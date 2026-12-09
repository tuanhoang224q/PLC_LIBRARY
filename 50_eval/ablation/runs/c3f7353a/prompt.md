# PLC_LIBRARY ablation task

## Instruction configuration B

The following text is the complete instruction configuration assigned to this run.

## tracking/optimization/drafts/CLAUDE_domain.md

# PLC_LIBRARY ? ch? d?n truy xu?t c? tri th?c mi?n (B)

## C?ch l?m vi?c
- Giao ti?p ti?ng Vi?t. M?i truy v?n MCP/search d?ng thu?t ng? ti?ng Anh ho?c mnemonic. Kh?ng t?m ki?m ti?ng Vi?t, embedding ?a ng? hay d?ch t? ??ng.
- X?c ??nh h?ng, CPU/model, firmware v? profile. Kh?ng suy r?ng gi?a c?c d?ng ho?c phi?n b?n. N?u thi?u d? li?u, n?u gi? ??nh ho?c n?i th? vi?n ch?a c? th?ng tin.
- G?i list_sources tr??c. Sau ?? d?ng get_instruction theo mnemonic/query v? ??ng family + operands, map_address cho m?i ??a ch?, get_error_code cho m? l?i, search_manual khi d? li?u c?u tr?c ch?a ??. Truy v?n ng?n v? FTS n?i c?c t? b?ng AND.
- M?i d? ki?n k? thu?t ph?i c? doc_id + trang PDF (1-based), t?n t?i li?u v? ??ng family/title. L?y ngu?n t? sources. Kh?ng ?o?n ch? k?, d?i ??a ch? ho?c h?nh vi ch?a c? ngu?n.
- Khi DB kh?ng truy c?p ???c, ??c tracking/registry.csv, sau ?? 10_processed/text/<nh?m>/<doc_id>.md theo marker <!-- page: N -->; n?i r? ?? d?ng fallback. FTS/60_index/library.db c?n Claude ch?y ? m?i tr??ng c? DB.
- Khi c? y?u c?u code, x?c ??nh I/O, tr?nh t? v? ?i?u ki?n an to?n. ??u ra g?m ST + Ladder, b?ng I/O, ngu?n v? gi?i h?n. N?u r? profile ST. D?ng get_template, validate_code, convert_ladder khi ph? h?p.
- Ph?n bi?t source_checked, software_checked, target_tested. Kh?ng kh?ng ??nh ?? compile/ch?y PLC n?u ch?a c? b?ng ch?ng. Vi?c ph?t tri?n th? vi?n xem DEVELOPMENT.md.

## IEC, CODESYS v? Ladder-IR
- IEC 61131-3 b?n tr?ch 1996 kh?c CODESYS hi?n h?nh. CTU c? kh?c bi?t gi?a b?o h?a t?i PV v? gi?i h?n PVmax theo profile. Overload th?i gian ph?n bi?t theo ki?u d? li?u. ??c S08_IEC_CODESYS_PLCOPEN.md v? S09_PLCOPEN_SOFTMOTION.md tr??c khi chuy?n profile Motion.
- core_scan_v1 ch? h? tr? contact NO/NC, n?i ti?p/song song, coil normal/SET/RESET, TON, CTU. Kh?ng c? c?nh, so s?nh ho?c s? h?c. C?nh l?n c?n bit nh? scan tr??c. Tr? t?t d?ng b?ng TON.
- analog_v1 h? tr? INT, DINT, REAL, compare, move, math, convert v? LIMIT. Kh?ng m?c ??nh m?i c?u tr?c ???c exporter h? tr?.

