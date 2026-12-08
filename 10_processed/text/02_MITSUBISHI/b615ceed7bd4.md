---
doc_id: b615ceed7bd4
source: 00_raw/02_MITSUBISHI/sh082060engc_e145bcc8158d.pdf
pages: 58
---

<!-- page: 1 -->
### MELSEC iQ-F Cam Output Control Function Block Reference

<!-- page: 2 -->


<!-- page: 3 -->
#### **CONTENTS**

**CHAPTER 1 OVERVIEW** **2**

**1.1** **Function Block (FB) List. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2**

**1.2** **Device Name . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2**

**1.3** **Procedure Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2**

**CHAPTER 2 SYSTEM CONFIGURATION** **4**

**CHAPTER 3 SPECIFICATION** **6**

**3.1** **Details of the FB Library. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10**

M+CamCtr_CamOutputTable_F (Cam output table setting) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10

M+CamCtr_AngleAdvFunc_F (Automatic angle advance function setting) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15

M+CamCtr_CamOutput_F (Cam output) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21

**3.2** **Global Labels. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26**

**CHAPTER 4 SETTING PARAMETERS** **27**

**4.1** **Setting the Fixed Cycle. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27**

**CHAPTER 5 WIRING** **29**

**CHAPTER 6 CREATING PROGRAMS** **31**

**6.1** **Library Registration Procedure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31**

**6.2** **Arranging the FB . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32**

**6.3** **Program Example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33**

CH1 program example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34

CH2 program example . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42

**INSTRUCTION INDEX** **51**

REVISIONS. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .53

INFORMATION AND SERVICES . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .54

TRADEMARKS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .54

###### **1**

<!-- page: 4 -->
#### **OVERVIEW**
# **1**
## **1.1 Function Block (FB) List**

The following shows the list of FBs for using the cam output control function.

## **1.2 Device Name** **1.3 Procedure Overview**

                                    - Fixed cycle setting

                                      - Interrupt setting

|Setting Pa|rameters*1|
|---|---|
|Wiri|ng*2|
|Creating th|e program*3|
|Creating th|e program*3|

*1 For details, refer toPage 27 SETTING PARAMETERS.
*2 For details, refer toPage 29 WIRING.
*3 For details, refer toPage 31 CREATING PROGRAMS.

1 OVERVIEW
###### 2 1.1 Function Block (FB) List

Wiring procedure

- Wiring example

Program setting

- Library registration procedure

- FB arrangement

- Program application examples

<!-- page: 5 -->
#### **MEMO**
###### **1**

1 OVERVIEW
###### 1.3 Procedure Overview 3

<!-- page: 6 -->
#### **SYSTEM CONFIGURATION**
# **2**

The following shows the system configuration example for this FB list.

An absolute encoder that supports the gray code is used.

FX5U CPU module

###### 4 2 SYSTEM CONFIGURATION

<!-- page: 7 -->
#### **MEMO**

###### **2**

###### 2 SYSTEM CONFIGURATION 5

<!-- page: 8 -->
#### **SPECIFICATION**
# **3**

The following shows an operation overview of the FBs.

|Global label||
|---|---|
|bRotateDirection<br>(Rotation direction)<br>bAutoOrIndividual<br>(Angle advance function<br>selection)<br>b48CamCtrAngle<br>(Control angle status)<br>b4CamAngleAdvFunc<br>(Angle advance function<br>setting status)<br>st48CamCtrAngle<br>(Control angle data)<br>st4CamAngleAdvFunc<br>(Angle advance function<br>setting data)<br>uResolution<br>(Resolution)<br>unCamOutput<br>(Cam output data)<br>[CH1]<br>Synchronization flag||
|bRotateDirection<br>(Rotation direction)<br>bAutoOrIndividual<br>(Angle advance function<br>selection)<br>b48CamCtrAngle<br>(Control angle status)<br>b4CamAngleAdvFunc<br>(Angle advance function<br>setting status)<br>st48CamCtrAngle<br>(Control angle data)<br>st4CamAngleAdvFunc<br>(Angle advance function<br>setting data)<br>uResolution<br>(Resolution)<br>unCamOutput<br>(Cam output data)<br>[CH1]<br>Synchronization flag|bRotateDirection<br>(Rotation direction)<br>bAutoOrIndividual<br>(Angle advance function<br>selection)<br>b48CamCtrAngle<br>(Control angle status)<br>b4CamAngleAdvFunc<br>(Angle advance function<br>setting status)<br>st48CamCtrAngle<br>(Control angle data)<br>st4CamAngleAdvFunc<br>(Angle advance function<br>setting data)<br>uResolution<br>(Resolution)<br>unCamOutput<br>(Cam output data)<br>[CH1]|
||unCamOutput<br>(Cam output data)|
||uResolution<br>(Resolution)|
||bRotateDirection<br>(Rotation direction)|
||bAutoOrIndividual<br>(Angle advance function<br>selection)|
||b48CamCtrAngle<br>(Control angle status)|
||st48CamCtrAngle<br>(Control angle data)|
||b4CamAngleAdvFunc<br>(Angle advance function<br>setting status)|
||st4CamAngleAdvFunc<br>(Angle advance function<br>setting data)|

||In normal use<br>Global label<br>Synchronization flag<br>unCamOutput<br>(Cam output data)<br>uResolution<br>(Resolution)<br>bRotateDirection 10.<br>(Rotation direction)<br>bAutoOrIndividual<br>(Angle advance function 11.<br>selection) Fixed cycle interrupt<br>b48CamCtrAngle<br>(Control angle status)<br>st48CamCtrAngle M+CamCtr_CamOutput Cam<br>(Control angle data) (Cam output)<br>b4CamAngleAdvFunc 1 1 .<br>(Angle advance function<br>setting status)<br>st4CamAngleAdvFunc<br>(Angle advance function<br>setting data) Current value<br>[CH1]<br>[CH2]<br>[CH3]|
|---|---|
|M+CamCtr_CamOutputTable<br>(Cam output table setting)<br>bRotateDirection<br>(Rotation direction)<br>bAutoOrIndividual<br>(Angle advance function<br>selection)<br>b48CamCtrAngle<br>(Control angle status)<br>b4CamAngleAdvFunc<br>(Angle advance function<br>setting status)<br>st48CamCtrAngle<br>(Control angle data)<br>st4CamAngleAdvFunc<br>(Angle advance function<br>setting data)<br>uResolution<br>(Resolution)<br>unCamOutput<br>(Cam output data)<br>[CH1]<br>[CH2]<br>[CH3]<br>Scan<br>At startup<br>Global label<br>Synchronization flag<br>**_1.3.4.6._**<br>**_2._**<br>**_8._**<br>**_8._**<br>**_7.9._**<br>M+CamCtr_AngleAdvFunc<br>(Automatic angle advance function setting)<br>**_2.5._**<br>**_5._**|bRotateDirection<br>(Rotation direction)<br>bAutoOrIndividual<br>(Angle advance function<br>selection)<br>b48CamCtrAngle<br>(Control angle status)<br>b4CamAngleAdvFunc<br>(Angle advance function<br>setting status)<br>st48CamCtrAngle<br>(Control angle data)<br>st4CamAngleAdvFunc<br>(Angle advance function<br>setting data)<br>uResolution<br>(Resolution)<br>unCamOutput<br>(Cam output data)<br>[CH1]<br>[CH2]<br>[CH3]<br>Global label<br>Synchronization flag|

At the startup, use M+CamCtr_CamOutputTable (Cam output table setting) and M+CamCtr_AngleAdvFunc (Automatic angle

advance function setting) and set each cam output data of the global label.

In normal use, the cam output is performed every 1 ms according to the setting data of the global label by turning on the

execution command of M+CamCtr_CamOutput (Cam output).

When using this FB library, set the program capacity of the CPU parameter to 64000 steps.

If it is set to 128000 steps, the operation may not be performed normally.

    - Cam output table setting

This FB is executed in the scan processing when the cam output table is set.

(When table data set is off)
_**1.**_ By turning on i_bEN (Execution command), the synchronization flag of the global label is turned on and becomes read

protected.
_**2.**_ The rotation direction, resolution, and control angle data for the input corresponding to the input channel number and the

cam output data of the cap output number are stored in the global label.
_**3.**_ By turning off i_bEN (Execution command), the synchronization flag of the global label is turned off and reading is

enabled.

(When table data set is on)
_**4.**_ By turning on i_bEN (Execution command), the synchronization flag of the global label is turned on and becomes read

protected.
_**5.**_ The cam output data is set according to the control angle data of all global labels.
_**6.**_ By turning off i_bEN (Execution command), the synchronization flag of the global label is turned off and reading is

enabled.

###### 6 3 SPECIFICATION

<!-- page: 9 -->
- Automatic angle advance function setting FB

This FB is executed in the scan processing when the angle advance function is set.
_**7.**_ By turning on i_bEN (Execution command), the synchronization flag of the global label is turned on and becomes read

protected.
_**8.**_ The angle advance function setting and angle advance function selection for the input corresponding to the input channel

number are stored in the global label.
_**9.**_ By turning off i_bEN (Execution command), the synchronization flag of the global label is turned off and reading is

enabled.

- Cam output FB

The cam output is executed in 1 ms cycles.
_**10.**_ While the synchronization flag of the global label is on, the response from the cam output is delayed.
_**11.**_ By turning on i_bEN (Execution command), the cam output is executed according to data of the rotation direction,

resolution, cam output data, angle advance function selection, and angle advance function setting for the global label

corresponding to the input channel number.

###### 3 SPECIFICATION 7

###### **3**

<!-- page: 10 -->
The following table shows the structure of the global label used in this FB.

