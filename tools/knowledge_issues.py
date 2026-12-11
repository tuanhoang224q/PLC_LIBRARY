"""Sổ lỗi GĐ 7.4. Chỉ ghi CSV lỗi, không duyệt hay sửa tri thức."""
import argparse
import csv
import json
import os
import re
import sys
import tempfile
import unicodedata
from collections import Counter
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIELDS = 'issue_id,created,source,area,record,doc_id,pages,cause,severity,summary,evidence,suggested_fix,status,proposal,approval,verified_by,notes'.split(',')
FINDING_FIELDS = 'area record doc_id pages cause severity summary evidence suggested_fix'.split()
AREAS = 'instructions memory_map error_code crossref template search skill tool'.split()
CAUSES = 'missing_data wrong_data retrieval'.split()
SEVERITIES = 'high medium low'.split()
STATUSES = 'OPEN PROPOSED APPROVED REJECTED APPLIED VERIFIED WONTFIX'.split()
TRANSITIONS = {
    'OPEN': {'PROPOSED', 'REJECTED', 'WONTFIX'},
    'PROPOSED': {'APPROVED', 'REJECTED', 'WONTFIX'},
    'APPROVED': {'APPLIED'}, 'APPLIED': {'VERIFIED', 'OPEN'},
    'VERIFIED': set(), 'REJECTED': set(), 'WONTFIX': set(),
}
AGENTS = {'codex', 'claude', 'agent', 'ai', 'bot', 'gpt'}
LEGACY = {
    'powershell_json': 'S45b: mcp_server.py call nhận @file.json hoặc stdin (-), giữ JSON UTF-8.',
    'search_manual_db': 'S45b: search_manual trả fallback khi không mở được SQLite.',
    'st_interface': 'S45b: validate_code nhận interface dạng danh sách {name,type,role}.',
    'st_var_role': 'S45b: evaluate_code_eval.py kiểm tên và kiểu đối với biến VAR thường.',
}


def normalized(value):
    return ' '.join(unicodedata.normalize('NFKC', value).casefold().split())


def key(row):
    return row['area'], row['record'], row['cause'], normalized(row['summary'])


def read_csv(path, fields=None, encoding='utf-8'):
    with path.open(encoding=encoding, newline='') as stream:
        reader = csv.DictReader(stream)
        if fields is not None and reader.fieldnames != fields:
            raise ValueError(f'{path.name}: header không hợp lệ')
        rows = list(reader)
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f'{path.name}: sai số cột')
        return rows


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def atomic_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', newline='', dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            stream.close()
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def pages_text(pages):
    if isinstance(pages, str):
        if not re.fullmatch(r'[1-9]\d*(?:\s*[-,]\s*[1-9]\d*)*', pages):
            raise ValueError(f'Trang không hợp lệ: {pages!r}')
        # A pair denotes an inclusive range; additional comma values are pages.
        parts = [part.strip() for part in pages.split(',')]
        for part in parts:
            nums = [int(n) for n in part.split('-')]
            if len(nums) > 2 or nums != sorted(nums):
                raise ValueError(f'Trang không hợp lệ: {pages!r}')
        return ','.join(parts)
    if not isinstance(pages, list) or not pages or any(type(p) is not int or p < 1 for p in pages):
        raise ValueError(f'Trang không hợp lệ: {pages!r}')
    if pages != sorted(pages):
        raise ValueError('Trang phải tăng dần')
    return str(pages[0]) if len(pages) == 1 or len(pages) == 2 and pages[0] == pages[1] else '-'.join(map(str, pages)) if len(pages) == 2 else ','.join(map(str, pages))


