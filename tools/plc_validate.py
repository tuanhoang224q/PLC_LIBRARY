"""Kiểm tra Ladder-IR, lint và chạy test trên hai mô hình phần mềm."""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
import time
from itertools import islice
from pathlib import Path

from jsonschema import Draft202012Validator

import ladder_ir as ir
import plc_io
from evaluate_templates import run_case

try:
    import plc_lint
except ImportError:
    plc_lint = None


MAX_SCANS = 20000
SCOPE = ('Schema và ngữ nghĩa Ladder-IR; lint nếu khả dụng; kiểm thử mô hình '
         'ST-subset và FX3U IL-subset với chu kỳ scan_ms lý tưởng (mặc định 100 ms).')
NOT_TESTED = [
    'Import/compile IDE (GX Works, CODESYS, TIA Portal)',
    'PLC thật, thời gian scan thực tế, I/O và an toàn máy',
]
NOTE = ('Chỉ kiểm tra ở mức phần mềm trong phạm vi mô hình. '
        'Cần rà soát an toàn, biên dịch trong IDE và thử trên PLC thật trước khi sử dụng.')
SEMANTIC_MESSAGES = {
    'Reversed source pages': 'Trang nguồn bị đảo: page_end phải >= page_start.',
    'Reversed memory region': 'Vùng nhớ bị đảo: start phải <= end.',
    'Reversed channel range': 'Dải kênh bị đảo: range_min phải <= range_max.',
    'Duplicate symbols': 'Trùng tên biến. Mỗi biến phải có tên duy nhất.',
    'Duplicate rung ids': 'Trùng ID rung. Mỗi rung phải có ID duy nhất.',
    'Missing or extra FX3U binding': 'Thiếu hoặc thừa ánh xạ FX3U. Mỗi biến cần đúng một địa chỉ.',
    'Aliased device addresses': 'Trùng địa chỉ thiết bị (kể cả alias như X0 và X000 hoặc word chồng lấn).',
    'M7000+ reserved by analog exporter': 'M7000 trở lên dành riêng cho bộ xuất analog.',
    'BOOL initial must be FALSE': 'Giá trị khởi tạo BOOL phải là FALSE.',
    'BOOL role': 'Role BOOL phải là input, output hoặc internal.',
    'BOOL address role mismatch': 'Địa chỉ BOOL sai role: input dùng X, output dùng Y, internal dùng M.',
    'Numeric role/address mismatch': 'Biến số cần analog_v1, role input/output/internal và địa chỉ D.',
    'D7000+ reserved by analog exporter': 'Vùng D7000 trở lên dành riêng cho bộ xuất analog.',
    'Overlapping D pair': 'Cặp thanh ghi D bị chồng lấn. DINT/REAL chiếm hai word liên tiếp.',
    'FB initial must be FALSE or omitted': 'Giá trị khởi tạo FB phải là FALSE hoặc bỏ qua.',
    'FB role mismatch': 'FB phải có role instance.',
    'FB address mismatch': 'FB sai địa chỉ: TON dùng T, CTU dùng C.',
    'Unsupported timer/counter range for FX3U profile': 'Timer/counter ngoài phạm vi hỗ trợ T0..T191 hoặc C0..C99.',
    'Expression too deep for supported IL stack subset': 'Biểu thức lồng quá sâu (tối đa 6 cấp tính từ 0).',
    'FB Q read before its call': 'Chỉ đọc instance.Q sau rung gọi TON/CTU.',
    'Contact must reference BOOL or instance.Q': 'Tiếp điểm phải tham chiếu BOOL hoặc instance.Q.',
    'compare requires analog_v1': 'So sánh số yêu cầu profile analog_v1.',
    'Comparison type mismatch': 'Hai toán hạng so sánh phải cùng kiểu.',
    'REAL equality is unstable; use a tolerance band': 'REAL không hỗ trợ EQ/NE chính xác; hãy dùng dải dung sai.',
    'Invalid coil target': 'Đích coil phải là biến BOOL đã khai báo và có thể ghi.',
    'Duplicate normal/mixed coil writer': 'Trùng coil normal hoặc trộn normal với set/reset trên cùng biến.',
    'Numeric action requires analog_v1': 'Action số yêu cầu profile analog_v1.',
    'Invalid numeric destination': 'Đích action số phải là biến số đã khai báo và có thể ghi.',
    'Conversion type mismatch': 'Lệnh chuyển kiểu không khớp kiểu nguồn và đích.',
    'Numeric type mismatch; explicit conversion required': 'Kiểu số không khớp; cần chuyển kiểu tường minh.',
    'FX3U LIMIT is integer only; use compare + move for REAL': 'FX3U LIMIT chỉ dùng số nguyên; dùng compare + move cho REAL.',
    'FB instance/type mismatch': 'Instance FB chưa khai báo hoặc sai kiểu TON/CTU.',
    'FB must be called once per scan': 'Mỗi FB chỉ được gọi một lần trong mỗi scan.',
    'FX3U T0..T191 requires exact 100 ms ticks and K1..K32767': 'Timer T0..T191 cần preset là bội số 100 ms, từ 100 đến 3276700 ms.',
    'Uncalled FB': 'Có FB đã khai báo nhưng chưa được gọi.',
    'REAL outside float32 range': 'REAL vượt miền float32.',
    'FX3U REAL subnormal/underflow outside supported range': 'REAL quá nhỏ hoặc dưới miền normal được hỗ trợ.',
}
SEMANTIC_PREFIXES = {
    'Unknown symbol ': 'Tham chiếu biến chưa khai báo: ',
    'Unknown/non-numeric operand ': 'Toán hạng chưa khai báo hoặc không phải biến số: ',
    'Expected finite ': 'Cần giá trị số hữu hạn kiểu ',
    'Integer literal/initial/input outside ': 'Hằng số, giá trị khởi tạo hoặc input vượt miền kiểu ',
    'Too many REAL compares in rung ': 'Quá nhiều so sánh REAL trong rung (tối đa 226): ',
}


