---
doc_id: dabb084b5de0
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/en-US/Library Types/LGF_SmoothByPolynomFB.pdf
pages: 3
---

<!-- page: 1 -->
**LGF_SmoothByPolynomFB/LGF_SmoothByPolynomFC**

**Short description**

For smoothing, a 3rd degree polynomial is placed through five value points. The
error squares of the distances between polynomial and real value are minimized.
The smoothed values can be determined from the polynomial parameters obtained
in this way.

The block is implemented as a function and as a function block.

|Function (FC)|Function block (FB)|
|---|---|
|The function calculates the smoothed values<br>acyclically.<br>The function reads an array that is smoothed. N-4<br>smoothed measured values can be calculated from<br>N measured values. The output array contains the<br>value 0 in the index (0,1,N-1,N). However,<br>replacement values can be calculated.<br>|The function block calculates the smoothed values<br>cyclically.<br>The function block reads-in a value with each<br>positive edge on the “insert” input. As soon as five<br>values have been read in, the block calculates a<br>smoothed value and outputs it.|

**Function block (FB)**

||FB LGF_SmoothByPolynomFB|
|---|---|
|<br>|enable<br> <br>smoothedValue<br>insert<br> <br>error<br>value<br> <br>status<br> <br> <br>|

**Input parameters**

|Parameters|Data type|Description|
|---|---|---|
|enable|BOOL|Activates the block. As long as enable is “TRUE”, the block can accept<br>values on the parameter “value”.|
|insert|BOOL|Accepts the value at input “value” and outputs a “smoothedValue” if five<br>values have been read in.|
|value|LREAL|Value that is to be included in the smoothing.|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|smoothedValue|LREAL|Smoothed value.|
|error|BOOL|FALSE: No error<br>TRUE: An error occurred during the execution of the FB.|
|status|WORD|16#0000-16#7FFF: Status of the FB,<br>16#8000-16#FFFF: Error identification (see following Table).|

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 2 -->
**Status and error displays**

|status|Meaning|Remedy / notes|
|---|---|---|
|16#0000|No error|Processing was completed successfully|
|16 #7000|Block is not being edited|The block waits for activation through the parameter<br>“enable”.|
|16#7001|First FB call.|-|
|16#7002|Processing is active.|Subsequent call of the FB|
|16#7010|Too few values|The block requires five values to calculate a smoothed<br>value. Transfer additional values with a positive edge on<br>the “insert” input.|

**Function (FC)**

ARRAY[*] of

ARRAY[*] of

||FC LGF_SmoothByPolynomFC|
|---|---|
|<br>|values (InOut)<br> <br>error<br>smoothedValues(InOut)<br> <br>status<br> <br> <br>|

**Input/output parameters (InOut)**

|Parameters|Data type|Description|
|---|---|---|
|values|ARRAY[*] of LREAL|Values that are to be included in the smoothing.|
|smoothedValues|ARRAY[*] of LREAL|The smoothed values.|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|error|BOOL|FALSE: No error<br>TRUE: An error occurred during the execution of the FB.|
|status|WORD|16#0000-16#7FFF: Status of the FB,<br>16#8000-16#FFFF: Error identification (see following Table).|

**Status and error displays**

|status|Meaning|Remedy / notes|
|---|---|---|
|16#0000|No error|Processing was completed successfully|
|16#8400|Unequal array sizes|The arrays “values” and “smoothedValues” must have the same<br>size.|
|16#8401|Too few values|The block requires five values to calculate a smoothed value.<br>Increase the size of the array at the input parameter “values”.<br>Adapt the array on the output parameter “smoothedValues” to the<br>new size.|

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 3 -->
**Principle of operation**

The 3rd degree compensation polynomial is calculated as follows:

𝑦(𝑛)̅̅̅̅̅̅ = [1]

35 [∗(−3 ∗𝑦(𝑛−2) + 12 ∗𝑦(𝑛−1) + 17 ∗𝑦(𝑛) + 12 ∗𝑦(𝑛+ 1) −3]

∗𝑦(𝑛+ 2))

N-4 smoothed measured values can thus be calculated from the N measured
values. The output array contains the value 0 in the index (0.1, N-1, N).

These “missing” values are calculated with the following formalisms:

𝑦(𝑛−2)̅̅̅̅̅̅̅̅̅̅̅ = [1]

70 [∗(69 ∗𝑦(𝑛−2) + 4 ∗𝑦(𝑛−1) −6 ∗𝑦(𝑛) + 4 ∗𝑦(𝑛+ 1) −𝑦(𝑛+ 2))]

𝑦(𝑛−1)̅̅̅̅̅̅̅̅̅̅̅ = [2]

70 [∗(2 ∗𝑦(𝑛−2) + 27 ∗𝑦(𝑛−1) + 12 ∗𝑦(𝑛) −8 ∗𝑦(𝑛+ 1) + 2]

∗𝑦(𝑛+ 2))

𝑦(𝑛+ 1)̅̅̅̅̅̅̅̅̅̅̅ = [2]

70 [∗(2 ∗𝑦(𝑛−2) −8 ∗𝑦(𝑛−1) + 12 ∗𝑦(𝑛) + 27 ∗𝑦(𝑛+ 1) + 2]

∗𝑦(𝑛+ 2))

𝑦(𝑛+ 2)̅̅̅̅̅̅̅̅̅̅̅ = [1]

70 [∗(−𝑦(𝑛−2) + 4 ∗𝑦(𝑛−1) −6 ∗𝑦(𝑛) + 4 ∗𝑦(𝑛+ 1) + 69]

∗𝑦(𝑛+ 2))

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