class Ledger:
    def __init__(self, root):
        self.root = root
        self.tracking = root / 'tracking'
        self.path = self.tracking / 'knowledge_issues.csv'
        self.rows = read_csv(self.path, FIELDS) if self.path.exists() else []

    def source(self, doc_id, pages):
        if not re.fullmatch(r'[0-9a-f]{12}', doc_id):
            raise ValueError(f'doc_id không hợp lệ: {doc_id!r}')
        if not hasattr(self, 'registry'):
            self.registry = {r['doc_id']: r for r in read_csv(self.tracking / 'registry.csv', encoding='utf-8-sig')}
        if doc_id not in self.registry:
            raise ValueError(f'doc_id không có trong registry: {doc_id}')
        pages = pages_text(pages)
        limit = int(self.registry[doc_id]['pages'] or 0)
        if max(map(int, re.findall(r'\d+', pages))) > limit:
            raise ValueError(f'{doc_id}: trang {pages} ngoài 1..{limit}')
        return pages

    def save(self):
        atomic_csv(self.path, self.rows)

    def add(self, candidates):
        seen = {key(row) for row in self.rows}
        next_id = max((int(row['issue_id'].split('-')[1]) for row in self.rows), default=0) + 1
        count = 0
        for candidate in candidates:
            row = dict.fromkeys(FIELDS, '')
            row.update(created=date.today().isoformat(), status='OPEN')
            row.update(candidate)
            if key(row) in seen:
                continue
            row['issue_id'] = f'KI-{next_id:04d}'
            self.rows.append(row)
            seen.add(key(row))
            next_id += 1
            count += 1
        if count or not self.path.exists():
            self.save()
        return count

    def get(self, issue_id):
        for row in self.rows:
            if row['issue_id'] == issue_id:
                return row
        raise ValueError(f'Không tìm thấy {issue_id}')

    def approval(self, issue_id):
        path = self.tracking / 'approvals.csv'
        if not path.exists():
            return None
        rows = read_csv(path, 'issue_id,decision,approver,date,note'.split(','))
        matches = [row for row in rows if row['issue_id'] == issue_id]
        if not matches:
            return None
        row = matches[-1]
        name = normalized(row['approver'])
        if row['decision'] != 'approved' or not name or name in AGENTS or not row['date'].strip():
            return None
        return row

    def proposal(self, row):
        expected = f"tracking/proposals/{row['issue_id']}.json"
        if row['proposal'] != expected:
            raise ValueError(f"{row['issue_id']}: proposal phải là {expected}")
        path = self.root / expected
        if not path.is_file():
            raise ValueError(f'Thiếu proposal {expected}')
        data = read_json(path)
        if not isinstance(data, dict) or data.get('issue_id') != row['issue_id']:
            raise ValueError(f'Proposal sai issue_id: {expected}')

    def set_status(self, issue_id, status, note=''):
        row = self.get(issue_id)
        previous = row['status']
        if status not in TRANSITIONS[previous]:
            raise ValueError(f'Chuyển trạng thái không hợp lệ: {previous} -> {status}')
        updated = row.copy()
        if status == 'PROPOSED':
            updated['proposal'] = f'tracking/proposals/{issue_id}.json'
            self.proposal(updated)
        if status in {'APPROVED', 'APPLIED', 'VERIFIED'}:
            self.proposal(updated)
            approval = self.approval(issue_id)
            if not approval:
                raise ValueError('Thiếu quyết định approved của người dùng trong approvals.csv')
            updated['approval'] = f"{approval['approver']} ({approval['date']})"
        if status == 'VERIFIED':
            if not note.strip():
                raise ValueError('VERIFIED cần --note nêu bằng chứng eval chạy lại')
            updated['verified_by'] = note.strip()
        if status == 'OPEN':
            updated.update(proposal='', approval='', verified_by='')
        updated['status'] = status
        entry = f'[{date.today().isoformat()} {previous}->{status}]'
        updated['notes'] = '\n'.join(filter(None, [row['notes'], entry, note.strip()]))
        row.update(updated)
        self.save()

    def check(self):
        errors = []
        seen = set()
        duplicates = set()
        for row in self.rows:
            issue_id = row['issue_id']
            try:
                if not re.fullmatch(r'KI-\d{4,}', issue_id) or int(issue_id[3:]) < 1 or issue_id in seen:
                    raise ValueError('ID sai hoặc trùng')
                seen.add(issue_id)
                if key(row) in duplicates:
                    raise ValueError('Khóa chống trùng bị lặp')
                duplicates.add(key(row))
                date.fromisoformat(row['created'])
                for field, allowed in [('area', AREAS), ('cause', CAUSES), ('severity', SEVERITIES), ('status', STATUSES)]:
                    if row[field] not in allowed:
                        raise ValueError(f'{field}={row[field]!r} không hợp lệ')
                for field in ('source', 'record', 'summary', 'evidence', 'suggested_fix'):
                    if not row[field].strip():
                        raise ValueError(f'Thiếu {field}')
                if row['doc_id'] or row['pages']:
                    self.source(row['doc_id'], row['pages'])
                history = re.findall(r'\[\d{4}-\d\d-\d\d ([A-Z]+)->([A-Z]+)\]', row['notes'])
                for index, (before, after) in enumerate(history):
                    if after not in TRANSITIONS.get(before, set()) or index and history[index-1][1] != before:
                        raise ValueError('Lịch sử chuyển trạng thái không hợp lệ')
                if history and history[-1][1] != row['status']:
                    raise ValueError('Trạng thái không khớp lịch sử')
                historical = (row['status'] == 'VERIFIED' and row['record'] in LEGACY and
                              row['source'].startswith('S45b historical: ') and row['verified_by'] == LEGACY[row['record']])
                if row['status'] in {'PROPOSED', 'APPROVED', 'APPLIED', 'VERIFIED'} and not historical:
                    self.proposal(row)
                    if row['status'] != 'PROPOSED' and (not self.approval(issue_id) or not row['approval']):
                        raise ValueError('Thiếu phê duyệt hợp lệ')
                    if row['status'] == 'VERIFIED' and not row['verified_by'].strip():
                        raise ValueError('Thiếu bằng chứng kiểm lại')
            except (ValueError, KeyError, TypeError, OSError) as exc:
                errors.append(f'{issue_id}: {exc}')
        return errors


