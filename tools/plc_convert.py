"""Chuyển Ladder-IR sang ST, FX3U IL, PLCopen XML LD và Siemens LAD."""
from __future__ import annotations

import argparse
import copy
import json
import subprocess
import sys
from pathlib import Path

from jsonschema import ValidationError

import ladder_ir as ir
import plc_io

TARGETS = {
    'st': 'program.st',
    'fx3u_il': 'program.fx3u.il',
    'plcopen_xml': 'program.plcopen.xml',
    'siemens_lad': 'siemens_lad.md',
}
ALIASES = {
    'mitsubishi': 'fx3u_il', 'il': 'fx3u_il', 'fx3u': 'fx3u_il',
    'codesys': 'plcopen_xml', 'plcopen': 'plcopen_xml', 'xml': 'plcopen_xml',
    'ld': 'plcopen_xml', 'siemens': 'siemens_lad', 'tia': 'siemens_lad',
    'lad': 'siemens_lad',
}
FORMAT_NOTES = {
    'st': 'Profile CODESYS Standard: TON(IN, PT), CTU(CU, RESET, PV kiểu WORD). Cần map I/O và build trong IDE.',
    'fx3u_il': 'Mnemonic FX3U, T0-T191 bước 100 ms. Nhập opcode/operand bằng chế độ list/mnemonic của GX Works cho CPU FX3U, convert/rebuild; đuôi .il không bảo đảm import trực tiếp.',
    'plcopen_xml': 'PLCopen XML LD TC6 2.01. Các mẫu trong repo đã qua XSD; chưa thử import/build CODESYS. Cần chọn thư viện Standard, nối task và map I/O.',
    'siemens_lad': 'Mô tả network để dựng tay trong TIA Portal, không phải file import. Map tag và kiểm tra chân TON/CTU theo CPU.',
}
NOTE = ('Kết quả do emitter của Ladder-IR sinh; các mẫu repo ở mức software_checked '
        '(mô hình ST/IL). Lần chuyển này chưa kiểm thử scan, XSD, import/compile IDE '
        'hoặc PLC thật. Cần rà soát an toàn và kiểm tra trên thiết bị đích.')


def _error(stage: str, message: str) -> dict:
    return {'error': message, 'errors': [{'stage': stage, 'message': message}]}


def _targets(targets: list[str] | str | None) -> list[str]:
    if targets is None:
        return list(TARGETS)
    if isinstance(targets, str):
        targets = targets.replace(',', ' ').split()
    valid = ', '.join(TARGETS)
    if not isinstance(targets, list) or not targets:
        raise ValueError(f'Cần ít nhất một target hợp lệ: {valid}.')
    selected = []
    for item in targets:
        name = item.strip().lower() if isinstance(item, str) else ''
        name = ALIASES.get(name, name)
        if name not in TARGETS:
            raise ValueError(f'Target không hợp lệ: {item!r}. Target hợp lệ: {valid}.')
        if name not in selected:
            selected.append(name)
    return selected


def _warnings(data: dict, targets: list[str]) -> list[str]:
    warnings = []
    if data['profile'] == 'analog_v1' and 'fx3u_il' in targets:
        warnings.append('analog_v1 dành riêng D7000-D7999/M7000-M7679 cho vùng tạm FX3U; tránh dùng chúng trong chương trình khác và không cấp D tạm làm file register.')
    for rung in data['rungs']:
        action = rung['action']
        kind, operator = action['kind'], action.get('operator')
        if kind == 'convert' and operator in {'REAL_TO_INT', 'REAL_TO_DINT'}:
            warnings.append(f'{rung["id"]}: {operator} cắt phần lẻ về 0; manual FX3U trang PDF 519-520 mâu thuẫn giữa cắt và làm tròn. Chặn ngoài miền đích và kiểm tra trên CPU.')
        if kind == 'math' and operator == 'DIV':
            warnings.append(f'{rung["id"]}: DIV cần chặn mẫu số bằng 0 (REAL dùng dải epsilon). Validator không chứng minh điều kiện EN; mô hình báo lỗi khi chia 0. Chia nguyên cắt về 0, MIN/-1 theo hợp đồng wrap.')
    return warnings


