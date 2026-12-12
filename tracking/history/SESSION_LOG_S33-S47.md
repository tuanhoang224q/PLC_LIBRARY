## S33 – 2026-12-09 – Phase 6.1 basic code examples

- The user chose to move to Phase 6 (5.7/5.8 are still pending: Omron p.206+, Panasonic chapter 13+). Claude handled the work without Codex.
- 6 samples in 30_templates/G01_basic/. Each sample has program.ladder.json (canonical source) and exported files: program.st (CODESYS), program.fx3u.il, program.plcopen.xml, siemens_lad.md. Also included are testcases.json and a README (I/O, operation, rung, safety, sources).
  - motor_start_stop: seal-in, StopOK/OverloadOK take priority, run lamp and overload lamp.
  - forward_reverse: KM cross-interlocking, pressing both buttons simultaneously prevents starting, IdleTimer 1 s before changing direction.
  - star_delta: star 5 s → open 200 ms → delta, electrical interlocking on both sides. Internally designed because the library has no star-delta documentation.
  - jog_run: jog cancels the seal-in circuit.
  - latch_set_reset: RST is placed after SET, so reset takes priority.
  - blink: two TONs at 0.5 s, using the CycleDone bit because the profile does not allow reading Q before calling the FB.
- Tools:
  - tools/evaluate_templates.py: validates Ladder-IR, performs deterministic exports, checks XML links and source pages. Runs test cases scan by scan on the ST and IL models. Both models must match every variable on every scan, and invariants are checked (e.g. NOT (KM_Star AND KM_Delta)). Report at tracking/template_validation.json.
  - evaluate_ladder_xml.ps1 accepts -Folder/-Expected/-ReportPath. By default, it preserves Phase 4 behavior.
- Results:
  - 92 checks passed, and 6/6 XML files passed PLCopen TC6 2.01 XSD validation (tracking/template_xml_validation.json). evaluate_ladder.py for Phase 4 still passes 107 checks.
  - Mutation testing introduced 9 faults and caught 7. The two missed faults were removal of the KM interlock contacts in forward_reverse and star_delta, because the timer condition had already blocked the operation. This is documented in the README. The interlock is retained as a second layer of protection.
- Sources: 42ccf0ec3a21 pp.96–103 (timers, flicker example), pp.185–193 (contacts/coils), pp.216–217 (SET/RST); 16bc81d5945a p.187 and 9a2f5b0ba897 p.217 (external interlocking); 22256a8f4e25 pp.770–771 (reversing circuit).
- Limitations: software_checked level. Not yet entered/compiled in GX Works, CODESYS, or TIA, and not yet run on a real PLC. Only FX3U mapping is available. FX5/Siemens use project-specific tags. The star-delta dead time is limited to multiples of 100 ms.
- Next: Phase 6.2 (applied timers/counters, traffic lights, product counting; CTU required). Or return to Phase 5 (Omron p.206+, Panasonic chapter 13+). Phase 8.1 get_template can follow once more samples are available.



## S34 – 2026-12-09 – Phase 6.2 timer/counter examples (5 Codex streams)

- The user requested 5 Codex streams. Each stream handled 2 samples and wrote only to its own sample directory and tracking/_parallel/<stream>/. Claude merged the work, reran checks, verified sources, and then deleted _parallel.
  - Stream A refused on its first attempt (it considered traffic lights restricted to simulation). The prompt was updated with an educational/training-board context. B, C, and A's second attempt lost connection, then completed when rerun.
- 10 samples in 30_templates/G02_timer_counter/: traffic_light, traffic_crossroad (all-red for 1 s, no flashing yellow at night), product_counter (CTU K10, ResetPB), box_pallet_counter (K6 × K4, BoxFull for one scan), off_delay_fan (TOF implemented with TON 30 s), one_shot_toggle (edge detection using a bit remembering the previous scan), sequential_start, sequential_stop (5 s per step), jam_watchdog (8 s, conditional Ack), interval_lubrication (60 s / 5 s, PressureOK).
- Tool: evaluate_templates.py added --only and --no-report (for parallel streams).
- Results:
  - evaluate_templates.py G02: 226 checks passed. G01+G02 total: 318 checks, 16 samples. XSD 10/10 (tracking/template_xml_validation_g02.json).
  - Codex mutation tests: 27/27 faults were caught.
  - Claude cross-checked 12 source pages against the PDF text: matched (42ccf0ec3a21 p.213 PLS/PLF, 413 ALT, 782 sequential start/stop example; 31932c6bc71b p.158 PLS, 1378 R_TRIG, 1393 TON, 1395 TOF; 2858fe1bb0a9 pp.201/206 timers, p.210 counter; 63b123cc9026 pp.38/40 IEC).
  - Added 10 g02_* rows to templates_done.csv. Stream review: tracking/s34_review_sample.json.
- Items requiring reviewer attention: off_delay_fan restarts automatically when the protection recovers while Heater is still on; one_shot_toggle has no debounce; sequential_start allows the downstream conveyor to keep running when the upstream conveyor overloads; TON asserts Q at scan P/100+1 in the model.
- Limitations: software_checked, FX3U mapping only, not yet tested in an IDE or on a real PLC. Traffic lights are for educational/training-board use only.
- Next: Phase 6.3 sequences (state machines, tank mixing, washing machine). Or Phase 8.1 get_template once there are 16 samples.


## S35 – 2026-12-09 – Phase 6.3 sequence examples (4 Codex streams)

