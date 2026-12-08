---
doc_id: 9adcd20fcdbc
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/en-US/Library Types/LGF_SplitWordToBits.pdf
pages: 2
---

<!-- page: 1 -->
**LGF_SplitWordToBits**

**Short description**

This block converts a WORD variable into 16 BOOL variables.

**Block**

||FC LGF_SplitWordToBits|
|---|---|
|<br>|word<br> <br>bit15<br> <br> <br>bit14<br> <br> <br>bit13<br> <br> <br>bit12<br> <br> <br>bit11<br> <br> <br>bit10<br> <br> <br>bit9<br> <br> <br>bit8<br> <br> <br>bit7<br> <br> <br>bit6<br> <br> <br>bit5<br> <br> <br>bit4<br> <br> <br>bit3<br> <br> <br>bit2<br> <br> <br>bit1<br> <br> <br>bit0<br> <br> <br>|
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>||

**Input parameters**

|Parameters|Data type|Description|
|---|---|---|
|word|WORD|Bit sequence to be parsed|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|bit15<br>… <br>bit0|BOOL|Bit variables, in which the individual bits are stored|

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 2 -->
**Further information on libraries in TIA Portal:**

      - Topic page libraries

[https://support.industry.siemens.com/cs/ww/en/view/109738702](https://support.industry.siemens.com/cs/ww/en/view/109738702)

      - Guideline on Library Handling

[https://support.industry.siemens.com/cs/ww/en/view/109747503](https://support.industry.siemens.com/cs/ww/en/view/109747503)

      - Programming Guideline for S7-1200/1500 in chapter “Libraries”

[https://support.industry.siemens.com/cs/ww/en/view/81318674](https://support.industry.siemens.com/cs/ww/en/view/81318674)

      - Programming Styleguide

[https://support.industry.siemens.com/cs/ww/en/view/81318674](https://support.industry.siemens.com/cs/ww/en/view/81318674)

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)