|Name|Structure name|Variable name|Data type|Setting<br>range|Latch|Description|
|---|---|---|---|---|---|---|
|Output data<br>structure|M+Global_FX5CPU<br>_CamCtr||Structure (0..2)||No|Output data of 3CH (Unlatched data)|
|Synchronization flag||uSemaphore|Word [Unsigned]/Bit<br>string [16-bit]|0 to HFFFF||Sets the synchronization of the data.<br>ON: Data read is disabled.<br>OFF: Data read is enabled.|
|Cam output data||unCamOutput|Word [Unsigned]/Bit<br>string [16-bit]<br>(0..3,0..2047)|0 to HFFFF||Stores the cam output data for 48<br>points of resolution.|
|Setting data<br>structure|M+Global_FX5CPU<br>_CamCtrLatch||Structure (0..2)||Yes|Setting data of 3CH (Latch data)|
|Resolution||uResolution|Word [Unsigned]/Bit<br>string [16-bit]|0 to 2048||Stores i_uResolution (Resolution)<br>specified in<br>M+CamCtr_CamOutputTable_F<br>(Cam output table setting).|
|Rotation direction||bRotateDirection|Bit|ON,OFF||Stores i_bRotateDirection (Rotation<br>direction) specified in<br>M+CamCtr_CamOutputTable_F<br>(Cam output table setting).|
|Angle advance<br>function selection||bAutoOrIndividual|Bit|ON,OFF||Stores i_bAutoOrIndividual (Angle<br>advance function selection) specified<br>in M+CamCtr_AngleAdvFunc_F<br>(Automatic angle advance function<br>setting).|
|Control angle status||b48CamCtrAngle|Bit (0..47)|ON,OFF||Sets the status where the control<br>angle data has been stored.|
|Control angle data||st48CamCtrAngle|M+Global_FX5CPU<br>_CtrAngle(0..47)|||Stores the control angle specified in<br>M+CamCtr_CamOutputTable_F<br>(Cam output table setting).|
|Angle advance<br>function setting<br>status||b4CamAngleAdvFunc|Bit (0..3)|ON,OFF||Sets the status where the angle<br>advance function setting data has<br>been stored.|
|Angle advance<br>function setting data||st4CamAngleAdvFunc|M+Global_FX5CPU<br>_AngleAdvFunc(0..<br>3)|||Stores the data specified in<br>M+CamCtr_AngleAdvFunc_F<br>(Automatic angle advance function<br>setting).<br>For the automatic angle advance,<br>only angle advance function setting<br>data 0 is enabled.|
|Control angle data<br>structure|M+Global_FX5CPU<br>_CtrAngle||Structure||Yes|Control angle data|
|Control angle STEP<br>data||st8CtrAngleSet|M+Global_FX5CPU<br>_CtrAngleSet(0..7)|||Stores i_u16AngleSet (Control<br>angle) specified in<br>M+CamCtr_CamOutputTable_F<br>(Cam output table setting).|
|Angle advance<br>function setting data<br>structure|M+Global_FX5CPU<br>_AngleAdvFunc||Structure||Yes|Angle advance function setting data|
|Angle advance<br>function setting<br>STEP data||st7AngleAdvFuncSet|M+Global_FX5CPU<br>_AngleAdvFuncSet(<br>0..6)|||Store i_u21AngleAdvFuncSet (Angle<br>advance function setting) specified in<br>M+CamCtr_AngleAdvFunc_F<br>(Automatic angle advance function<br>setting).|
|Control angle STEP<br>data structure|M+Global_FX5CPU<br>_CtrAngleSet||Structure||Yes|Control angle data of STEP0 to<br>STEP7|
|Output ON angle||uOutOnAngle|Word [Unsigned]/Bit<br>string [16-bit]|0 to<br>resolution||Stores the output ON angle.|
|Output OFF angle||uOutOffAngle|Word [Unsigned]/Bit<br>string [16-bit]|0 to<br>resolution||Stores the output OFF angle.|

###### 8 3 SPECIFICATION

<!-- page: 11 -->
Angle advance
function setting
STEP data structure

of STEP0 to STEP6

ON angle advance
amount

OFF angle advance
amount

Stores the ON angle advance
amount.

Stores the OFF angle advance
amount.

###### 3 SPECIFICATION 9

###### **3**

|Structure name|Variable name|Data type|Setting<br>range|Latch|
|---|---|---|---|---|
|M+Global_FX5CPU<br>_AngleAdvFuncSet||Structure||Yes|
|M+Global_FX5CPU<br>_AngleAdvFuncSet|uRotationalSpeed|Word [Unsigned]/Bit<br>string [16-bit]|0 to HFFFF||
|M+Global_FX5CPU<br>_AngleAdvFuncSet|uOnAdvanceAmount|Word [Unsigned]/Bit<br>string [16-bit]|0 to<br>resolution||
|M+Global_FX5CPU<br>_AngleAdvFuncSet|uOffAdvanceAmount|Word [Unsigned]/Bit<br>string [16-bit]|0 to<br>resolution||

<!-- page: 12 -->
## **3.1 Details of the FB Library**

###### **M+CamCtr_CamOutputTable_F (Cam output table setting)**

**Name**

M+CamCtr_CamOutputTable_F

**Overview**

|**Item**|**Description**|
|---|---|
|Function overview|Sets the angle for ON/OFF control of the cam output.|
|Symbol|i_bEN<br>B<br>:<br>o_uErrId<br>UW<br>:<br>M+CamCtr_CamOutputTable_F<br>o_bErr<br>B<br>:<br>o_bOK<br>B<br>:<br>o_bENO<br>B<br>:<br>i_uCamNo<br>UW :<br>i_uCh<br>UW :<br>(1)<br>(9)<br>(10)<br>(11)<br>(12)<br>(2)<br>(3)<br>i_bRotateDirection<br>B<br>:<br>i_u16AngleSet<br>UW :<br>i_uResolution<br>UW :<br>(4)<br>(5)<br>(6)<br>i_bTableDataClear<br>B<br>:<br>(7)<br>i_bTableDataSet<br>B<br>:<br>(8)|

**Label**

 **Input label**

|No.|Name|Variable name|Data type|Setting range|Description|
|---|---|---|---|---|---|
|(1)|Execution<br>command|i_bEN|Bit|ON, OFF|ON: The FB is activated.<br>OFF: The FB is not activated.|
|(2)|Channel number|i_uCh|Word [Unsigned]/Bit<br>string [16-bit]|1 to 3|Set the channel to be used.|
|(3)|Cam output<br>number|i_uCamNo|Word [Unsigned]/Bit<br>string [16-bit]|0 to 47|Specify the cam output number for<br>setting the control angle.|
|(4)|Rotation direction|i_bRotateDirection|Bit|ON, OFF|Set the rotation direction for the<br>angle detection target.<br>ON: Reverse direction<br>OFF: Forward direction|
|(5)|Resolution|i_uResolution|Word [Unsigned]/Bit<br>string [16-bit]|1 to 2048|Set the resolution of the encoder to<br>be used.|
|(6)|Control angle|i_u16AngleSet|Word [Unsigned]/Bit<br>string [16-bit] (0..15)<br>For details of the input<br>label array, refer to<br>Page 11 Details of<br>the input label array.|0 to i_uResolution (Resolution) - 1|Set digit for the output ON angle<br>and output OFF angle in the target<br>step.|
|(7)|Table data clear|i_bTableDataClear|Bit|ON, OFF|When i_bEN (Execution command)<br>is turned on while this label is on,<br>the rotation direction, resolution,<br>and control angle settings of all the<br>cam output numbers for the<br>channel specified with i_uCh<br>(Channel number) will be cleared.|
|(8)|Table data set|i_bTableDataSet|Bit|ON, OFF|When i_bEN (Execution command)<br>is turned on and this label is on, the<br>cam output data for all the channels<br>are generated based on the control<br>angle data of the global data.|

3 SPECIFICATION
###### 10 3.1 Details of the FB Library

<!-- page: 13 -->
 **Details of the input label array**

|Target step|Setting item|Data type|
|---|---|---|
|STEP 0|Output ON angle|Word [Unsigned]/Bit string [16-bit]|
|STEP 0|Output OFF angle||
|STEP 1|Output ON angle||
|STEP 1|Output OFF angle||
||||
|STEP 7|Output ON angle||
|STEP 7|Output OFF angle||

 **Output label**

###### **3**

|No.|Name|Variable name|Data type|Default value|Description|
|---|---|---|---|---|---|
|(9)|Execution status|o_bENO|Bit|OFF|ON: The execution command is on.<br>OFF: The execution command is<br>off.|
|(10)|Normal<br>completion|o_bOK|Bit|OFF|When this label is on, it indicates<br>that the cam output table setting is<br>completed normally.|
|(11)|Error completion|o_bErr|Bit|OFF|When this label is on, it indicates<br>that an error has occurred in the<br>FB.|
|(12)|Error Code|o_uErrId|Word [Unsigned]/Bit<br>string [16-bit]|0|The error code that occurred in the<br>FB is stored.|

 **External public label**

|No.|Name|Variable name|Data type|Default value|Description|
|---|---|---|---|---|---|
|None||||||

 **Global label**
Refer to Page 26 Global Labels.

**Function overview**

|**Item**|**Description**||
|---|---|---|
|Applicable hardware and<br>software|Target CPU module|FX5U/FX5UC CPU module|
|Applicable hardware and<br>software|Applicable engineering tool|GX Works3 Version 1.050C or later|
|Programming language|Ladder||
|Number of basic steps|1,523 step<br>The number of FB steps integrated in the program varies depending on the CPU module used, the input/output definition, and the<br>setting options of GX Works3. For the option settings of GX Works3, refer to theGX Works3 Operating Manual.||
|Used label amount|Label<br>4.16 K point [WORD]<br>Latch label<br>0 K point [WORD]<br>The used label amount integrated in the program varies depending on the device specified in the parameters and the option<br>settings of GX Works3. For the option settings of GX Works3, refer toGX Works3 Operating Manual.||