- At session start: ingest registered 1 new document, `00_raw/04_OMRON/SYSMAC CP Series CP1E CPU Unit Software USER'S MANUAL.pdf` (NEW, not yet extracted/classified/indexed; likely W480 for the CP1E memory-area tables). The registry still has 1 missing-file entry: 20_TEXTBOOKS/Lessons_In_Industrial_Instrumentation.pdf – awaiting user confirmation.
- The user requested 4 Codex streams, each handling 2 samples in `30_templates/G03_sequence/`. Stream A completed fully. B, C, and D were stopped near the end because the Codex usage limit was reached. B and C provided complete handoffs. D was missing notes/readme_rows, so Claude ran D's validation script (PASS, 9/9 mutations) and wrote the missing content.
- 8 samples: step_sequence (Idle→S1..S4, CycleMode, timeout 10 s), selective_branch (selective A/B branching, latch the selection when transitioning steps), tank_mixing, tank_heat_mix (Heater ⇒ LevelMid AND Mixer), washing_machine (forward/reverse 3 cycles CTU K3, DoorLock), car_wash (4-position gantry), pneumatic_sequence (A+ B+ B− A−, 2-coil valve), drilling_station (clamp/drill/dwell/raise, loss of clamp triggers recovery lifting, CTU K3).
- Steps are implemented with one-hot SET/RST bits. Each sample's README includes mappings to FX3U STL, FX5 SFC, S7-1500 GRAPH, and CODESYS SFC.
- Results: evaluate_templates G03 passed 332 checks; all 24 samples passed 650 checks; Phase 4 evaluate_ladder passed 107 checks; XSD 8/8 (tracking/template_xml_validation_g03.json). Codex mutation tests: A 6/6, B and C 8/8 each, D 9/9 – all faults were caught by tests. Exports are deterministic.
- Claude cross-checked 9/16 source-page groups against the PDF text: 42ccf0ec3a21 pp.106, 760–762, 764, 766, 773–774, 790–791; 63b123cc9026 p.4; fed04eaddbee p.11; 51d7829ad405 p.7 – matched.
- Added 8 g03_* rows to templates_done.csv. Review: tracking/s35_review_sample.json (includes notes from each stream). Deleted tracking/_parallel.
- Items requiring reviewer attention: Stop halts immediately (does not complete or return home automatically) in the pneumatic, drilling, and car-wash samples – a separate homing procedure is needed; the tank does not drain automatically on Stop; Start held TRUE at power-up is treated as an edge; one-hot validity is guaranteed only at the end of a scan; backup interlocking could not be verified by mutation testing because one-hot logic masks the fault (fault injection is proposed for evaluate_templates).
- Limitations: software_checked, FX3U mapping only, not yet tested in an IDE or on a real PLC. The washing machine, car wash, and drilling station are educational examples.
- Tool note: PowerShell on this machine blocks scripts. Run XSD validation with `powershell -ExecutionPolicy Bypass -File ...`. Codex has usage limits, so 4 streams may hit the limit mid-task.
- Next: Phase 6.4 Analog (Ladder-IR needs comparison/arithmetic/MOV support) or CP1E memory areas after extracting the new document.
- S35 supplement (after Codex usage limits were restored): Codex performed a read-only review of stream D. Fixed the drilling_station fault where a part was lost but recovery lifting continued (Abort now adds StepRecover AND NOT PartPresent). Fixed a held Reset during operation that caused a step to hang (Enabled removes NOT ResetPB, Go1 adds NOT ResetPB) in drilling_station and pneumatic_sequence. Restored the G03 group README, which had been emptied by the merge script. Added 4 regression cases and confirmed they catch the old logic. Still open: several edge cases in recovery/CountResetPB (see s35_review_sample.json).


## S36 – 2026-12-09 – Extend Ladder-IR analog_v1 (preparation for Phase 6.4)

- Codex INFRA stream: analog_v1 profile, schema 1.1. ladder_ir.py has a validator and four exporters (CODESYS ST, FX3U IL, PLCopen XML, Siemens description). evaluate_ladder/evaluate_templates have a numeric scan model. Added ANALOG_V1_NOTES.md and 3 conformance examples, analog_scale_int, analog_compare_alarm, and analog_real_math. core_scan_v1 remains unchanged: all 108/108 previous export files are byte-identical.
- The session was interrupted after INFRA completed. Session wrap-up was redone using 4 review streams. GPT-6 Pro failed during context compaction and ran out of quota, so the work switched to GPT-6 Sol xhigh. The bridge's limit of 5 simultaneous browser sessions was encountered.
  - A1/A2/B: cross-checked 42ccf0ec3a21 pp.90–95, 133–134, 158–160, 251–282, 338–339, 489, 492, 507–510, 519–520, 656–657, 663–665, 827, 867 and 2858fe1bb0a9 pp.92, 268–269. No confirmed discrepancies.
  - C: audited 64 checks, 61 passed, 3 failed. D: rewrote the report, XSD 30/30.
- Claude fixed 3 issues:
  - The ST model's `__literal_N` constant names could shadow variables with the same name. It now avoids name collisions.
  - More than 226 REAL comparisons in one rung exhausted the temporary M bits. The validator now rejects this, and the limitation is documented in SPEC/NOTES.
  - ST and IL shared quotient(), so large DINT division errors went undetected. Added a Fraction oracle and expect DQuot for ±2^31/−3. Confirmed that the previous mutation is now caught.
- Results: evaluate_ladder passed 151 checks, G01–G03 passed 654 checks / 24 samples, and analog conformance passed 52 checks. XSD 6 + 6 + 10 + 8. No encoding errors.
- Claude cross-checked 42ccf0ec3a21 pp.90, 91, 280, 489, 519, 520, 663, 867 against the PDF: matched.
- Still open: truncate/rounded INT/DINT (pp.519–520 conflict), conservative DINT limits, DECMP/LIMIT bits due to lost table layout, D7000+ must not be treated as file registers. Level is software_checked, not yet tested in an IDE or on a PLC.
- Review: tracking/s36_review_sample.json (combined INFRA notes and stream reports). Deleted tracking/_parallel.
- Next: Phase 6.4 analog samples (4–20 mA scaling, filtering, hysteresis thresholds, PID) based on ANALOG_V1_NOTES. Or extract the new Omron CP1E document.


