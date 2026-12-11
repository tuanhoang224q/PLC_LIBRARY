"""Phase 7.0 - grade the PLC_LIBRARY eval suite.

Three parts:
  1. Validate the gold dataset: record IDs, memory regions, doc_id and pages exist; paraphrase proportion (library is English-only since 3B).
  2. Retrieval: run checks through the same code as the MCP server (mcp_server.call_tool).
       literal  = use the original question terms (measure raw retrieval, Phase 3.1 decision)
       assisted = literal passes, OR translated checks pass (model translates into manual terminology)
  3. (optional) --answers <file.json>: grade answers {id: "text"} on facts, citations, and ST/Ladder.

    python tools/evaluate_eval.py                 # grade, write tracking/eval_last.json, compare with baseline
    python tools/evaluate_eval.py --baseline      # ghi tracking/eval_baseline.json
    python tools/evaluate_eval.py --answers answers.json
"""
from __future__ import annotations
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plclib import ROOT  # noqa: E402
import mcp_server as mcp  # noqa: E402

EVAL = ROOT / '50_eval/eval_v0.json'
THRESHOLD, GAP = 0.80, 0.15  # Phase 3.1 criteria in GOAL_MAP


def norm(s: str) -> str:
    return mcp._norm(s)


# ------------------------------------------------------------ 1. gold

def validate_gold(items: list[dict]) -> list[str]:
    errs = []
    ids = {r['id'] for r in mcp._instructions()}
    regions = {(m['family'], r['name']) for m in mcp._maps() for r in m['regions']}
    with open(ROOT / 'tracking/registry.csv', encoding='utf-8-sig', newline='') as f:
        pages = {r['doc_id']: int(r['pages'] or 0) for r in csv.DictReader(f)}
    seen = set()
    for it in items:
        i = it['id']
        if i in seen:
            errs.append(f'{i}: duplicate id')
        seen.add(i)
        for k in ('group', 'lang', 'style', 'question', 'answer', 'facts', 'sources', 'checks'):
            if not it.get(k):
                errs.append(f'{i}: missing {k}')
        for s in it.get('sources', []):
            n = pages.get(s['doc_id'])
            if n is None:
                errs.append(f"{i}: doc_id {s['doc_id']} not found in registry")
            elif not (1 <= s['pages'][0] <= s['pages'][1] <= n):
                errs.append(f"{i}: pages {s['pages']} outside 1..{n} for {s['doc_id']}")
        for c in it.get('checks', []):
            e = c['expect']
            for x in e.get('ids_any', []) + e.get('ids_all', []):
                if x not in ids:
                    errs.append(f'{i}: record {x} does not exist')
            if 'region' in e and not any(name == e['region'] for _, name in regions):
                errs.append(f"{i}: region {e['region']!r} does not exist")
            for d in e.get('doc_ids_any', []):
                if d not in pages:
                    errs.append(f'{i}: doc_id {d} not found in registry')
            if c.get('as') not in ('literal', 'translated'):
                errs.append(f'{i}: checks.as must be literal|translated')
    n = len(items)
    vi = sum(it['lang'] == 'vi' for it in items) / n
    para = sum(it['style'] == 'paraphrase' for it in items) / n
    if not 30 <= n <= 150:  # Phase 7.2: dataset expanded to 150 questions
        errs.append(f'question count {n} outside 30–150')
    if para < 0.20:
        errs.append(f'paraphrase {para:.0%} < 20%')
    return errs


# ------------------------------------------------------------ 2. retrieval