def eval_candidates(ledger):
    tracking = ledger.tracking
    gold_path = ledger.root / '50_eval/eval_v2_en.json'
    gold = {r['id']: r for r in read_json(gold_path)['items']} if gold_path.exists() else {}

    def base(item, path):
        definition = gold.get(item['id'], {})
        source = next(iter(definition.get('sources', [])), {})
        doc_id = source.get('doc_id', '')
        pages = ledger.source(doc_id, source['pages']) if doc_id else ''
        return dict(source=f'tracking/{path.name}', record=item['id'], doc_id=doc_id, pages=pages)

    candidates = []
    for name in ('eval_last_en.json', 'eval_baseline_en.json', 'eval_last.json', 'eval_baseline.json'):
        path = tracking / name
        if not path.exists():
            continue
        for item in read_json(path)['retrieval']:
            if item['literal'] and item['assisted']:
                continue
            failed = [check for check in item['detail'] if not check['ok']]
            evidence = json.dumps(failed, ensure_ascii=False, sort_keys=True)
            if item['id'] == 'B37':
                manual = next(ledger.root.glob('10_processed/text/*/8a53125452ab.md'), None)
                if manual:
                    page = manual.read_text(encoding='utf-8').split('<!-- page: 277 -->', 1)[1].split('<!-- page: 278 -->', 1)[0]
                    quote = 'Invalid value at "Input_PER" parameter. Check whether an error is pending at the analog input.'
                    if quote in page:
                        evidence += '\nPDF 277: ' + quote
            candidates.append(dict(base(item, path), area='search', cause='retrieval',
                severity='medium' if not item['assisted'] else 'low',
                summary='Eval truy xuất không đạt' + (' cả literal và assisted' if not item['assisted'] else ' literal (assisted đạt)'),
                evidence=evidence, suggested_fix='Kiểm tra ranking, alias và câu truy vấn; chạy lại check thất bại.',
                notes='B37: Input_PER, trang PDF 277 không vào top 10.' if item['id'] == 'B37' else ''))
    path = tracking / 'eval_e2e_s45.json'
    if path.exists():
        for item in read_json(path)['answers']['items']:
            if item['score'] >= 0.8:
                continue
            missing_cite = not item.get('cites_source', False)
            candidates.append(dict(base(item, path), area='skill',
                cause='retrieval' if missing_cite else 'wrong_data', severity='low',
                summary='Eval end-to-end dưới 0.8, cần người xem',
                evidence=json.dumps(item, ensure_ascii=False, sort_keys=True),
                suggested_fix='Đối chiếu câu trả lời, manual và tiêu chí chấm trước khi đề xuất sửa.',
                notes='cần phân loại tay; thiếu trích nguồn gold hoặc khác nguồn hợp lệ.' if missing_cite else 'cần phân loại tay; lệch facts có thể do cách chấm, chưa xác nhận dữ liệu sai.'))
    return candidates


NOTE_RULES = [
    ('powershell_json', 'tool', 'retrieval', r'PowerShell.*(?:JSON|stdin)', 'PowerShell truyền JSON không ổn định'),
    ('search_manual_db', 'tool', 'retrieval', r'unable to open database file', 'search_manual không mở được SQLite'),
    ('st_interface', 'tool', 'retrieval', r'(?:interface.*(?:danh sách|list|mapping|ánh xạ)|(?:danh sách|list).*interface)', 'validate_code ST không nhận interface dạng danh sách'),
    ('st_var_role', 'tool', 'retrieval', r'VAR thường|VAR normal|role mismatch|role.*(?:sai|mismatch)|(?:sai|mismatch).*role', 'Bộ chấm ST không nhận role của VAR thường'),
    ('rg_missing', 'tool', 'missing_data', r'rg (?:không có|khong co|unavailable|not found)', 'Thiếu rg trong môi trường agent'),
    ('template_search', 'search', 'retrieval', r'get_template.*(?:không sát|khong sat|irrelevant)', 'Tìm mẫu theo truy vấn trả kết quả không sát'),
    ('map_address_fx5u', 'search', 'retrieval', r'map_address FX5U unavailable', 'map_address FX5U không có kết quả'),
    ('map_address_invalid_source', 'skill', 'retrieval', r'map_address.*không kèm nguồn', 'map_address địa chỉ sai không kèm nguồn'),
    ('instruction_section', 'skill', 'missing_data', r'get_instruction.*không ghi số mục', 'get_instruction thiếu số mục tài liệu'),
    ('ir_argument', 'tool', 'retrieval', r'(?:unexpected keyword argument [\'\"]ir[\'\"]|dùng nhầm khóa ir)', 'Gọi validate_code nhầm khóa ir'),
    ('ir_schema', 'skill', 'retrieval', r'IR.*(?:missing comment|thiếu comment)|convert_ladder.*required property', 'IR thiếu trường bắt buộc khi sinh code'),
]


