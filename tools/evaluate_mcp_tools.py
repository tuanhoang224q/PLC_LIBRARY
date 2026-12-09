"""Harness hồi quy GĐ 8.1. Chạy với --no-report trong quá trình phát triển."""
from __future__ import annotations

import argparse
import copy
import importlib
import json
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True

from ladder_ir import emit_il, emit_siemens, emit_st, emit_xml, validate
from mutate_templates import contact_paths, drop
from plc_io import MAX_INPUT_BYTES, template_dirs

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "tracking/mcp_tools_eval.json"
FORMATS = {
    "readme": "README.md", "st": "program.st", "ladder_ir": "program.ladder.json",
    "fx3u_il": "program.fx3u.il", "plcopen_xml": "program.plcopen.xml",
    "siemens_lad": "siemens_lad.md", "testcases": "testcases.json",
}
EXPORTS = {"st": emit_st, "fx3u_il": emit_il,
           "plcopen_xml": emit_xml, "siemens_lad": emit_siemens}
ALIASES = {
    "mitsubishi": "fx3u_il", "il": "fx3u_il", "fx3u": "fx3u_il",
    "codesys": "plcopen_xml", "plcopen": "plcopen_xml", "xml": "plcopen_xml",
    "ld": "plcopen_xml", "siemens": "siemens_lad", "tia": "siemens_lad",
    "lad": "siemens_lad",
}

# Kỳ vọng cố định từ tiêu đề và chức năng trong README.md của từng mẫu.
# Chấp nhận hai mẫu traffic nếu truy vấn chung vì cùng chức năng đèn giao thông.
QUERIES = {
    "vi": [
        ("khởi động sao tam giác", ("star_delta",)),
        ("bơm luân phiên", ("pump_duty_standby",)),
        ("đèn giao thông", ("traffic_light", "traffic_crossroad")),
        ("đảo chiều động cơ", ("forward_reverse",)),
        ("bôi trơn định kỳ", ("interval_lubrication",)),
        ("rửa xe kiểu cổng", ("car_wash",)),
        ("máy giặt đơn giản", ("washing_machine",)),
        ("trung bình trượt bốn mẫu", ("moving_average_4",)),
        ("chuyển đổi dòng 4 20 mA sang bar", ("scale_4_20ma",)),
        ("đếm sản phẩm theo lô", ("product_counter",)),
    ],
    "en": [
        ("star delta", ("star_delta",)),
        ("modbus", ("comm_heartbeat", "meter_dint_word_order", "rtu_master_poll_cycle",
                    "rtu_timeout_retry", "slave_command_handshake", "slave_setpoint_status",
                    "tcp_client_cyclic")),
        ("recipe", ("recipe_select_load", "recipe_edit_validate")),
        ("axis jog manual", ("axis_jog_manual",)),
        ("axis home sequence", ("axis_home_sequence",)),
        ("vfd run fwd rev", ("vfd_run_fwd_rev",)),
        ("traffic crossroad", ("traffic_crossroad",)),
        ("one shot toggle", ("one_shot_toggle",)),
        ("moving average", ("moving_average_4",)),
        ("box pallet counter", ("box_pallet_counter",)),
    ],
}

# (rung, coil output, contact bảo vệ/liên động). Đã kiểm chứng từng ca
# bằng bộ mô phỏng ST/IL độc lập trước khi chọn.
MUTATIONS = {
    "motor_start_stop": ("r1", "KM", "StopOK"),
    "forward_reverse": ("r2", "KM_Fwd", "StopOK"),
    "star_delta": ("r4", "KM_Star", "StarTimer.Q"),
    "jog_run": ("r2", "KM", "StopOK"),
    "vfd_run_fwd_rev": ("r31", "FaultReset", "DrvRun"),
    "axis_jog_manual": ("r10", "AxJogFwd", "Alarm"),
    "axis_home_sequence": ("r9", "AxEnable", "StopOK"),
    "pump_duty_standby": ("r31", "Pump1Cmd", "Pump2Cmd"),
}
MCP_TOOLS = {
    "list_sources", "get_instruction", "get_error_code", "map_address",
    "search_manual", "get_template", "validate_code", "convert_ladder",
}


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def excerpt(value, limit=400):
    return str(value)[:limit]