3 SPECIFICATION
###### 3.1 Details of the FB Library 11

<!-- page: 14 -->
|Item|Description|
|---|---|
|Function description|(1) By turning on i_bEN (Execution command), unCamOutput (Cam output data) of M+Global_FX5CPU_CamCtr (Output data of<br>3CH (Unlatched data)) and uResolution (Resolution), bRotateDirection (Rotation direction), and st48CamCtrAngle (Control<br>angle data) of M+Global_FX5CPU_CamCtrLatch (Setting data of 3CH (Latch data)) are set.<br>Also, b48CamCtrAngle (Control angle status) for the cam output number is turned on.<br>unCamOutput (Cam output data) is set according to the setting value specified by i_uCh (Channel number), i_uCamNo (Cam<br>output number), and i_bRotateDirection (Rotation direction). After the setting processing is complete, o_bOK (Normal<br>completion) turns on.<br>Setting example of cam output data<br>When i_uCh (Channel number) = 1, i_uCamNo (Cam output number) = 5, and i_bRotateDirection (Rotation direction) = OFF, the<br>ON/OFF state is sequentially set as follows: unCamOutput[0].bit4 = ON, unCamOutput[3].bit4 = ON, ..., unCamOutput[84].bit4 =<br>OFF, ..., unCamOutput[6141].bit4 = ON.<br>When the cam output data is not set, the ON angle and OFF angle of STEP 0 to STEP 7 become 0. To prevent the ON output<br>without setting, when the ON angle and OFF angle are the same in a STEP, the corresponding angle outputs OFF.<br>When the ON angle and OFF angle are the same in different STEPs (for example, when STEP 1 ON angle = STEP 2 OFF angle),<br>the corresponding angle outputs ON.<br>(2) When i_bEN (Execution command) is turned on while i_bTableDataSet (Table data set) is on, the following operation is<br>performed.<br>• unCamOutput (Cam output data) is generated for all channels based on st48CamCtrAngle (Control angle data) of<br>M+Global_FX5CPU_CamCtrLatch (Setting data of 3CH (Latch data)).<br>• The values set in i_uCh (Channel number), i_uCamNo (Cam output number), i_bRotateDirection (Rotation direction),<br>i_uResolution (Resolution), and i_bTableDataClear (Table data clear) are ignored.<br>• When the processing of the FB is interrupted before o_bOK (Normal completion) turns on, the generation of unCamOutput (Cam<br>output data) is interrupted.<br>(3) When i_bEN (Execution command) is turned on while i_bTableDataClear (Table data clear) is on, the followings are cleared.<br>• unCamOutput (Cam output data) of M+Global_FX5CPU_CamCtr (Output data of 3CH (Unlatched data)) of the channel<br>specified with i_uCh (Used channel)<br>• uResolution (Resolution), bRotateDirection (Rotation direction), b48CamCtrAngle (Control angle status), st48CamCtrAngle<br>(Control angle data) of M+Global_FX5CPU_CamCtrLatch (Setting data of 3CH (Latch data))<br>(4) By turning off i_bEN (Execution command), the FB is stopped and the processing is not performed.<br>(5) When the setting value of i_uCh (Channel number) is out of range, o_bErr (Error completion) turns on, the error code 100<br>(hexadecimal) is stored in o_uErrId (Error code), and FB processing stops.<br>For details of the error code, refer toPage 14 Error code.<br>(6) When the setting value of i_uCamNo (Cam output number) is out of range, o_bErr (Error completion) turns on, the error code<br>102 (hexadecimal) is stored in o_uErrId (Error code), and FB processing stops.<br>For details of the error code, refer toPage 14 Error code.<br>(7) When the setting value of i_uResolution (Resolution) is out of range, o_bErr (Error completion) turns on, the error code 103<br>(hexadecimal) is stored in o_uErrId (Error code), and FB processing stops.<br>For details of the error code, refer toPage 14 Error code.<br>(8) When the setting value of i_u16AngleSet (Control angle) is out of range, o_bErr (Error completion) turns on, the error code 104<br>(hexadecimal) is stored in o_uErrId (Error code), and FB processing stops.<br>For details of the error code, refer toPage 14 Error code.<br>0<br>170<br>STEP0<br>Control angle (digit)<br>(ON angle) (OFF angle)<br>170<br>225<br>STEP1<br>340<br>425<br>STEP2<br>510<br>680<br>STEP3<br>595<br>850<br>STEP4<br>1020<br>1110<br>STEP5<br>1200<br>1285<br>STEP6<br>1370<br>1455<br>STEP7<br>Cam output data (u3CamOutputData)<br>1540<br>85<br>340<br>510<br>680<br>1020<br>1200<br>1370<br>1540<br>• • • •<br>2047<br>0<br>170<br>STEP1<br>Control angle (digit)<br>(ON angle) (OFF angle)<br>**340**<br>**340**<br>STEP2<br>510<br>425<br>Cam output data (u3CamOutputData)<br>340<br>510<br>680<br>1020<br>1200<br>1370<br>1540<br>• • • •<br>2047|
|FB compiling method|Macro type|
|FB operation type|Pulsed execution (multiple scan execution type)|
|Application example|Refer toPage 33 Program Example.|

3 SPECIFICATION
###### 12 3.1 Details of the FB Library

<!-- page: 15 -->
###### **3**

|Item|Description|
|---|---|
|Timing chart|[For normal completion]<br>[For error completion]<br>i_bEN (Execution command)<br>o_uErrId (Error code)<br>o_bENO (Execution status)<br>o_bErr (Error completion)<br>o_bOK (Normal completion)<br>i_u16AngleSet (Control angle)<br>unCamOutputData<br>(Cam output data)<br>0<br>Data<br>Output data<br>i_bEN (Execution command)<br>o_uErrId (Error code)<br>o_bENO (Execution status)<br>o_bErr (Error completion)<br>o_bOK (Normal completion)<br>i_u16AngleSet (Control angle)<br>unCamOutputData<br>(Cam output data)<br>Data<br>Not executed<br>0<br>Error code<br>0|

3 SPECIFICATION
###### 3.1 Details of the FB Library 13

<!-- page: 16 -->
|Item|Description|
|---|---|
|Restrictions and<br>precautions|(1) This FB does not include error recovery processing. Program the error recovery processing separately in accordance with the<br>required system operation.<br>(2) This FB uses M+Global_FX5CPU_CamCtr (Output data of 3CH (Unlatched data)) and M+Global_FX5CPU_CamCtrLatch<br>(Setting data of 3CH (Latch data)).<br>(3) In the setting of i_u16AngleSet (Control angle), when the output ON angle is larger than the output OFF angle in a STEP, the<br>ON section is across the control angle 0.<br>(4) The error check for i_u16AngleSet (Control angle) in this FB does not consider the ON/OFF angle advance amount set in<br>Page 15 M+CamCtr_AngleAdvFunc_F (Automatic angle advance function setting).<br>(5) This FB is required to be called 48 times at a maximum for one channel since the output control can be performed for 48 points<br>at a maximum per channel.<br>(6) Turn off i_bEN (Execution command) after o_bOK (Normal completion) or o_bErr (Error completion) is turned on. By turning off<br>i_bEN (Execution command), o_bOK (Normal completion) and o_bErr (Error completion) are turned off and o_uErrId (Error<br>code) is cleared to 0.<br>(7) When o_bErr (Error completion) is turned on, the values set in the input label are not reflected and thus the settings remain the<br>same as before the FB execution.<br>(8) When the power is turned off, unCamOutput (Cam output data) of M+Global_FX5CPU_CamCtr (Output data of 3CH<br>(Unlatched data)) is cleared. Execute this FB while i_bTableDataSet (Table data set) is on and generate unCamOutput (Cam<br>output data) of M+Global_FX5CPU_CamCtr (Output data of 3CH (Unlatched data)) again.<br>The local label is cleared by STOP RUN.<br>(9) Using the FB in a program that is to be executed only once, such as a subroutine program or a FOR-NEXT loop, has a problem<br>that i_bEN (Execution command) can no longer be turned off and normal operation is not possible; Always use the FB in a<br>program that is capable of turning off i_bEN (Execution command).<br>(10)This FB requires the configuration of the ladder for every input label. Set the global label as necessary.<br>(11)The capacity of the latch label must be 5.03 KB or more for using this FB.|
|Relevant manual|• MELSEC iQ-F FX5S/FX5UJ/FX5U/FX5UC User's Manual (Hardware)<br>• MELSEC iQ-F FX5 User's Manual (Application)<br>• MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks)<br>• MELSEC iQ-F FX5 Programming Manual (Program Design)<br>• GX Works3 Operating Manual|
|Performance value|(1) When cam output data is set: 3.2 ms<br>(2) When table data is set: 3.0 ms<br>(3) When table data is cleared: 850s|

**Error code**

|**Error code**<br>**(hexadecimal)**|**Description**|**Action**|
|---|---|---|
|100H|The setting value of i_uCh (Channel number) is out of range.|Review and correct the setting and then execute the FB again.|
|102H|The setting value of i_uCamNo (Cam output number) is out of<br>range.|Review and correct the setting and then execute the FB again.|
|103H|The setting value of i_uResolution (Resolution) is out of range.|Review and correct the setting and then execute the FB again.|
|104H|The setting value of i_u16AngleSet (Control angle) is out of<br>range.|Review and correct the setting and then execute the FB again.|

**FB version upgrade history**

|**Version**|**Date**|**Description**|
|---|---|---|
|00A|January 2019|First edition|

**Note**

