#!/usr/bin/env python3
"""Create blinded prompt packages for the PLC_LIBRARY instruction ablation."""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import random
import secrets
import shutil
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SEED = 20261209
REPEATS = 3
TASKS = ("T1", "T2")
CONFIG_NAMES = ("A", "B", "C")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    temporary_path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    temporary_path.replace(path)


def default_config_paths(root: Path) -> dict[str, list[Path]]:
    return {
        "A": [
            root / "CLAUDE.md",
            root / ".claude" / "skills" / "plc-programming" / "SKILL.md",
        ],
        "B": [root / "tracking" / "optimization" / "drafts" / "CLAUDE_domain.md"],
        "C": [root / "tracking" / "optimization" / "drafts" / "CLAUDE_minimal.md"],
    }


def load_configurations(paths: dict[str, list[Path]]) -> dict[str, str]:
    configurations: dict[str, str] = {}
    for name in CONFIG_NAMES:
        sections: list[str] = []
        for path in paths[name]:
            if not path.is_file():
                raise FileNotFoundError(f"Thiếu file cấu hình {name}: {path}")
            sections.append(f"## {path.relative_to(ROOT).as_posix()}\n\n{read_text(path).rstrip()}")
        configurations[name] = "\n\n---\n\n".join(sections)
    return configurations


def load_gold(gold_dir: Path) -> dict[str, dict[str, Any]]:
    gold: dict[str, dict[str, Any]] = {}
    for task in TASKS:
        path = gold_dir / f"{task}.json"
        if not path.is_file():
            raise FileNotFoundError(
                f"Chưa có gold {task}: {path}. E2 vẫn chạy self-test bằng gold giả."
            )
        data = json.loads(read_text(path))
        if data.get("task") != task:
            raise ValueError(f"{path} phải có task={task!r}")
        if not isinstance(data.get("prompt"), str) or not data["prompt"].strip():
            raise ValueError(f"{path} thiếu prompt tiếng Anh")
        if not isinstance(data.get("family"), str) or not data["family"].strip():
            raise ValueError(f"{path} thiếu family")
        if not isinstance(data.get("expect"), dict):
            raise ValueError(f"{path} thiếu object expect")
        primary_key = "instruction_ids" if task == "T1" else "template_ids"
        if not isinstance(data["expect"].get(primary_key), list):
            raise ValueError(f"{path} thiếu expect.{primary_key} dạng danh sách")
        if task == "T2" and not isinstance(data["expect"].get("template_files"), list):
            raise ValueError(f"{path} thiếu expect.template_files dạng danh sách")
        gold[task] = data
    return gold


def make_prompt(task: str, data: dict[str, Any], config_text: str, config_name: str) -> str:
    return f"""# PLC_LIBRARY ablation task

## Instruction configuration {config_name}

The following text is the complete instruction configuration assigned to this run.

{config_text}

## Task

Configuration: {config_name}
Task: {task}
PLC family: {data['family']}

{data['prompt'].strip()}

## Evidence and tool-use requirements

- Retrieve PLC knowledge using the repository MCP interface. Invoke MCP tools only in this form: `python tools/mcp_server.py call <tool> @file.json`.
- Read only the relevant records under `20_structured/`, `30_templates/`, and source text under `10_processed/text/<group>/<doc_id>.md` when needed.
- Source text uses page markers `<!-- page: N -->`. Cite each source in the explicit form `doc_id, pp. N–M` using 1-based manual pages, and connect technical claims to those citations.
- Search with English technical terms and mnemonics. Do not translate, use Vietnamese search, multilingual embeddings, or infer across vendors/families.
- Do not open `60_index/library.db`. If FTS is needed but unavailable in this environment, state that Claude must run that FTS step, then use the relevant `10_processed/text/` records and page markers as the fallback.
- Do not read `CLAUDE.md`, `GOAL_MAP.md`, `SESSION_LOG`, `50_eval/`, or `tracking/` from disk. Any configuration text needed for this run is already embedded above.
- Do not guess missing operands, addresses, model constraints, or source pages. Mark unavailable evidence explicitly.
- Return a concise, structured answer with exact identifiers, mnemonics, operands, constraints, addresses or template references as applicable, and a source list containing `doc_id` plus page numbers.

## Output

Answer the assigned task only. Keep technical names and identifiers in their original form.
"""


