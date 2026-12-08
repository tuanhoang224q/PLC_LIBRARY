---
doc_id: cf92f5db2caf
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/en-US/Library Types/LGF_Histogram_UDInt.pdf
pages: 3
---

<!-- page: 1 -->
**LGF_Histogram_UDInt**

**Short description**

The histogram shows the frequency distribution of a sample by class. A class
describes a value interval in which the individual frequencies are added together.
After specifying the number of classes, the class width and the respective class
center are calculated. The number of classes is limited to 15.

The distribution is represented as a rectangle around the class mean with the class
width and the cumulated frequency as height.

# **Range**

9
8
7
6
5
4
3
2
1
0

154,00 158,93 163,86 168,79 173,72 178,65 183,58

**Middle of Classes**

8

**WinCC-Control**

To visualize the histogram, Siemens Industry Online Support offers you a .Net
Control that you can use in conjunction with WinCC Runtime Professional. You can
[find the download under the entry ID: 81662739.](https://support.industry.siemens.com/cs/ww/en/view/81662739)

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 2 -->
**Block**

ARRAY[*] of

Array[0..1, 0..14]
of LREAL

Array[0..3]

**Input parameters**

|Parameters|Data type|Description|
|---|---|---|
|execute|BOOL|Activation of the calculation with each positive edge.|
|numberOfClasses|UINT|Number of desired classes.|

||FB LGF_Histogram_UDInt|
|---|---|
|<br>|execute<br> <br>error<br>numberOfClasses<br> <br>status<br>values (InOut)<br> <br>subFunctionStatus<br> <br> <br>histValues<br> <br> <br>axis<br> <br> <br>classWidth<br> <br> <br>|

**Input/output parameters (InOut)**

|Parameters|Data type|Description|
|---|---|---|
|values|ARRAY[*] of UDINT|Array that should be used for calculation.|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|error|BOOL|FALSE: No error<br>TRUE: An error occurred during the execution of the FB.|
|status|WORD|16#0000-16#7FFF: Status of the FB,<br>16#8000-16#FFFF: Error identification (see following Table).|
|subFunctionStatus|WORD|Status or return value of the called FCs and system blocks.|
|histValues|ARRAY<br>[0..1, 0..14]<br>of LREAL|Outputs the calculated values in a two-dimensional array.<br>• <br>HistValues[0,0..14] displays the relative frequency of the<br>individual classes.<br>• <br>HistValues[1,0..14] displays the class centers.<br>• <br>If fewer than 15 classes are desired, the array elements that are<br>not required are output with 0.|
|axis|Array[0..3]<br>of LREAL|Specifies the axis values:<br>• <br>Lower X axis value<br>• <br>Upper X axis value<br>• <br>Lower Y axis value<br>• <br>Upper Y axis value|
|classWidth|LREAL|Returns the calculated class width.|

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 3 -->
**Status and error displays**

|status|Meaning|Remedy / notes|
|---|---|---|
|16#0000|No error|-|
|16 #7000|Block is not being edited|-|
|16#7001|First FB call.|-|
|16#8600|Error in command<br>“LGF_ShellSort_UDInt”.|Check the error code in “subFunctionStatus”.<br>Information on this block can be found in the<br>documentation of this block.|
|16#9101|Incorrect number of classes|Give the parameter “NumberOfClasses” a valid<br>value (1 to 15).|

**Principle of operation**

The block sorts the passed data and calculates the general class width using the
passed class count and data range. The block then counts the values that lie within
a class. In order to draw a histogram, the block also calculates the necessary
X and Y coordinates.

The elements of the passed array “values” are sorted in ascending order by the
block. The block “LGF_ShellSort_UDInt” is used for sorting.

The number of classes can be specified using the following rule of thumb:

𝑁𝑢𝑚𝑏𝑒𝑟 𝑜𝑓 𝐶𝑙𝑎𝑠𝑠𝑒𝑠= √𝑛𝑢𝑚𝑏𝑒𝑟 𝑜𝑓 𝑒𝑙𝑒𝑚𝑒𝑛𝑡𝑠

e.g. 100 values -> 𝑁𝑢𝑚𝑏𝑒𝑟 𝑜𝑓 𝐶𝑙𝑎𝑠𝑠𝑒𝑠= √100 = 10

**Formulas**

The block uses the following formula to calculate the class width:

𝑚𝑎𝑥 −𝑚𝑖𝑛
𝑐𝑙𝑎𝑠𝑠𝑊𝑖𝑑𝑡ℎℎ=
𝑁𝑢𝑚𝑏𝑒𝑟 𝑜𝑓 𝑐𝑙𝑎𝑠𝑠𝑒𝑠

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