This chapter includes information related to the function block.

It does not include information on restrictions of use such as combination with modules or programmable controller CPUs.

Please make sure to read user's manuals for the corresponding products before using the products.

3 SPECIFICATION
###### 14 3.1 Details of the FB Library

<!-- page: 17 -->
###### **M+CamCtr_AngleAdvFunc_F (Automatic angle advance function** **setting)**

**Name**

M+CamCtr_AngleAdvFunc_F

**Overview**

###### **3**

|**Item**|**Description**|
|---|---|
|Function overview|Sets the automatic angle advance.|
|Symbol|i_bEN<br>B<br>:<br>o_uErrId<br>UW<br>:<br>M+CamCtr_AngleAdvFunc_F<br>o_bErr<br>B<br>:<br>o_bOK<br>B<br>:<br>o_bENO<br>B<br>:<br>i_bAutoOrIndividual<br>B<br>:<br>i_uCh<br>UW :<br>(1)<br>(2)<br>(3)<br>i_uCamNo<br>UW :<br>i_bAngleAdvFuncClear<br>B<br>:<br>i_u21AngleAdvFuncSet<br>UW :<br>(4)<br>(5)<br>(6)<br>(7)<br>(8)<br>(9)<br>(10)|

**Label**

 **Input label**

|No.|Name|Variable name|Data type|Setting range|Description|
|---|---|---|---|---|---|
|(1)|Execution<br>command|i_bEN|Bit|ON, OFF|ON: The FB is activated.<br>OFF: The FB is not activated.|
|(2)|Channel number|i_uCh|Word [Unsigned]/Bit<br>string [16-bit]|1 to 3|Set the channel to be used.|
|(3)|Angle advance<br>function selection|i_bAutoOrIndividual|Bit|ON, OFF|ON: Individual automatic angle<br>advance<br>OFF: Automatic angle advance|
|(4)|Cam output<br>number|i_uCamNo|Word [Unsigned]/Bit<br>string [16-bit]|Automatic angle advance: 0<br>Individual automatic angle advance: 0<br>to 3|Specify the cam output number for<br>setting the control angle.<br>When the automatic angle<br>advance function is selected, the<br>settings are applied in common to<br>cam output numbers 0 to 15 (16<br>points) by specifying 0.|
|(5)|Angle advance<br>function setting|i_u21AngleAdvFuncSet|Word [Unsigned]/Bit<br>string [16-bit] (0..20)||The setting data of the automatic<br>angle advance or individual<br>automatic angle advance is<br>stored.<br>For details of the input label array,<br>refer toPage 16 Details of the<br>input label array.|
|(6)|Angle advance<br>function clear|i_bAngleAdvFuncClear|Bit|ON, OFF|When i_bEN (Execution<br>command) is turned on while this<br>label is on, all the settings of the<br>angle advance function are<br>cleared.|

3 SPECIFICATION
###### 3.1 Details of the FB Library 15

<!-- page: 18 -->
 **Details of the input label array**

|Array|When the automatic angle advance is specified|||When the individual automatic angle advance is specified|||
|---|---|---|---|---|---|---|
|**Array**|**Setting**<br>**point**|**Setting item**|**Setting range**|**Setting**<br>**point**|**Setting item**|**Setting range**|
|0|S0|Rotation speed a (rpm)|0 to 1000 rpm|S0|Rotation speed a (rpm)|0 to 1000 rpm|
|1||ON angle advance<br>amount A (digit)|0 to resolution/2||ON angle advance<br>amount A (digit)|0 to resolution/2<br>Under the following condition*2|
|2|S1|Rotation speed b (rpm)|S0 rotation speed < S1 rotation<br>speed 1000 rpm||OFF angle advance<br>amount A (digit)|0 to resolution/2<br>Under the following condition*2|
|3||ON angle advance<br>amount B (digit)|S0 ON angle advance amount <<br>S1 ON advance amount <br>resolution/2|S1|Rotation speed b (rpm)|S0 rotation speed < S1 rotation<br>speed 1000 rpm|
|4|S2|Rotation speed c (rpm)|S1 rotation speed < S2 rotation<br>speed 1000 rpm||ON angle advance<br>amount B (digit)|S0 ON angle advance amount <<br>S1 ON advance amount <br>resolution/2<br>Under the following condition*2|
|5||ON angle advance<br>amount C (digit)|S1 ON angle advance amount <<br>S2 ON advance amount <br>resolution/2||OFF angle advance<br>amount B (digit)|S0 OFF angle advance amount <<br>S1 OFF advance amount <br>resolution/2<br>Under the following condition*2|
||||||||
|12|S6|Rotation speed g (rpm)|S5 rotation speed < S6 rotation<br>speed 1000 rpm|S4|Rotation speed e (rpm)|S3 rotation speed < S4 rotation<br>speed 1000 rpm|
|13||ON angle advance<br>amount G (digit)|S5 ON angle advance amount <<br>S6 ON advance amount <br>resolution/2||ON angle advance<br>amount E (digit)|S3 ON angle advance amount <<br>S4 ON advance amount <br>resolution/2<br>Under the following condition*2|
|14|*1||||OFF angle advance<br>amount E (digit)|S3 OFF angle advance amount <<br>S4 OFF advance amount <br>resolution/2<br>Under the following condition*2|
|15||||S5|Rotation speed f (rpm)|S4 rotation speed < S5 rotation<br>speed 1000 rpm|
|16|||||ON angle advance<br>amount F (digit)|S4 ON angle advance amount <<br>S5 ON advance amount <br>resolution/2<br>Under the following condition*2|
|17|||||OFF angle advance<br>amount F (digit)|S4 OFF angle advance amount <<br>S5 OFF advance amount <br>resolution/2<br>Under the following condition*2|
|18||||S6|Rotation speed g (rpm)|S5 rotation speed < S6 rotation<br>speed 1000 rpm|
|19|||||ON angle advance<br>amount G (digit)|S5 ON angle advance amount <<br>S6 ON advance amount <br>resolution/2<br>Under the following condition*2|
|20|||||OFF angle advance<br>amount G (digit)|S5 OFF angle advance amount <<br>S6 OFF advance amount <br>resolution/2<br>Under the following condition*2|

*1 This indicates the array of the unused input label.
*2 When the individual automatic angle advance function is specified, set the angle advance amount so that it is 1 digit or more away from

Y20

Y20

|revious ON/OFF.|||||
|---|---|---|---|---|
||OFF<br>angle advance<br>amount|||OFF<br>angle advance<br>amount|
|ON<br>angle<br>advance<br>amount|||||
|ON<br>angle<br>advance<br>amount||OFF<br>angle advance<br>amount|ON<br>angle<br>advance<br>amount||
|ON<br>angle<br>advance<br>amount|||||
|ON<br>angle<br>advance<br>amount|||||

1 digit
or more

When the individual
automatic angle advance
function is not used

When the individual
automatic angle advance
function is used

1 digit
or more

1 digit
or more

0 degrees 359 degrees

3 SPECIFICATION
###### 16 3.1 Details of the FB Library

<!-- page: 19 -->
G

F

E

D

C

B

A

###### **3**

planation of angle advance S0 S1 S2 S3 S4 S5 S6 S5 S4 S3 S2 S1 S0

a b c d e f g Rotation speed (r/min)

- Automatic angle advance function

In accordance with the rotation speed of the encoder, this function executes the ON/OFF operation faster by the applied

arbitrary angle amount (angle advance amount) than the set angle.

By using this function, the mechanical operation delay that occurs during the high-speed rotation can be compensated.

 Configure the automatic angle advance function setting in 7 steps from S0 to S6 and set the value of each rotation speed (a

to g) and angle advance amount (A to G).

 When the rotation speed is 0 (initial value), the angle advance amount is treated as zero.

 Set S0 to S6 in ascending order of rotation angle. (S0 < S1 < ... < S6)

 The rotation speed and ON angle advance amount set in i_u21AngleAdvFuncSet (Angle advance function setting) are

applied in common to cam output numbers 0 to 15 (16 points).

- Individual automatic angle advance function

This function performs the output ON/OFF operation faster than the angle set as the desired angle (angle advance amount)

according to the rotation speed of the encoder.

Since the angle advance can be set for ON and OFF of the output separately, a minor delay in the mechanical operation that

occurs during the high-speed rotation can be compensated.

 The rotation speed and ON/OFF angle advance amount set in i_u21AngleAdvFuncSet (Angle advance function setting) are

applied to cam output numbers 0 to 3 (4 points).

 Configure the individual automatic angle advance function setting in 7 steps from S0 to S6 and set the value of each rotation

speed (a to g) and angle advance amount (A to G).

 When the rotation speed is 0 (initial value), the angle advance amount is treated as zero.

 Set S0 to S6 in ascending order of rotation angle. (S0 < S1 < ... < S6)

3 SPECIFICATION
###### 3.1 Details of the FB Library 17

<!-- page: 20 -->
 **Output label**

**Description**

OFF: The execution command is off.

setting is completed normally.

the FB.

|Name|Variable name|Data type|Default<br>value|
|---|---|---|---|
|Execution status|o_bENO|Bit|OFF|
|Normal<br>completion|o_bOK|Bit|OFF|
|Error completion|o_bErr|Bit|OFF|
|Error code|o_uErrId|Word [Unsigned]/Bit<br>string [16-bit]|0|

 **External public label**

|No.|Name|Variable name|Data type|Default<br>value|Description|
|---|---|---|---|---|---|
|None||||||

 **Global label**
Refer to Page 26 Global Labels.

**Function overview**

