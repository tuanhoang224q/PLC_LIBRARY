"""Shared helpers for phase 8.1 tools (get_template, validate_code, convert_ladder).

Read-only. Does not write to 20_structured/ or 30_templates/.

    template_dirs(include_conformance=False) -> dict[id, Path]
    resolve_template(template_id) -> Path | None     # accepts 'motor_start_stop' or 'g01_motor_start_stop'
    load_ir(ladder_ir=None, template_id=None) -> (data: dict, tests: dict | None, origin: str)
        ladder_ir: dict or JSON string (up to MAX_INPUT_BYTES). Invalid input -> InputError.
"""
from __future__ import annotations
import json
import re
from pathlib import Path

from plclib import ROOT

TEMPLATE_ROOT = ROOT / '30_templates'
MAX_INPUT_BYTES = 512 * 1024
_ID_RE = re.compile(r'^[A-Za-z0-9_]{1,80}$')


class InputError(ValueError):
    """Invalid input (malformed JSON, oversized input, unknown ID). Message returned directly to the model."""


def template_dirs(include_conformance: bool = False) -> dict[str, Path]:
    out: dict[str, Path] = {}
    patterns = ['G*/*/program.ladder.json'] + (['00_conformance/*/program.ladder.json'] if include_conformance else [])
    for pat in patterns:
        for f in sorted(TEMPLATE_ROOT.glob(pat)):
            out[f.parent.name] = f.parent
    return out


def resolve_template(template_id: str, include_conformance: bool = True) -> Path | None:
    tid = (template_id or '').strip()
    if not _ID_RE.match(tid):
        return None
    dirs = template_dirs(include_conformance)
    if tid in dirs:
        return dirs[tid]
    m = re.match(r'^(?:g\d\d|conformance)_(.+)$', tid)  # ID in templates_done.csv format
    if m and m.group(1) in dirs:
        return dirs[m.group(1)]
    return None


def load_ir(ladder_ir=None, template_id: str | None = None) -> tuple[dict, dict | None, str]:
    if ladder_ir is not None and template_id:
        raise InputError('Provide only one of ladder_ir or template_id.')
    if template_id:
        d = resolve_template(template_id)
        if d is None:
            raise InputError(f'Template "{template_id}" not found. Use get_template to list IDs.')
        data = json.loads((d / 'program.ladder.json').read_text(encoding='utf-8'))
        tc = d / 'testcases.json'
        tests = json.loads(tc.read_text(encoding='utf-8')) if tc.exists() else None
        return data, tests, d.relative_to(ROOT).as_posix()
    if ladder_ir is None:
        raise InputError('Missing ladder_ir (Ladder-IR JSON) or template_id.')
    if isinstance(ladder_ir, str):
        if len(ladder_ir.encode('utf-8')) > MAX_INPUT_BYTES:
            raise InputError(f'ladder_ir is too large (> {MAX_INPUT_BYTES} bytes).')
        try:
            ladder_ir = json.loads(ladder_ir)
        except json.JSONDecodeError as e:
            raise InputError(f'ladder_ir is not valid JSON: line {e.lineno}, column {e.colno}: {e.msg}') from None
    if not isinstance(ladder_ir, dict):
        raise InputError('ladder_ir must be a JSON object.')
    if len(json.dumps(ladder_ir).encode('utf-8')) > MAX_INPUT_BYTES:
        raise InputError(f'ladder_ir is too large (> {MAX_INPUT_BYTES} bytes).')
    return ladder_ir, None, 'inline'


def load_testcases(testcases) -> dict | None:
    if testcases is None:
        return None
    if isinstance(testcases, str):
        if len(testcases.encode('utf-8')) > MAX_INPUT_BYTES:
            raise InputError('testcases is too large.')
        try:
            testcases = json.loads(testcases)
        except json.JSONDecodeError as e:
            raise InputError(f'testcases is not valid JSON: {e.msg}') from None
    if not isinstance(testcases, dict) or not isinstance(testcases.get('cases'), list):
        raise InputError('testcases must be an object with a "cases" array (30_templates testcases.json format).')
    return testcases