## Mitsubishi FX
- X/Y d?ng h? b?t ph?n. X10 n?m sau X7; X18 kh?ng h?p l?. Q0.0 kh?ng ph?i ??a ch? FX3U. H?u t? b?t ph?n 367 t??ng ?ng 247 th?p ph?n.
- FX3U T0?T191 c? time base 100 ms; preset kh?ng ???c t? l?m tr?n. FX5U kh?c FX3U v? timer, T/ST, C/LC v? latch. Tra S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md.
- FX1S T32?T62 ??i b??c b?ng M8028. FX1N ph?n bi?t EEPROM v? v?ng gi? b?ng t?. FX2NC c? latch c? ??nh. Tra S16_MITSUBISHI_FX1_FX2_DEVICE_COMPARISON.md.
- FX3U exporter d?nh ri?ng D7000?D7999 v? M7000?M7679. Gi?i h?n 226 so s?nh REAL m?i rung. REAL sang INT/DINT c?t v? 0. Manual trang 519?520 t? m?u thu?n, ph?i ki?m ch?ng tr?n PLC. Kh?ng d?ng REAL EQ/NE. M?i DIV ph?i ch?n m?u s? 0.

## Siemens
- S7-1200 d?ng addressing theo byte. V? d? I0.0, IW64, MD20, I0.3:P, DB5.DBX2.1, c? th? c? %. Kh?ng suy d?i DB/L n?u manual kh?ng n?u. M100 Mitsubishi kh?c MB100 Siemens. Tra S22_SIEMENS_S7_1200_MEMORY_AREAS.md, ngu?n 2858fe1bb0a9.
- S7-200 SMART d?ng addressing theo element cho T/C/HC/AC, c?ng VB/VW/VD, AIW ? byte ch?n v? SM. Ch?n ??ng model, v? d? SR30. Ph?n bi?t VB12287 (E.5) v? VB12281 (Retentive Ranges). Tra S23_SIEMENS_S7_200_SMART_S7_1500_MEMORY.md, ngu?n e01b21f7169d.
- S7-1500 hi?n ch? c? ??i chi?u ??nh t?nh t? Programming Guideline, ch?a c? System Manual ?? kh?ng ??nh d?i I/Q/M. Ngu?n fed04eaddbee.
- PID_Compact V2/V3, PID_3Step V2 v? PID_Temp c? ErrorBits t? h?p. T?ch v? gi?i th?ch t?ng bit, kh?ng coi m? t? h?p l? m?t l?i ??n. Ngu?n 8a53125452ab.

## Veichi VC
- Manual 8d9225e42bea ch? cung c?p IL/LD, kh?ng c? ST. B?ng soft element c? ? g?p, ph?i ??c constraints c?a operand.
- B?ng thi?t b? ch? ?p d?ng VC1S/VC1. X/Y b?t ph?n. T0?209 l? 100 ms, T210?251 l? 10 ms, T252?255 l? 1 ms. Kh?ng suy v?ng R ho?c map c?a VC2/VC3/VC5. Tra S26_VEICHI_VC_SOFT_ELEMENTS.md.
- L?nh 32 bit (D?) v? s? th?c (R?) l? b?n ghi/ch? k? ri?ng. Manual c? l?i in ? ?i?u ki?n l?i SQT/DIV v? v? d? DMUL; ki?m constraints v? ngu?n tr??c khi d?ng.
- FROM/TO/DFROM/DTO ch? ?p d?ng VC2/VC3/VC5. SM80 Zero, SM81 Carry, SM82 Borrow (trang 69, 344); SM85 ch?n ch? ?? ASCII. Ti?p ?i?m so s?nh LD/AND/OR c? bi?n th? ri?ng nh? veichi_vc_ld_cmp, veichi_vc_and_cmp, veichi_vc_or_cmp; kh?ng nh?m v?i ti?p ?i?m c? b?n.

## Omron, Panasonic v? AutomationDirect
- Omron CP1H/CP1L c? v? d? CIO 0.00, W5.03, D200, T0000; truy?n ??ng family CP1H ho?c CP1L. Ch?a c? ngu?n W480 n?n ch?a l?p memory map CP1E.
- Panasonic FP0R: R10F l? word 10 bit F. Ch?n family FP0R, C32 ho?c T32. C?c overload F32 l? ch? k? ri?ng, v? d? panasonic_fp0r_f32_div; tra mnemonic F32 c?ng family FP0R.
- Mnemonic c? k? hi?u ST/, OR?, ST= l? b?n ghi ri?ng. Tra nguy?n v?n v? get_instruction ?u ti?n kh?p k? hi?u.
- AutomationDirect DL405 hi?n c? IBox trong manual ???c x? l?, ch?a c? manual l?nh c? b?n v? V-memory. Inovance hi?n ch?a c? manual l?nh/soft element trong kho. N?u r? kho?ng tr?ng ngu?n.