class Group:
    def __init__(self, name, module=None):
        self.name = name
        self.started = time.perf_counter()
        self.checks = []
        self.module = None
        self.missing = None
        if module:
            try:
                self.module = importlib.import_module(module)
            except ModuleNotFoundError as exc:
                if exc.name == module:
                    self.missing = f"Chưa có module {module}: {exc}"
                else:
                    self.check("import", lambda: require(False, str(exc)))
                    self.missing = f"Không thể import {module}: {exc}"
            except Exception as exc:
                self.check("import", lambda: require(False, f"{type(exc).__name__}: {exc}"))
                self.missing = f"Không thể import {module}: {exc}"

    def check(self, name, fn):
        if self.missing:
            status, detail = "missing", self.missing
        else:
            try:
                detail = fn() or "Đạt"
                status = "pass"
            except Exception as exc:
                status, detail = "fail", f"{type(exc).__name__}: {exc}"
        self.checks.append({"name": name, "status": status, "detail": detail})
        if status == "fail":
            print(f"  FAIL {self.name}/{name}: {detail}", flush=True)

    def finish(self):
        counts = {s: sum(c["status"] == s for c in self.checks)
                  for s in ("pass", "fail", "missing")}
        seconds = round(time.perf_counter() - self.started, 3)
        print(f"{self.name}: {counts}, {seconds:.3f} s", flush=True)
        return {"name": self.name, "seconds": seconds, "counts": counts,
                "checks": self.checks}


def success(result):
    require(isinstance(result, dict) and "error" not in result,
            f"Kết quả lỗi: {excerpt(result)}")
    return result


def error_result(result):
    require(isinstance(result, dict) and bool(result.get("error")),
            f"Thiếu error: {excerpt(result)}")
    return excerpt(result["error"])


def check_templates(dirs, standard):
    g = Group("get_template", "plc_templates")

    def listing(include, expected, total):
        r = success(g.module.get_template(include_conformance=include, limit=1000))
        ids = [x["id"] for x in r["results"]]
        require(len(expected) == total, f"Số mẫu trên đĩa: {len(expected)}")
        require(r["count"] == total and len(ids) == total and set(ids) == set(expected),
                f"count={r['count']}, thiếu={sorted(set(expected)-set(ids))}, "
                f"thừa={sorted(set(ids)-set(expected))}, len={len(ids)}")
        return f"{total} ID"

    g.check("list_76", lambda: listing(False, standard, 76))
    g.check("list_82", lambda: listing(True, dirs, 82))

    def files(tid, directory):
        r = success(g.module.get_template(template_id=tid, formats="all"))
        require(r["template"]["id"] == tid, "Sai ID mẫu")
        expected = {fmt: (directory / filename).read_text(encoding="utf-8")
                    for fmt, filename in FORMATS.items() if (directory / filename).is_file()}
        # G05-G08 còn có vendor notes riêng trong thư mục mẫu.
        vendors = {p.name: p.read_text(encoding="utf-8")
                   for parent in (directory.parent, directory)
                   for p in sorted(parent.glob("vendor_*.md"))}
        if vendors:
            expected["vendor_notes"] = vendors
        actual = r["files"]
        require(set(actual) == set(expected),
                f"Định dạng thiếu={sorted(set(expected)-set(actual))}, "
                f"thừa={sorted(set(actual)-set(expected))}")
        for fmt, content in expected.items():
            require(actual[fmt] == content, f"Nội dung {fmt} khác đĩa")
        require(set(r["available_formats"]) == set(expected), "available_formats sai")
        return f"{len(expected)} định dạng"

    for tid, directory in dirs.items():
        g.check(f"files/{tid}", lambda tid=tid, directory=directory: files(tid, directory))

    def search(query, expected):
        r = success(g.module.get_template(query=query, limit=3))
        ids = [x["id"] for x in r["results"][:3]]
        require(any(tid in ids for tid in expected),
                f"{query!r}: top 3={ids}, kỳ vọng={expected}")
        return f"{query!r}: top 3={ids}, kỳ vọng={expected}"

    for lang, cases in QUERIES.items():
        for i, (query, expected) in enumerate(cases, 1):
            g.check(f"search/{lang}/{i:02d}", lambda q=query, e=expected: search(q, e))
    g.check("unknown_id", lambda: error_result(g.module.get_template(template_id="no_such_template_s42")))
    g.check("path_traversal", lambda: error_result(g.module.get_template(template_id="../../tools")))
    g.check("unknown_format", lambda: error_result(
        g.module.get_template(template_id="motor_start_stop", formats="unknown_format")))
    return g.finish()