def _semantic_message(exc):
    msg = str(exc)
    if msg in SEMANTIC_MESSAGES:
        return SEMANTIC_MESSAGES[msg]
    for prefix, translation in SEMANTIC_PREFIXES.items():
        if msg.startswith(prefix):
            return translation + msg[len(prefix):]
    return 'Lỗi ngữ nghĩa: ' + msg


def _path(parts):
    out = ''
    for part in parts:
        out += f'[{part}]' if isinstance(part, int) else ('.' if out else '') + str(part)
    return out or '$'


def _schema_leaves(error):
    """Ưu tiên nhánh oneOf có kind/op khớp để báo đúng trường lỗi."""
    if error.validator == 'oneOf' and isinstance(error.instance, dict):
        for index, branch in enumerate(error.validator_value):
            props = branch.get('properties', {})
            for key in ('kind', 'op'):
                if key not in props or key not in error.instance:
                    continue
                rule = props[key]
                value = error.instance[key]
                if value == rule.get('const') or value in rule.get('enum', []):
                    for child in error.context:
                        if child.schema_path[0] == index:
                            yield from _schema_leaves(child)
                    return
    yield error


def _schema_errors(data):
    schema = json.loads((ir.ROOT / '20_structured/schemas/ladder_ir.schema.json').read_text(encoding='utf-8'))
    seen = set()
    for root in Draft202012Validator(schema).iter_errors(data):
        for error in _schema_leaves(root):
            parts = list(error.absolute_path)
            value = error.validator_value
            if error.validator == 'required':
                match = re.match(r"^'([^']+)' is a required property$", error.message)
                if match:
                    parts.append(match[1])
                message = 'Thiếu trường bắt buộc.'
            elif error.validator == 'type':
                message = f'Sai kiểu dữ liệu; cần {value}.'
            elif error.validator == 'pattern':
                message = f'Không khớp mẫu {value}.'
            elif error.validator == 'enum':
                message = f'Giá trị phải thuộc {value}.'
            elif error.validator == 'const':
                message = f'Giá trị phải là {value!r}.'
            elif error.validator == 'oneOf':
                message = 'Cấu trúc không khớp kiểu được hỗ trợ; kiểm tra kind/op và các trường.'
            elif error.validator == 'additionalProperties':
                message = 'Có trường không được phép: ' + error.message[:180]
            elif error.validator in ('minimum', 'maximum', 'minItems', 'maxItems', 'minLength', 'maxLength'):
                message = f'Không đạt giới hạn {error.validator} = {value}.'
            else:
                message = 'Không hợp lệ: ' + error.message[:180]
            key = (_path(parts), message)
            if key not in seen:
                seen.add(key)
                yield {'stage': 'schema', 'path': key[0], 'message': message}