def convert_ladder(ladder_ir: dict | str | None = None, template_id: str | None = None,
                   targets: list[str] | str | None = None) -> dict:
    try:
        selected = _targets(targets)
        data, _, origin = plc_io.load_ir(ladder_ir, template_id)
    except (plc_io.InputError, ValueError, TypeError, OSError, RecursionError, OverflowError) as exc:
        return _error('input', str(exc))
    try:
        ir.validate(data)
    except ValidationError as exc:
        return _error('schema', f'Ladder-IR sai schema: {exc.message}')
    except (ValueError, TypeError, KeyError, OverflowError, RecursionError) as exc:
        return _error('semantic', f'Ladder-IR không hợp lệ: {exc}')

    emitters = {'st': ir.emit_st, 'fx3u_il': ir.emit_il,
                'plcopen_xml': ir.emit_xml, 'siemens_lad': ir.emit_siemens}
    outputs = {}
    for target in selected:
        try:
            text = emitters[target](data)
        except (ValueError, TypeError, KeyError, OverflowError, RecursionError) as exc:
            return _error('emit', f'Không thể sinh {target}: {exc}')
        note = FORMAT_NOTES[target]
        if target == 'fx3u_il' and data['profile'] == 'analog_v1':
            note += ' Vùng tạm D7000-D7999/M7000-M7679 dành riêng cho exporter analog_v1.'
        outputs[target] = {'filename': TARGETS[target], 'text': text,
                           'lines': len(text.splitlines()), 'format_note': note}
    return {'id': data['id'], 'title': data['title'], 'profile': data['profile'],
            'origin': origin, 'outputs': outputs,
            'bindings_fx3u': data['bindings']['mitsubishi_fx3u'],
            'warnings': _warnings(data, selected), 'note': NOTE}


def _check_output_path(path: Path) -> Path:
    resolved = path.resolve()
    for name in ('20_structured', '30_templates'):
        protected = (ir.ROOT / name).resolve()
        if resolved.is_relative_to(protected):
            raise ValueError(f'Không được ghi --out vào {name}/ hoặc thư mục con.')
    return resolved


def _write_outputs(result: dict, directory: Path) -> None:
    directory = _check_output_path(directory)
    paths = [(directory / item['filename'], item['text'])
             for item in result['outputs'].values()]
    for path, _ in paths:
        _check_output_path(path)
        if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_nlink > 1)):
            raise ValueError(f'Không thể ghi đè liên kết hoặc đối tượng không phải file thường: {path}')
    directory.mkdir(parents=True, exist_ok=True)
    for path, text in paths:
        path.write_bytes(text.encode('utf-8'))


