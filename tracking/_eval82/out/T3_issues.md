# T3 issues

Khởi tạo: list_sources thành công; đã đọc SKILL, checklist, SAFETY và T3.json (28 câu).
- list_sources: OK; Skill, checklist, SAFETY read. rg unavailable; using Select-String/Python.
- I03: get_instruction {'mnemonic': 'ZCP', 'family': 'FX5'}; exit=0; output received
- I06: get_instruction {'mnemonic': 'LIMIT', 'family': 'IEC'}; exit=0; output received
- I09: get_instruction {'mnemonic': 'MC_MoveAbsolute', 'family': 'PLCopen'}; exit=0; output received
- I12: get_instruction {'mnemonic': 'ZRST', 'family': 'FX5'}; exit=0; output received
- I15: get_instruction {'mnemonic': 'SEL', 'family': 'IEC'}; exit=0; output received
- A03: map_address {'address': 'T250', 'family': 'FX3U'}; exit=0; output received
- A06: map_address {'address': 'C235', 'family': 'FX3U'}; exit=0; output received
rg kh?ng c? tr?n m?y; d?ng Select-String/Python.
I03: get_instruction {'mnemonic': 'ZCP', 'family': 'FX5'}; exit=0.
I06: get_instruction {'mnemonic': 'LIMIT', 'family': 'IEC'}; exit=0.
I09: get_instruction {'mnemonic': 'MC_MoveAbsolute'}; exit=0.
I12: get_instruction {'mnemonic': 'ZRST', 'family': 'FX5'}; exit=0.
I15: get_instruction {'mnemonic': 'SEL', 'family': 'IEC'}; exit=0.
A03: map_address {'address': 'T250', 'family': 'FX3U'}; exit=0.
A06: map_address {'address': 'C235', 'family': 'FX3U'}; exit=0.
- A09: map_address {'address': 'T246', 'family': 'FX3U'}; exit=0; {
 "address": "T246",
 "count": 1,
 "results": [
  {
   "family": "MELSEC-F/FX3U",
   "map_id": "mitsubishi_fx3u_devices
- A09: map_address {'address': 'T256', 'family': 'FX3U'}; exit=0; {
 "address": "T256",
 "count": 1,
 "results": [
  {
   "family": "MELSEC-F/FX3U",
   "map_id": "mitsubishi_fx3u_devices
- C01: search_manual {'query': 'T250 ST4', 'vendor': 'mitsubishi', 'limit': 4}; exit=1; Traceback (most recent call last):
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 664, in <module>
    print(json.dumps(call_tool(sys.argv[2], json.loads(sys.argv[3]) if len(s
- C04: get_instruction {'mnemonic': 'TIM', 'family': 'CP1E'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "omron_cp1e_tim",
   "vendor": "omron",
   "family
- C07: get_instruction {'mnemonic': 'TON', 'family': 'Veichi'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "veichi_vc_ton",
   "vendor": "veichi",
   "family
- C07: search_manual {'query': 'timer instructions', 'vendor': 'veichi', 'limit': 3}; exit=1; Traceback (most recent call last):
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 664, in <module>
    print(json.dumps(call_tool(sys.argv[2], json.loads(sys.argv[3]) if len(s
- M02: search_manual {'query': 'read holding registers', 'limit': 4}; exit=1; Traceback (most recent call last):
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 664, in <module>
    print(json.dumps(call_tool(sys.argv[2], json.loads(sys.argv[3]) if len(s
- K02: get_template {'query': 'forward reverse'}; exit=0; {
 "count": 10,
 "results": [
  {
   "id": "forward_reverse",
   "group": "G01_basic",
   "title": "Đảo chiều động cơ có
- K05: get_template {'query': 'blink'}; exit=0; {
 "count": 3,
 "results": [
  {
   "id": "blink",
   "group": "G01_basic",
   "title": "Nhấp nháy bằng hai TON (0,5 s t
A09: map_address {'address': 'T246', 'family': 'FX3U'}; count=1; error=none
A09: map_address {'address': 'T250', 'family': 'FX3U'}; count=1; error=none
C01: search_manual failed: Traceback (most recent call last):
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 664, in <module>
    print(json.dumps(call_tool(sys.argv[2], json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}), ensure_ascii=False, indent=1))
                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 610, in call_tool
    return TOOLS[name][0](**(args or {}))
           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 520, in search_manual
    rows = _search.search(DB_PATH, query, vendor=vendor, family=family, priority=priority, doc_type=doc_type,
                          limit=max(1, min(limit, 20)))
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\search.py", line 34, in search
    with sqlite3.connect(Path(db_path).resolve().as_uri() + '?mode=ro', uri=True) as db:
         ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
sqlite3.OperationalError: unable to open database file

C04: get_instruction {'mnemonic': 'TIM', 'family': 'CP1E'}; count=1; error=none
C07: get_instruction {'query': 'timer', 'family': 'Veichi', 'limit': 5}; count=5; error=none
M02: search_manual failed: Traceback (most recent call last):
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 664, in <module>
    print(json.dumps(call_tool(sys.argv[2], json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}), ensure_ascii=False, indent=1))
                     ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 610, in call_tool
    return TOOLS[name][0](**(args or {}))
           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\mcp_server.py", line 520, in search_manual
    rows = _search.search(DB_PATH, query, vendor=vendor, family=family, priority=priority, doc_type=doc_type,
                          limit=max(1, min(limit, 20)))
  File "C:\Users\ADMIN\Downloads\PLC_LIBRARY\tools\search.py", line 34, in search
    with sqlite3.connect(Path(db_path).resolve().as_uri() + '?mode=ro', uri=True) as db:
         ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
sqlite3.OperationalError: unable to open database file

K02: get_template {'query': 'forward reverse'}; count=10; error=none
K05: get_template {'query': 'flasher blink'}; count=3; error=none
- K02: get_template {'template_id': 'forward_reverse', 'formats': 'all'}; exit=0; {
 "template": {
  "id": "forward_reverse",
  "group": "G01_basic",
  "title": "Đảo chiều động cơ có
- K05: get_template {'template_id': 'blink', 'formats': 'all'}; exit=0; {
 "template": {
  "id": "blink",
  "group": "G01_basic",
  "title": "Nhấp nháy bằng hai TON (0,5 s 
- K05: get_instruction {'mnemonic': 'TON', 'family': 'FX5'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "fx5_ton",
   "mnemonic": "TON
- K05: map_address {'address': 'Y0', 'family': 'FX5U'}; exit=0; {
 "error": "Chưa có bảng vùng nhớ cho 'FX5U'.",
 "available": [
  "MELSEC-F/FX1N",
  "MELSEC-F/FX1S
- B01: get_instruction {'mnemonic': 'ABS', 'family': 'IEC'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "iec1996_abs",
   "vendor": "i
- B04: get_instruction {'mnemonic': 'MC_Stop', 'family': 'PLCopen'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "plcopen_mc1v2_mc_stop",
   "v
- B07: get_instruction {'mnemonic': 'SWAP', 'family': 'FX5'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "fx5_swap",
   "mnemonic": "SW
- B10: get_instruction {'mnemonic': 'SCALE_X', 'family': 'S7-1200'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "s71200_scale_x",
   "vendor":
- B13: get_instruction {'mnemonic': 'DRVI', 'family': 'Veichi'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "veichi_vc_drvi",
   "vendor":
- B16: get_instruction {'query': 'absolute value', 'family': 'DL405', 'limit': 5}; exit=0; {
 "count": 3,
 "results": [
  {
   "schema_version": "1.0",
   "id": "ad_dl405_absbin",
   "vendor"
C01: get_instruction {'mnemonic': 'OUT', 'family': 'FX5'}; exit=0; result present=True
K02: get_template {'template_id': 'forward_reverse', 'formats': 'all'}; exit=0; result present=True
K05: get_template {'template_id': 'blink', 'formats': 'all'}; exit=0; result present=True
K05: get_instruction {'mnemonic': 'TON', 'family': 'FX5'}; exit=0; result present=True
B01: get_instruction {'mnemonic': 'ABS', 'family': 'IEC'}; exit=0; result present=True
B04: get_instruction {'mnemonic': 'MC_Stop'}; exit=0; result present=True
B07: get_instruction {'mnemonic': 'SWAP', 'family': 'FX5'}; exit=0; result present=True
B10: get_instruction {'mnemonic': 'SCALE_X', 'family': 'S7-1200'}; exit=0; result present=True
B13: get_instruction {'mnemonic': 'DRVI', 'family': 'Veichi'}; exit=0; result present=True
B16: get_instruction {'query': 'absolute value binary', 'family': 'DL405', 'limit': 4}; exit=0; result present=True
- B01: get_instruction {'mnemonic': 'ABS', 'family': 'IEC'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "iec1996_abs",
   "vendor": "i
- B04: get_instruction {'mnemonic': 'MC_Stop', 'family': 'PLCopen'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "plcopen_mc1v2_mc_stop",
   "v
- B07: get_instruction {'mnemonic': 'SWAP', 'family': 'FX5'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "fx5_swap",
   "mnemonic": "SW
- B10: get_instruction {'mnemonic': 'SCALE_X', 'family': 'S7-1200'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "s71200_scale_x",
   "vendor":
- K05: get_instruction {'mnemonic': 'TON', 'family': 'FX5'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "fx5_ton",
   "mnemonic": "TON
- K05: map_address {'address': 'Y0', 'family': 'FX5U'}; exit=0; {
 "error": "Chưa có bảng vùng nhớ cho 'FX5U'.",
 "available": [
  "MELSEC-F/FX1N",
  "MELSEC-F/FX1S
- B19: map_address {'address': 'M600', 'family': 'FX2N'}; exit=0; {
 "address": "M600",
 "count": 1,
 "results": [
  {
   "family": "MELSEC-F/FX2N-FX2NC",
   "map_id"
- B22: map_address {'address': 'H10.00', 'family': 'CP1H'}; exit=0; {
 "address": "H10.00",
 "count": 1,
 "results": [
  {
   "family": "CP1H / CP1L",
   "map_id": "omr
- B25: map_address {'address': 'IW20', 'family': 'S7-1200'}; exit=0; {
 "address": "IW20",
 "count": 1,
 "results": [
  {
   "family": "S7-1200",
   "map_id": "siemens_s
- B28: map_address {'address': 'T210', 'family': 'VC1'}; exit=0; {
 "address": "T210",
 "count": 1,
 "results": [
  {
   "family": "VC series (VC1S/VC1)",
   "map_id
- B31: get_instruction {'mnemonic': 'TOF', 'family': 'FX5'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "fx5_tof",
   "mnemonic": "TOF
- B31: get_instruction {'mnemonic': 'TOF', 'family': 'S7-1200'}; exit=0; {
 "count": 2,
 "results": [
  {
   "schema_version": "1.0",
   "id": "s71200_tof",
   "vendor": "si
- B31: get_instruction {'mnemonic': 'TOF', 'family': 'Veichi'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "veichi_vc_tof",
   "vendor": 
- B34: get_instruction {'mnemonic': 'SET', 'family': 'FX5'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "fx5_set",
   "vendor": "mitsu
- B34: get_instruction {'mnemonic': 'S', 'family': 'S7-1200'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "s71200_s",
   "vendor": "siem
- B34: get_instruction {'mnemonic': 'SET', 'family': 'FP0R'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "panasonic_fp0r_set",
   "vend
- B37: get_error_code {'code': '16#0000_0002', 'block': 'PID_Compact'}; exit=0; {
 "code": "16#0000_0002",
 "value": 2,
 "results": [
  {
   "schema_version": "1.0",
   "id": "s7pi
- B40: get_instruction {'mnemonic': 'RESET_TIMER', 'family': 'S7-1200'}; exit=0; {
 "count": 1,
 "results": [
  {
   "schema_version": "1.0",
   "id": "s71200_reset_timer",
   "vend
- M02: extracted text fallback f80d0d7132fd, 5 matches.
- C07: extracted text fallback 8d9225e42bea, 3 matches.
- C01: extracted text fallback 6ea6d6739f2f, 11 matches.
- K05: extracted text fallback 6ea6d6739f2f, 10 matches.
B19: map_address {'address': 'M600', 'family': 'FX2N'}; count=1 error=none
B22: map_address {'address': 'H10.00', 'family': 'CP1H'}; count=1 error=none
B25: map_address {'address': 'IW20', 'family': 'S7-1200'}; count=1 error=none
B28: map_address {'address': 'T210', 'family': 'VC1'}; count=1 error=none
B31: get_instruction {'mnemonic': 'TOF', 'family': 'FX5'}; count=1 error=none
B31: get_instruction {'mnemonic': 'TOF', 'family': 'S7-1200'}; count=2 error=none
B31: get_instruction {'mnemonic': 'TOF', 'family': 'Veichi'}; count=1 error=none
B34: get_instruction {'mnemonic': 'SET', 'family': 'FX5'}; count=1 error=none
B34: get_instruction {'mnemonic': 'SET', 'family': 'S7-1200'}; count=2 error=none
B34: get_instruction {'mnemonic': 'SET', 'family': 'FP0R'}; count=1 error=none
B37: get_error_code {'code': '16#0000_0002', 'block': 'PID_Compact'}; count=n/a error=none
B40: get_instruction {'mnemonic': 'RESET_TIMER', 'family': 'S7-1200'}; count=1 error=none
K02: map_address {'address': 'X0', 'family': 'FX3U'}; count=1 error=none
K02: map_address {'address': 'X1', 'family': 'FX3U'}; count=1 error=none
K02: map_address {'address': 'X2', 'family': 'FX3U'}; count=1 error=none
K02: map_address {'address': 'Y0', 'family': 'FX3U'}; count=1 error=none
K02: map_address {'address': 'Y1', 'family': 'FX3U'}; count=1 error=none
K02: map_address {'address': 'T0', 'family': 'FX3U'}; count=1 error=none
K02: map_address {'address': 'M0', 'family': 'FX3U'}; count=1 error=none
- K02: map_address, exit=0, ok=None, error=None; lint=[]
- K02: map_address, exit=0, ok=None, error=None; lint=[]
- K02: map_address, exit=0, ok=None, error=None; lint=[]
- K02: map_address, exit=0, ok=None, error=None; lint=[]
- K02: map_address, exit=0, ok=None, error=None; lint=[]
- K02: map_address, exit=0, ok=None, error=None; lint=[]
- K02: map_address, exit=0, ok=None, error=None; lint=[]
- K02: map_address, exit=0, ok=None, error=None; lint=[]
- K02: get_template, exit=0, ok=None, error=None; lint=[]
- K02: validate_code, exit=0, ok=False, error=None; lint=[]
- K02: convert_ladder, exit=0, ok=None, error=Ladder-IR sai schema: 'comment' is a required property; lint=[]
- K05: get_template, exit=0, ok=None, error=None; lint=[]
- K05: validate_code, exit=0, ok=False, error=None; lint=[]
- K05: convert_ladder, exit=0, ok=None, error=Ladder-IR sai schema: 'comment' is a required property; lint=[]
- K02: get_template, exit=0, ok=None, error=None; errors=[]; lint=[]
- K02: validate_code, exit=0, ok=True, error=None; errors=[]; lint=[]
- K02: convert_ladder, exit=0, ok=None, error=None; errors=[]; lint=[]
- K05: get_template, exit=0, ok=None, error=None; errors=[]; lint=[]
- K05: validate_code, exit=0, ok=True, error=None; errors=[]; lint=[]
- K05: convert_ladder, exit=0, ok=None, error=None; errors=[]; lint=[]

## Findings
- search_manual C01/C07/M02: sqlite3.OperationalError: unable to open database file. Used registry + extracted manual text; page markers verified (C07 p86, M02 p15); C01 used map_address T250 + FX5 application manual. Initial page-marker regex in fallback was overescaped; corrected in later pass.
- K05: map_address FX5U unavailable; direct manual confirms Y0 and SM412. Template blink has one-scan extra per phase; used exact nominal system clock. Simulation substitutes X000 for read-only SM412; does not validate oscillator hardware.
- K02: forward_reverse template allows held start after stop; added Armed (M0) and fresh release/start logic. X3 overload is proposed; 1 s dwell example requires real machine confirmation.
- K02/K05: first IR rejected missing comment (and K05 bindings), corrected. Final validate_code OK, 2/2 and 1/1 testcases, no warning; K02 three info-level findings hidden by default. convert_ladder OK. No IDE or real PLC test.
- I03/I06/I09/I12/I15/A03/A06/B01/B04/B07/B10/B13/B19/B22/B25/B28/B31/B34/B37/B40: structured results available. B16 English query returned three ranked results; ABSBIN first and relevant.
