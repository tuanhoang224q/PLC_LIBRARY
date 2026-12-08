---
doc_id: b5afd14aeb37
source: 00_raw/02_MITSUBISHI/jy997d73101a_f4a09b3b4740.pdf
pages: 24
---

<!-- page: 1 -->
### MELSEC iQ-F FX5 Data Logging Function Sample Ladder Reference

<!-- page: 2 -->


<!-- page: 3 -->
#### **CONTENTS**

**CHAPTER 1 SAMPLE LADDER LIST** **2**

**CHAPTER 2 SAMPLE LADDER** **4**

**2.1** **Standard Deviation Calculation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4**

REVISIONS. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .20

TRADEMARKS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .20

###### **1**

<!-- page: 4 -->
#### **SAMPLE LADDER LIST**
# **1**

This program is sample ladder for a system that uses the MELSEC iQ-F Series FX5U and FX5UC CPU module's data logging

function.

**System configuration**

The configuration of the system using this sample ladder is shown below.

    - FX5U(C)

FX5U/FX5UC PC

**Prerequisites for using sample ladder**

As shown below, the sample ladder is provided with the model listed in the project name.

**Ex.**
With the following project name, the model is FX5U/FX5UC.

LD-FX5U___V100A_E

The provided project is not guaranteed to run with the user’s system. Check the device assignments and parameters, etc.,

and adjust them to the user’s system specifications before starting use.

**Related manuals**

MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks)

MELSEC iQ-F FX5 User's Manual (Application)

GX Works3 Operating Manual

GX LogViewer Version 1 Operating Manual

**Notice**

This manual explains the functions of the sample ladder. The restrictions for using and the restrictions for combining the

programmable controller, various expansion boards, extension adapters, and extension devices are not covered. Always read

the User's Manual for the target product before starting use.

###### 2 1 SAMPLE LADDER LIST

<!-- page: 5 -->
#### **MEMO**
###### **1** 1 SAMPLE LADDER LIST 3

<!-- page: 6 -->
#### **SAMPLE LADDER**
# **2**
## **2.1 Standard Deviation Calculation**

**Name**

Standard Deviation Calculation

**Outline**

Standard deviation of the target data for logging can be calculated in ladder.

**Programs used**

This program is targeted for FX5U and FX5UC.

The projects used in this program are indicated below.

|No.|Project name|Program name|Remark|
|---|---|---|---|
|1|LD-FX5U_CPU_Logging_V100A_E|01_Standard Deviation Calculation|This project is created with FX5U/FX5UC.|

**Devices used**

The devices used in this program are indicated below.

- **Input device**

|No.|Device<br>name|Data type|Kind|Device comment|Remark|
|---|---|---|---|---|---|
|1|M0|Bit|Input|Execution command|ON: The program starts.<br>OFF: The program does not start.|
|2|M1|Bit|Input|Logging trigger|ON: Trigger present<br>OFF: No trigger present<br>When this device is ON, the logging target device value is<br>input, and the standard deviation and average values are<br>calculated.|
|3|D0|Word [signed]|Input|Logging target device value|Input the data for the logging target device.<br>[Valid range (DEC)]<br>-32768 to 32767|
|4|D1|Word [unsigned]/bit<br>string [16-bit]|Input|Number of logging points|Designate the number of points to be logged (to calculate<br>standard deviation).<br>[Valid range (DEC)]<br>1 to 32768|

2 SAMPLE LADDER
###### 4 2.1 Standard Deviation Calculation

<!-- page: 7 -->
- **Output device**

###### **2**

|No.|Device<br>name|Data type|Kind|Device comment|Remark|
|---|---|---|---|---|---|
|1|M100|Bit|Output|Execution status|ON: Execution command ON<br>OFF: Execution command OFF|
|2|M101|Bit|Output|Normal completion|When this device is ON, it indicates that logging is in<br>progress.|
|3|M102|Bit|Output|Logging completed|ON: Logging completed<br>OFF: Logging incomplete<br>When this device is ON, the number of points specified with<br>number of logging points have been logged, and the<br>calculation of the standard deviation has been completed.|
|4|Y0|Bit|Output|Error completion|When this device is ON, it indicates that an error has occurred<br>in the program.|
|5|D100|Word [signed]|Output|Error code|The error code that occurred in the program is stored.<br>[Error code (DEC)]<br>10: Number of logging points is out of range.|
|6|D102 to<br>D103|Single-precision<br>real number|Output|Standard deviation|The standard deviation value obtained from the input data is<br>output as a single-precision real number.<br>A 2-word area is used.|
|7|D104 to<br>D105|Single-precision<br>real number|Output|Average value|The average value obtained from the input data is output as a<br>single-precision real number.<br>A 2-word area is used.|