|**Item**|**Description**||
|---|---|---|
|Applicable hardware and<br>software|Target CPU module|FX5U/FX5UC CPU module|
|Applicable hardware and<br>software|Applicable engineering tool|GX Works3 Version 1.050C or later|
|Programming language|Ladder||
|Number of basic steps|1,559 step<br>The number of FB steps integrated in the program varies depending on the CPU module used, the input/output definition, and the<br>setting options of GX Works3. For the option settings of GX Works3, refer to theGX Works3 Operating Manual.||
|Used label amount|Label<br>2.15 K point [WORD]<br>Latch label<br>0 K point [WORD]<br>The number of the label used amount integrated in the program varies depending on the device specified as a parameter and the<br>setting options of GX Works3. For the option settings of GX Works3, refer toGX Works3 Operating Manual.||
|Function description|(1) The following operations are performed by turning on i_bEN (Execution command).<br>• i_u21AngleAdvFuncSet (Angle advance function setting) is stored in st4CamAngleAdvFunc (Angle advance function setting) of<br>M+Global_FX5CPU_CamCtrLatch (Setting data of 3CH (Latch data)). After the processing is complete, o_bOK (Normal<br>completion) turns on.<br>(2) By turning off i_bEN (Execution command), the FB is stopped and the processing is not performed.<br>(3) When the setting value of i_uCh (Channel number) is out of range, o_bErr (Error completion) turns on, the error code 100<br>(hexadecimal) is stored in o_uErrId (Error code), and FB processing stops.<br>For details of the error code, refer toPage 20 Error code.<br>(4) When the setting value of i_uCamNo (Cam output number) is out of range, o_bErr (Error completion) turns on, the error code<br>102 (hexadecimal) is stored in o_uErrId (Error code), and FB processing stops.<br>For details of the error code, refer toPage 20 Error code.<br>(5) When the setting value of i_u21AngleAdvFuncSet (Advance angle function setting) is not S0 < S1 < ... < S6, or the setting is<br>"resolution/2" or more, o_bErr (Error completion) turns on, the error code 105 (hexadecimal) is stored in o_uErrId (Error code),<br>and FB processing stops.<br>For details of the error code, refer toPage 20 Error code.||
|FB compiling method|Macro type||
|FB operation type|Pulsed execution (1 scan execution type)||
|Application example|Refer toPage 33 Program Example.||

3 SPECIFICATION
###### 18 3.1 Details of the FB Library

<!-- page: 21 -->
###### **3**

|Item|Description|
|---|---|
|Timing chart|[When operation completes without error]<br>[When an error occurs]<br>i_bEN (Execution command)<br>o_bErr (Error completion)<br>o_uErrId (Error code)<br>u63AngleAdvFuncSet<br>(Angle advance function setting)<br>o_bENO (Execution status)<br>o_bOK (Normal completion)<br>i_u21AngleAdvFuncSet<br>(Angle advance function setting)<br>Data<br>0<br>Setting data<br>i_bEN (Execution command)<br>o_bErr (Error completion)<br>o_uErrId (Error code)<br>u63AngleAdvFuncSet<br>(Angle advance function setting)<br>o_bENO (Execution status)<br>o_bOK (Normal completion)<br>i_u21AngleAdvFuncSet<br>(Angle advance function setting)<br>Data<br>0<br>Error code<br>0<br>Not executed|

3 SPECIFICATION
###### 3.1 Details of the FB Library 19

<!-- page: 22 -->
|Item|Description|
|---|---|
|Restrictions and<br>precautions|(1) This FB does not include error recovery processing. Program the error recovery processing separately in accordance with the<br>required system operation.<br>(2) This FB uses M+Global_FX5CPU_CamCtrLatch (Setting data of 3CH (Latch data)).<br>(3) The cam output table setting must be completed before the execution of this FB, as the ON/OFF advance angle amount is<br>judged from the maximum value of the ON/OFF advance angle amount set byPage 10 M+CamCtr_CamOutputTable_F<br>(Cam output table setting).<br>(4) The following shows the number of calls per channel of this FB.<br>• Automatic angle advance: Once for cam output numbers 0 to 15 (16 points) in common<br>• Individual advance angle: Up to 4 times for cam output numbers 0 to 3 (4 points)<br>(5) Turn off i_bEN (Execution command) after o_bOK (Normal completion) or o_bErr (Error completion) is turned on. By turning off<br>i_bEN (Execution command), o_bOK (Normal completion) and o_bErr (Error completion) are turned off and o_uErrId (Error<br>code) is cleared to 0.<br>(6) When o_bErr (Error completion) is turned on, the values set in the input label are not reflected and thus the settings remains<br>the same as before the FB execution.<br>(7) Using the FB in a program that is to be executed only once, such as a subroutine program or a FOR-NEXT loop, has a problem<br>that i_bEN (Execution command) can no longer be turned off and normal operation is not possible; Always use the FB in a<br>program that is capable of turning off i_bEN (Execution command).<br>(8) This FB requires the configuration of the ladder for every input label. Set the global label as necessary.<br>(9) Do not perform operation in a direction opposite to the rotation direction (i_bRotateDirection) set inPage 10<br>M+CamCtr_CamOutputTable_F (Cam output table setting) during operation of this FB.<br>(10)During low-speed rotation in which an encoder value does not change for 50 ms or more, rotation speed may be calculated as<br>0 rpm.<br>(11)During high-speed rotation, rotation speed may not be calculated properly.<br>(12)The capacity of the latch label must be 5.03 KB or more for using this FB.|
|Relevant manual|• MELSEC iQ-F FX5S/FX5UJ/FX5U/FX5UC User's Manual (Hardware)<br>• MELSEC iQ-F FX5 User's Manual (Application)<br>• MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks)<br>• MELSEC iQ-F FX5 Programming Manual (Program Design)<br>• GX Works3 Operating Manual|
|Performance value|(1) When automatic angle advance is set: 52 ms<br>(2) When individual automatic angle advance is set: 52 ms<br>(3) When automatic angle advance is cleared: 420s|

**Error code**

|**Error code**<br>**(hexadecimal)**|**Description**|**Action**|
|---|---|---|
|100H|The setting value of i_uCh (Channel number) is out of range.|Review and correct the setting and then execute the FB again.|
|102H|The setting value of i_uwCamNo (Cam output number) is out of<br>range.|Review and correct the setting and then execute the FB again.|
|105H|The setting value of i_u21AngleAdvFuncSet (Angle advance<br>function setting) is out of range.|Review and correct the setting and then execute the FB again.|

**FB version upgrade history**

|**Version**|**Date**|**Description**|
|---|---|---|
|00A|January 2019|First edition|

**Note**

This chapter includes information related to the function block.

It does not include information on restrictions of use such as combination with modules or programmable controller CPUs.

Please make sure to read user's manuals for the corresponding products before using the products.

3 SPECIFICATION
###### 20 3.1 Details of the FB Library

<!-- page: 23 -->
###### **M+CamCtr_CamOutput_F (Cam output)**

**Name**

M+CamCtr_CamOutput_F

**Overview**

###### **3**

|**Item**|**Description**|
|---|---|
|Function overview|Turns on and off the cam output according to the input angle (count value).|
|Symbol|i_bEN<br>B<br>:<br>o_uErrId<br>UW<br>:<br>M+CamCtr_CamOutput_F<br>o_bErr<br>B<br>:<br>o_bOK<br>B<br>:<br>o_bENO<br>B<br>:<br>i_b48CamOutputNo<br>B<br>:<br>i_uCh<br>UW :<br>(1)<br>(5)<br>(6)<br>(7)<br>(8)<br>(2)<br>(3)<br>i_uCounterValue<br>UW :<br>(4)<br>(9)<br>o_b48CamOutput<br>B<br>:<br>(10):  pbo_uRevolvingSpeed|

**Label**

 **Input label**

|No.|Name|Variable name|Data type|Setting range|Description|
|---|---|---|---|---|---|
|(1)|Execution<br>command|i_bEN|Bit|ON, OFF|ON: The FB is activated.<br>OFF: The FB is not activated.|
|(2)|Channel number|i_uCh|Word [Unsigned]/<br>Bit string [16-bit]|1 to 3|Set the channel to be used.|
|(3)|Cam output<br>number|i_b48CamOutputNo|Bit (0..47)|ON, OFF|Set the cam output number to be<br>enabled.<br>ON: The cam output is enabled.<br>OFF: The cam output is stopped.|
|(4)|Current value|i_uCounterValue|Word [Unsigned]/<br>Bit string [16-bit]|0 to [Global label]<br>M+Global_FX5CPU_CamCtrLatch: uResolution|Input the current position<br>provided by the encoder.<br>Input a value converted from<br>Gray code to binary.<br>The upper limit is i_uResolution<br>(Resolution) set in<br>M+CamCtr_CamOutputTable_F<br>(Cam output table setting).|

 **Output label**

|No.|Name|Variable name|Data type|Default value|Description|
|---|---|---|---|---|---|
|(5)|Execution status|o_bENO|Bit|OFF|ON: The execution command is on.<br>OFF: The execution command is off.|
|(6)|Normal<br>completion|o_bOK|Bit|OFF|When this label is on, it indicates that the cam output control<br>is in progress.|
|(7)|Error completion|o_bErr|Bit|OFF|When this label is on, it indicates that an error has occurred in<br>the FB.|
|(8)|Error code|o_uErrId|Word [Unsigned]/<br>Bit string [16-bit]|0|The error code that occurred in the FB is stored.|
|(9)|Cam output|o_b48CamOutput|Bit (0..47)|OFF|The cam output enabled by i_b48CamOutputNo (Cam output<br>number) is turned on or off by comparing the cam output data<br>set in i_uCounterValue (Current value) and<br>M+CamCtr_CamOutputTable_F (Cam output table setting).|

3 SPECIFICATION
###### 3.1 Details of the FB Library 21

<!-- page: 24 -->
 **External public label**

