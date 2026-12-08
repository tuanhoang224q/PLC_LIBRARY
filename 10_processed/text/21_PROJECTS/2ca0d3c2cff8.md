---
doc_id: 2ca0d3c2cff8
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/en-US/Library Types/LGF_MergeBitsToDWord.pdf
pages: 2
---

<!-- page: 1 -->
**LGF_MergeBitsToDWord**

**Short description**

This block converts 32 Boolean variables into a DWord variable.

**Block**

||FC LGF_MergeBitsToDWord||
|---|---|---|
|<br>|bit31<br> <br>Ret_Val<br>bit30<br> <br> <br>bit29<br> <br> <br>bit28<br> <br> <br>bit27<br> <br> <br>bit26<br> <br> <br>bit25<br> <br> <br>bit24<br> <br> <br>bit23<br> <br> <br>bit22<br> <br> <br>bit21<br> <br> <br>bit20<br> <br> <br>bit19<br> <br> <br>bit18<br> <br> <br>bit17<br> <br> <br>bit16<br> <br> <br>bit15<br> <br> <br>bit14<br> <br> <br>bit13<br> <br> <br>bit12<br> <br> <br>bit11<br> <br> <br>bit10<br> <br> <br>bit9<br> <br> <br>bit8<br> <br> <br>bit7<br> <br> <br>bit6<br> <br> <br>bit5<br> <br> <br>bit4<br> <br> <br>bit3<br> <br> <br>bit2<br> <br> <br>bit1<br> <br> <br>bit0<br> <br> <br> <br> <br>||
|||<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>|

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 2 -->
**Input parameters**

|Parameters|Data type|Description|
|---|---|---|
|bit31<br>… <br>bit0|BOOL|Bit variables, whose bits are combined to form a bit sequence|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|Ret_Val|DWORD|Composite bit sequence stored in a variable|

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
