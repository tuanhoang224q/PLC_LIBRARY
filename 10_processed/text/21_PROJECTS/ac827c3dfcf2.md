---
doc_id: ac827c3dfcf2
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/en-US/Library Types/LGF_StringToDTL_ISO.pdf
pages: 2
---

<!-- page: 1 -->
**LGF_StringToDTL_ISO**

**Short description**

This function block converts a character string in international format with date
components into the data type DTL.

**Block**

||FC LGF_StringToDTL_ISO|
|---|---|
|<br>|date<br> <br>Ret_Val<br> <br> <br>error<br> <br> <br>status<br> <br> <br>|
|<br> <br>||
|<br> <br>||
|<br> <br>||

**Input parameters**

|Parameters|Data type|Description|
|---|---|---|
|date|STRING|Date as a character string according to the format.<br>Example: ‘2019-01-22 14:06:51.524621000’|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|Ret_Val|DTL|Displays the read in date|
|error|BOOL|FALSE: No error<br>TRUE: An error occurred during the execution of the FB.|
|status|WORD|16#0000-16#7FFF: Status of the FB,<br>16#8000-16#FFFF: Error identification (see following Table).|

**Status and error displays**

|Status|Meaning|Remedy / notes|
|---|---|---|
|16#0000|No error|-|
|16 #7000|Initial value|-|
|16#8201|Format: Year|Year specification does not correspond to the format or<br>specification (outside the value range of DTL)|
|16#8202|Format: Month|Month specification does not correspond to the format or<br>specification (outside the value range of DTL)|
|16#8203|Format: Tag|Day specification does not correspond to the format or<br>specification (outside the value range of DTL)|
|16#8204|Format: Hour|Hour specification does not correspond to the format or<br>specification (outside the value range of DTL)|
|16#8205|Format: Minute|Minute specification does not correspond to the format or<br>specification (outside the value range of DTL)|
|16#8206|Format: Second|Second specification does not correspond to the format or<br>specification (outside the value range of DTL)|
|16#8207|Format: Nanosecond|Nanosecond indication does not correspond to the format or<br>(indication outside the value range of DTL)|

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 2 -->
**Principle of operation**

The block reads a date as a character string and converts it to the data type DTL.
The individual date components in the character string are separated according to
the international format. The separator between the components in the character
string is irrelevant.

**International format (ISO 8601)**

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
