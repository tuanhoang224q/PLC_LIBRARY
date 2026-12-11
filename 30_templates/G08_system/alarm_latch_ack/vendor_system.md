# Vendor specifics — Latched Alarm, Ack, Reset and Silence

In FX3U, ANS/ANR is only an integrated annunciator option. Common Ack, conditional Reset, Silence and flashing using two TON still require logic in the correct program scan order.

## Mitsubishi FX3U
The annunciator has relays S900–S999; some states can be retained depending on the configuration (doc_id 42ccf0ec3a21, PDF page 97). The ANS instruction applies a timer-based delay filter before setting the annunciator (doc_id 42ccf0ec3a21, pages 334–335). ANR clears the lowest-numbered active annunciator; ANRP is pulse-operated (doc_id 42ccf0ec3a21, page 336). M8048 indicates an active annunciator, M8049 enables monitoring and D8049 reports the lowest active relay number, updated at the end of the scan (doc_id 42ccf0ec3a21, pages 99 and 830). D8049 cannot replace the code of the source that occurs first chronologically. This template uses M/Y latch logic with TON and a separate reset to comply with the cold_nonretentive contract.

## Mitsubishi FX5
SET F and the event queue SD62 (earliest source), SD63, SD64–SD79 are available (doc_id 31932c6bc71b, pages 151–152). ANS and ANR/ANRP are available for F annunciators (doc_id 31932c6bc71b, pages 155 and 157). When migrating to FX5, map the addresses and verify the project's scan order, reset and retention behavior.

## Siemens S7-1200
RS/SR blocks provide latching with selectable set/reset priority (doc_id 2858fe1bb0a9, page 197), R_TRIG uses a memory bit for edge detection (doc_id 2858fe1bb0a9, pages 199–200), and IEC TON is available (doc_id 2858fe1bb0a9, page 201). Gen_UsrMsg supports diagnostic messages with Mode/TextID/TextListID (doc_id 2858fe1bb0a9, pages 386–388). For Program_Alarm, no source is available in the repository yet. ACK and HMI display must be integrated to suit the project.

## CODESYS / IEC 61131-3
R_TRIG instances can replace the previous-scan memory bits; each instance generates one pulse when the signal changes from FALSE to TRUE (doc_id 63b123cc9026, pages 38–39). Preserve the rung processing order and map I/O according to the target device.

## Veichi VC
ANS and S900–S999 are available; SM400/SM401 and SD401 indicate annunciator status and the lowest-numbered relay (doc_id 8d9225e42bea, page 261). ANR resets the lowest-numbered annunciator (doc_id 8d9225e42bea, page 262). Verify retention and reset modes on the target PLC.