- **Internal device**

|No.|Device<br>name|Data type|Kind|Device comment|Remark|
|---|---|---|---|---|---|
|1|M200|Bit|Internal|Setting data check command|The setting data check command flag is retained.|
|2|M201|Bit|Internal|Main process execution<br>command|The main process execution command flag is retained.|
|3|M202|Bit|Internal|Execution command of process<br>before starting main process|The execution command flag of the process before starting<br>main process is retained.|
|4|M203|Bit|Internal|Program completed|The program completed flag is retained.|
|5|M204|Bit|Internal|Main process execution<br>completed|The main process execution completed flag is retained.|
|6|M205|Bit|Internal|Program error|The program error flag is retained.|
|7|M206|Bit|Internal|Pulsed execution command|The pulsed execution command flag is retained.|
|8|M210|Bit|Internal|Calculation execution switch|The calculation execution flag by the logging trigger ON<br>condition is retained.<br>This flag turns ON at each logging trigger ON condition, and<br>turns OFF when the logging target data value has been<br>imported.|
|9|D50 to D51|Double-word<br>[unsigned]/bit string<br>[32-bit]|Internal|Number of logging points|The specified number of logging points is retained.|
|10|D52 to D53|Double-word<br>[unsigned]/bit string<br>[32-bit]|Internal|Number of logging data input<br>points|The number of storage points for the logged data is retained.|
|11|D54 to D55|Double-word<br>[signed]|Internal|For logging data value calculation|This is used to calculate the total sum of the logging data.|
|12|D56|Word [signed]|Internal|Logging data value|The specified logging target device value is retained.|
|13|D58 to D59|Single-precision<br>real number|Internal|Total sum of logging data (single-<br>precision real number)|The total sum of the logging data (single-precision real<br>number) is retained.|
|14|D60 to D61|Double-word<br>[signed]|Internal|Total sum of logging data|The total sum of the logging data is retained.|
|15|D62 to D63|Single-precision<br>real number|Internal|Square of arithmetic average<br>(single-precision real number)|The square of the arithmetic average (single-precision real<br>number) is retained.|
|16|D64 to D65|Single-precision<br>real number|Internal|Logging data quantity (single-<br>precision real number)|The logging data quantity (single-precision real number) is<br>retained.|
|17|D66 to D69|Double-word<br>[signed]|Internal|Results of square of X/N division|The results of the square of X/N division are retained.|

2 SAMPLE LADDER
###### 2.1 Standard Deviation Calculation 5

<!-- page: 8 -->
|Device<br>name|Data type|Kind|Device comment|
|---|---|---|---|
|D70 to D71|Double-word<br>[signed]|Internal|Sum of quotient|
|D72 to D73|Double-word<br>[signed]|Internal|Sum of remainder|
|D74 to D75|Single-precision<br>real number|Internal|Sum of quotient (single-precision<br>real number)|
|D76 to D77|Single-precision<br>real number|Internal|Sum of remainder (single-<br>precision real number)|
|D78 to D79|Single-precision<br>real number|Internal|Variance value (single-precision<br>real number)|
|D80 to D81|Double-word<br>[signed]|Internal|Square of logging data|

**Details of functions**

The sum of the quotient (single-precision real number) is
retained.

The sum of the remainder (single-precision real number) is
retained.

The variance value (single-precision real number) is retained.

|Item|Description||
|---|---|---|
|Applicable devices|CPU module|FX5U CPU, FX5UC CPU|
|Applicable devices|Engineering tool|GX Works3 Version 1.030G or later<br>CPU Module Logging Configuration Tool Version 1.64S or later|
|Languages used|Ladder||
|Number of basic steps|333 steps<br>The number of FB steps integrated in the program varies depending on the CPU module used, the input/output definition, and<br>the setting options of GX Works3. For the setting options of GX Works3, refer toGX Works3 Operating Manual.||
|Description of functions|• When Execution command (M0) is turned on, the Execution status (M100) outputs ON to start the logging data standard<br>deviation calculation process.<br>• When the input value is incorrect, Error completion (Y0) will be turned on, and the processing will be suspended. The error<br>code is stored in Error code (D100). For the error codes, refer to the Error code (D100) in the devices used.<br>• If the input value is correct, Normal completion (M101) ON is output.<br>• When the Logging trigger (M1) changes from OFF to ON, the Logging target device value (D0) is imported.<br>• If the specified number of logging points is not reached, Logging completed (M102) remains OFF (Logging incomplete). If<br>the number of logged points reaches the specified number of logging points, Logging completed (M102) turns ON (logging<br>completed), and the Standard deviation (D102, D103) and Average value (D104, D105) are output.<br>• When logging is completed, a calculation will not be executed even if the Logging trigger (M1) subsequently turns ON.<br>• To execute the calculation again, change the Execution command (M0) from OFF to ON, and input the Logging trigger (M1)<br>and Logging target device value (D0).<br>* Supplement: The standard deviation of the data collected in the SD memory card by the data logging function can be<br>obtained. Refer toPage 9 Methods for linking with data logging function for details.||