|Name|Variable name|Data type|Default value|
|---|---|---|---|
|Rotation speed|pbo_uRevolvingSpeed|Word [Unsigned]/<br>Bit string [16-bit]|0|

 **Global label (using latch label)**
Refer to Page 26 Global Labels.

**Function overview**

(Unit: rpm)

|**Item**|**Description**||
|---|---|---|
|Applicable hardware and<br>software|Target CPU module|FX5U/FX5UC CPU module|
|Applicable hardware and<br>software|Applicable engineering tool|GX Works3 Version 1.050C or later|
|Programming language|Ladder||
|Number of basic steps|1,555 step<br>The number of FB steps integrated in the program varies depending on the CPU module used, the input/output definition, and the<br>setting options of GX Works3. For the option settings of GX Works3, refer to theGX Works3 Operating Manual.||
|Used label amount|Label<br>2.34 K point [WORD]<br>Latch label<br>0 K point [WORD]<br>The used label amount integrated in the program varies depending on the device specified as a parameter and the option settings<br>of GX Works3. For the option settings of GX Works3, refer to theGX Works3 Operating Manual.||
|Function description|(1) By turning on i_bEN (Execution command), o_bOK (Normal completion) is turned on when the specified input label is in the<br>setting range.<br>(2) When i_bEN (Execution command) is turned off, o_b48CamOutput (Cam output) is all off and the FB stops.<br>(3) The cam output data at the position of i_dCounterValue (Current value) is output to the specified o_b48CamOutput (Cam<br>output) as follows.<br>• Only the number that is set to ON in i_b48CamOutputNo (Cam output number) is the cam output control target. (When this label<br>is off, the cam output is always off.)<br>• The speed*1 is calculated from the difference between the previous current value and present current value. The cam output<br>data after ON angle advance amount / OFF angle advance amount that is set in st4AngleAdvFunc (Angle advance function<br>setting) from i_dCounterValue (Current value) is output to o_b48CamOutput (Cam output).<br>o_b48CamOutput (Cam output) of each i_uCh (Channel number) is independent.<br>(4) The calculated speed is stored in pbo_uRevolvingSpeed (Rotation speed).<br>(5) When the setting value of i_uCh (Channel number) is out of range, o_bErr (Error completion) turns on, the error code 100<br>(hexadecimal) is stored in o_uErrId (Error code), and FB processing stops.<br>For details of the error code, refer toPage 25 Error code.<br>(6) When the input value of i_uCounterValue (Current value) is out of range, o_bErr (Error completion) turns on, the error code 101<br>(hexadecimal) is stored in o_uErrId (Error code), and FB processing stops.<br>For details of the error code, refer toPage 25 Error code.||
|FB compiling method|Macro type||
|FB operation type|Real-time execution||
|Application example|Refer toPage 33 Program Example.||

3 SPECIFICATION
###### 22 3.1 Details of the FB Library

<!-- page: 25 -->
|Item|Description|
|---|---|
|Timing chart|[When operation completes without error]<br>[When an error occurs]<br>i_bEN (Execution command)<br>o_uErrId (Error code)<br>o_bENO (Execution status)<br>o_bErr (Error completion)<br>o_bOK (Normal completion)<br>o_b48CamOutput<br>(Cam output)<br>0<br>0<br>Output data<br>0<br>i_bEN (Execution command)<br>o_uErrId (Error code)<br>o_bENO (Execution status)<br>o_bErr (Error completion)<br>o_bOK (Normal completion)<br>o_b48CamOutput<br>(Cam output)<br>0<br>0<br>Error code<br>0|

3 SPECIFICATION
###### 3.1 Details of the FB Library 23

###### **3**

<!-- page: 26 -->
|Item|Description|
|---|---|
|Restrictions and<br>precautions|(1) Set the program capacity of the CPU parameter to 64000 steps to use this FB library. If it is set to 128000 steps, the operation<br>may not be performed normally.<br>(2) This FB does not include error recovery processing. Program the error recovery processing separately in accordance with the<br>required system operation.<br>(3) This FB uses M+Global_FX5CPU_CamCtr (Output data of 3CH (Unlatched data)) and M+Global_FX5CPU_CamCtrLatch<br>(Setting data of 3CH (Latch data)).<br>The operations are not guaranteed in the following cases.<br>• When output is ON for the cam output channel or cam output number that has not been set in the cam output table setting or<br>automatic angle advance function FB<br>• When M+Global_FX5CPU_CamCtr or M+Global_FX5CPU_CamCtrLatch is changed in the user program<br>(4) Do not change i_uCh (Channel number) during operation of this FB. Do not perform multiple calls of this FB simultaneously for<br>the same channel number.<br>(5) Turn off i_bEN (Execution command) after o_bOK (Normal completion) or o_bErr (Error completion) is turned on. By turning off<br>i_bEN (Execution command), o_bOK (Normal completion) and o_bErr (Error completion) are turned off and o_uErrId (Error<br>code) is cleared to 0.<br>(6) This FB is recommended to be used in the 1 ms interrupt program.<br>When this FB is used in the main program, it may not operate normally. Do not enable the multiple interruptions. Otherwise,<br>this FB may not be processed in 1 ms cycles and may not operate normally.<br>(7) Since the speed is calculated from the change of the current value in 1 ms cycles, the angle advance function setting does not<br>operate correctly when the interrupt cycle becomes 1 ms or more due to interruption prohibition or multiple interruptions.<br>Also, when the operation is suddenly started after a long interval of stop (the current value input from the encoder has not<br>changed), the advance angle amount decreases since the rotation speed is detected slowly for 1 ms after stop at a maximum.<br>(8) pbo_uRevolvingSpeed (Rotation speed) is calculated on the basis of i_bRotateDirection (Rotation direction) set inPage 10<br>M+CamCtr_CamOutputTable_F (Cam output table setting). When the rotation is judged as opposite to i_bRotateDirection<br>(Rotation direction), pbo_uRevolvingSpeed (Rotation speed) outputs 0 rpm.<br>(9) When the rotation speed is more than 1000 rpm, the value of pbo_uRevolvingSpeed (Rotation speed) and cam output may not<br>operate normally.<br>(10)When the following functions are used, the speed calculation may not operate correctly since the functions affect the<br>interruption of the 1 ms cycle.<br>• Serial communication function<br>• User fixed cycle interrupt function<br>• High-speed input and output function<br>• Positioning function<br>• High-speed comparison function (High-speed comparison table, multipoint output high-speed comparison)<br>(11)The response of cam output delays during execution ofPage 10 M+CamCtr_CamOutputTable_F (Cam output table<br>setting).<br>(12)The response of camp output delays during execution ofPage 15 M+CamCtr_AngleAdvFunc_F (Automatic angle<br>advance function setting).<br>(13)SM8099 and SD8099 are used for the high-speed ring counter. Do not change them in a user program.<br>(14)This FB requires the configuration of the ladder for every input label.<br>(15)The capacity of the latch label must be 5.03 KB or more for using this FB.|
|Relevant manual|• MELSEC iQ-F FX5S/FX5UJ/FX5U/FX5UC User's Manual (Hardware)<br>• MELSEC iQ-F FX5 User's Manual (Application)<br>• MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks)<br>• MELSEC iQ-F FX5 Programming Manual (Program Design)<br>• GX Works3 Operating Manual|
|Performance value|(1) Without angle advance: 195s<br>(2) With angle advance, without speed calculation: 195s<br>(3) With angle advance and speed calculation: 195s|

3 SPECIFICATION
###### 24 3.1 Details of the FB Library

<!-- page: 27 -->
*1 The speed is calculated by using the high-speed ring counter (SD8099) under the following conditions, and the calculation result is
displayed in [External public label] rotation speed.
1) The value of the high-speed ring counter (SD8099) is stored every 1 ms from i_bEN (Execution command) on.
2) The value of [input label] current value is stored every 1 ms from i_bEN (Execution command) on.
3) The latest 48 values in 1) and 2) are used for speed calculation. When 48 values do not exist, the speed is not calculated and the
rotation speed will be 0 rpm.
4) Among the latest 48 values in 1) and 2), the 1st and 48th values are used for the calculation. The following formula is applied to the
calculation.
Travel distance is calculated from the difference between 1st and 48th values of 1), and elapsed time is calculated from the difference
between 1st and 48th values of 2).

Number of repeated rotations per minute

Rotation speed

(Unit: rpm)

=  600000  ×

(Unit: 0.1 ms)

One minute Distance of one rotation

###### **3**

Resolution

Travel distance

Elapsed time

(Unit: 0.1 ms)

÷

    - The speed rounded to unit is stored in the [external public label] rotation speed.

5) During low-speed rotation, the current value does not change and thus the rotation speed is 0 rpm.
In this FB, rotations are regarded as low-speed rotation when the 1st and 48th current values are the same.

**Error code**

|**Error code**<br>**(hexadecimal)**|**Description**|**Action**|
|---|---|---|
|100H|The setting value of i_uCh (Channel number) is out of range.|Review and correct the setting and then execute the FB again.|
|101H|The setting value of i_uCounterValue (Current value) is out of<br>range.|Review and correct the setting and then execute the FB again.|

**FB version upgrade history**

**Note**

This chapter includes information related to the function block.

It does not include information on restrictions of use such as combination with modules or programmable controller CPUs.

Please make sure to read user's manuals for the corresponding products before using the products.

3 SPECIFICATION
###### 3.1 Details of the FB Library 25

<!-- page: 28 -->
## **3.2 Global Labels**

The following global labels are used in each FB.

The global labels are used in each FB processing. Do not change data.

**Global label configuration**

CH1

CH2

CH3