def notes_candidates(path, root):
    source = path.resolve().relative_to(root.resolve()).as_posix() if path.resolve().is_relative_to(root.resolve()) else str(path)
    candidates = []
    for line in path.read_text(encoding='utf-8').splitlines():
        for record, area, cause, pattern, summary in NOTE_RULES:
            if re.search(pattern, line, re.I):
                candidates.append(dict(source=source, area=area, record=record, cause=cause,
                    severity='low', summary=summary, evidence=line[:1500],
                    suggested_fix=LEGACY.get(record, 'Xem lại ghi chú và tái hiện lỗi trước khi đề xuất sửa.')))
        if len(line) < 1000 and re.search(r'(?:thiếu dữ liệu|không có dữ liệu|không tìm thấy|missing data|no data|not found|tool error|lỗi công cụ)', line, re.I) and not re.search(r'rg |đề không|không có mã lỗi', line, re.I):
            summary = line.strip(' -\t')
            candidates.append(dict(source=source, area='search', record='agent_notes', cause='missing_data',
                severity='low', summary=summary, evidence=line, suggested_fix='Cần người xem và tái hiện vấn đề.', notes='cần phân loại tay'))
    return candidates


def findings_candidates(ledger, path):
    data = read_json(path)
    if not isinstance(data, list):
        raise ValueError('Findings phải là danh sách JSON')
    result = []
    for index, item in enumerate(data, 1):
        if not isinstance(item, dict) or any(field not in item for field in FINDING_FIELDS):
            raise ValueError(f'Finding {index}: thiếu trường bắt buộc')
        row = {field: item[field] for field in FINDING_FIELDS}
        for field in FINDING_FIELDS:
            if field != 'pages' and (not isinstance(row[field], str) or not row[field].strip()):
                raise ValueError(f'Finding {index}: {field} phải là chuỗi không rỗng')
        for field, allowed in [('area', AREAS), ('cause', CAUSES), ('severity', SEVERITIES)]:
            if row[field] not in allowed:
                raise ValueError(f'Finding {index}: {field} không hợp lệ')
        row['pages'] = ledger.source(row['doc_id'], row['pages'])
        row['source'] = str(path)
        result.append(row)
    return result


def report(rows):
    print(f'Tổng issue: {len(rows)}')
    for field, values in [('status', STATUSES), ('cause', CAUSES), ('area', AREAS)]:
        counts = Counter(row[field] for row in rows)
        print(field + ': ' + ', '.join(f'{value}={counts[value]}' for value in values))
    ages = [(date.today() - date.fromisoformat(row['created'])).days for row in rows if row['status'] in {'OPEN', 'PROPOSED', 'APPROVED', 'APPLIED'}]
    print(f'Tuổi issue chưa kết thúc: min={min(ages, default=0)}, max={max(ages, default=0)}, TB={sum(ages)/len(ages) if ages else 0:.1f} ngày')
    print('Chờ duyệt:')
    for row in rows:
        if row['status'] == 'PROPOSED':
            print(f"  {row['issue_id']} {row['record']} {row['summary']}")