## S37 – 2026-12-09 – Phase 6.4 analog examples (5 Codex streams)

- At session start: `60_index/library.db` was missing from the machine, so it was rebuilt with `index_library.py --session S37 --rebuild` (514 documents, 65.680 chunks). The user chose to keep the Lessons_In_Industrial_Instrumentation.pdf registry entry (the PDF is gone, but text 22256a8f4e25 remains usable).
- 5 Codex streams (GPT-6 Sol xhigh through the bridge, started 15 s apart due to the 5-browser-session limit). C, D, and E were interrupted at the final response step after 600 s without a response, but had written complete handoff files.
- 9 samples in 30_templates/G04_analog/ (analog_v1 profile):
  - A: scale_4_20ma (FX5 board 0..3200 → 0..10 bar, retain last value when out of range), scale_int_permille (DINT 0..1000, prevent division by zero).
  - B: low_pass_filter (IIR, Ts 300 ms), moving_average_4 (4 REAL shift registers, Ready via CTU).
  - C: threshold_alarm_hysteresis (2 s delay, deadband, Ack, flashing lamp), high_high_trip (latched Trip, Reset only after falling below the threshold minus the hysteresis).
  - D: level_onoff_control (level-based pump, Auto/Manual, DryRun/Overload), temperature_onoff (SP ± Band/2, clamp SP, latched overtemperature).
  - E: pi_controller (discrete PI, clamp I, Manual tracking, Ts 200 ms; compare FNC88 and PID_Compact).
- Claude reran the checks: validate 9/9; evaluate_templates G04 passed 163 checks, all of G01–G04 passed 817 checks / 33 samples; evaluate_ladder 151; XSD 9/9 (tracking/template_xml_validation_g04.json); all 9 exports were byte-identical after regeneration; all 55/55 mutations were caught (A 10, B 10, C 13, D 15, E 7). No encoding errors.
- Claude cross-checked the sources: 0c230f03bb59 p.98, 42ccf0ec3a21 pp.100 and 478, 6ea6d6739f2f p.787, 8a53125452ab p.245, 2858fe1bb0a9 p.268 matched. Corrected the citation in low_pass_filter and moving_average_4 from 22256a8f4e25 p.439 (electrical LR filter circuit) to pp.1296–1298 (18.4 Damping adjustments).
- Claude wrote the G04 group README. Added 9 g04_* rows to templates_done.csv. Review: tracking/s37_review_sample.json. Deleted tracking/_parallel.
- Items requiring reviewer attention:
  - The raw value/module range is assumed; a real module diagnostic bit is needed.
  - The effective Ts differs between the filter and PI.
  - PI: an out-of-range ManualOut causes a bump when switching to Auto.
  - scale_4_20ma retains the last value when the sensor fails.
  - The software Trip is lost on cold start; hardware protection is required.
- Limitations: software_checked, not yet tested in an IDE or on a real PLC. The 9 samples exceeded the 5–8 sample target per stream.
- Next: Phase 6.5 Modbus communications (requires extending Ladder-IR or using ST-only samples), or Phase 8.1 get_template (33 samples are available), or extract the new Omron CP1E document.



## S38 – 2026-12-09 – Phase 6.5 Modbus communication samples (5 Codex streams)

- At session start: status.py showed only the known warning (the Lessons_In_Industrial_Instrumentation.pdf registry entry, which the user chose to keep in S37). The Codex bridge was running on port 17841.
- Design: Ladder-IR has no communication instructions. Samples model an application layer around an abstract Modbus driver: inputs DrvDone/DrvError/DrvBusy/error code/data, outputs DrvReq/index/write data. Each sample also has a manually written `vendor_comm.md`, mapping to FX3U/FX5 ADPRW, FX5 MODBUS/TCP FB, S7-1200 MB_MASTER/MB_CLIENT/MB_SERVER/MB_SLAVE, and S7-200 SMART, with doc_id + page. The repository has no CODESYS Modbus manual.
- 5 Codex streams (GPT-6 Sol xhigh, started 15 s apart). D was interrupted at the final response (600 s) but had completed the handoff.
- 8 samples in 30_templates/G05_comm/ (profile analog_v1):
  - A: rtu_master_poll_cycle, rtu_timeout_retry.
  - B: tcp_client_cyclic, comm_heartbeat.
  - C: slave_command_handshake, slave_setpoint_status.
  - D: meter_dint_word_order.
  - E: comm_error_diagnostics.
- Claude reran the checks:
  - validate 8/8; evaluate_templates G05 passed 168 checks, all 41 samples passed 985; evaluate_ladder 151.
  - XSD 8/8 (tracking/template_xml_validation_g05.json); all 8 exports were byte-identical after regeneration.
  - All 35/35 mutations were caught (A 8, B 8, C 8, D 6, E 5). No encoding errors.
- Claude cross-checked the sources and found them consistent:
  - 2858fe1bb0a9 tr.1053–1058 and 1070–1077: DONE/ERROR for one scan; RETRIES→80C8; tr.1076 80C8.
  - 31932c6bc71b tr.1113–1115: d2 3 bit.
  - 2276624772d5 tr.726–727: Ver.2.40, sharing the same port is prohibited.
  - f80d0d7132fd tr.47–48; 59d55abddfe3 tr.865–866; e01b21f7169d tr.528; 475b34cc120d tr.71–76.