def _result():
    return {
        'valid': False, 'errors': [], 'lint': [],
        'lint_summary': {'error': 0, 'warning': 0, 'info': 0},
        'tests': {'ran': False, 'passed': 0, 'failed': 0, 'cases': []},
        'ok': False, 'origin': '', 'scope': SCOPE,
        'not_tested': list(NOT_TESTED), 'note': NOTE,
    }


def _error(result, stage, path, message):
    result['errors'].append({'stage': stage, 'path': path, 'message': str(message)})
    return result


def _input_stage(exc):
    return 'json' if isinstance(exc, json.JSONDecodeError) or 'không phải JSON hợp lệ' in str(exc) else 'input'


def _scan_budget(tests):
    total = 0
    for ci, case in enumerate(tests['cases']):
        if not isinstance(case, dict) or not isinstance(case.get('steps'), list):
            continue  # run_case sẽ báo lỗi riêng cho ca này.
        for si, step in enumerate(case['steps']):
            if not isinstance(step, dict):
                continue
            scans = step.get('scans', 1)
            path = f'testcases.cases[{ci}].steps[{si}].scans'
            if type(scans) is not int or scans < 1:
                return path, 'scans phải là số nguyên dương.'
            total += scans
            if total > MAX_SCANS:
                return path, f'Tổng scans vượt giới hạn {MAX_SCANS}.'
    return None


def _run_tests(data, tests, result):
    summary = result['tests']
    summary['ran'] = True
    for index, case in enumerate(tests['cases']):
        name = str(case.get('name', f'Ca {index + 1}')) if isinstance(case, dict) else f'Ca {index + 1}'
        entry = {'name': name, 'status': 'pass', 'scans': 0, 'message': 'Đạt.'}
        try:
            if not isinstance(case, dict) or not isinstance(case.get('steps'), list) or not case['steps']:
                raise ValueError('Ca kiểm thử cần mảng steps không rỗng.')
            entry['scans'] = run_case(data, tests, case, lambda *_: None, name)
        except AssertionError as exc:
            entry.update(status='fail', message=f'Không đạt kỳ vọng: {exc}')
        except ValueError as exc:
            entry.update(status='error', message=f'Lỗi giá trị: {exc}')
        except KeyError as exc:
            entry.update(status='error', message=f'Thiếu trường hoặc biến: {exc}')
        except Exception as exc:
            entry.update(status='error', message=f'Lỗi thực thi {type(exc).__name__}: {exc}')
        summary['cases'].append(entry)
        summary['passed' if entry['status'] == 'pass' else 'failed'] += 1