def check_convert(dirs):
    g = Group("convert_ladder", "plc_convert")

    def conversion(tid, directory):
        data = read_json(directory / "program.ladder.json")
        r = success(g.module.convert_ladder(template_id=tid, targets=list(EXPORTS)))
        outputs = r["outputs"]
        require(set(outputs) == set(EXPORTS), f"Targets: {list(outputs)}")
        problems = []
        for target, emit in EXPORTS.items():
            out = outputs[target]
            filename = FORMATS[target]
            if out["filename"] != filename:
                problems.append(f"{target}: sai filename")
            actual = out["text"].encode("utf-8")
            expected = emit(data).encode("utf-8")
            disk = (directory / filename).read_bytes()
            if actual != expected:
                problems.append(f"{target}: khác byte emitter")
            # S42 (Claude): repo lưu LF; checkout Windows với core.autocrlf=true đổi thành CRLF.
            # So sau khi chuẩn hoá xuống dòng, giống evaluate_templates.py (read_text).
            if actual != disk.replace(b"\r\n", b"\n"):
                problems.append(f"{target}: khác byte đĩa")
        require(not problems, "; ".join(problems))
        return f"{len(EXPORTS)} target trùng byte"

    for tid, directory in dirs.items():
        g.check(f"exports/{tid}", lambda tid=tid, directory=directory: conversion(tid, directory))

    def alias_check(alias, canonical):
        args = {"template_id": "motor_start_stop"}
        a = success(g.module.convert_ladder(**args, targets=alias))["outputs"]
        b = success(g.module.convert_ladder(**args, targets=canonical))["outputs"]
        require(set(a) == {canonical} and a == b, f"Alias {alias} sai")
        return f"{alias} -> {canonical}"

    for alias, canonical in ALIASES.items():
        g.check(f"alias/{alias}", lambda a=alias, c=canonical: alias_check(a, c))
    g.check("unknown_target", lambda: error_result(
        g.module.convert_ladder(template_id="motor_start_stop", targets="unknown_target")))

    def invalid(data):
        r = g.module.convert_ladder(ladder_ir=data)
        error_result(r)
        require("outputs" not in r, "IR sai vẫn sinh outputs")
        require(isinstance(r.get("errors"), list) and r["errors"], "Thiếu errors")
        return excerpt(r["error"])

    g.check("invalid_ir", lambda: invalid({}))
    g.check("broken_json", lambda: invalid("{"))
    return g.finish()


def mutate(tid, directory):
    data = read_json(directory / "program.ladder.json")
    rung_id, output, contact = MUTATIONS[tid]
    require(any(v["name"] == output and v["role"] == "output" for v in data["variables"]),
            f"{output} không là output")
    action = next(r["action"] for r in data["rungs"] if r["id"] == rung_id)
    require(action["kind"] == "coil" and action["target"] == output, "Sai coil")
    condition = action["condition"]
    for path in contact_paths(condition):
        trial = copy.deepcopy(condition)
        removed = drop(trial, path)
        if removed and removed["ref"] == contact:
            action["condition"] = trial
            validate(data)
            return data
    raise AssertionError(f"Không tìm thấy contact {contact} có thể bỏ")