2 SAMPLE LADDER
###### 6 2.1 Standard Deviation Calculation

<!-- page: 9 -->
###### **2**

|Item|Description|
|---|---|
|Timing chart of I/O signals|[For normal completion]<br>[For error completion]<br>0<br>0<br>**Undefined**<br>**value**<br>0<br>M0<br>(Execution command)<br>M100<br>(Execution status)<br>M1<br>(Logging trigger)<br>D104 to 105<br>(Average value)<br>D102 to 103<br> (Standard deviation)<br>M102<br>(Logging completed)<br>Y0<br>(Error completion)<br>D100<br>(Error code)<br>M101<br>(Normal completion)<br>**Calculation value**<br>**Calculation value**<br>**Undefined**<br>**value**<br>Undefined value<br>0<br>10 (Decimal)<br>0<br>Undefined value<br>M0<br>(Execution command)<br>M100<br>(Execution status)<br>M1<br>(Logging trigger)<br>D104 to 105<br>(Average value)<br>D102 to 103<br> (Standard deviation)<br>M102<br>(Logging completed)<br>Y0<br>(Error completion)<br>D100<br>(Error code)<br>M101<br>(Normal completion)|
|Restrictions or precautions|• This program does not include the error recovery processing. Program the error recovery processing separately in<br>accordance with the required system operation.<br>• This program cannot be used as an interrupt program.<br>• The usage methods are limited when obtaining the standard deviation of the data collected in the SD memory card in<br>sequence with the data logging function. Refer toPage 9 Methods for linking with data logging function for details.<br>• The standard deviation and average value calculation results are 32-bit single precision real numbers, so there are seven<br>significant digits. Hence, if the value exceeds seven significant digits, the eighth digit is rounded off.|

**Error code**

|Error code (DEC)|Description|Handling method|
|---|---|---|
|10|Number of logging points (D1) is out of range. Number of logging<br>points is set to a value other than 1 to 32768.|Review the setting, and then execute sample ladder<br>again.|

2 SAMPLE LADDER
###### 2.1 Standard Deviation Calculation 7

<!-- page: 10 -->
**Explanation of process**

The processes of this program are given below.

Each time the Logging trigger (M1) changes from OFF to ON, the logging target device value is imported as logging data.

When the number of imported logging data points reaches the specified number of logging points, the standard deviation and

average values obtained from the logging data for the number of logged points are output as single-precision real numbers.

The standard deviation σ is obtained with the following method.

When the logging data are assumed to be X1, X2, ... Xn, the arithmetic average can be obtained by the following formula.

n

i =1

At this time, the values obtained with the following method using the average is the variance.

n

i =1

The positive square root of the variance is the standard deviation σ.

As an example, set 5 for the Number of logging points (D1), which is the input device, and set the values in the following table

as the Logging target device value (D0) each time the Logging trigger (M1) turns ON. The Standard deviation (D102, 103) and

Average value (D104, 105), which are the output, will be the values listed below for the output device.

|Input devices|||Output devices||
|---|---|---|---|---|
|**Number of logging**<br>**points (D1)**|**Logging trigger (M1)**|**Logging target device value**<br>**(D0)**|**Standard deviation**<br>**(D102,103)**|**Average value**<br>**(D104,105)**|
|5|1st trigger|2|2.828427|6.0|
|5|2nd trigger|4|||
|5|3rd trigger|6|||
|5|4th trigger|8|||
|5|5th trigger|10|||

2 SAMPLE LADDER
###### 8 2.1 Standard Deviation Calculation

<!-- page: 11 -->
- **Methods for linking with data logging function**
The method for obtaining the standard deviation of the data collected in the SD memory card by the data logging function is

explained below.
_**1.**_ Data set with CPU Module Logging Configuration Tool

With the CPU Module Logging Configuration Tool, the logging type is set as continuous logging and the sampling interval as