- Merge fixes: the templates_done rows for C and D had program.st in the codesys column, so it was changed to program.plcopen.xml. Claude wrote the G05 group README; added 8 g05_* rows to templates_done.csv. Review: tracking/s38_review_sample.json. Deleted tracking/_parallel.
- Items requiring reviewer attention:
  - The driver contract is inconsistent: rtu_* holds Req high, while the other samples pulse it. A real adapter must generate Done/Error for one scan.
  - FX3U-485ADP-MB and the method for holding ADPRW flags need review.
  - The application watchdog must account for RESP_TO/RETRIES.
  - meter assumes a signed DINT.
  - CmdCode/CmdSeq must be written atomically.
  - Saturation at 32767 has not been stress-tested.
- Limitations: software_checked, not yet tested with a real driver, IDE, PLC, or network.
- Next: Phase 6.6 VFDs (should reuse the G05 abstract driver), or Phase 8.1 get_template (41 samples are available), or extract the Omron CP1E document.


## S39 – 2026-12-09 – Phase 6.6 VFD samples (5 Codex streams)

- Design: reuse the G05 approach. Samples form an application layer around an abstract VFD adapter: level-based outputs DrvRun/DrvRev/FreqRef (INT 0.01 Hz)/FaultReset, and inputs DrvRunning/DrvFault/FreqOut/CommOK (+StatusWord, current) updated at the start of each scan. The manually written `vendor_drive.md` maps to Mitsubishi FR (IVCK/IVDR/IVRD/IVWR/IVBWR/IVMC, codes H6F/H70/H74/H7A/HFA/HED), Siemens G120 (USS_Drive_Control S7-1200, USS_CTRL S7-200 SMART), Veichi (VC MODRW), and Inovance MD800 (Easy320 GE20-485/CAN).
- 5 Codex streams (GPT-6 Sol xhigh). A was interrupted at the final response ("ChatGPT is waiting for plugin permission") but completed the handoff; C reconnected and compacted context once before completing.
- 8 samples in 30_templates/G06_drive/:
  - A: vfd_run_fwd_rev, vfd_status_monitor.
  - B: vfd_control_word_builder, vfd_status_word_decode.
  - C: vfd_fault_auto_reset, vfd_comm_loss_fallback.
  - D: vfd_preset_speed_select.
  - E: vfd_setpoint_ramp.
- Claude reran the checks: validate 8/8; evaluate_templates G06 177 checks, all 49 samples 1162; evaluate_ladder 151; XSD 8/8 (tracking/template_xml_validation_g06.json); all 8 exports were byte-identical after regeneration; mutations 42/42 (A 10, B 10, C 9, D 5, E 8). No "?" or BOM issues.
- Claude cross-checked all 6 sources: 42ccf0ec3a21 p.689 IVDR; 59d55abddfe3 p.349 H6F/H7A; 2858fe1bb0a9 p.923 USS_Drive_Control; e01b21f7169d p.580 USS_CTRL; 8d9225e42bea p.200 MODRW; 40ed6fcc29a3 p.39 MD800. Stream E's note cited p.370 (actually Grounding), but this appears only in notes and not in the sample.
- No registers were fabricated: Veichi, Inovance, and G120 addresses/bits/scales are marked "VFD manual required – not available in repository"; control/status word weights are simulation examples.
- Merge: Claude wrote the G06 group README; added 8 g06_* rows to templates_done.csv (correct codesys column); review tracking/s39_review_sample.json; deleted tracking/_parallel. Also fixed 4 G04 READMEs and 2 G06 READMEs that still pointed to `tracking/_parallel/...` so they point to the sNN review files.
- Items requiring reviewer attention: AutoRestart policy (default FALSE); correct FR model manual (HFA/HED/H7A/H70); G120/Veichi/MD800 manuals; simulation limits of 300 Hz, 100 Hz/s, 10 A; reversing must wait for an actual stop.
- Progress statistics (based on planned GOAL_MAP sessions, total ≈49.5): ≈34.9 complete (≈70.5%), ≈29.5% remaining (~15 sessions). Blockers: Inovance PLC manual, DL405, Omron W480 extraction, VFD manuals.
- Limitations: software_checked, not yet tested in an IDE or on a real PLC/VFD.
- Next: Phase 6.7 Motion (PLCopen MC_*, pulse generation), or Phase 8.1 get_template (49 samples are available).


## S40 – 2026-12-09 – Phase 6.7 motion samples (5 Codex streams, 2 rounds)

- Design: abstract PLCopen-style axis. AxEnable output (level-based), Ax*Exec held until Done/Error/Aborted and then lowered for ≥1 scan, AxTargetPos/AxVelocity DINT 0.01 mm. Inputs AxPowered/AxHomed/AxStandstill/AxBusy/AxDone/AxError/AxAborted/AxActPos/LimitPos/NegOK. The manually written `vendor_motion.md` covers PLCopen/SoftMotion (adac5d8d5f77), FX3U/FX5 DSZR/ZRN/PLSV/DRVI/DRVA (42ccf0ec3a21 pp.549–563, 31932c6bc71b 13.1), S7-1200 MC_* PTO (2858fe1bb0a9 pp.531–540), Veichi VC/VC5 (8d9225e42bea pp.240–243, 55c9c3ae219d), and notes that an Inovance manual is required.
- 8 samples in 30_templates/G07_motion/:
  - A: axis_power_reset, axis_jog_manual.
  - B: axis_home_sequence, axis_move_absolute_handshake.
  - C: axis_soft_limits_guard, axis_stop_halt.
  - D: pulse_axis_scaling.
  - E: two_axis_pick_place.
