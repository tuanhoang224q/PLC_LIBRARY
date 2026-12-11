# VEICHI VC — S30 Error Codes

Sole source: doc_id 8d9225e42bea, physical PDF pages.

- Appendix E pp.375–376: 37 meaningful decimal codes, including code 0 (no error). Reserved 1–9, 46–59, and 71 are omitted.
- Appendix D p.374: 19 meaningful hexadecimal codes. 0x21 and 0x25 (Reserved) are omitted.
- Appendix B pp.361, 363, 365: 9 received-error bit records (bits 3/4/5 of SD105/125/145). The code preserves the Bit 3/4/5 labels in the table and the text radix. Registers are distinguished by id and name. Bits 0–2 indicate completion status, and bits 6–15 are Reserved.
- 65 JSON records in total. Severity is classified by the table's stated impact, and set to vendor_defined when undetermined. Blank Description cells and reset behavior are not inferred.

## Related Registers and Flags

pp.39–41, 341–342, 357–358: SD3/SD03 retain the most severe system error code, and SM3 indicates a system error. SD20–SD24 form a FIFO of the five most recent execution error codes (a code is pushed only when the new code differs from SD20); SD20 retains the code after SM20 is reset. Appendix B p.357 shows only SD20–SD23, while p.40 confirms SD24. SM21 indicates element-index overflow, and SM22 indicates an invalid parameter. SD25/26 store the number of the faulty I/O module/chip, with an initial value of 255. These are diagnostic flags/indices, not independent error-code tables. SM190–193 are bus/RTC flags (pp.347–348); SM140–171 are station 0–31 error flags (p.347).

pp.346, 361, 363, 365: SD113/133/153 are the Modbus PORT0/1/2 error codes listed in Appendix B; SM126/136 indicate PORT1/2 errors. SD134/154 are also described as Error code for Modbus master station, with a value of 0 when no error is present. Appendix D refers to a detailed error code element but does not clearly assign an address. SD134/154 are therefore not identified as detailed-code registers. p.200 also uses SD113 (SD123) for inter-character timeout and requires PDF review.

## Discrepancies Requiring PDF Review

- p.39 refers to Appendix F for System error codes, while the actual list is in Appendix E pp.375–376.
- The MODRW table on pp.202–203 uses decimal codes: 17 Reserved versus Appendix D's 0x11 frame error; 26 CRC/LRC versus 0x20 (32 decimal); 28–30 versus 0x22–0x24; and 32/33/34 for non-modifiable/password versus 0x26/0x27. Do not treat the two tables as the same code space or normalize their numbering. MODRW is outside the scope of Appendices A/B/D/E, so no separate records have been created.
- p.375 lists code 24 as EEPROM read/read. On p.376, codes 65–69 and 72–78 have blank Description cells in the extracted text. Check the merged cells in the PDF.
- p.358 gives different limits for SD34, stating both less than 100 and less than 1000. Do not infer the clamp range.

Hardware testing and PDF image review have not been performed. Formatting may erase all data and the program (p.41).