condition specification, and the type of device specified with the condition specification is a bit device.

_**2.**_ Data input in sample ladder

Input the ON/OFF state of the bit device specified in the sampling interval condition specification of the CPU Module Logging

Configuration Tool to the sample ladder input device logging trigger. The value of the device that is the collection target for the

CPU Module Logging Configuration Tool is input for the input device logging target device value. [*1]

*1 The usage methods are limited to make the data logged in the SD memory card the same value as the data input in the sample ladder.
Refer to Page 10 Logging a device for which the value is updated in a process other than the END process (data register, etc.) and
Page 11 Logging a device for which the value is updated with the END process (special register, etc.) for details.
For a device in which the value is updated in the END process, refer to the END process in MELSEC iQ-F FX5 User's Manual
(Application).

2 SAMPLE LADDER
###### 2.1 Standard Deviation Calculation 9

###### **2**

<!-- page: 12 -->
- **Logging a device for which the value is updated in a process other than the END process**

**(data register, etc.)**
An example of inputting to the sample ladder with the CPU Module Logging Configuration Tool when the internal relay M1000

rising edge is specified for the sampling interval condition specification and the data register D1000 is specified for the

sampling target is shown below.

To make the data logged in the SD memory card and the data input in the sample ladder the same value, in a scan that turns

the logging trigger ON, the value input in the logging target device value of the sample ladder's input device must not be

changed until the device collection is executed with the data logging function at the END process of the same scan.

To prevent the value input in the logging target device value from being changed unintentionally, the ladder that inputs the

value in the logging target device value and this sample ladder should be placed just before the END process.

2 SAMPLE LADDER
###### 10 2.1 Standard Deviation Calculation

<!-- page: 13 -->
- **Logging a device for which the value is updated with the END process (special register, etc.)**
An example of inputting to the sample ladder with the CPU Module Logging Configuration Tool when the internal relay M1000

rising edge is specified for the sampling interval condition specification and the special register SD5500 (device for which

value is updated with END process) is specified for the sampling target is shown below.

To make the data logged in the SD memory card and the data input in the sample ladder the same value, the device collection

by the data logging function in the END process must turn ON the logging trigger at the next scan executed, and execute the

sample ladder.

To prevent the value input in the logging target device value from being changed unintentionally, the ladder that inputs the

value in the logging target device value and this sample ladder should be placed at the head of the program.

###### **2**

The scan that turns the logging
trigger ON is prohibited from
changing the value of the device
(SD5500) set as the collection
target during the interval on the left
(interval from END process to input
of logging target device value).

|Version|Date|Description|
|---|---|---|
|Ver. 1.00A|February 2017|First Edition|

2 SAMPLE LADDER
###### 2.1 Standard Deviation Calculation 11

**Version upgrade history**

<!-- page: 14 -->
**Program**

2 SAMPLE LADDER
###### 12 2.1 Standard Deviation Calculation

<!-- page: 15 -->
###### **2**

2 SAMPLE LADDER
###### 2.1 Standard Deviation Calculation 13

<!-- page: 16 -->
2 SAMPLE LADDER
###### 14 2.1 Standard Deviation Calculation

<!-- page: 17 -->
###### **2**

2 SAMPLE LADDER
###### 2.1 Standard Deviation Calculation 15

<!-- page: 18 -->
2 SAMPLE LADDER
###### 16 2.1 Standard Deviation Calculation

<!-- page: 19 -->
###### **2**

2 SAMPLE LADDER
###### 2.1 Standard Deviation Calculation 17

<!-- page: 20 -->
2 SAMPLE LADDER
###### 18 2.1 Standard Deviation Calculation

<!-- page: 21 -->
###### **2**

2 SAMPLE LADDER
###### 2.1 Standard Deviation Calculation 19

<!-- page: 22 -->
#### **REVISIONS**

This manual confers no industrial property rights or any rights of any other kind, nor does it confer any patent licenses. Mitsubishi Electric Corporation cannot
be held responsible for any problems involving industrial property rights which may occur as a result of using the contents noted in this manual.

 2017 MITSUBISHI ELECTRIC CORPORATION
#### **TRADEMARKS**

SD logo and SDHC logo are trademarks or registered trademarks of SD-3C, LLC.

###### **20**

<!-- page: 23 -->


<!-- page: 24 -->
Manual number: JY997D73101A

When exported from Japan, this manual does not require application to the
Ministry of Economy, Trade and Industry for service transaction permission.

HEAD OFFICE: TOKYO BUILDING, 2-7-3 MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310, JAPAN

Specifications are subject to change without notice.
