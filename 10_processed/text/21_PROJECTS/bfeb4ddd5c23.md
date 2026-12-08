---
doc_id: bfeb4ddd5c23
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/en-US/Library Types/LGF_FIFO.pdf
pages: 3
---

<!-- page: 1 -->
**LGF_FIFO**

**Short description**

This block stores incoming data and outputs the oldest unprocessed data.

**Block**

**Input parameters**

|Parameters|Data type|Description|
|---|---|---|
|enqueue|BOOL|Row data into the buffer|
|dequeue|BOOL|Remove data from the buffer|
|reset|BOOL|Initialize buffer (reset index and counter)|
|clear|BOOL|Empty the buffer and initialize with the initial value “initialItem”<br>(Reset index and counter).|
|initialItem|VARIANT|Value for initializing the buffer (usually: 0)|

||FB LGF_FIFO||
|---|---|---|
|<br>|enqueue<br> <br>error<br>dequeue<br> <br>status<br>reset<br> <br>subFunctionStatus<br>clear<br> <br>elementCount<br>initialItem<br> <br>isEmpty<br> <br> <br> <br>item (InOut)<br> <br> <br>buffer (InOut)<br> <br> <br> <br> <br>||
|<br>||<br> <br> <br>|

**Input/output parameters (InOut)**

|Parameters|Data type|Description|
|---|---|---|
|item|VARIANT|Value that will be returned from the buffer or written into the ring buffer.|
|buffer|VARIANT|Buffer (Array of…)|

**Output parameters**

|Parameters|Data type|Description|
|---|---|---|
|error|BOOL|FALSE: No error<br>TRUE: An error occurred during the execution of the FB.|
|status|WORD|16#0000-16#7FFF: Status of the FB,<br>16#8000-16#FFFF: Error identification (see following Table).|
|subFunctionStatus|WORD|Status or return value of the called FCs and system blocks.|
|elementCount|DINT|Number of elements in the buffer|
|isEmpty|BOOL|TRUE: Buffer is empty|

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 2 -->
**Status and error displays**

|status|Meaning|Remedy / notes|
|---|---|---|
|16#0000|No error|-|
|16 #7000|Initial value|-|
|16#8001|The buffer is empty.|-|
|16#8002|The buffer is full.|-|
|16#8200|There is no array on the “buffer” input.|-|
|16#8201|The data type of the InOut parameter “item”<br>does not equal the data type of the array<br>elements of the input “buffer”.|-|
|16#8202|The data type of the “initialItem” input does not<br>correspond to the data type of the InOut<br>parameter “item”.|-|
|16#8601|The variable “nextEmptyItemIndex” does not<br>lie within the array boundaries.|-|
|16#8602|The variable “firstItemIndex” is not within the<br>array boundaries.|-|
|16#8610|Error in “MOVE_BLK_VARIANT” command.<br>(clearing buffer)|Check the error code in<br>“subFunctionStatus”|
|16#8611|Error in “MOVE_BLK_VARIANT” command.<br>(return first entry of buffer)|Check the error code in<br>“subFunctionStatus”|
|16#8612|Error in “MOVE_BLK_VARIANT” command.<br>(replace item by initial value)|Check the error code in<br>“subFunctionStatus”|
|16#8613|Error in “MOVE_BLK_VARIANT” command.<br>(write entry to buffer)|Check the error code in<br>“subFunctionStatus”|

**Note** In computer science, the queue is also based on the FIFO principle.

**Principle of operation**

With the “enqueue” input, a new item is stored to the InOut parameter “item” in the
next free position in the buffer. The output “elementCount” is incremented by the
value “1”.

With the “dequeue” input, the next element to be processed is output to the InOut
parameter “item”, and this field in the buffer is replaced by the value in the
parameter “initialItem”. The output “elementCount” is decremented by the value “1”.

With the “reset” input, the buffer is initialized and the index and counter are reset.
The “elementCount” output is set to “0” and the “isEmpty” output is set to TRUE.

With the “clear” input, the buffer is emptied and initialized with the initial value
“initialItem”. Index and counter are reset. The “elementCount” output is set to “0”
and the “isEmpty” output is set to TRUE.

Block from Library LGF
[https://support.industry.siemens.com/cs/ww/en/view/109479728](https://support.industry.siemens.com/cs/ww/en/view/109479728)

<!-- page: 3 -->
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