- Round 1: streams reported 100% mutation detection in their own tests. Claude measured using system mutations (removing each contact from the command coil) and caught only 2/8–6/26; stream E reported 6/6, but every "caught" case was actually a harness FileNotFoundError crash. Stream B was interrupted (one mutation remained undetected and notes were missing), so B2 completed the work.
- Round 2: each stream eliminated surviving mutations with a test/invariant or documented an equivalent reason (a rung on the RESET bit enables the condition before the output rung). Final results: power_reset 3/10, jog 4/8, home 5/10, move_abs 5/10, soft_limits 16/25, stop_halt 8/23, pulse 6/9, pick_place 23/26; EVERY surviving mutation had an equivalent reason (Claude checked 2 reasons against the actual rungs). Stream B fixed a real logic bug: losing LimitPos/NegOK while homing did not cancel Active.
- New tool `tools/mutate_templates.py --group <G>` (systematic mutation testing, for subsequent packages).
- Claude reran the checks: validate 8/8; evaluate G07 246, all 57 samples 1408; evaluate_ladder 151; XSD 8/8 (tracking/template_xml_validation_g07.json); all 8 exports were byte-identical after regeneration; no BOM; fixed 1 testcase name with missing diacritics.
- All 7 source checks matched: 42ccf0ec3a21 p.556 ZRN, p.562 DRVA; 31932c6bc71b p.1057 DRVA; 2858fe1bb0a9 p.536 MC_Home/MC_Halt; adac5d8d5f77 p.31 MC_Stop; 8d9225e42bea p.243 DRVA; 55c9c3ae219d p.43 MC_Power. M8029/M8329 are mentioned only with a verification requirement, without assigning pulse terminals/pulses/mm.
- Merge: G07 group README; added 8 g07_* rows to templates_done.csv; review tracking/s40_review_sample.json; deleted tracking/_parallel.
- Items requiring reviewer attention: simulation parameters (watchdog, jog, soft limits, ZSafe); FX completion flags by CPU; Inovance motion manual; not yet tested in an IDE or with a real servo.
- Next: Phase 6.8 Systems (alarms, Auto/Manual, recipes, runtime counters). Consider running `tools/mutate_templates.py` on the older G05/G06 groups (system mutations have not been measured).


## S41 – 2026-12-09 – Phase 6.8 system samples (5 Codex streams, 2 rounds)

- At session start: status.py showed only the known warning (the Lessons_In_Industrial_Instrumentation.pdf registry entry). Codex bridge on port 17841, model gpt-6-sol xhigh.
- 9 samples in 30_templates/G08_system/:
  - A: alarm_latch_ack, alarm_first_out.
  - B: auto_manual_mode, machine_state_lite.
  - C: recipe_select_load, recipe_edit_validate.
  - D: runtime_hour_meter, start_count_maintenance.
  - E: pump_duty_standby.
- For profiles without retentive memory: runtime hours, start count, and recipes use Restore* inputs or initial values. Manually written vendor_system.md cites latch/retentive areas: FX3U D latch, S7-1200 retentive, IEC VAR RETAIN, Veichi Saving Range. Recipes use EQ + MOVE because arrays are unavailable.
- Tool: fixed mutate_templates.py (a coil with one contact caused KeyError 'children'). Added the `--all` flag: mutate set/reset coils, move, math, and remove comparisons too. Default mode remains unchanged, and G07 measurements were unchanged.
- System mutations with `--all`:
  - Round 1 Claude measured 185/287.
  - Round 2: C2 completed. A2/D2 were interrupted but had eliminated most mutations. Claude analyzed B, E, and the remainder of A.
  - Final results: first_out 30/34, latch_ack 29/33, auto_manual 41/73, machine_state 46/50, pump 23/35, recipe_edit 17/18, recipe_select 3/3, hour_meter 8/8, start_count 33/33. Every surviving mutation had an equivalent explanation based on rung count, mostly intentional duplicate interlocks.
- Claude fixes:
  - Added an Abort-while-Held test case (machine_state_lite).
  - Added a test case for simultaneously enabling both Pref signals while running (pump_duty_standby).
  - Fixed 7 testcase names corrupted with "?" by B2.
  - Removed the `_parallel` reference from the recipe README.
  - Wrote B's templates_done row manually (stream B left no notes).
- Claude reran the checks: validate 9/9; evaluate G08 339, all 66 samples 1747; evaluate_ladder 151; XSD 9/9 (tracking/template_xml_validation_g08.json); all 9 exports were byte-identical after regeneration; no BOM or "?".
- All 13 source checks matched:
  - 42ccf0ec3a21 tr.97 S900–S999, 135 D latch pin, 216 SET/RST, 259 BMOV, 334 ANS.
  - 31932c6bc71b tr.55 OUT, 152 SD62.
  - 2858fe1bb0a9 tr.81 retentive, 197 RS/SR.
  - 63b123cc9026 tr.12 ARRAY/STRUCT, 15 RETAIN.
  - 8d9225e42bea tr.29 Saving Range, 261 ANS.
- Bridge issues:
  - A/B/D/E round 1 and A2/B2/D2 were interrupted (no activity 600 s / plugin permission).
  - E2 failed during context compaction.
  - B3/E3 encountered "Selected model is at capacity".
- The files on disk remained usable.
- Merge: G08 group README; added 9 g08_* rows to templates_done.csv; review tracking/s41_review_sample.json; deleted tracking/_parallel.
- Items requiring reviewer attention:
  - Simulation parameters.
  - Adapter save/restore and EEPROM/flash write endurance (no source available).
  - PackML is conceptual only (the standard is not in the repository).
  - The startup window is fixed and does not slide.
  - recipe_edit has additional error codes 6 and 7.
- Progress statistics (total ≈49.5 sessions): ≈36.9 complete (≈74.5%), ≈25.5% remaining (~13 sessions).
- Limitations: software_checked, not yet tested in an IDE or on a real PLC.
- Next: Phase 6.9–6.10 integrated sample projects, or Phase 8.1 get_template (66 samples are available). Consider running `mutate_templates.py --all` on G05/G06/G07.


## S42 – 2026-12-09 – Phase 8.1 MCP get_template / validate_code / convert_ladder (5 Codex streams)