|M+Global_FX5CPU_CamCtr||
|---|---|
|uSemaphore<br>(Synchronization flag)||
|unCamOutput<br>(Cam output data)|Current value 0|
|unCamOutput<br>(Cam output data)|Current value 1|
|unCamOutput<br>(Cam output data)|Current value 2|
|unCamOutput<br>(Cam output data)|Current value 3|
|unCamOutput<br>(Cam output data)|• • •|
|unCamOutput<br>(Cam output data)|Current value 2047|

|STEP0|Rotation speed<br>ON angle advance amount<br>OFF angle advance amount|Rotation speed|
|---|---|---|
|STEP1||ON angle advance amount|
|STEP2||OFF angle advance amount|
|STEP3|||
|STEP4|||
|STEP5|||
|STEP6|||

**Unlatched size**

|**Date name**|**Variable name**|**Data type**|**Size (word)**||**Total**|
|---|---|---|---|---|---|
|Synchronization flag|uSemaphore|Word|3CH 1 word|3 words|18,435 words<br>(36,870 bytes)|
|Cam output data|unCamOutput|Word|3CH 3 words 2048 points|18,432 words||

**Latch size**

|**Date name**|**Variable name**|**Data type**|**Size (word)**||**Total**|
|---|---|---|---|---|---|
|Resolution|uResolution|Word|3CH 1 word|3 words|2,574 words<br>(5,148 bytes)|
|Rotation direction|bRotateDirection|Bit|3CH 1 word|3 words||
|Angle advance function<br>selection|bAutoOrIndividual|Bit||||
|Control angle status|b48CamCtrAngle|Bit|3CH 3 words|9 words||
|Control angle data|st48CamCtrAngle|Structure|3CH 48 structures 8<br>arrays 2 words|2,304 words||
|Angle advance function<br>setting status|b4CamAngleAdvFunc|Bit|3CH 1 word|3 words||
|Angle advance function<br>setting data|st4CamAngleAdvFunc|Structure|3CH 4 structures 7 arrays<br> 3 words|252 words||

3 SPECIFICATION
###### 26 3.2 Global Labels

<!-- page: 29 -->
#### **SETTING PARAMETERS**
# **4**

For the fixed cycle interrupt and high-speed counter, set parameters with GX Works3.
## **4.1 Setting the Fixed Cycle**

Set the interrupt program of the 1 ms cycle internal timer.
_**1.**_ Select [Add New Data] from Navigation window  [Program]  [Fixed Scan] and create the fixed scan program.

The fixed scan program is registered in interrupt pointer I31.

4 SETTING PARAMETERS
###### 4.1 Setting the Fixed Cycle 27

###### **4**

<!-- page: 30 -->
_**2.**_ Select "Interrupt Settings" from Navigation window  [Parameter]  [FX5UCPU]  [CPU Parameter].

_**3.**_ Set the fixed cycle interval of I31 in "Interrupt Setting from Internal Timer" to "1 ms".

4 SETTING PARAMETERS
###### 28 4.1 Setting the Fixed Cycle

<!-- page: 31 -->
#### **WIRING**
# **5**

The following shows a wiring example for CPU module, an encoder, and a device.

Gray code signal, etc.

(1) FX5U CPU module

|No.|Device|Remarks|
|---|---|---|
|(1)|FX5U/FX5UC CPU module|The input number of X20 or later and output number of Y20 or later are recommended.*1|
|(2)|Absolute encoder|Resolution: 2048<br>Output format: sink output|
|(3)|Device controlled by cam output FB||

||V 24V|20|21|22|23|24|25|26|27|28|29|210|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|0<br>S/S|V<br>24V|X20|X21|X22|X23|X24|X25|X26|X27|X30|X31|X32|

*1 When the filter is used in the input terminal, one-fourth of the constant is added as the difference (delay). Set the input response time
(digital filter setting value) to "None". For the setting method, refer to MELSEC iQ-F FX5 User's Manual (Application).

###### 5 WIRING 29

###### **5**

<!-- page: 32 -->
#### **MEMO**

###### 30 5 WIRING

<!-- page: 33 -->
#### **CREATING PROGRAMS**
# **6**
## **6.1 Library Registration Procedure**

_**1.**_ Select the library tag in the "Element Selection" window. Click the "Register to Library List" icon and select "Register

Library...".

_**2.**_ The "Register Library to Library List" window appears. Select "M+CamCtr_F.mslm" and click the [Open] button.

_**3.**_ The imported FB is displayed in the "Element Selection" window.

6 CREATING PROGRAMS
###### 6.1 Library Registration Procedure 31

###### **6**

<!-- page: 34 -->
## **6.2 Arranging the FB**

_**1.**_ Select the FB from the "Element Selection" window and arrange it.

_**2.**_ Enter the execution commands and setting of the FB.
_**3.**_ Assign the devices which will store the execution completion state and error codes of the FB.

6 CREATING PROGRAMS
###### 32 6.2 Arranging the FB

<!-- page: 35 -->
## **6.3 Program Example**

In the program example, two absolute encoders are used, each treated as CH1/CH2, to control Y devices.

treated as the home position in the program.

according to the encoder rotation speed.

6 CREATING PROGRAMS
###### 6.3 Program Example 33

|Absolute encoder resolution|Output|
|---|---|
|2048|Y0, Y1|
|360|Y100|

###### **6**

<!-- page: 36 -->
###### **CH1 program example**

Control is performed so that the absolute encoder home position plus 30 is treated as the home position of the device.

Encoder Device
home position home position

Axis

+30 der

An absolute encoder resolution of 2048 is converted so as to be treated as 360 in the program for easy-to-understand control

angles, and the Y devices are controlled as follows.

The values in parentheses are the values when the resolution is 2048.

Y0

Y1

0° 45° (256) 135° (768) 225° (1280) 270° (1536)

0° 90° (512) 180° (1024)

Wire the absolute encoder to X20 through X32.

The program performs the following operations.
_**1.**_ Execution of 0 degree offset
_**2.**_ Execution of the cam output table setting ( Page 10 M+CamCtr_CamOutputTable_F (Cam output table setting))
_**3.**_ Execution of the cam output ( Page 21 M+CamCtr_CamOutput_F (Cam output))

    - Devices used

|Device|Description|
|---|---|
|D100|Offset value storage device|
|M5, M200|Execution command|
|M6|Rotation direction|
|M7|Table data clear|
|M8|Table data set|
|M10, M210|Execution status|
|M11, M211|Normal completion|
|M12, M212|Error completion|
|D0|Channel number|
|D1|Cam output number|
|D2|Resolution|
|D10, D210|Error code|
|D20|Current angle (Gray code)|
|D21|Current angle (BIN 16-bit)|
|D200|Current value|
|D1000, D1001|Control angle|
|Y20|Cam output status|

6 CREATING PROGRAMS
###### 34 6.3 Program Example

<!-- page: 37 -->
**0 degree offset program**

Set the offset value in D100, which considers the CH1 encoder home position plus 30 as the home position of the device.

**Cam output table setting program**

Set the following contents using M+CamCtr_CamOutputTable_F (Cam output table setting).

- Set the rotation direction to forward.

- Set table data clear to off in order to prevent clearing cam output table data before the setting.

- In this program example, set i_bTableDataSet (Table data set) to off not to develop the cam output table from the control

angle table of the global label.

- Set i_u16AngleSet (Control angle: Output ON/OFF angle of STEP 0 to STEP 7) in i_uCamNo (Cam output number) 0 and

1. Cam output number 0 is the setting for controlling Y0, and cam output number 1 is the setting for controlling Y1.

- Set i_uResolution (Resolution) to 360.
_**1.**_ Clear the interrupt disable state.

_**2.**_ Set the rotation direction to forward, table data clear to off, and table data set to off.

6 CREATING PROGRAMS
###### 6.3 Program Example 35

###### **6**

<!-- page: 38 -->
_**3.**_ Set the control angle data of CH1. The following shows examples of setting cam output numbers 0 and 1.

    - Cam output number 0 (Y0)

STEP 0: Output ON angle = 45, Output OFF angle = 135

STEP 1: Output ON angle = 225, Output OFF angle = 270

0 45 (256) 135 (768) 225 (1280) 270 (1536) 359 (2047)

STEP0

STEP1

Cam output data
(unCamOutput)

6 CREATING PROGRAMS
###### 36 6.3 Program Example

<!-- page: 39 -->
- Cam output number 1 (Y1)

STEP 0: Output ON angle = 90, Output OFF angle = 180

0 90 (512) 180 (1024) 359 (2047)

STEP0

Cam output data
(unCamOutput)

6 CREATING PROGRAMS
###### 6.3 Program Example 37

###### **6**

<!-- page: 40 -->
_**4.**_ Set the cam output table by turning on i_bEN (Execution command).

6 CREATING PROGRAMS
###### 38 6.3 Program Example

<!-- page: 41 -->
**Cam output program**

M+CamCtr_CamOutput_F (Cam output) controls the Y devices according to the value of encoder CH1.

Arrange this FB in the 1 ms interrupt processing. (Describe it in the fixed scan execution type program.)

The program example uses the following labels to control Y0 and Y1.

|Date type|Class|
|---|---|
|Bit (0..47)|VAR|
|Bit (0..47)|VAR|

 **Concept of the program that controls Y devices**
_**1.**_ Setting cam output numbers to be controlled by the cam output FB

_**2.**_ Outputting a cam output number for on/off from the FB according to the current value entered from the encoder

###### **6**

[b48_CH1_CamNo]

[Current value]

_**3.**_ Reflecting the control details output from the FB to Y device

|Cam output number|Description|
|---|---|
|b48_CH1_CamOutput [0]|Reflected to Y0|
|b48_CH1_CamOutput [1]|Reflected to Y1|
|b48_CH1_CamOutput [2]|As it is set to disabled, no program required|
|||