def _validate_st(st_code, testcases=None, interface=None):
    from st_parser import parse, STError, Semantic, FB
    from st_interp import STProgram, run_case as run_st_case

    result = _result()
    result['origin'] = 'st'
    result['scope'] = ('Parser và ngữ nghĩa ST tập con CODESYS Standard; '
                       'mô hình scan lý tưởng, software_checked.')
    result['st'] = {'supported': True, 'diagnostics': []}
    try:
        if not isinstance(st_code, str) or len(st_code.encode('utf-8')) > plc_io.MAX_INPUT_BYTES:
            raise ValueError('ST cần chuỗi UTF-8 trong giới hạn kích thước.')
        program = parse(st_code)
        if isinstance(interface, str):
            interface = json.loads(interface)
        if isinstance(interface, list):  # danh sách {name,type,role} như interface của đề eval
            interface = {'variables': interface}
        if interface is not None and not isinstance(interface, dict):
            raise ValueError('interface cần object JSON.')
        interface = dict(interface or {})
        if isinstance(interface.get('variables'), list):
            for v in interface.pop('variables'):
                if isinstance(v, dict) and v.get('role') in ('input', 'output') and isinstance(v.get('name'), str):
                    interface.setdefault(v['role'] + 's', {})[v['name']] = v.get('type')
        for role in ('inputs', 'outputs'):  # [{name,type}] -> {name: type}
            raw = interface.get(role)
            if isinstance(raw, list) and raw and all(isinstance(v, dict) and 'name' in v for v in raw):
                interface[role] = {v['name']: v.get('type') for v in raw}
        tests = plc_io.load_testcases(testcases if testcases is not None else
                                     interface if 'cases' in interface else None)
        input_names = set()
        for role in ('inputs', 'outputs'):
            raw = interface.get(role, [])
            if not isinstance(raw, (dict, list)):
                raise ValueError(f'{role} cần danh sách tên hoặc object tên/kiểu.')
            for name in raw:
                if not isinstance(name, str) or name.upper() not in program.symbols:
                    raise ValueError(f'{role}: biến không tồn tại: {name}. interface dạng {{"inputs": ["A"], "outputs": {{"Y": "BOOL"}}}} hoặc danh sách [{{name,type,role}}]')
                symbol = program.symbols[name.upper()]
                if isinstance(raw, dict) and raw[name] not in (None, symbol.typ):
                    raise ValueError(f'{name}: kiểu interface khác khai báo ST.')
                if symbol.typ in FB or symbol.constant:
                    raise ValueError(f'{name}: interface không hợp lệ.')
                if role == 'inputs':
                    input_names.add(name.upper())
                elif symbol.block == 'VAR_INPUT' or (symbol.address or '').startswith('%I'):
                    raise ValueError(f'{name}: input không thể là output.')
        if tests is not None:
            budget = _scan_budget(tests)
            if budget:
                return _error(result, 'input', *budget)
            # Exporter dùng VAR cho I/O ký hiệu. Testcases có thể cung cấp tên input.
            if 'inputs' not in interface:
                for case in tests['cases']:
                    if isinstance(case, dict) and isinstance(case.get('steps'), list):
                        for step in case['steps']:
                            if isinstance(step, dict) and isinstance(step.get('in'), dict):
                                input_names.update(name.upper() for name in step['in'])
        # Kiểm cả các input được xác định từ interface ngoài chương trình.
        STProgram(program, input_names)
        for name in input_names:
            program.symbols[name].block = 'VAR_INPUT'
        program.warnings.clear()
        Semantic(program).run()
    except STError as exc:
        diag = exc.diagnostic
        result['st']['diagnostics'].append(diag)
        stage = 'syntax' if diag['code'] in {'LEX', 'SYNTAX', 'DEPTH', 'UNSUPPORTED'} else 'semantic'
        result['errors'].append({'stage': stage, 'path': f"{diag['line']}:{diag['column']}", **diag})
        return result
    except (ValueError, TypeError, KeyError, UnicodeError, ArithmeticError) as exc:
        return _error(result, 'input', 'st/interface', exc)
    result['valid'] = True
    result['st']['diagnostics'] = list(program.warnings)
    result['lint'] = [dict(w, severity='warning') for w in program.warnings]
    result['lint_summary']['warning'] = len(program.warnings)
    if tests is not None:
        summary = result['tests']
        summary['ran'] = True
        for i, case in enumerate(tests['cases']):
            name = str(case.get('name', f'Ca {i+1}')) if isinstance(case, dict) else f'Ca {i+1}'
            entry = {'name': name, 'status': 'pass', 'scans': 0, 'message': 'Đạt.'}
            try:
                entry['scans'] = run_st_case(program, tests, case, input_names)
            except STError as exc:
                entry.update(status='error', message=str(exc), diagnostic=exc.diagnostic)
            except AssertionError as exc:
                entry.update(status='fail', message=str(exc))
            except (ValueError, KeyError, TypeError, AttributeError, ArithmeticError) as exc:
                entry.update(status='error', message=str(exc))
            summary['cases'].append(entry)
            summary['passed' if entry['status'] == 'pass' else 'failed'] += 1
    result['ok'] = not result['tests']['failed']
    return result


