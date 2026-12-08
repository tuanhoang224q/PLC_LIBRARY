---
doc_id: ab5ae0c7cbb1
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/en-US/Library Types/LGF_DTLToUnixTime.pdf
pages: 1
---

<!-- page: 1 -->
**LGF_DTLToUnixTime**

**Short description**

This block converts the date and time of data type DTL to a Unix time of data type
DInt. The timestamp is calculated in UTC. This means that the time zone is not
taken into account.

Only times after 01/01/1990 are permitted.

**Block**

||FC LGF_DTLToUnixTime|
|---|---|
|<br>|timeDTL<br> <br>Ret_Val<br> <br> <br>error<br> <br> <br>status<br> <br> <br>|
|<br> <br>||
|<br> <br>||
|<br> <br>||

**Input parameters**

|Parameters|Data type|Description|
|---|---|---|
|timeDTL|DTL|Date and time|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|Ret_Val|DINT|Converted Unix time|
|error|BOOL|FALSE: No error<br>TRUE: An error occurred during the execution of the FB.|
|status|WORD|16#0000-16#7FFF: Status of the FB,<br>16#8000-16#FFFF: Error identification (see following Table).|

**Status and error displays**

|Status|Meaning|Remedy|
|---|---|---|
|16#0000|No error.|-|
|16#8000|Unix time (timeUnix) is before 01/01/1990|-|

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