def run_check(c: dict) -> tuple[bool, str]:
    data = mcp.call_tool(c['tool'], c['args'])
    e, k = c['expect'], c.get('k', 5)
    res = data.get('results', [])[:k]
    if c['tool'] == 'get_instruction':
        got = [r.get('id') for r in res]
        if 'ids_all' in e:
            return all(x in got for x in e['ids_all']), str(got)
        return any(x in got for x in e['ids_any']), str(got)
    if c['tool'] == 'map_address':
        if e.get('error'):
            ok = 'error' in data or any('error' in r for r in data.get('results', []))
            return ok and data.get('count', 0) == 0, data.get('error') or str(data.get('results'))[:80]
        if e.get('none'):
            return data.get('count', 0) == 0 and 'error' not in data, f"count={data.get('count')}"
        got = [r['region']['name'] for r in res if isinstance(r.get('region'), dict)]
        return e['region'] in got, str(got)
    if c['tool'] == 'search_manual':
        def hit(r):
            if r['doc_id'] not in e['doc_ids_any']:
                return False
            if 'pages' in e:
                a, b = e['pages']
                return r['page_start'] <= b and r['page_end'] >= a
            return True
        return any(hit(r) for r in res), str([(r['doc_id'], r['page_start']) for r in res])
    raise ValueError(c['tool'])


def run_retrieval(items: list[dict]) -> list[dict]:
    out = []
    for it in items:
        lit = [c for c in it['checks'] if c['as'] == 'literal']
        tra = [c for c in it['checks'] if c['as'] == 'translated']
        rl = [run_check(c) for c in lit]
        rt = [run_check(c) for c in tra]
        literal = all(ok for ok, _ in rl) if rl else False
        assisted = literal or (bool(rt) and all(ok for ok, _ in rt))
        out.append({'id': it['id'], 'group': it['group'], 'lang': it['lang'], 'style': it['style'],
                    'literal': literal, 'assisted': assisted,
                    'detail': [{'as': c['as'], 'tool': c['tool'], 'args': c['args'], 'ok': ok, 'got': g}
                               for c, (ok, g) in zip(lit + tra, rl + rt)]})
    return out


def aggregate(rows: list[dict], key: str) -> dict:
    agg = {'all': summarize(rows)}
    for dim in ('group', 'lang', 'style'):
        for v in sorted({r[dim] for r in rows}):
            agg[f'{dim}={v}'] = summarize([r for r in rows if r[dim] == v])
    agg['lang=vi&style=paraphrase'] = summarize([r for r in rows if r['lang'] == 'vi' and r['style'] == 'paraphrase'])
    return agg


def summarize(rows: list[dict]) -> dict:
    n = len(rows)
    return {'n': n, 'literal': round(sum(r['literal'] for r in rows) / n, 3) if n else None,
            'assisted': round(sum(r['assisted'] for r in rows) / n, 3) if n else None}


# Policy since 3B: the library is English-only; agents translate user questions and search in English
# (plc-programming skill). The primary metric is 'assisted'; 'literal' is retained for monitoring.
PRIMARY = 'assisted'


def decide_3_1(agg: dict, metric: str = PRIMARY) -> dict:
    kw = agg['style=keyword'][metric]
    weak = {k: agg[k][metric] for k in ('lang=vi', 'style=paraphrase') if agg.get(k, {}).get('n')}
    reasons = [f'{k} {metric} {v:.0%} < {THRESHOLD:.0%}' for k, v in weak.items() if v < THRESHOLD]
    reasons += [f'{k} trails keyword ({kw:.0%}) by ≥ {GAP:.0%}' for k, v in weak.items() if kw - v >= GAP]
    return {'metric': metric, 'needed': bool(reasons), 'reasons': reasons}


# ------------------------------------------------------------ 3. answers

ST_RE = re.compile(r':=|\bEND_IF\b|\bVAR\b|\bIF\b.+\bTHEN\b', re.S)
LD_RE = re.compile(r'ladder|\bLD\b|\bLDI\b|\bOUT\b|--\[|\]--|\(\s*\)|rung|"rungs"', re.I)