def check_validation(dirs):
    g = Group("validate_code", "plc_validate")

    def baseline(tid):
        r = g.module.validate_code(template_id=tid)
        require(r.get("valid") is True and r.get("ok") is True,
                f"valid={r.get('valid')}, errors={excerpt(r.get('errors'))}, "
                f"lint={r.get('lint_summary')}, failed={r.get('tests', {}).get('failed')}")
        tests = r["tests"]
        if (dirs[tid] / "testcases.json").exists():
            expected = len(read_json(dirs[tid] / "testcases.json")["cases"])
            require(tests["ran"] is True and tests["passed"] == expected and tests["failed"] == 0,
                    f"Testcases không chạy đầy đủ: {excerpt(tests)}")
        return f"ok=True; {tests['passed']} ca đạt"

    for tid in dirs:
        g.check(f"template/{tid}", lambda tid=tid: baseline(tid))

    def mutation(tid):
        data = mutate(tid, dirs[tid])
        tests = read_json(dirs[tid] / "testcases.json")
        r = g.module.validate_code(ladder_ir=data, testcases=tests)
        failed = [c["name"] for c in r["tests"]["cases"] if c["status"] == "fail"]
        require(r["valid"] is True and r["ok"] is False and failed,
                f"Đột biến hợp lệ phải có ca fail: {excerpt(r)}")
        return f"Bỏ {MUTATIONS[tid][2]} ở {MUTATIONS[tid][1]}; ca fail={failed}"

    for tid in MUTATIONS:
        g.check(f"mutation/{tid}", lambda tid=tid: mutation(tid))

    def stage(result, expected):
        require(result.get("valid") is False and result.get("ok") is False,
                f"Đầu vào sai vẫn hợp lệ: {excerpt(result)}")
        errors = result.get("errors", [])
        require(errors and all(e["stage"] == expected for e in errors),
                f"Kỳ vọng stage={expected}; errors={excerpt(errors)}")
        return f"stage={expected}: {excerpt(errors)}"

    base = read_json(dirs["motor_start_stop"] / "program.ladder.json")
    missing_field = copy.deepcopy(base)
    del missing_field["rungs"]
    missing_binding = copy.deepcopy(base)
    del missing_binding["bindings"]["mitsubishi_fx3u"]["StopOK"]
    for name, data, expected in [
        ("broken_json", "{", "json"),
        ("missing_field", missing_field, "schema"),
        ("missing_binding", missing_binding, "semantic"),
        ("oversize", " " * (MAX_INPUT_BYTES + 1), "input"),
    ]:
        g.check(f"invalid/{name}", lambda d=data, e=expected: stage(
            g.module.validate_code(ladder_ir=d), e))

    def scan_budget():
        # Tách process để giới hạn thời gian nếu module chưa chặn tổng scans.
        code = """
import json
from plc_validate import validate_code
from plc_io import resolve_template
p = resolve_template('motor_start_stop')
d = json.loads((p / 'program.ladder.json').read_text(encoding='utf-8'))
tests = {'scan_ms': 100, 'cases': [{'name': 'budget', 'steps': [{'scans': 1000, 'in': {}}] * 10000}]}
print(json.dumps(validate_code(ladder_ir=d, testcases=tests), ensure_ascii=True))
"""
        proc = subprocess.run([sys.executable, "-B", "-c", code],
                              cwd=ROOT / "tools", capture_output=True,
                              text=True, encoding="utf-8", timeout=30)
        require(proc.returncode == 0, f"Process lỗi: {excerpt(proc.stderr)}")
        return stage(json.loads(proc.stdout), "input")

    g.check("invalid/total_scans", scan_budget)
    return g.finish()


def check_lint():
    g = Group("plc_lint", "plc_lint")

    def cli(flag):
        proc = subprocess.run([sys.executable, "-B", "-X", "utf8", "tools/plc_lint.py", flag],
                              cwd=ROOT, capture_output=True, encoding="utf-8",
                              timeout=120)
        detail = (proc.stdout + "\n" + proc.stderr).strip()
        require(proc.returncode == 0, f"exit={proc.returncode}: {detail[-1500:]}")
        if flag == "--self-test":
            require("PASS" in detail.upper(), f"Thiếu PASS: {detail[-1000:]}")
        else:
            # Kiểm trực tiếp severity để không phụ thuộc định dạng CLI.
            errors = []
            for tid, directory in template_dirs(True).items():
                data = read_json(directory / "program.ladder.json")
                validate(data)
                errors.extend((tid, finding) for finding in g.module.lint(data)
                              if finding["severity"] == "error")
            require(not errors, f"Lint error: {excerpt(errors, 1500)}")
        return f"exit=0; {detail[-800:]}"

    g.check("all_templates", lambda: cli("--all-templates"))
    g.check("self_test", lambda: cli("--self-test"))
    return g.finish()