def _self_test() -> None:
    def check(condition, message):
        if not condition:
            raise AssertionError(message)

    dirs = plc_io.template_dirs(include_conformance=True)
    check(len(dirs) >= 72, f'Thiếu mẫu: {len(dirs)}')
    emitters = (ir.emit_st, ir.emit_il, ir.emit_xml, ir.emit_siemens)
    lf_count = crlf_count = 0
    for template_id, directory in dirs.items():
        result = convert_ladder(template_id=template_id)
        check('error' not in result, f'{template_id}: {result.get("error")}')
        data, _, origin = plc_io.load_ir(template_id=template_id)
        check(result['origin'] == origin and result['bindings_fx3u'] == data['bindings']['mitsubishi_fx3u'], template_id)
        check(list(result['outputs']) == list(TARGETS), template_id)
        for (target, filename), emitter in zip(TARGETS.items(), emitters):
            item = result['outputs'][target]
            body = item['text'].encode('utf-8')
            check(body == emitter(data).encode('utf-8'), f'{template_id}/{target}: khác emitter')
            disk = (directory / filename).read_bytes()
            if body == disk:
                lf_count += 1
            else:
                # Git autocrlf có thể tạo checkout CRLF từ blob LF. So đúng
                # từng byte sau phép đổi duy nhất này, không bỏ qua khoảng trắng.
                check(body.replace(b'\n', b'\r\n') == disk, f'{template_id}/{filename}: khác file đĩa')
                crlf_count += 1
            check(item['filename'] == filename and item['lines'] == len(item['text'].splitlines()), target)

    sample = next(iter(dirs))
    data, _, _ = plc_io.load_ir(template_id=sample)
    for alias, target in ALIASES.items():
        result = convert_ladder(data, targets=[alias.upper(), target, alias])
        check(list(result.get('outputs', {})) == [target], f'Alias {alias}')
    check(list(convert_ladder(json.dumps(data), targets='ST')['outputs']) == ['st'], 'JSON string')
    check(list(convert_ladder(data, targets=['XML', 'ST', 'ld'])['outputs']) == ['plcopen_xml', 'st'], 'Thứ tự target')
    for bad in (convert_ladder(data, targets='unknown'), convert_ladder({}),
                convert_ladder('{'), convert_ladder(template_id='missing_template')):
        check('error' in bad and bad.get('errors') and 'outputs' not in bad, 'Đầu vào sai')
    bad_target = convert_ladder(data, targets='unknown')['error']
    check(all(target in bad_target for target in TARGETS), 'Danh sách target hợp lệ')
    timer_data, _, _ = plc_io.load_ir(template_id='blink')
    invalid = copy.deepcopy(timer_data)
    next(r['action'] for r in invalid['rungs'] if r['action']['kind'] == 'ton')['preset_ms'] = 101
    rejected = convert_ladder(invalid, targets='st')
    check(rejected.get('errors', [{}])[0].get('stage') == 'semantic' and 'outputs' not in rejected, 'TON 101 ms')

    for folder in ('30_templates', '20_structured'):
        proc = subprocess.run([sys.executable, '-B', str(Path(__file__).resolve()),
                               '--template', sample, '--out', str(ir.ROOT / folder)],
                              capture_output=True, encoding='utf-8', check=False)
        check(proc.returncode != 0, f'CLI cho phép ghi {folder}')
        error = json.loads(proc.stdout)
        check(error['errors'][0]['stage'] == 'output' and 'outputs' not in error, f'CLI {folder}: {error}')
    print(f'PASS: {len(dirs)} mẫu, {lf_count + crlf_count} output; '
          f'{lf_count} byte LF trực tiếp, {crlf_count} checkout CRLF; alias, IR sai, --out bảo vệ.')


def main() -> int:
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', newline='\n')
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('file', nargs='?', type=Path)
    source.add_argument('--template')
    source.add_argument('--self-test', action='store_true')
    parser.add_argument('--targets', nargs='+')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    if args.self_test:
        try:
            _self_test()
        except (AssertionError, ValueError, OSError) as exc:
            print(f'FAIL: {exc}', file=sys.stderr)
            return 1
        return 0
    try:
        if args.file and args.file.stat().st_size > plc_io.MAX_INPUT_BYTES:
            raise ValueError(f'File quá lớn (> {plc_io.MAX_INPUT_BYTES} byte).')
        raw = args.file.read_text(encoding='utf-8') if args.file else None
        result = convert_ladder(raw, args.template, args.targets)
    except (ValueError, OSError) as exc:
        result = _error('input', str(exc))
    if args.out is not None and 'error' not in result:
        try:
            _write_outputs(result, args.out)
        except (ValueError, OSError, RuntimeError) as exc:
            result = _error('output', str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int('error' in result)


if __name__ == '__main__':
    sys.exit(main())