- At session start: status.py showed only the known warning (Lessons_In_Industrial_Instrumentation.pdf, 103 MB, missing from disk). The 00_inbox/ and 60_index/ directories were absent.
- Claude wrote the shared interface specification and `tools/plc_io.py` (load IR/template/testcases, 512 KB limit, reject unknown IDs).
- 5 Codex streams gpt-6.2-sol, effort high:
  - A: plc_templates.py (get_template).
  - B: plc_lint.py, 12 rules, 21 fixtures.
  - C: plc_validate.py (validate_code).
  - D: plc_convert.py (convert_ladder).
  - E: evaluate_mcp_tools.py.
- Bridge issue: xhigh was unsupported. Killing a run midway left a placeholder tab, triggering the 5-session limit. The user closed the tab, and all 5 streams completed when restarted 30 s apart.
- Claude fixes:
  - L011 removes same-rung seal-in and groups by variable (565 → 253 info); updated fixture L011.json.
  - Harness compares disk files after CRLF normalization (repo LF, checkout CRLF).
  - Integrated 3 tools into mcp_server.py (8 tools, v0.2.0; validate_code defaults to lint_level=warning; list_sources includes templates).
  - Updated the plc-programming Skill.
- Claude reran the checks:
  - 4 self-test PASS; harness 274/274 (tracking/mcp_tools_eval.json).
  - 10 additional queries returned the correct top 1 result.
  - 8 mutations caused their named test cases to fail.
  - validate_code 66/66 ok (slowest was washing_machine at 36 s).
  - No BOM and no "?".
- Rebuilt 60_index (514 documents, 65.680 chunks). Eval assisted 100%, literal 86% (baseline 82%).
- Lint on 72 samples: 0 errors, 62 warnings (L005 40, L012 12, L003 7, L009 3), all have rung-level explanations in tracking/s42_review_sample.json.
- Items requiring reviewer attention:
  - axis_home_sequence RejectFault has only RESET.
  - L012 infers pairs from names.
  - L009 does not yet trace intermediate bits.
  - Handwritten ST has not yet been checked (Phase 7.3).
- Deleted tracking/_parallel. Registry unchanged.
- Progress statistics: ≈37.9/49.5 sessions complete (≈76.5%).
- Next: Phase 6.9–6.10 integrated sample projects, or Phase 7.1–7.3 (rules, expanded eval, ST parser for validate_code).

## S43 – 2026-12-09 – Phase 6.9 integrated sample projects (5 Codex streams)

- At session start: continued directly after S42 (not committed, as requested by the user).
- 5 Codex streams gpt-6.2-sol, effort high. Each stream handled one MIT-licensed project in 00_raw/21_PROJECTS → `30_templates/G09_projects/<id>/` (IR, 4 export files, testcases, README with "Differences from the original", vendor_project.md):
  - A: conveyor_jam_auto_manual (316d537c3afb). core_scan_v1, 21 rung, 15 ca.
  - B: tank_level_pump_valve (f68fdb80e0e9). core_scan_v1, 32 rung, 16 ca.
  - C: motor_dol_fault_hmi (aa1f01fc1069). analog_v1, 29 rung.
  - D: pneumatic_pick_place_station (6c11a7ce365e). analog_v1, 116 rung, 81 ca.
  - E: pump_station_pid_vfd (9d6386c3bf57). analog_v1, 44 rung, 19 ca.
- Streams C and D did not complete mutation measurements. Claude measured all 5 samples using mutate_templates.py --all:
  - 14/14, 38/40, 28/34, 29/30, 154/172.
  - motor_dol initially scored 26/34: 2 genuine test gaps were found (r15 removing FaultTemp prevented AlarmLamp from turning on; r07 removing EStopOK). Claude added 18 test cases.
  - All remaining surviving mutations were equivalent (reasons documented in the sample README and tracking/s43_review_sample.json).
- Claude reran the checks:
  - evaluate G09 273/273, XSD 5/5, lint 0 error/0 warning.
   - Regenerated exports have identical content; no BOM and no "?".
   - Cross-checks against 4 source pages matched.
- Claude updated tools:
  - plc_templates (71 samples, added synonyms for conveyor/pressure/pneumatics/pick-and-place/projects) and evaluate_mcp_tools (71/77). Harness 289/289.
  - Updated the get_template description in mcp_server.
- Merged 5 templates_done.csv rows. Deleted tracking/_parallel. Registry unchanged.
- Items requiring reviewer attention: pump station omits P2 DOL/flow/valve; motor uses DOL (source mixes star-delta); level tank replaces dry-run monitoring with SupplyLowOK.
- Progress statistics: ≈38.9/49.5 sessions complete (≈78.6%).
- Next: Phase 6.10 (projects from 20_TEXTBOOKS) or Phase 7.1–7.3.

## S44 – 2026-12-09 – Phase 6.10 sample projects from textbooks (5 Codex streams)

- Sources in 20_TEXTBOOKS contain concepts only (PLC Handbook 6a68d631c972, Lessons In Industrial Instrumentation 22256a8f4e25), with no Ladder programs. Streams designed the examples themselves; additions beyond the textbooks are documented in each sample README.
- 5 Codex streams gpt-6.2-sol, effort high, worked in `30_templates/G10_textbook_projects/<id>/`:
  - A: motor_starter_permissive_reversing. core_scan_v1, 33 rung, 35 ca.
  - B: ultrasonic_hopper_level_station. analog_v1, 38 rung, 26 ca.
  - C: trash_rack_screen_cleaner. core_scan_v1, 37 rung, 21 ca.
  - D: cascade_temp_flow_control. analog_v1, 56 rung, 25 ca.
  - E: ratio_blending_control. analog_v1, 33 rung, 20 ca.
