# Setup on a new machine

1. `git clone https://github.com/tuanhoang224q/PLC_LIBRARY.git` (about 1.5 GB) and `cd PLC_LIBRARY`.
2. `pip install -r requirements.txt` (Python 3).
3. Rebuild the search index (not in Git): `python tools/index_library.py --session Sxx --rebuild`.
4. Verify: `python tools/status.py` and `python tools/ci.py --quick` (expect 25/25).
5. MCP: `.mcp.json` is committed (server `plc-library`, `python tools/mcp_server.py`, relative path). Open the repo root in Claude Code and approve the project MCP server.

Not in Git (machine-local):
- Codex bridge (127.0.0.1:17841): reinstall it separately if you want to run Codex lanes.
- `.claude/settings.local.json`, `60_index/library.db`, `10_processed/chunks/`, logs.

Notes:
- Windows is the tested platform. On Linux/macOS, line endings (CRLF/LF) may affect byte comparisons in export checks.
- Resume work: read `GOAL_MAP.md` and the last entry of `tracking/SESSION_LOG.md` (L4 is in progress).