def validate_code(ladder_ir: dict | str | None = None, template_id: str | None = None,
                  testcases: dict | str | None = None, run_lint: bool = True,
                  st_code: str | None = None, interface: dict | str | None = None) -> dict:
    result = _result()
    if st_code is not None:
        if ladder_ir is not None or template_id is not None:
            return _error(result, 'input', 'st_code', 'Chỉ chọn một nguồn ST hoặc Ladder-IR.')
        return _validate_st(st_code, testcases, interface)
    if plc_lint is None and run_lint:
        result['note'] += ' Chưa import được plc_lint; đã bỏ qua lint.'
    try:
        data, defaults, origin = plc_io.load_ir(ladder_ir, template_id)
        result['origin'] = origin
    except (plc_io.InputError, json.JSONDecodeError, OSError, UnicodeError) as exc:
        return _error(result, _input_stage(exc), 'template_id' if template_id else 'ladder_ir', exc)
    try:
        tests = plc_io.load_testcases(defaults if testcases is None else testcases)
    except plc_io.InputError as exc:
        return _error(result, _input_stage(exc), 'testcases', exc)
    if tests is not None:
        budget_error = _scan_budget(tests)
        if budget_error:
            return _error(result, 'input', *budget_error)
        if 'template' in tests and tests['template'] != data.get('id'):
            result['note'] += ' Cảnh báo: testcases.template khác ID Ladder-IR.'
    result['errors'] = list(islice(_schema_errors(data), 20))
    if result['errors']:
        return result
    try:
        ir.validate(data)
    except ValueError as exc:
        return _error(result, 'semantic', '$', _semantic_message(exc))
    result['valid'] = True
    if run_lint and plc_lint is not None:
        result['lint'] = plc_lint.lint(data)
        for finding in result['lint']:
            result['lint_summary'][finding['severity']] += 1
    if tests is not None:
        _run_tests(data, tests, result)
    result['ok'] = not result['lint_summary']['error'] and not result['tests']['failed']
    return result