## Safety, analog, communication, drive v? motion
- StopOK/OverloadOK l? TRUE khi thi?t b? kh?e. D?ng c? ?u ti?n. E-stop/qu? t?i c?n ti?p ?i?m NC ph?n c?ng v? m?ch an to?n ph? h?p. T?i lo?i tr? nhau c?n interlock c?ng. Tr?nh coil tr?ng; n?u reset, cold-start v? tr?ng th?i latch.
- Tr?nh t? one-hot: SET b??c k? ti?p, RST b??c hi?n t?i; c? Idle, timeout b??c chuy?n sang Alarm t? gi?.
- D?i analog th? ph? thu?c model. V? d? FX5 4?20 mA ? 0..3200 ch? l? gi? ??nh c?a m?u. Nh?p l?y m?u d?ng TON t? reset v? ph?i n?u Ts hi?u d?ng. PI trong m?u ch? ph?c v? h?c t?p; thi?t b? th?t c?n ??i chi?u FNC88 ho?c PID_Compact.
- Modbus d?ng adapter Drv* v? vendor_comm.md. H?p ??ng Req m?c hay xung ph? thu?c t?ng m?u/driver. C?n x?c nh?n tr??c khi ?p d?ng.
- VFD d?ng vendor_drive.md. Bit, thanh ghi v? scale c?a Veichi/Inovance/G120 ch?a c? ngu?n manual t??ng ?ng; gi? tr? control/status word trong m?u ch? l? m? ph?ng.
- Motion d?ng handshake tr?c tr?u t??ng Ax*Exec, gi? t?i Done/Error/Aborted, sau ?? h? l?nh ?t nh?t m?t scan. ??i chi?u vendor_motion.md v?i MC_*, DSZR, ZRN, PLSV, DRVI, DRVA v? PTO ??ng h?ng.
- Retentive ?i qua Restore* v? v?ng latch trong vendor_system.md. Profile hi?n t?i kh?ng m? ph?ng l?u gi? qua m?t ngu?n.

## Ngu?n mi?n c?n tra
- IEC/CODESYS/Motion: 63b123cc9026, S08_IEC_CODESYS_PLCOPEN.md, S09_PLCOPEN_SOFTMOTION.md.
- Mitsubishi FX3U/FX5U v? FX1/FX2: S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md, S16_MITSUBISHI_FX1_FX2_DEVICE_COMPARISON.md.
- Siemens S7-1200: 2858fe1bb0a9; S7-200 SMART: e01b21f7169d; S7-1500: fed04eaddbee; PID: 8a53125452ab.
- Veichi VC: 8d9225e42bea; Omron CP1E: a06e9257be1d; Panasonic FP0R: cf83f16babc5; AutomationDirect DL405: a2e86730511d.
- D? ?n gi?o tr?nh ch? cung c?p kh?i ni?m: PLC Handbook 6a68d631c972, Lessons 22256a8f4e25. Ph?n bi?t thi?t k? b? sung c?a m?u v?i n?i dung s?ch.

## Task

Configuration: B
Task: T2
PLC family: Mitsubishi FX3U native pump duty/standby template with documented cross-vendor porting notes

Retrieve a complete PLC program sample for alternating duty/standby control of two pumps. Identify its canonical template ID and relevant files. Explain the native Mitsubishi FX3U behavior and bindings, including automatic duty alternation, preference inputs, high-demand operation, feedback timeouts, fault lockout and failover, edge-qualified reset, stop behavior, and start staggering. Extract the X/Y/M/T address ranges and timer usage. Identify the standard IEC TON interface (IN, PT, Q, ET), and distinguish ET as an available output from outputs actually consumed by the sample. Add concise source-backed implementation notes for FX5, Siemens S7-1200, and CODESYS/IEC, clearly identifying address mapping or IDE/runtime details that require target-specific verification. Cite each hardware or instruction claim with doc_id and PDF page. Do not claim that FX3U addresses transfer unchanged to another PLC family.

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