def check_mcp():
    g = Group("mcp_stdio")
    messages = [
        {"id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-06-18", "capabilities": {},
            "clientInfo": {"name": "evaluate_mcp_tools", "version": "1"}}},
        {"method": "notifications/initialized"},
        {"id": 2, "method": "tools/list"},
        {"id": 3, "method": "tools/call", "params": {
            "name": "get_template", "arguments": {"template_id": "motor_start_stop"}}},
        {"id": 4, "method": "tools/call", "params": {
            "name": "convert_ladder", "arguments": {
                "template_id": "motor_start_stop", "targets": ["st"]}}},
    ]
    replies = {}

    def exchange():
        wire = "".join(json.dumps({"jsonrpc": "2.0", **msg}) + "\n" for msg in messages)
        proc = subprocess.run([sys.executable, "-B", "tools/mcp_server.py"],
                              cwd=ROOT, input=wire, capture_output=True,
                              encoding="utf-8", timeout=60)
        require(proc.returncode == 0, f"exit={proc.returncode}: {excerpt(proc.stderr)}")
        for line in proc.stdout.splitlines():
            message = json.loads(line)
            require(message.get("jsonrpc") == "2.0", "Sai JSON-RPC")
            ident = message.get("id")
            require(ident not in replies, f"Trùng id: {ident}")
            replies[ident] = message
        return f"{len(replies)} phản hồi"

    g.check("exchange", exchange)

    def result(ident):
        require(ident in replies, f"Thiếu phản hồi id={ident}")
        reply = replies[ident]
        require("error" not in reply, f"RPC error: {excerpt(reply)}")
        return reply["result"]

    def initialize():
        r = result(1)
        require(r.get("protocolVersion") and "tools" in r.get("capabilities", {}),
                f"Initialize sai: {excerpt(r)}")
        return r["protocolVersion"]

    def list_tools():
        names = {tool["name"] for tool in result(2)["tools"]}
        require(MCP_TOOLS <= names, f"Thiếu tool: {sorted(MCP_TOOLS - names)}")
        return f"{len(names)} tool"

    def call(ident):
        r = result(ident)
        require(not r.get("isError"), f"Tool lỗi: {excerpt(r)}")
        return success(json.loads(r["content"][0]["text"]))

    def template_call():
        r = call(3)
        require(r["template"]["id"] == "motor_start_stop", "Sai template")
        return "motor_start_stop"

    def convert_call():
        r = call(4)
        expected = emit_st(read_json(template_dirs()["motor_start_stop"] / "program.ladder.json"))
        require(r["outputs"]["st"]["text"] == expected, "ST không trùng emitter")
        return "ST trùng emitter"

    g.check("initialize", initialize)
    g.check("tools_list", list_tools)
    g.check("call_get_template", template_call)
    g.check("call_convert_ladder", convert_call)
    return g.finish()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-report", action="store_true", help="Không ghi báo cáo JSON")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    start = time.perf_counter()
    dirs, standard = template_dirs(True), template_dirs()
    groups = [
        check_templates(dirs, standard), check_convert(dirs),
        check_validation(dirs), check_lint(), check_mcp(),
    ]
    counts = {s: sum(group["counts"][s] for group in groups)
              for s in ("pass", "fail", "missing")}
    report = {"groups": groups, "counts": counts,
              "seconds": round(time.perf_counter() - start, 3),
              "ok": counts["fail"] == counts["missing"] == 0}
    print(f"Tổng: {counts}, {report['seconds']:.3f} s", flush=True)
    if not args.no_report:
        REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                          encoding="utf-8", newline="\n")
        print(f"Báo cáo: {REPORT}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())