6 CREATING PROGRAMS
###### 6.3 Program Example 39

<!-- page: 42 -->
 **Program example**
_**1.**_ Set cam output numbers 0 and 1 to enabled.

_**2.**_ Read the current value of the encoder.

Refresh the status of the X terminal for 11 bits as the resolution is 2048.

_**3.**_ Convert the gray code data that is output from the encoder to BIN 16-bit data.

_**4.**_ Add (subtract) the offset value D100 saved in the 0 degree offset program to offset the current angle.

_**5.**_ Convert the resolution to the specified resolution.

This program example performs calculation with an encoder resolution of 2048 and a resolution of 360 for the cam output

program.

Current angle = Encoder current angle  360  2048 [*1]

*1 Convert (round down) the real number to an integer.

6 CREATING PROGRAMS
###### 40 6.3 Program Example

<!-- page: 43 -->
_**6.**_ Turn on i_bEN (Execution command) in the main scan processing to start the cam output.

_**7.**_ Reflect the cam output status set by the cam output FB to Y device to refresh it.

6 CREATING PROGRAMS
###### 6.3 Program Example 41

###### **6**

<!-- page: 44 -->
###### **CH2 program example**

Control is performed so that the absolute encoder home position is treated as the home position of the device.

The Y device is controlled according to the current value of the absolute encode as follows.

0° 45° 135° 180° 315° 359°

Y100

The rotation speed is calculated from the value entered from the absolute encoder [*1], and the correction process is performed

to add the value to the current value according to the speed as follows.

*1 The rotation speed is calculated with the M+CamCtr_CamOutput_F (Cam output) FB.

20

10

S1 S0

0 5 10

Rotation speed (r/min)

Wire the absolute encoder to X40 through X52.

The program performs the following operations.
_**1.**_ Execution of the cam output table setting ( Page 10 M+CamCtr_CamOutputTable_F (Cam output table setting))
_**2.**_ Execution of the automatic angle advance function setting ( Page 15 M+CamCtr_AngleAdvFunc_F (Automatic angle

advance function setting))
_**3.**_ Execution of the cam output (Page 21 M+CamCtr_CamOutput_F (Cam output))

    - Devices used

|Device|Description|
|---|---|
|M305, M352, M400|Execution command|
|M306|Rotation direction|
|M307|Table data clear|
|M308|Table data set|
|M310, M360, M410|Execution status|
|M311, M361, M411|Normal completion|
|M312, M362, M412|Error completion|
|M353|Angle advance function selection|
|M354|Angle advance function clear|
|D300, D350|Channel number|
|D301, D351|Cam output number|
|D302|Resolution|
|D310, D360, D410|Error code|
|D400|Current angle (Gray code)|
|D401|Current angle (BIN 16-bit)|
|D2000 to D2003|Control angle|
|D2100 to D2103|Angle advance function setting|

6 CREATING PROGRAMS
###### 42 6.3 Program Example

<!-- page: 45 -->
**Cam output table setting program**

Set the following contents using M+CamCtr_CamOutputTable_F (Cam output table setting).

- Set the rotation direction to forward.

- Set table data clear to off in order to prevent clearing cam output table data before the setting.

- In this program example, set i_bTableDataSet (Table data set) to off not to develop the cam output table from the control

angle table of the global label.

- Set i_u16AngleSet (Control angle: Output ON/OFF angle of STEP 0 to STEP 7) in i_uCamNo (Cam output number) 0. Cam

output number 0 is the setting for controlling Y100.

- Set i_uResolution (Resolution) to 360.
_**1.**_ Clear the interrupt disable state.

_**2.**_ Set the rotation direction to forward, table data clear to off, and table data set to off.

6 CREATING PROGRAMS
###### 6.3 Program Example 43

###### **6**

<!-- page: 46 -->
_**3.**_ Set the control angle data of CH2.

    - Cam output number 0 (Y100)

STEP 0: Output ON angle = 135, Output OFF angle = 180

STEP 1: Output ON angle = 315, Output OFF angle = 45

0 45 135 180 225 270 315 359

STEP0

STEP1

Cam output data
(unCamOutput)

6 CREATING PROGRAMS
###### 44 6.3 Program Example

<!-- page: 47 -->
_**4.**_ Set the cam output table by turning on i_bEN (Execution command).

**Automatic angle advance function setting program**

Set the following contents using M+CamCtr_AngleAdvFunc_F (Automatic angle advance function setting) for CH2.

- Configure the automatic angle advance setting in i_uCamNo (Cam output number) 0.

- In this program example, set i_bAngleAdvFuncClear (Angle advance function clear) to off not to clear the angle advance

function setting.
_**1.**_ Set the angle advance function selection to the automatic angle advance, and the angle advance function clear to off.

6 CREATING PROGRAMS
###### 6.3 Program Example 45

###### **6**

<!-- page: 48 -->
_**2.**_ Set the data of the automatic angle advance in i_u21AngleAdvFuncSet (Angle advance function setting).

Set the angle advance function setting data.

The following setting example shows when 10 is added to the current value of the encoder if the rotation speed is equal to or

higher than 5 r/min, and when 20 is added if it is equal to or higher than 10 r/min.

STEP 0: Speed = 5, Angle advance amount = 10

STEP 1: Speed = 10, Angle advance amount = 20

Rotation speed (r/min)

6 CREATING PROGRAMS
###### 46 6.3 Program Example

<!-- page: 49 -->
_**3.**_ Execute the angle advance function setting by turning on i_bEN (Execution command).

M+CamCtr_CamOutput_F (Cam output) controls Y devices according to the value of absolute encoder CH2.

Arrange this FB in the 1 ms interrupt processing. (Describe it in the fixed scan execution type program.)

The program example uses the following labels.

|Label name|Date type|Class|Description|
|---|---|---|---|
|b48_CH2_CamNo|Bit (0..47)|VAR|Sets cam output numbers to be enabled for CH2.|
|b48_CH2_CamOutput|Bit (0..47)|VAR|Stores the on/off results of enabled cam output numbers for CH2.|

 **Concept of the program that controls Y devices**
_**1.**_ Setting cam output numbers to be controlled by the cam output FB

|Cam output number|Description|
|---|---|
|b48_CH2_CamNo [0]|Enabled (ON)|
|b48_CH2_CamNo [1]|Enabled (ON)|
|b48_CH2_CamNo [2]|Disabled (OFF)|
|||

_**2.**_ Outputting a cam output number for on/off from the FB according to the current value entered from the encoder

###### **6**

[b48_CH2_CamNo]

[Current value]

_**3.**_ Reflecting the control details output from the FB to Y device

6 CREATING PROGRAMS
###### 6.3 Program Example 47

<!-- page: 50 -->
 **Program example**
_**1.**_ Set cam output number 0 to enabled.

_**2.**_ Read the current value of the encoder.

Refresh the status of the X terminal for 10 bits as the resolution is 360.

_**3.**_ Convert the gray code data that is output from the encoder to BIN 16-bit data, and subtract the remainder gray code [*1] .

*1 Regarding the absolute encoder that outputs a gray code, if the resolution is not a multiplier of 2, the remainder gray code needs to be
subtracted as follows. For information on subtracted values, check the specifications of the absolute encoder used.

|Resolution|Subtracted value|
|---|---|
|180|38|
|360|76|
|720|150|

_**4.**_ Turn on i_bEN (Execution command) in the main scan processing to start the cam output.

6 CREATING PROGRAMS
###### 48 6.3 Program Example

<!-- page: 51 -->
_**5.**_ Reflect the cam output status set by the cam output FB to Y device to refresh it.

###### **6**

6 CREATING PROGRAMS
###### 6.3 Program Example 49

<!-- page: 52 -->
#### **MEMO**

6 CREATING PROGRAMS
###### 50 6.3 Program Example

<!-- page: 53 -->
#### **INSTRUCTION INDEX**

**M**

M+CamCtr_AngleAdvFunc_F. . . . . . . . . . . . . . . 15
M+CamCtr_CamOutput_F . . . . . . . . . . . . . . . . . 21
M+CamCtr_CamOutputTable_F . . . . . . . . . . . . . 10

###### **I**

###### **51**

<!-- page: 54 -->
#### **MEMO**

###### **52**

<!-- page: 55 -->
#### **REVISIONS**

*The manual number is given on the bottom left of the back cover.

Japanese manual number: SH-082059-C

This manual confers no industrial property rights of any other kind, nor does it confer any patent licenses. Mitsubishi Electric Corporation cannot be held
responsible for any problems involving industrial property rights which may occur as a result of using the contents noted in this manual.

 2019 MITSUBISHI ELECTRIC CORPORATION

###### **53**

<!-- page: 56 -->
###### **54**

#### **INFORMATION AND SERVICES**

For further information and services, please contact your local Mitsubishi Electric sales office or representative.

Visit our website to find our locations worldwide.

MITSUBISHI ELECTRIC Factory Automation Global Website

Locations Worldwide

www.MitsubishiElectric.com/fa/about-us/overseas/
#### **TRADEMARKS**

The company names, system names, and product names mentioned in this manual are either registered trademarks or

trademarks of their respective companies.

In some cases, trademark symbols such as ' [] ' or ' [] ' are not specified in this manual.

SH(NA)-082060ENG-C

<!-- page: 57 -->


<!-- page: 58 -->
Manual number: SH(NA)-082060ENG-C

HEAD OFFICE: TOKYO BLDG., 2-7-3, MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310, JAPAN
NAGOYA WORKS: 1-14, YADA-MINAMI 5-CHOME, HIGASHI-KU, NAGOYA 461-8670, JAPAN

When exported from Japan, this manual does not require application to the
Ministry of Economy, Trade and Industry for service transaction permission.

Specifications subject to change without notice.