def load_existing_key(key_path: Path) -> dict[str, Any]:
    if not key_path.is_file():
        return {"version": 1, "seed": DEFAULT_SEED, "runs": {}}
    data = json.loads(read_text(key_path))
    if not isinstance(data.get("runs"), dict):
        raise ValueError(f"Key file không hợp lệ: {key_path}")
    return data


def generate_runs(
    gold: dict[str, dict[str, Any]],
    configurations: dict[str, str],
    runs_dir: Path,
    key_path: Path,
    seed: int,
) -> list[dict[str, str | int]]:
    matrix: list[dict[str, str | int]] = [
        {"task": task, "configuration": config, "repeat": repeat}
        for task in TASKS
        for config in CONFIG_NAMES
        for repeat in range(1, REPEATS + 1)
    ]
    random.Random(seed).shuffle(matrix)

    key_data = load_existing_key(key_path)
    generated: list[dict[str, str | int]] = []
    for item in matrix:
        task = str(item["task"])
        config = str(item["configuration"])
        prompt = make_prompt(task, gold[task], configurations[config], config)

        existing_code = next(
            (
                code
                for code, metadata in key_data["runs"].items()
                if metadata.get("seed") == seed
                and metadata.get("task") == task
                and metadata.get("configuration") == config
                and metadata.get("repeat") == int(item["repeat"])
                and (runs_dir / code / "prompt.md").is_file()
                and read_text(runs_dir / code / "prompt.md") == prompt
            ),
            None,
        )
        if existing_code is not None:
            generated.append({"code": existing_code, **item})
            continue

        code = secrets.token_hex(4)
        while code in key_data["runs"] or (runs_dir / code).exists():
            code = secrets.token_hex(4)

        run_dir = runs_dir / code
        run_dir.mkdir(parents=True, exist_ok=False)
        (run_dir / "prompt.md").write_text(prompt, encoding="utf-8", newline="\n")

        key_data["runs"][code] = {
            "task": task,
            "configuration": config,
            "repeat": int(item["repeat"]),
            "seed": seed,
        }
        generated.append({"code": code, **item})

    key_data["seed"] = seed
    write_json(key_path, key_data)
    return generated