- Issue: streams C and E exited immediately on their first attempt (C: "not executed"; E: plan only). They completed after rerunning with the first prompt line "EXECUTE NOW using tools, and do not stop before completing the checks". Stream C showed "Reconnecting 1/2" once but recovered automatically.
- The S43 prompt was deleted with `tracking/_parallel`; reconstructed COMMON.md from the transcript. Next time, keep the original prompt outside `_parallel` or delete it only after finalizing.
- Claude measured the results:
  - Mutations caught 63/70, 30/31, 35/40, 27/28, 25/26 (matching the stream reports). All surviving mutations involved cross-interlocks or duplicated permissives, which were blocked by an earlier rung in the same scan.
  - evaluate G10 244/244, XSD 5/5.
  - Lint: 0 errors; added 1 warning L003 (Initialized, intentional cold start), 63 total.
  - Regenerated exports have identical content; no BOM and no "?".
  - Source cross-checks matched: Lessons pp.747, 851, 2540; FX5 p.1382; analog 0c230f03bb59 p.98.
- Claude updated tools:
  - plc_templates and evaluate_mcp_tools (76 samples, 82 including conformance), added synonyms for ratio/cascade/trash rack/ultrasonic/reversing; harness 304/304.
  - mcp_server: get_template description now covers 76 samples.
- Merged 5 templates_done.csv rows. Deleted tracking/_parallel. Registry unchanged.
- Items requiring reviewer attention: thresholds/timings/error codes are additional design choices; trash_rack's 30-minute timer cycle is shortened for simulation; ratio_blending uses delayed on/off control.
- Progress statistics: ≈39.9/49.5 sessions complete (≈80.6%). Phase 6 fully complete: 76 main samples (G01–G10) and 6 conformance samples.
- Next: Phase 7.1–7.3 (rules, expanded eval, ST parser for validate_code) or Phase 8.2.

## S45 – 2026-12-09 – Phase 7.1–7.3 (5 Codex streams)

- Streams (gpt-6.2-sol, effort high; prompts in tracking/_prompts_s45/): A `40_rules/` (60 rules, validate_rules.py); B 40 retrieval eval questions; C 30 coding tasks with tests + `tools/evaluate_code_eval.py`; D `st_parser.py` + `st_interp.py`; E lint L013–L024 + `plc_property.py`. All 5 streams completed without reruns.
- Claude reran the checks: validate_rules 0 errors; st_parser 49/49, st_interp self-test, `--check-templates` 82/82 samples, 941 cases; lint 45/45, 0 errors, 97 warnings (34 new: L018=32, L023=2, all unused interfaces/REAL→INT, see s45_review_sample.json); plc_property 12/12, 82 samples with 0 errors; evaluate_templates 2264 passed; code eval reference 30/30, 88/103 mutations caught (85,4%); MCP harness 304/304.
- Merged eval: `50_eval/eval_v1.json` = v0 (44) + B (40) = 84 questions (60 Vietnamese, 30 paraphrases). Increased the evaluate_eval limit to 150 questions. Baseline v1: literal 83%, assisted 99% (v0 retained in eval_baseline_v0.json). Fixed the incorrect family filter in checks B37/B39 (answers unchanged). B37 remains (search_manual Input_PER, page 277 did not reach the top 10) = a genuine retrieval issue; manual group assisted 86%.
- MCP: `validate_code` accepts `st_code` + `interface`; updated the description and Skill. Phase 7.2 has not yet reached 100–150: there are 84 questions + 30 coding tasks = 114.
- Cleanup: tracking/_parallel was deleted; coding-task reports were written to tracking/code_eval_reference.json (the temporary path was changed to tracking/code_eval_reports, which is covered by .gitignore).
- Reviewer attention required: the `repo_convention` rule has no PDF source; coding tasks are additional designs; ST does not yet support custom FBs/arrays/RETAIN; not yet checked in a real IDE or on a real PLC.
- Existing status.py warning: the registry is missing Lessons_In_Industrial_Instrumentation.pdf (unresolved).
- Progress statistics: ≈42,9/49,5 sessions (≈86,7%). Next: Phase 7.4, Phase 8.2, then the remaining Phase 5 items (Inovance, 5.10).

## S45b – 2026-12-09 – Phase 8.2 (incomplete, Codex failure)

- End-to-end measurement using 5 Codex streams acting as agents (questions only as input, prompts in tracking/_prompts_s45/e82_*.md; outputs in tracking/_eval82/). Codex failed: "model at capacity" caused T1/T2 to exit mid-run; C1/C2 stopped because of the 5-tab ChatGPT Web limit. At the user's request, reruns were stopped and the remaining processes were killed.
- Available results: 58/84 retrieval questions (T3 completed all 28, T1 18, T2 12). Average end-to-end score 0,965 (instruction 0,995; address 0,95; cross 0,908; manual 1,0 (5 questions); code 0,938 (4 questions)); doc_id cited in 55/58. Lowest-scoring questions: A05, A10, C01, K05. Note: rough automatic grading, 26 unanswered questions are excluded; **none of the 30 coding tasks had solutions, so they were not graded** (`evaluate_code_eval.py --answers` had not been run). There is no 7.0 end-to-end baseline for comparison; the 7.0 baseline measures retrieval only (literal 82%/assisted 93% → v1 83%/99%).
- Findings from agent issues: (1) PowerShell strips JSON quotation marks when calling `mcp_server.py call` → added `@file.json` and `-` (stdin); (2) `search_manual` loses the DB in the Codex sandbox → confusing sqlite error, now returns a clear `error` + `fallback`; (3) `rg` is not installed on the machine. Added sections 6a–6c to the Skill. MCP harness 304/304 after the fixes.
- Phase 8.2 is NOT complete: 26 questions and 30 coding tasks remain to be run (when Codex is stable or using another method), then graded and the Skill/CLAUDE.md revised again.

## S45c – 2026-12-09 – Phase 8.2 end-to-end measurement completed (Codex working again)

