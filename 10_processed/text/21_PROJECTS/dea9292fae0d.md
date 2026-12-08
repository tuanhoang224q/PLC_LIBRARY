---
doc_id: dea9292fae0d
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/en-US/Library Types/LGF_MergeBytesToDWord.pdf
pages: 1
---

<!-- page: 1 -->
**LGF_MergeBytesToDWord**

**Short description**

This block converts 4 Byte variables into a DWord variable.

**Block**

||FC LGF_MergeBytesToDWord||
|---|---|---|
|<br>|byte3<br> <br>Ret_Val<br>byte2<br> <br> <br>byte1<br> <br> <br>byte0<br> <br> <br> <br> <br>||
|||<br> <br> <br>|

**Input parameters**

|Parameters|Data type|Description|
|---|---|---|
|byte3<br>… <br>byte0|BYTE|Byte variables, whose Bytes are combined to a DWord|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|Ret_Val|DWORD|Assembled Byte sequence, stored in a variable|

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
