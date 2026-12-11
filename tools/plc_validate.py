"""Validate Ladder-IR, lint and run tests on two software models."""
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
SCOPE = ('Ladder-IR schema and semantics; lint if available; model testing of '
         'ST and FX3U IL subsets with an ideal scan_ms cycle (default 100 ms).')
NOT_TESTED = [
    'Import/compile IDE (GX Works, CODESYS, TIA Portal)',
    'Actual PLC, real scan timing, I/O and machine safety',
]
NOTE = ('Software checks within the model scope only. '
        'Review safety, compile in the IDE and test on the actual PLC before use.')
SEMANTIC_MESSAGES = {
    'Reversed source pages': 'Reversed source pages: page_end must be >= page_start.',
    'Reversed memory region': 'Reversed memory region: start must be <= end.',
    'Reversed channel range': 'Reversed channel range: range_min must be <= range_max.',
    'Duplicate symbols': 'Duplicate variable names. Each variable must have a unique name.',
    'Duplicate rung ids': 'Duplicate rung IDs. Each rung must have a unique ID.',
    'Missing or extra FX3U binding': 'Missing or extra FX3U binding. Each variable requires exactly one address.',
    'Aliased device addresses': 'Duplicate device addresses (including aliases such as X0 and X000 or overlapping words).',
    'M7000+ reserved by analog exporter': 'M7000 and above are reserved for the analog exporter.',
    'BOOL initial must be FALSE': 'BOOL initial value must be FALSE.',
    'BOOL role': 'BOOL role must be input, output or internal.',
    'BOOL address role mismatch': 'BOOL address role mismatch: input uses X, output uses Y, internal uses M.',
    'Numeric role/address mismatch': 'Numeric variables require analog_v1, an input/output/internal role and a D address.',
    'D7000+ reserved by analog exporter': 'D7000 and above are reserved for the analog exporter.',
    'Overlapping D pair': 'Overlapping D register pair. DINT/REAL occupy two consecutive words.',
    'FB initial must be FALSE or omitted': 'FB initial value must be FALSE or omitted.',
    'FB role mismatch': 'FB must have the instance role.',
    'FB address mismatch': 'FB address mismatch: TON uses T, CTU uses C.',
    'Unsupported timer/counter range for FX3U profile': 'Timer/counter outside supported range T0..T191 or C0..C99.',
    'Expression too deep for supported IL stack subset': 'Expression nesting too deep (maximum depth 6, starting at 0).',
    'FB Q read before its call': 'Read instance.Q only after the rung calling TON/CTU.',
    'Contact must reference BOOL or instance.Q': 'Contact must reference BOOL or instance.Q.',
    'compare requires analog_v1': 'Numeric comparison requires the analog_v1 profile.',
    'Comparison type mismatch': 'Comparison operands must have the same type.',
    'REAL equality is unstable; use a tolerance band': 'Exact REAL EQ/NE is unsupported; use a tolerance band.',
    'Invalid coil target': 'Coil target must be a declared writable BOOL variable.',
    'Duplicate normal/mixed coil writer': 'Duplicate normal coil or mixed normal and set/reset coils on the same variable.',
    'Numeric action requires analog_v1': 'Numeric action requires the analog_v1 profile.',
    'Invalid numeric destination': 'Numeric action destination must be a declared writable numeric variable.',
    'Conversion type mismatch': 'Conversion does not match source and destination types.',
    'Numeric type mismatch; explicit conversion required': 'Numeric type mismatch; explicit conversion required.',
    'FX3U LIMIT is integer only; use compare + move for REAL': 'FX3U LIMIT is integer only; use compare + move for REAL.',
    'FB instance/type mismatch': 'Undeclared FB instance or incorrect TON/CTU type.',
    'FB must be called once per scan': 'Each FB must be called only once per scan.',
    'FX3U T0..T191 requires exact 100 ms ticks and K1..K32767': 'Timers T0..T191 require a preset in 100 ms increments, from 100 to 3276700 ms.',
    'Uncalled FB': 'A declared FB has not been called.',
    'REAL outside float32 range': 'REAL outside float32 range.',
    'FX3U REAL subnormal/underflow outside supported range': 'REAL underflow or below the supported normal range.',
}
SEMANTIC_PREFIXES = {
    'Unknown symbol ': 'Reference to undeclared variable: ',
    'Unknown/non-numeric operand ': 'Undeclared or non-numeric operand: ',
    'Expected finite ': 'Expected finite numeric value of type ',
    'Integer literal/initial/input outside ': 'Literal, initial value or input outside range of type ',
    'Too many REAL compares in rung ': 'Too many REAL comparisons in rung (maximum 226): ',
}