- Codex reran the work: C1, C2 (coding tasks) completed; T1b/T2b (the 26 remaining questions) completed in the next run. All 84/84 questions + 30/30 coding tasks are complete.
- Scores: average retrieval question 0,972 (instruction 0,992; address 0,96; cross 0,943; manual 1,0; code 0,964), citations 81/84; (Vietnamese, paraphrase) 0,99. Coding tasks: Ladder 30/30 (232/232 cases), ST 30/30. No stream opened 50_eval (checked logs). Coding tasks remain easy → only a weak signal.
- Agent-driven fixes: ST grader (ordinary VAR = undefined role, previously incorrectly marked 33%); `validate_code` accepts an interface list {name,type,role}; plc_validate self-test increased from 66→76 samples (previous defect). MCP harness 304/304.
- Reviewer attention required: the 4 low-scoring questions (A05, A10, C01, K05) reflect differences in citation/solution approach and are not necessarily incorrect; automatic grading only matches strings.
- Next: Phase 7.4; harder coding tasks (beyond sample variations); remaining Phase 5 items.

## S46 – 2026-12-09 – Phase 7.4 (5 Codex streams)

- Streams A issue ledger, B apply_proposal, C verification_levels, D/E audits (prompts in tracking/_prompts_s45/f74_*.md). All 5 completed without reruns. Claude reran the checks: 3 self-tests PASS (apply_proposal 20/20), `check` OK, validate_knowledge PASS; `git diff` showed no changes to 20_structured data.
- Audit D: 80 records (IEC, PLCopen, FX5, FP0R) → 27 missing_data (6 high: MC_SetOverride, VelocityProfile, CombineAxes, MC_Power, FX5 RST, FP0R INT), 13 unverified. E: 90 items → 5 errors (4 missing, 1 incorrect: veichi_vc_limit describes S1/S2). Cross-check: 31/32 citations matched the PDF page text verbatim (1 was a Vietnamese note); manually inspect MC_Power p29, FX5 RST p150, LIMIT p225.
- Ingested 32 findings into the issue ledger (61 issues). No proposals drafted, no knowledge edited, and no verification level raised.
- Reviewer attention required: approve/reject each finding (especially the 6 high items); provide real IDE/PLC evidence if target_tested is desired; B37 was handled by Claude (requires DB).
- Cleanup: tracking/_parallel was deleted, and D/E results are retained in tracking/audit_s46/.
- Next: resolve B37, draft proposals for confirmed findings (pending reviewer approval), create harder coding tasks, and complete the remaining Phase 5 items (Inovance, 5.10).
- B37 (KI-0014) was subsequently resolved: `Input_PER` appears on 49 pages of the PID manual, while page 277 mentions it only once, so a single-identifier query cannot rank 277 in the top 10 (changing the FTS5 tokenizer did not help; web research: tokenchars only preserves `_` within a token). The check itself was worded incorrectly relative to the question; changing the query to "ErrorBits 0002 Input_PER" ranked page 277 second, literal 83%→84%. No tool/knowledge changes. The issue remained OPEN because set-status does not allow OPEN→VERIFIED; a person must close it.
- S46 (continued): KI-0014 closed as WONTFIX (check B37 was incorrectly worded, not a tool/knowledge defect). Split Lessons into `00_raw/20_TEXTBOOKS/_split_lessons/` part1of2 (1655 pages, 47,9 MB) + part2of2 (1656 pages, 53,9 MB), `tools/split_pdf.py split|join|verify` (Claude reran verification: 3311 pages, 66/66 text pages, 4/4 renders matched); original file retained and still covered by .gitignore; citations continue to use doc_id 22256a8f4e25 + original file page numbers; status.py skips the `_split_*` directory. 32 change proposals `tracking/proposals/KI-0030…KI-0061.json` (Codex P1–P3): Claude reran validate+plan, 32/32 PASS, 20_structured unchanged. NOT applied: awaiting approvals.csv entries. Web research only partially confirmed the details (MC_SetOverride ranges differ by manufacturer; RST/MC_Power could not be found), with content based on source PDF pages.
- S46 (approval + application): the user approved all 32 proposals (approvals.csv, approver tuanhoang224q). `apply_proposal.py apply` 32/32 PASS (9 groups: dl405, iec1996, fx5, cp1e, fp0r, plcopen part1/part4, s7_1200, veichi_vc); validate_knowledge passed for all 9 groups; no corrupted "?". build_aliases (1233/1373), eval_v1 literal 84,5%/assisted 100%, MCP harness 304/304 → 32 issues VERIFIED (verification level remains source_checked; not tested on a real PLC). Revert is available through `apply_proposal.py revert <change_id>` (tracking/knowledge_changes.csv). Issue ledger: 61 issues, 36 VERIFIED, 1 WONTFIX, 24 OPEN (mainly retrieval literal/paraphrase and agent notes).

## S47 – 2026-12-10 – Agent instruction ablation + CLAUDE.md reduction

- Fixed 16 SOURCE_PAGE_MISSING (README/vendor md G04–G10), CI quick was 23/23 at the time. Phase 5.6 Inovance skipped at the user's direction. Added the `library-autopilot` skill.
- Ablation across 18 Codex runs (the first 5 bridge attempts failed and were rerun): 17 valid, 025ed6e9 had missing data. Fixed `grade_ablation.py` (only considers commands in exec blocks; self-test PASS). Two separate Claude subagents blindly scored the results: median T1 A97/B95/C94, T2 A90/B89/C93, 0 critical errors → insufficient evidence to retain the full version. Details: tracking/optimization/ablation_scorecard.md.
- Reduced CLAUDE.md from 36,9 KB → 3,0 KB (moved content, not deleted). Not committed. Next: rerun 025ed6e9 if the bridge is stable, create harder tasks, convert 14 enforceable blocks into lint rules, and run `python tools/ingest.py --session S47` to clear the Lessons warning.