def _self_test():
    start = time.perf_counter()
    checks = []

    def check(name, condition):
        checks.append({'name': name, 'status': 'pass' if condition else 'fail'})

    templates = plc_io.template_dirs()
    check('Có đủ 76 mẫu', len(templates) == 76)
    cases = scans = 0
    for tid in templates:
        result = validate_code(template_id=tid)
        tests = result['tests']
        check(tid, result['valid'] and tests['ran'] and tests['passed'] > 0 and tests['failed'] == 0)
        cases += tests['passed']
        scans += sum(case['scans'] for case in tests['cases'])
    elapsed = time.perf_counter() - start
    data, tests, _ = plc_io.load_ir(template_id='motor_start_stop')

    def stage(name, result, expected):
        check(name, not result['valid'] and not result['ok'] and
              any(error['stage'] == expected for error in result['errors']))

    stage('JSON hỏng', validate_code(ladder_ir='{'), 'json')
    broken = copy.deepcopy(data)
    del broken['rungs']
    del broken['title']
    result = validate_code(ladder_ir=broken)
    stage('Thiếu rungs và title', result, 'schema')
    check('Nhiều lỗi schema', {'rungs', 'title'} <= {e['path'] for e in result['errors']})
    broken = copy.deepcopy(data)
    del broken['bindings']['mitsubishi_fx3u']['StartPB']
    stage('Thiếu binding', validate_code(ladder_ir=broken), 'semantic')
    broken = copy.deepcopy(data)
    broken['bindings']['mitsubishi_fx3u']['StartPB'] = 'Y777'
    stage('BOOL input gán Y', validate_code(ladder_ir=broken), 'semantic')
    wrong = copy.deepcopy(tests)
    expect = wrong['cases'][0]['steps'][0]['expect']
    key = next(iter(expect))
    expect[key] = not expect[key]
    result = validate_code(template_id='motor_start_stop', testcases=wrong)
    check('Kỳ vọng sai', result['valid'] and not result['ok'] and
          result['tests']['cases'][0]['status'] == 'fail' and result['tests']['passed'] > 0)
    stage('Hai nguồn IR', validate_code(ladder_ir=data, template_id='motor_start_stop'), 'input')
    wrong = copy.deepcopy(tests)
    wrong['cases'][0]['steps'][0]['scans'] = MAX_SCANS + 1
    stage('Vượt giới hạn scan', validate_code(ladder_ir=data, testcases=wrong), 'input')
    wrong = copy.deepcopy(tests)
    wrong['cases'][0]['steps'][0]['expect']['UnknownSymbol'] = True
    result = validate_code(ladder_ir=data, testcases=wrong)
    check('Lỗi riêng từng ca', result['valid'] and result['tests']['cases'][0]['status'] == 'error'
          and result['tests']['passed'] > 0)
    st = 'VAR_INPUT x:BOOL; END_VAR VAR_OUTPUT y:BOOL; END_VAR y:=x;'
    result = validate_code(st_code=st, testcases={'cases':[{'steps':[{'in':{'x':True},'expect':{'y':True}}]}]})
    check('ST viết tay có test', result['ok'] and result['tests']['passed'] == 1)
    stage('ST biến chưa khai báo', validate_code(st_code='x := TRUE;'), 'semantic')
    stage('ST lỗi cú pháp', validate_code(st_code='IF THEN END_IF;'), 'syntax')
    stage('Hai nguồn ST và IR', validate_code(ladder_ir=data, st_code=st), 'input')
    ok = all(c['status'] == 'pass' for c in checks)
    return {'status': 'PASS' if ok else 'FAIL', 'templates': len(templates),
            'cases_passed': cases, 'scans': scans, 'templates_seconds': round(elapsed, 3),
            'lint_available': plc_lint is not None, 'checks': checks}


def _main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path)
    parser.add_argument('--template')
    parser.add_argument('--testcases', type=Path)
    parser.add_argument('--interface', type=Path, help='JSON interface ST hoặc testcases.json')
    parser.add_argument('--no-lint', action='store_true')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if args.self_test:
        result = _self_test()
        ok = result['status'] == 'PASS'
    else:
        try:
            data = args.file.read_text(encoding='utf-8') if args.file else None
            tests = args.testcases.read_text(encoding='utf-8') if args.testcases else None
            if args.file and args.file.suffix.lower() == '.st':
                interface = args.interface.read_text(encoding='utf-8') if args.interface else None
                result = validate_code(template_id=args.template, testcases=tests,
                                       st_code=data, interface=interface)
            else:
                result = validate_code(data, args.template, tests, not args.no_lint)
        except (OSError, UnicodeError) as exc:
            result = _error(_result(), 'input', '$', f'Không đọc được file UTF-8: {exc}')
        ok = result['ok']
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(_main())