def grade_answers(items: list[dict], answers: dict) -> dict:
    rows = []
    for it in items:
        text = answers.get(it['id'])
        if text is None:
            continue
        n, low = norm(text), text.lower()

        def has(alt: str) -> bool:  # short facts (≤3 characters: s, d, n, PT, d+1) must match whole terms
            if len(norm(alt)) <= 3:
                return re.search(r'(?<![\w+])' + re.escape(alt.lower()) + r'(?![\w+])', low) is not None
            return norm(alt) in n
        facts = [any(has(alt) for alt in grp) for grp in it['facts']]
        cites = [s['doc_id'] for s in it['sources'] if s['doc_id'] in text]
        score = sum(facts) / len(facts)
        row = {'id': it['id'], 'facts': f'{sum(facts)}/{len(facts)}', 'cites_source': bool(cites)}
        parts = [score, 1.0 if cites else 0.0]
        if it.get('code'):
            st = bool(ST_RE.search(text)) if it['code'].get('require_st') else True
            ld = bool(LD_RE.search(text)) if it['code'].get('require_ladder') else True
            row.update(has_st=st, has_ladder=ld)
            parts += [float(st), float(ld)]
        row['score'] = round(sum(parts) / len(parts), 3)
        rows.append(row)
    return {'n': len(rows), 'mean': round(sum(r['score'] for r in rows) / len(rows), 3) if rows else None, 'items': rows}


# ------------------------------------------------------------ main

def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--eval', type=Path, default=EVAL)
    ap.add_argument('--baseline', action='store_true', help='Save results as baseline')
    ap.add_argument('--answers', type=Path, help='JSON {id: answer} for end-to-end grading')
    ap.add_argument('--session', default='')
    args = ap.parse_args()
    spec = json.loads(args.eval.read_text(encoding='utf-8'))
    items = spec['items']

    errs = validate_gold(items)
    print(f'Dataset: {len(items)} questions · vi {sum(i["lang"] == "vi" for i in items)} · paraphrase {sum(i["style"] == "paraphrase" for i in items)}')
    if errs:
        print('DATASET ERRORS:'); [print('  -', e) for e in errs]
        return 1
    print('  OK gold: record IDs, memory regions, doc_id and pages are valid')

    rows = run_retrieval(items)
    agg = aggregate(rows, 'literal')
    print(f'\n{"group":28} {"n":>3} {"literal":>8} {"assisted":>9}')
    for k, v in agg.items():
        if v['n']:
            print(f'{k:28} {v["n"]:>3} {v["literal"]:>8.0%} {v["assisted"]:>9.0%}')
    fails = [r for r in rows if not r['literal']]
    print(f'\nLiteral failures ({len(fails)}):')
    for r in fails:
        bad = [d for d in r['detail'] if d['as'] == 'literal' and not d['ok']] or [{'tool': '-', 'args': {}, 'got': 'no literal check'}]
        print(f"  {r['id']} [{r['lang']}/{r['style']}] assisted={'PASS' if r['assisted'] else 'NO'} · {bad[0]['tool']} {json.dumps(bad[0]['args'], ensure_ascii=False)} → {bad[0]['got'][:70]}")
    decision = decide_3_1(agg)
    lit = decide_3_1(agg, 'literal')
    print(f"\nRetrieval below threshold by {decision['metric']} (primary metric): {'YES' if decision['needed'] else 'NO'}"
          f" · by literal (reference): {'YES' if lit['needed'] else 'NO'}")
    for r in decision['reasons']:
        print('  -', r)

    report = {'eval_version': spec['version'], 'session': args.session, 'items': len(items),
              'summary': agg, 'decision_3_1': decision, 'retrieval': rows}
    if args.answers:
        report['answers'] = grade_answers(items, json.loads(args.answers.read_text(encoding='utf-8')))
        print(f"\nAnswer grading: {report['answers']['n']} questions, mean score {report['answers']['mean']}")
    sfx = '_en' if str(args.eval).endswith('_en.json') else ''
    base_path = ROOT / f'tracking/eval_baseline{sfx}.json'
    if not args.baseline and base_path.exists():
        base = json.loads(base_path.read_text(encoding='utf-8'))['summary']
        print('\nCompared with baseline (literal):')
        for k in ('all', 'lang=vi', 'style=paraphrase'):
            if k in base:
                print(f"  {k:20} {base[k]['literal']:.0%} → {agg[k]['literal']:.0%}")
    out = base_path if args.baseline else ROOT / f'tracking/eval_last{sfx}.json'
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'\nWrote {out.relative_to(ROOT).as_posix()}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