def self_test():
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        tracking = root / 'tracking'
        tracking.mkdir()
        (tracking / 'registry.csv').write_text('doc_id,pages\nabcdef123456,5\n', encoding='utf-8')
        ledger = Ledger(root)
        finding = dict(area='instructions', record='TEST', doc_id='abcdef123456', pages=[1, 2], cause='wrong_data', severity='medium', summary='Sai dữ liệu', evidence='source', suggested_fix='Sửa')
        path = tracking / 'test.json'
        path.write_text(json.dumps([finding]), encoding='utf-8')
        assert ledger.add(findings_candidates(ledger, path)) == 1
        assert ledger.add(findings_candidates(ledger, path)) == 0
        assert not ledger.check()

        def rejected(action):
            try:
                action()
            except ValueError:
                return
            raise AssertionError('Phải từ chối')

        for invalid in (dict(finding, pages=[6]), dict(finding, doc_id='ffffffffffff'), dict(finding, cause='unclear')):
            path.write_text(json.dumps([invalid]), encoding='utf-8')
            rejected(lambda: findings_candidates(ledger, path))
        rejected(lambda: ledger.set_status('KI-0001', 'APPROVED'))
        rejected(lambda: ledger.set_status('KI-0001', 'PROPOSED'))
        proposals = tracking / 'proposals'
        proposals.mkdir()
        (proposals / 'KI-0001.json').write_text('{"issue_id":"KI-0001"}', encoding='utf-8')
        ledger.set_status('KI-0001', 'PROPOSED')
        rejected(lambda: ledger.set_status('KI-0001', 'APPROVED'))
        approval_path = tracking / 'approvals.csv'
        approval_path.write_text('issue_id,decision,approver,date,note\nKI-0001,approved,CODEX,2026-12-09,test\n', encoding='utf-8')
        rejected(lambda: ledger.set_status('KI-0001', 'APPROVED'))
        approval_path.write_text('issue_id,decision,approver,date,note\nKI-0001,approved,Human Test,2026-12-09,test\n', encoding='utf-8')
        ledger.set_status('KI-0001', 'APPROVED')
        ledger.set_status('KI-0001', 'APPLIED')
        rejected(lambda: ledger.set_status('KI-0001', 'VERIFIED'))
        ledger.set_status('KI-0001', 'OPEN', 'Eval chưa đạt')
        ledger.set_status('KI-0001', 'PROPOSED')
        ledger.set_status('KI-0001', 'APPROVED')
        ledger.set_status('KI-0001', 'APPLIED')
        ledger.set_status('KI-0001', 'VERIFIED', 'Eval đạt')
        assert not Ledger(root).check()
        assert not ledger.path.read_bytes().startswith(b'\xef\xbb\xbf')
        note = tracking / 'agent.md'
        note.write_text('PowerShell stripped JSON quotes\nsearch_manual: unable to open database file\n', encoding='utf-8')
        assert ledger.add(notes_candidates(note, root)) == 2
        assert ledger.add(notes_candidates(note, root)) == 0
        assert not ledger.check()
    print('SELF-TEST OK')


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    sub = parser.add_subparsers(dest='command')
    sub.add_parser('ingest-eval')
    for command in ('ingest-agent-notes', 'ingest-findings'):
        sub.add_parser(command).add_argument('file', type=Path)
    listing = sub.add_parser('list')
    for field, choices in [('status', STATUSES), ('cause', CAUSES), ('area', AREAS)]:
        listing.add_argument('--' + field, choices=choices)
    sub.add_parser('show').add_argument('issue_id')
    status = sub.add_parser('set-status')
    status.add_argument('issue_id')
    status.add_argument('status', choices=STATUSES)
    status.add_argument('--note', default='')
    sub.add_parser('report')
    sub.add_parser('check')
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not args.command:
        parser.error('Cần lệnh hoặc --self-test')
    try:
        ledger = Ledger(ROOT)
        if args.command == 'ingest-eval':
            print(f'Thêm {ledger.add(eval_candidates(ledger))} issue')
        elif args.command == 'ingest-agent-notes':
            print(f'Thêm {ledger.add(notes_candidates(args.file, ROOT))} issue')
        elif args.command == 'ingest-findings':
            print(f'Thêm {ledger.add(findings_candidates(ledger, args.file))} issue')
        elif args.command == 'show':
            print(json.dumps(ledger.get(args.issue_id), ensure_ascii=False, indent=2))
        elif args.command == 'list':
            for row in ledger.rows:
                if all(not getattr(args, field) or row[field] == getattr(args, field) for field in ('status', 'cause', 'area')):
                    print(f"{row['issue_id']} {row['status']} {row['area']} {row['cause']} {row['record']} | {row['summary']}")
        elif args.command == 'set-status':
            ledger.set_status(args.issue_id, args.status, args.note)
            print(f'{args.issue_id}: {args.status}')
        elif args.command == 'report':
            report(ledger.rows)
        else:
            if not ledger.path.exists():
                raise ValueError('Thiếu knowledge_issues.csv')
            errors = ledger.check()
            if errors:
                print('\n'.join(errors), file=sys.stderr)
                return 1
            print(f'CHECK OK: {len(ledger.rows)} issue')
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f'Lỗi: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