def ps_quote(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"


def print_powershell_commands(repo: Path, generated: list[dict[str, str | int]], runs_dir: Path) -> None:
    print("# Chạy bằng PowerShell. Tối đa 5 lượt Codex chạy đồng thời.")
    print(f"$repo = {ps_quote(str(repo.resolve()))}")
    print("$items = @(")
    for item in generated:
        run_dir = runs_dir / str(item["code"])
        prompt = str((run_dir / "prompt.md").resolve())
        output = str((run_dir / "response.md").resolve())
        log = str((run_dir / "run.log").resolve())
        print(
            "    @{ Prompt = "
            + ps_quote(prompt)
            + "; Output = "
            + ps_quote(output)
            + "; Log = "
            + ps_quote(log)
            + " }"
        )
    print(")")
    print("for ($offset = 0; $offset -lt $items.Count; $offset += 5) {")
    print("    $batch = @($items | Select-Object -Skip $offset -First 5)")
    print("    $jobs = foreach ($item in $batch) {")
    print("        Start-Job -ArgumentList $repo, $item.Prompt, $item.Output, $item.Log -ScriptBlock {")
    print("            param($repo, $prompt, $output, $log)")
    print("            Set-Location -LiteralPath $repo")
    print("            $OutputEncoding = [System.Text.UTF8Encoding]::new($false)")
    print("            Get-Content -LiteralPath $prompt -Raw -Encoding UTF8 | & codex.exe exec -C $repo -s workspace-write -m chatgpt-web/gpt-6.2-sol -c model_reasoning_effort=high -o $output - 2>&1 | Tee-Object -FilePath $log")
    print("            if ($LASTEXITCODE -ne 0) { throw \"Codex exit code $LASTEXITCODE\" }")
    print("        }")
    print("    }")
    print("    $jobs | Wait-Job | ForEach-Object { Receive-Job $_; Remove-Job $_ }")
    print("}")


def self_test() -> None:
    test_root = ROOT / "50_eval" / "ablation" / "selftest" / "run_ablation"
    if test_root.exists():
        shutil.rmtree(test_root)
    gold_dir = test_root / "gold"
    config_dir = test_root / "configs"
    runs_dir = test_root / "runs"
    key_path = test_root / "key.json"
    gold_dir.mkdir(parents=True)
    config_dir.mkdir(parents=True)

    fixture_gold = {
        "T1": {
            "task": "T1",
            "prompt": "Identify the instruction signature, operands, constraints, pulse addresses, and manual pages for the specified family.",
            "family": "Veichi VC",
            "expect": {"instruction_ids": ["VEI-DRVA-001"], "mnemonics": ["DRVA"]},
        },
        "T2": {
            "task": "T2",
            "prompt": "Find a relevant clamp-cylinder sample and its supporting technical evidence.",
            "family": "Veichi VC",
            "expect": {"template_ids": ["TMP-CLAMP-001"], "template_files": ["CLAMP_CYLINDER_1START.md"]},
        },
    }
    for task, data in fixture_gold.items():
        write_json(gold_dir / f"{task}.json", data)
    config_paths = {
        "A": [config_dir / "A.md"],
        "B": [config_dir / "B.md"],
        "C": [config_dir / "C.md"],
    }
    for name, paths in config_paths.items():
        paths[0].write_text(f"Fixture configuration {name}", encoding="utf-8")

    gold = load_gold(gold_dir)
    configurations = load_configurations(config_paths)
    generated = generate_runs(gold, configurations, runs_dir, key_path, 12345)
    key_data = load_existing_key(key_path)
    combinations = {
        (str(item["task"]), str(item["configuration"]), int(item["repeat"]))
        for item in generated
    }
    if len(generated) != 18 or len(combinations) != 18 or len(key_data["runs"]) != 18:
        raise AssertionError("Runner phải sinh đủ 18 tổ hợp duy nhất")
    for item in generated:
        prompt_path = runs_dir / str(item["code"]) / "prompt.md"
        prompt = read_text(prompt_path)
        task = str(item["task"])
        if gold[task]["prompt"] not in prompt or "Fixture configuration" not in prompt:
            raise AssertionError("Prompt thiếu cấu hình hoặc đề bài")
        if "VEI-DRVA-001" in prompt or "TMP-CLAMP-001" in prompt:
            raise AssertionError("Prompt làm lộ gold expect")
    repeated = generate_runs(gold, configurations, runs_dir, key_path, 12345)
    if [item["code"] for item in repeated] != [item["code"] for item in generated]:
        raise AssertionError("Runner phải tái sử dụng cùng batch khi seed và đầu vào không đổi")
    command_output = io.StringIO()
    with contextlib.redirect_stdout(command_output):
        print_powershell_commands(ROOT, generated[:2], runs_dir)
    command_text = command_output.getvalue()
    if "codex.exe exec -C $repo -s workspace-write" not in command_text or "-m chatgpt-web/gpt-6.2-sol" not in command_text or "-Encoding UTF8" not in command_text or "$OutputEncoding = [System.Text.UTF8Encoding]::new($false)" not in command_text or "$offset += 5" not in command_text:
        raise AssertionError("--print chưa tạo đúng lệnh Codex hoặc giới hạn 5 luồng")
    print("run_ablation.py self-test: PASS — 18/18 tổ hợp, mã ngẫu nhiên, key riêng, prompt không lộ expect.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--print", dest="print_commands", action="store_true", help="In PowerShell chạy Codex tối đa 5 luồng. Không thực thi Codex.")
    parser.add_argument("--self-test", action="store_true")
    return parser.parse_args()


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    args = parse_args()
    if args.self_test:
        self_test()
        return 0

    try:
        gold_dir = ROOT / "50_eval" / "ablation" / "gold"
        runs_dir = ROOT / "50_eval" / "ablation" / "runs"
        key_path = ROOT / "tracking" / "_parallel" / "E2" / "key.json"
        gold = load_gold(gold_dir)
        configurations = load_configurations(default_config_paths(ROOT))
        generated = generate_runs(gold, configurations, runs_dir, key_path, args.seed)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"Lỗi run_ablation: {error}", file=sys.stderr)
        return 2

    print(f"Đã tạo {len(generated)} prompt trong {runs_dir} với seed={args.seed}.")
    print("Key ánh xạ bí mật:", key_path)
    print("Chưa chạy Codex.")
    if args.print_commands:
        print_powershell_commands(ROOT, generated, runs_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