def _semantic_message(exc):
    msg = str(exc)
    if msg in SEMANTIC_MESSAGES:
        return SEMANTIC_MESSAGES[msg]
    for prefix, translation in SEMANTIC_PREFIXES.items():
        if msg.startswith(prefix):
            return translation + msg[len(prefix):]
    return 'Semantic error: ' + msg


def _path(parts):
    out = ''
    for part in parts:
        out += f'[{part}]' if isinstance(part, int) else ('.' if out else '') + str(part)
    return out or '$'


def _schema_leaves(error):
    """Prefer the oneOf branch with matching kind/op to report the correct error field."""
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
                message = 'Missing required field.'
            elif error.validator == 'type':
                message = f'Invalid data type; expected {value}.'
            elif error.validator == 'pattern':
                message = f'Does not match pattern {value}.'
            elif error.validator == 'enum':
                message = f'Value must be one of {value}.'
            elif error.validator == 'const':
                message = f'Value must be {value!r}.'
            elif error.validator == 'oneOf':
                message = 'Structure does not match a supported type; check kind/op and fields.'
            elif error.validator == 'additionalProperties':
                message = 'Disallowed field: ' + error.message[:180]
            elif error.validator in ('minimum', 'maximum', 'minItems', 'maxItems', 'minLength', 'maxLength'):
                message = f'Constraint not met: {error.validator} = {value}.'
            else:
                message = 'Invalid: ' + error.message[:180]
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
    return 'json' if isinstance(exc, json.JSONDecodeError) or 'is not valid JSON' in str(exc) else 'input'


def _scan_budget(tests):
    total = 0
    for ci, case in enumerate(tests['cases']):
        if not isinstance(case, dict) or not isinstance(case.get('steps'), list):
            continue  # run_case reports a separate error for this case.
        for si, step in enumerate(case['steps']):
            if not isinstance(step, dict):
                continue
            scans = step.get('scans', 1)
            path = f'testcases.cases[{ci}].steps[{si}].scans'
            if type(scans) is not int or scans < 1:
                return path, 'scans must be a positive integer.'
            total += scans
            if total > MAX_SCANS:
                return path, f'Total scans exceed the limit of {MAX_SCANS}.'
    return None


def _run_tests(data, tests, result):
    summary = result['tests']
    summary['ran'] = True
    for index, case in enumerate(tests['cases']):
        name = str(case.get('name', f'Case {index + 1}')) if isinstance(case, dict) else f'Case {index + 1}'
        entry = {'name': name, 'status': 'pass', 'scans': 0, 'message': 'Passed.'}
        try:
            if not isinstance(case, dict) or not isinstance(case.get('steps'), list) or not case['steps']:
                raise ValueError('Test case requires a nonempty steps array.')
            entry['scans'] = run_case(data, tests, case, lambda *_: None, name)
        except AssertionError as exc:
            entry.update(status='fail', message=f'Expectation failed: {exc}')
        except ValueError as exc:
            entry.update(status='error', message=f'Value error: {exc}')
        except KeyError as exc:
            entry.update(status='error', message=f'Missing field or variable: {exc}')
        except Exception as exc:
            entry.update(status='error', message=f'Execution error {type(exc).__name__}: {exc}')
        summary['cases'].append(entry)
        summary['passed' if entry['status'] == 'pass' else 'failed'] += 1


def _validate_st(st_code, testcases=None, interface=None):
    from st_parser import parse, STError, Semantic, FB
    from st_interp import STProgram, run_case as run_st_case

    result = _result()
    result['origin'] = 'st'
    result['scope'] = ('Parser and semantics for the CODESYS Standard ST subset; '
                       'ideal scan model, software_checked.')
    result['st'] = {'supported': True, 'diagnostics': []}
    try:
        if not isinstance(st_code, str) or len(st_code.encode('utf-8')) > plc_io.MAX_INPUT_BYTES:
            raise ValueError('ST requires a UTF-8 string within the size limit.')
        program = parse(st_code)
        if isinstance(interface, str):
            interface = json.loads(interface)
        if isinstance(interface, list):  # List of {name,type,role}, as in the evaluation interface
            interface = {'variables': interface}
        if interface is not None and not isinstance(interface, dict):
            raise ValueError('interface requires a JSON object.')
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
                raise ValueError(f'{role} requires a list of names or a name/type object.')
            for name in raw:
                if not isinstance(name, str) or name.upper() not in program.symbols:
                    raise ValueError(f'{role}: Unknown variable: {name}. interface format {{"inputs": ["A"], "outputs": {{"Y": "BOOL"}}}} or a list [{{name,type,role}}]')
                symbol = program.symbols[name.upper()]
                if isinstance(raw, dict) and raw[name] not in (None, symbol.typ):
                    raise ValueError(f'{name}: interface type differs from ST declaration.')
                if symbol.typ in FB or symbol.constant:
                    raise ValueError(f'{name}: Invalid interface.')
                if role == 'inputs':
                    input_names.add(name.upper())
                elif symbol.block == 'VAR_INPUT' or (symbol.address or '').startswith('%I'):
                    raise ValueError(f'{name}: Input cannot be an output.')
        if tests is not None:
            budget = _scan_budget(tests)
            if budget:
                return _error(result, 'input', *budget)
            # The exporter uses VAR for symbolic I/O. Test cases may supply input names.
            if 'inputs' not in interface:
                for case in tests['cases']:
                    if isinstance(case, dict) and isinstance(case.get('steps'), list):
                        for step in case['steps']:
                            if isinstance(step, dict) and isinstance(step.get('in'), dict):
                                input_names.update(name.upper() for name in step['in'])
        # Also check inputs identified by the external program interface.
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
            name = str(case.get('name', f'Case {i+1}')) if isinstance(case, dict) else f'Case {i+1}'
            entry = {'name': name, 'status': 'pass', 'scans': 0, 'message': 'Passed.'}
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
            return _error(result, 'input', 'st_code', 'Select only one source, ST or Ladder-IR.')
        return _validate_st(st_code, testcases, interface)
    if plc_lint is None and run_lint:
        result['note'] += ' Could not import plc_lint; lint skipped.'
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
            result['note'] += ' Warning: testcases.template differs from the Ladder-IR ID.'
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
    check('All 76 templates present', len(templates) == 76)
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

    stage('Malformed JSON', validate_code(ladder_ir='{'), 'json')
    broken = copy.deepcopy(data)
    del broken['rungs']
    del broken['title']
    result = validate_code(ladder_ir=broken)
    stage('Missing rungs and title', result, 'schema')
    check('Multiple schema errors', {'rungs', 'title'} <= {e['path'] for e in result['errors']})
    broken = copy.deepcopy(data)
    del broken['bindings']['mitsubishi_fx3u']['StartPB']
    stage('Missing binding', validate_code(ladder_ir=broken), 'semantic')
    broken = copy.deepcopy(data)
    broken['bindings']['mitsubishi_fx3u']['StartPB'] = 'Y777'
    stage('BOOL input mapped to Y', validate_code(ladder_ir=broken), 'semantic')
    wrong = copy.deepcopy(tests)
    expect = wrong['cases'][0]['steps'][0]['expect']
    key = next(iter(expect))
    expect[key] = not expect[key]
    result = validate_code(template_id='motor_start_stop', testcases=wrong)
    check('Incorrect expectation', result['valid'] and not result['ok'] and
          result['tests']['cases'][0]['status'] == 'fail' and result['tests']['passed'] > 0)
    stage('Two IR sources', validate_code(ladder_ir=data, template_id='motor_start_stop'), 'input')
    wrong = copy.deepcopy(tests)
    wrong['cases'][0]['steps'][0]['scans'] = MAX_SCANS + 1
    stage('Scan limit exceeded', validate_code(ladder_ir=data, testcases=wrong), 'input')
    wrong = copy.deepcopy(tests)
    wrong['cases'][0]['steps'][0]['expect']['UnknownSymbol'] = True
    result = validate_code(ladder_ir=data, testcases=wrong)
    check('Per-case errors', result['valid'] and result['tests']['cases'][0]['status'] == 'error'
          and result['tests']['passed'] > 0)
    st = 'VAR_INPUT x:BOOL; END_VAR VAR_OUTPUT y:BOOL; END_VAR y:=x;'
    result = validate_code(st_code=st, testcases={'cases':[{'steps':[{'in':{'x':True},'expect':{'y':True}}]}]})
    check('Handwritten ST with tests', result['ok'] and result['tests']['passed'] == 1)
    stage('ST undeclared variable', validate_code(st_code='x := TRUE;'), 'semantic')
    stage('ST syntax error', validate_code(st_code='IF THEN END_IF;'), 'syntax')
    stage('Both ST and IR sources', validate_code(ladder_ir=data, st_code=st), 'input')
    ok = all(c['status'] == 'pass' for c in checks)
    return {'status': 'PASS' if ok else 'FAIL', 'templates': len(templates),
            'cases_passed': cases, 'scans': scans, 'templates_seconds': round(elapsed, 3),
            'lint_available': plc_lint is not None, 'checks': checks}


def _main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path)
    parser.add_argument('--template')
    parser.add_argument('--testcases', type=Path)
    parser.add_argument('--interface', type=Path, help='ST interface JSON or testcases.json')
    parser.add_argument('--no-lint', action='store_true')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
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
            result = _error(_result(), 'input', '$', f'Cannot read UTF-8 file: {exc}')
        ok = result['ok']
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(_main())
