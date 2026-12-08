---
doc_id: 8683cfadfc3a
source: 00_raw/17_PLCOPEN/document_76a22270e932.pdf
pages: 46
---

<!-- page: 1 -->
PLCopen
®
for efficiency in automation

Total number of pages: 46

PLCopen - Promotional Committee 2
–
Training

Application Examples for Motion Control
Porting “Function blocks for motion control” into OOP
Version 1.0 – Official Release

DISCLAIMER OF WARANTIES

THIS DOCUMENT IS PROVIDED ON AN “AS IS” BASIS AND MAY BE SUBJECT TO FUTURE ADDITIONS,
MODIFICATIONS, OR CORRECTIONS. PLCOPEN HEREBY DISCLAIMS ALL WARRANTIES OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING ANY WARRANTY OF MERCHANTABILITY OR FITNESS FOR
A PARTICULAR PURPOSE, FOR THIS DOCUMENT. IN NO EVENT WILL PLCOPEN BE RESPONSIBLE
FOR ANY LOSS OR DAMAGE ARISING OUT OR RESULTING FROM ANY DEFECT, ERROR OR
OMISSION IN THIS DOCUMENT OR FROM ANYONE’S USE OF OR RELIANCE ON THIS DOCUMENT.

Copyright © 2022 by PLCopen. All rights reserved.

Date: November 2, 2022

<!-- page: 2 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

##### **Application Example for Motion Control**

The following paper is a document created within the PLCopen Promotional Committee 2 – Training.

It summarizes the results of the PLCopen Promotional Committee meetings, containing contributions of its
members as well as external sources:

|Name|Company|
|---|---|
|John Dixon|ABB|
|Dominik Franz|ABB|
|Klaus Bernzen|Beckhoff|
|Wolfgang Doll|Codesys|
|Daniel Wall|Eaton|
|Anders Lekve Brandseth|Framo|
|Rene Simon|Hochschule Harz|
|Yves de la Broise|IntervalZero|
|Yo Takahashi|Mitsubishi Electric|
|Saele Beltrani|SACMI|
|Filippo Venturi|SACMI|
|Juliane Fischer|Technische Universität München|
|Georg Rempfler|Wyon|
|Eelco van der Wal|PLCopen|

#### **Change Status List:**

|Version<br>number|Date|Change comment|
|---|---|---|
|**V 0.1**|Sept 8, 2021|First version by Juliane Fischer, based on the video with Yves de la<br>Broise.|
|**V 0.1a**|Sept 10, 2021|Discussed in the webmeeting & commented|
|**V 0.2**|Sept 23|As result of the webmeeting Sept. 22. First doc version with template|
|**V 0.3**|Oct. 6, 2021|As a result of the webmeeting on Oct. 6|
|**V 0.4**|Dec. 17, 2021|Adding draft of the Axis interface|
|**V 0.5**|Feb. 11, 2022|Adding the OO example for warehousing|
|**V 0.51**|April 20, 2022|Intro reworked and discussed during the webmeeting|
|**V 0.52**|May 4, 2022|Open issue’s introduction resolved.|
|**V 0.53**|May 19, 2022|After webmeeting, adding multi-axes definitions and inclusion of 3rd <br>example.|
|**V 0.54**|June 15, 2022|As result from the input from Yves, adding of Part 4 and the webmeeting|
|**V 0.55**|June 29, 2022|With input from Juliane Fischer and webmeeting|
|**V 0.99**|June 30, 2022|Published as Release for Comments till August 31, 2022|
|**V 1.0**|Nov. 2, 2022|Published as Version 1.0 – Official Release|

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 2/46

<!-- page: 3 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**Contents**

**1** **INTRODUCTION TO THIS DOCUMENT ............................................................................. 6**
1.1. GOALS OF THIS WORKING GROUP ......................................................................................... 6

**2** **ELEMENTS OF THE OOP MOTION CONTROL LIBRARY ............................................ 7**
2.1. REFERENCES ........................................................................................................................ 7
2.2. COMMANDS .......................................................................................................................... 7
2.3. INTERFACE AXIS DEFINITION ................................................................................................ 7

**3** **COMMAND INTERFACE DEFINITIONS ........................................................................... 10**
3.1. BASE ITFCOMMAND ........................................................................................................... 10
_3.1.1._ _Properties ....................................................................................................................... 10_
_3.1.2._ _Methods .......................................................................................................................... 10_
3.2. ITFAXISCOMMAND : EXTENDS ITFCOMMAND .................................................................... 11
_3.2.1._ _Added Methods............................................................................................................... 11_
3.3. ITFCONTINUOUSAXISCOMMAND : EXTENDS ITFAXISCOMMAND ....................................... 11
_3.3.1._ _Added Properties ........................................................................................................... 11_
3.4. ITFSYNCHRONIZEDAXISCOMMAND : EXTENDS ITFAXISCOMMAND ................................... 11
_3.4.1._ _Added Properties ........................................................................................................... 11_

**4** **ITFCAMTABLE INTERFACE DEFINITION ..................................................................... 12**
4.1. METHODS ........................................................................................................................... 12

**5** **ITFAXIS INTERFACE DEFINITION ................................................................................... 13**
5.1. ENUMS ............................................................................................................................. 13
5.2. PROPERTIES ........................................................................................................................ 14
_5.2.1._ _Actual values .................................................................................................................. 14_
_5.2.2._ _Status .............................................................................................................................. 14_
5.3. METHODS ........................................................................................................................... 14
_5.3.1._ _Control ........................................................................................................................... 14_
_5.3.2._ _Single Axis Motion ......................................................................................................... 17_
_5.3.3._ _Multi-Axes Motion ......................................................................................................... 21_

**6** **WAREHOUSING EXAMPLE ................................................................................................ 24**
6.1. APPLICATION DESCRIPTION ................................................................................................ 24
6.2. FIRST PROGRAMMING EXAMPLE (USING FBS FROM PART 1) ............................................... 26
6.3. TIMING DIAGRAM ............................................................................................................... 27
6.4. CONVERSION TO OOP ........................................................................................................ 27

**7** **LABELING EXAMPLE ........................................................................................................... 30**
7.1. APPLICATION DESCRIPTION ................................................................................................ 30
7.2. PROGRAMMING EXAMPLE................................................................................................... 30
7.3. CONVERSION TO OOP ........................................................................................................ 31

**8** **EXAMPLE WITH CAM AND GEAR .................................................................................... 34**
8.1. APPLICATION DESCRIPTION ................................................................................................ 34
8.2. CLASSICAL PROGRAMMING EXAMPLE ................................................................................ 34
8.3. CONVERSION TO OOP ........................................................................................................ 35

**APPENDIX 1: PORTING “FUNCTIONS BLOCKS FOR MOTION CONTROL: PART 4-**
**COORDINATED MOTION” INTO OOP .................................................................................... 37**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 3/46

<!-- page: 4 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**1** **GOAL ......................................................................................................................................... 37**
1.1. COORDINATE INTERFACE ................................................................................................... 37
_1.1.1._ _Coordinate system property ........................................................................................... 37_
_1.1.2._ _Coordinate transformation ............................................................................................ 37_
1.2. SHORT OVERVIEW OF THE FUNCTION BLOCKS OF PART 4 .................................................. 37

**2** **COMMAND INTERFACE DEFINITIONS ........................................................................... 38**
2.1. ITFGROUPCOMMAND: EXTENDS ITFCOMMAND ................................................................. 38
_2.1.1._ _Added Methods............................................................................................................... 38_
2.2. ITFSYNCHRONIZEDGROUPCOMMAND : EXTENDS ITFGROUPCOMMAND ............................ 38
_2.2.1._ _Added Properties ........................................................................................................... 38_

**3** **COORDINATE INTERFACE DEFINITIONS ..................................................................... 39**
3.1. ITFGROUPPOSITION INTERFACE .......................................................................................... 39
_3.1.1._ _Properties ....................................................................................................................... 39_
3.2. ITFGROUPVELOCITY INTERFACE ........................................................................................ 39
_3.2.1._ _Properties ....................................................................................................................... 39_
3.3. ITFGROUPACCELERATION INTERFACE ................................................................................ 39
_3.3.1._ _Properties ....................................................................................................................... 39_
3.4. ITFPATH INTERFACE DEFINITION ........................................................................................ 39
_3.4.1._ _Methods .......................................................................................................................... 39_

**4** **ITFGROUP INTERFACE ....................................................................................................... 40**
4.1. ENUMS ............................................................................................................................. 40
4.2. PROPERTIES ........................................................................................................................ 40
_4.2.1._ _Actual values .................................................................................................................. 40_
_4.2.2._ _Status .............................................................................................................................. 40_
_4.2.3._ _Transform ....................................................................................................................... 40_
4.3. METHODS ........................................................................................................................... 41
_4.3.1._ _Transform ....................................................................................................................... 41_
_4.3.2._ _Control ........................................................................................................................... 42_
_4.3.3._ _Motion ............................................................................................................................ 43_
4.4. ITFAXIS EXTENSION ........................................................................................................... 46
_4.4.1._ _Added Methods............................................................................................................... 46_

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 4/46

<!-- page: 5 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**List of figures**
Project tree showing _ENUMS_, interfaces and _STRUCTS_ of the OOP Motion Control Library ... 9

Interface implemented by Classes returned by an a-synchronous method ................................. 10

ENUM AXIS_STATUS defining all the possible states of an axis............................................ 13

Overview of the warehousing example ....................................................................................... 24

First Program for warehousing example ..................................................................................... 26

Timing diagram for warehousing example ................................................................................. 27

Program example in OOP ........................................................................................................... 28

Timing Diagram of warehouse example implemented in OOP with legend .............................. 29

Labeling machine ........................................................................................................................ 30

Program example for labeling machine ................................................................................... 30

Variable declaration part of the main program ........................................................................ 31

Implementation part of the labeling example converted in OOP and implemented with a state
machine for each of the 2 axes ........................................................................................................................ 32

Timing diagram of labeling example with legend ................................................................... 33

Classical FBD implementation of a synchronization example with three drives .................... 34

Variable declaration part of the synchronization example’s main program ............................ 35

Implementation of the three drives (each with a state machine in ST) ................................... 36

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 5/46

<!-- page: 6 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **1 Introduction to this document**

With the published specification “Function blocks for motion control (formerly Part 1 and Part 2)”, the
PLCopen Task Force Motion Control provided a set of standardized Function Blocks to ease modularization
and reuse of motion control software. This document presents an object-oriented implementation of the
motion control specification, which can be combined with the set of procedural standard Function Blocks
(FBs). The general design of the proposed object-oriented (OO) implementation is a single _Axis Class_
implementing different functions as _Methods_ instead of formerly used multiple FBs. A benefit of the proposed
software design is the compatibility with procedural motion control FBs: The standard Motion Control
libraries can call the _Axis Class_ internally to combine both approaches in one application. Thus, the user of
the OO implementation needs not to be familiar with the detailed OO principles or language elements for
using it.

As common in object-oriented programming (OOP), an _interface_ is used to define the motion standard since
it describes how a _class_ is presented to the outside (sometimes including the behavior). More precisely, an
_interface_ is the definition of the functionalities that a _class_ may implement. The _class_ is the actual
implementation of the defined functionalities, including vendor-specific aspects. Correspondingly, this
document standardizes a motion _interface_ . For using this standard, an _axis class_ needs to be implemented,
which follows (“implements”) this standardized motion _interface_ . In short: the _interface_ defines the
functionalities, but not how they are implemented (their content), which is done vendor-specific in an axis
class.
##### **_1.1. Goals of this working group_**

In this document we use three application examples:

(1) A labeling example where a label is put on a product on a belt
(2) A warehousing example, where a pallet is moved out of a warehouse shelve
(3) A combination of multiple axes FBs: CamIn and GearIn.

Via these examples it is shown how the standardized FBs from the PLCopen motion control specification
(https://www.plcopen.org/technical-activities/motion-control) can be ported to OOP by using a standardized
interface _itfAxis_ as introduced below. To apply the standard in a vendor-specific implementation, the
programmer develops a _class_, which implements the interfaces _itfAxis_ and, thus, has all the functionalities
standardized in _itfAxis_ without implementation. Then the actual, vendor-specific implementation of these
functionalities is programmed.

The advantage of the proposed interface _itfAxis_ is that one can decide how to program: on the one hand, the
standard FBs can be used, and they can internally call the _itfAxis_ methods. On the other hand, it is possible to
program in OOP by using the defined methods to start a new command, get the status of an axis, and update
or abort a command.

The details on the proposed _interface_ and the contained _methods_ as well as several user-defined data types are
introduced below.

This document focuses on the motion control part of the axes only. In real projects, the axis class will have
many other properties and methods for communication, hardware configuration, and additional aspects. For
simplicity, these are not explained in this document.

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 6/46

<!-- page: 7 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **2 Elements of the OOP Motion Control Library**

The starting point for porting the motion FBs to OOP is the definition of the interface _itfAxis_ as standardization
for the _axis class_ as a representation of the PLCopen motion control specification. Initially, several _ENUMS_
are defined, which are used inside the interface _itfAxis_ (cf. Figure 1: top).
##### **_2.1. References_**

In this document we will not see the AXIS_REF, CAM_REF, MC_INPUT_REF, MC_OUTPUT_ REF,
etc., because they are vendor specific and not used as inputs for any Method.

We expect vendors to add and ID property to the interfaces in a vendor specific way.
##### **_2.2. Commands_**

To represent a previously made command, an _itfCommand_ interface and its various extensions for motion
control are defined. The itfCommand contains “Getter Functions” to query the status of the command. To be
compliant with the IEC 61131-3 standard, the “Getter Functions” are implemented as _methods_ . (Note: the
actual values can be implemented as properties, which can be more compact compared to “Getter Functions”
(methods). Thus, they are simpler to use. Only a Get-Method of these properties is required for reading the
current values of the linked variables.) An _Abort method_ is defined for canceling a command that is running.
In preparation for future control strategies (for example, event-driven programming as defined by the IEC
61499), the method _Wait_ is defined. In case of event-driven programming, synchronous calls would be
possible, and this command would enable waiting on a command to finish or time-out. It is not included in
the current motion control specification but represents an extension that could be used in event-driven
architectures for synchronous calls.

The _itfAxisCommand_ interface extends _itfCommand_ by adding an Update method that can be called when the
inputs of a move change. This mimics the functionality of the ContinuousUpdate input of classic FBs. It is
used to update the call parameters (position, acceleration, etc.) of a command like _MoveAbsolute._

Overall, the defined commands (like _itfCommand_, _itfAxisCommand_, etc.) are generic and can be used with
every API, Application Programming Interface (absolute move, relative move, velocity move, halt or stop).
This allows to use schedulers, error handlers and the like.
##### **_2.3. Interface Axis definition_**

The _itfAxis_ interface itself is organized in different sub-folders to group the functionalities according to their
categories (cf. Figure 1, middle). These categories correspond to the FBs from the motion control
specification. The first folder is the folder _ActualValues_, which contains the ActualPosition, ActualTorque
and ActualVelocity “Getter Function” to query the actual status of the axis.

In the second folder _Control_, nine methods are contained for the axis control such as _Power_, _Reset_ and
_SetPosition._ Using a Stop / Gear / Cam command, the axis is moved to a specific state: either Stop or
Synchronized_Motion. Since the setting of the Execute to FALSE does not make sense in OOP, a _Release_
_Method_ is added to return the axis to the _StandStill_ state.

The third and fourth folders contain methods for _Motion_ - for example, the method _MoveAbsolute_, for an
absolute movement of an axis. The method comprises input parameters but no outputs. Its status is returned
with a return variable of the Class-type _itfAxisCommand_, which contains variables related to motion and a
reference number of the command. The user can adapt this interface to include all additional, required
information. When a method like _MoveAbsolute_ is called, the command status is returned. Simple programs
can ignore the return value and use the status of the axis instead to check when the triggered movement is

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 7/46

<!-- page: 8 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

completed (axis returns to the status _StandStill_ ). The return value enables to follow up on the command by
using the methods of the _itfAxisCommand_ interface.

Finally, the folder _Status_ contains 13 properties (see Chapter 5.2.2 Status) to observe the state of the axis. The
motion control specification defines four FBs for this, namely, _MC_ReadStatus_, _MC_ReadAxisInfo_,
_MC_ReadAxisError_, and _MC_ReadMotionState_ . The return values of these standard FBs are turned into
properties such as the property _Status_ . In OOP it is not practical to have all axis states (e.g., standstill, error,
stop, etc.) as individual Boolean properties. For reasons of simpler manipulation, a property of an ENUMtype is defined instead. All possible states of the axis are merged in the ENUM _AXIS_STATUS_ (cf. Fig. 1 and
Chapter 5.1 ENUMs). The property _Status_ returns a variable of the ENUM _AXIS_STATUS_ type. The property
_MotionStatus_ is defined in a similar way.

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 8/46

<!-- page: 9 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

Project tree showing _ENUMS_, interfaces and _STRUCTS_ of the OOP Motion Control Library

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 9/46

<!-- page: 10 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **3 Command interface definitions**
##### **_3.1. Base itfCommand_**

Interface implemented by Classes returned by an a-synchronous method

This is the interface for any vendor implemented Command class. This class contains the status of a running
command and is not limited to the Motion Control.

**3.1.1.** **Properties**

|Name|Access|Type|
|---|---|---|
|Done|Read|BOOL|
|Busy|Read|BOOL|
|Active|Read|BOOL|
|CommandAborted|Read|BOOL|
|Error|Read|BOOL|
|ErrorId|Read|MC_ERROR|

For a description of the properties, see PLCopen Motion Control Part 1.

The properties _InVelocity_ and _InSync_ are extensions of this base type, see Chapter 3.3 and 3.4 hereunder.

**3.1.2.** **Methods**

The interface does not show it, but the Command classes will implement an internal Get method that will
update the properties.

**METHOD** Abort : **MC_ERROR**

**VAR_INPUT**
**END_VAR**

**END_METHOD**

The Method Wait hereunder is a placeholder for IEC-61499:

**METHOD** Wait : **MC_ERROR**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 10/46

<!-- page: 11 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**VAR_INPUT**

Timeout : **TIME;**

AbortOnTimeout : **BOOL;**

**END_VAR**

**END_METHOD**

##### **_3.2. itfAxisCommand : Extends itfCommand_**

Extension of _itfCommand_ for Axis motion methods.

**3.2.1.** **Added Methods**

**METHOD** Update : **MC_ERROR**

**VAR_INPUT**
Position : **REAL** ;
Velocity : **REAL** ;
EndVelocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
**END_VAR**

**END_METHOD**

##### **_3.3. itfContinuousAxisCommand : Extends itfAxisCommand_**

For moves that set the axis in ContinuousMotion state.

**3.3.1.** **Added Properties**

|Name|Access|Type|
|---|---|---|
|InVelocity|Read|BOOL|

##### **_3.4. itfSynchronizedAxisCommand : Extends itfAxisCommand_**

For moves that set the axis in SynchronizedMotion state.

**3.4.1.** **Added Properties**

|Name|Access|Type|
|---|---|---|
|InSync|Read|BOOL|

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 11/46

<!-- page: 12 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **4 itfCamTable interface definition**
##### **_4.1. Methods_**

**METHOD** Select : **itfCommand**

**VAR_INPUT**
Periodic : **BOOL** ;
MasterAbsolute: **BOOL** ;
SlaveAbsolute: **BOOL** ;
CamTable: **MC_CAM_REF** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 12/46

<!-- page: 13 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **5 itfAxis interface definition**
##### **_5.1. ENUMs_**

ENUM AXIS_STATUS defining all the possible states of an axis

|No.|MC_AXIS_STATUS|
|---|---|
||mcErrorStop|
||mcDisabled|
||mcStandstill|
||mcHoming|
||mcStopping|
||mcDiscreteMotion|
||mcContinuousMotion|
||mcSynchronizedMotion|

|No.|MC_MOTION_STATUS|
|---|---|
||mcConstantVelocity|
||mcAccelerating|
||mcDecelerating|

|No.|MC_AXIS_DIRECTION|
|---|---|
||mcDirectionPositive|
||mcDirectionNegative|

For a description of the status, see PLCopen Motion Control Part 1.

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 13/46

<!-- page: 14 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

##### **_5.2. Properties_**

**5.2.1.** **Actual values**

|Name|Access|Type|
|---|---|---|
|ActualPosition|Read|REAL|
|ActualTorque|Read|REAL|
|ActualVelocity|Read|REAL|

For a description of the properties, see PLCopen Motion Control Part 1.

**5.2.2.** **Status**

|Name|Access|Type|
|---|---|---|
|AxisWarning|Read|BOOL|
|CommunicationReady|Read|BOOL|
|Direction|Read|MC_AXIS_DIRECTION|
|ErrorId|Read|MC_ERROR|
|HomeAbsSwitch|Read|BOOL|
|IsHomed|Read|BOOL|
|LimitSwitchNegative|Read|BOOL|
|LimitSwitchPositive|Read|BOOL|
|MotionStatus|Read|MC_MOTION_STATUS|
|PowerOn|Read|BOOL|
|ReadyForPowerOn|Read|BOOL|
|Simulation|Read|BOOL|
|Status|Read|MC_AXIS_STATUS|

For a description of the properties, see PLCopen Motion Control Part 1.

##### **_5.3. Methods_**

**5.3.1.** **Control**

**METHOD** Power : **itfCommand**

**VAR_INPUT**
Enable : **BOOL** ;
EnablePositive : **BOOL** ;
EnableNegative : **BOOL** ;
**END_VAR**

**END_METHOD**

**METHOD** ReadBoolParameter : **MC_ERROR**

**VAR_INPUT**
ParameterNumber : **INT** ;
**END_VAR**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 14/46

<!-- page: 15 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**VAR_OUTPUT**
Value : **BOOL** ;
**END_VAR**

**END_METHOD**

**METHOD** ReadParameter : **MC_ERROR**

**VAR_INPUT**
ParameterNumber : **INT** ;
**END_VAR**

**VAR_OUTPUT**
Value : **INT** ;
**END_VAR**

**END_METHOD**

**METHOD** Release : **MC_ERROR**

**VAR_INPUT**
**END_VAR**

**END_METHOD**

**METHOD** Reset : **MC_ERROR**

**VAR_INPUT**
**END_VAR**

**END_METHOD**

**METHOD** SetOverride : **MC_ERROR**

**VAR_INPUT**
VelFactor : **REAL** ;
AccFactor : **REAL** ;
JerkFactor : **REAL** ;
**END_VAR**

**END_METHOD**

**METHOD** SetPosition : **itfCommand**

**VAR_INPUT**
Position : **REAL** ;
Relative : **BOOL** ;
ExecutionMode : **MC_EXECUTION_MODE** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 15/46

<!-- page: 16 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** WriteBoolParameter: **MC_ERROR**

**VAR_INPUT**
ParameterNumber : **INT** ;
Value : **BOOL** ;
**END_VAR**

**END_METHOD**

**METHOD** WriteParameter: **MC_ERROR**

**VAR_INPUT**
ParameterNumber : **INT** ;
Value : **REAL** ;
**END_VAR**

**END_METHOD**

**METHOD** DigitalCamSwitch : **itfCommand**

**VAR_INPUT**
Switches : **MC_CAMSWITCH_REF** ;
Outputs : **MC_OUTPUT_REF** ;
TrackOptions : **MC_TRACK_REF** ;
Enable : **BOOL** ;
EnableMask : **DWORD** ;
ValueSource : **MC_SOURCE** ;
**END_VAR**

**END_METHOD**

**METHOD** TouchProbe : **itfCommand**

**VAR_INPUT**
TriggerInput : **MC_TRIGGER_REF** ;
WindowOnly : **BOOL** ;
FirstPosition : **REAL** ;
LastPosition : **REAL** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 16/46

<!-- page: 17 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** AbortTrigger : **itfCommand**

**VAR_INPUT**
TriggerInput : **MC_TRIGGER_REF** ;
**END_VAR**

**END_METHOD**

**5.3.2.** **Single Axis Motion**

**METHOD** Home : **itfAxisCommand**

**VAR_INPUT**
Position : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** Stop : **itfAxisCommand**

**VAR_INPUT**

Deceleration : **REAL** ;
Jerk : **REAL** ;
**END_VAR**

**END_METHOD**

**METHOD** Halt : **itfAxisCommand**

**VAR_INPUT**
Deceleration : **REAL** ;
Jerk : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 17/46

<!-- page: 18 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** MoveAbsolute : **itfAxisCommand**

**VAR_INPUT**
Position : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
Direction : **MC_DIRECTION** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** MoveRelative : **itfAxisCommand**

**VAR_INPUT**
Distance : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** MoveAdditive : **itfAxisCommand**

**VAR_INPUT**
Distance : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 18/46

<!-- page: 19 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** MoveSuperimposed : **itfAxisCommand**

**VAR_INPUT**
Distance : **REAL** ;
VelocityDiff : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
**END_VAR**

**END_METHOD**

**METHOD** HaltSuperimposed : **itfAxisCommand**

**VAR_INPUT**
Deceleration : **REAL** ;
Jerk : **REAL** ;
**END_VAR**

**END_METHOD**

**METHOD** MoveVelocity : **itfContinousAxisCommand**

**VAR_INPUT**
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** MoveContinuousAbsolute : **itfContinousAxisCommand**

**VAR_INPUT**
Position : **REAL** ;
EndVelocity : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
Direction : **MC_DIRECTION** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 19/46

<!-- page: 20 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** MoveContinuousRelative : **itfContinousAxisCommand**

**VAR_INPUT**
Distance : **REAL** ;
EndVelocity : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
Direction : **MC_DIRECTION** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** TorqueControl : **itfAxisCommand**

**VAR_INPUT**
Torque : **REAL** ;
TorqueRamp : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
Direction : **MC_DIRECTION** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** PositionProfile : **itfCommand**

**VAR_INPUT**
TimeScale : **REAL** ;
PositionScale : **REAL** ;
Offset : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 20/46

<!-- page: 21 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** VelocityProfile : **itfCommand**

**VAR_INPUT**
TimeScale : **REAL** ;
VelocityScale : **REAL** ;
Offset : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** AccelerationProfile : **itfCommand**

**VAR_INPUT**
TimeScale : **REAL** ;
AccelerationScale : **REAL** ;
Offset : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**5.3.3.** **Multi-Axes Motion**

**METHOD** CamIn : **itfSynchronizedCommand**

**VAR_INPUT**
Master : **itfAxis** ;
MasterOffset : **REAL** ;
SlaveOffset : **REAL** ;
MasterScaling : **REAL** ;
SlaveScaling : **REAL** ;
MasterStartDistance : **REAL** ;
MasterSyncPosition : **REAL** ;
StartMode : **MC_START_MODE** ;
MasterValueSource : **MC_SOURCE** ;
CamTable : **itfCamTable** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 21/46

<!-- page: 22 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** GearIn : **itfSynchronizedCommand**

**VAR_INPUT**
Master : **itfAxis** ;
RatioNumerator: **REAL** ;
RatioDenominator: **REAL** ;
MasterValueSource : **MC_SOURCE** ;
Acceleration: **REAL** ;
Deceleration: **REAL** ;
Jerk: **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** GearInPos : **itfSynchronizedCommand**

**VAR_INPUT**
Master : **itfAxis** ;
RatioNumerator : **REAL** ;
RatioDenominator : **REAL** ;
MasterValueSource : **MC_SOURCE** ;
MasterSyncPosition : **REAL** ;
SlaveSyncPosition : **REAL** ;
SyncMode : **MC_SYNC_MODE** ;
MasterStartDistance : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** PhasingAbsolute : **itfSynchronizedCommand**

**VAR_INPUT**
Master : **itfAxis** ;
PhaseShift : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 22/46

<!-- page: 23 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** PhasingRelative : **itfSynchronizedCommand**

**VAR_INPUT**
Master : **itfAxis** ;
PhaseShift : **REAL** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

**METHOD** CombineAxes : **itfSynchronizedCommand**

**VAR_INPUT**
Master1 : **itfAxis** ;
Master2 : **itfAxis** ;
CombineMode : **MC_COMBINE_MODE** ;
GearRatioNumeratorM1 : **INT** ;
GearRatioDenominatorM1 : **INT** ;
GearRatioNumeratorM2 : **INT** ;
GearRatioDenominatorM2 : **INT** ;
MasterValueSourceM1 : **MC_SOURCE** ;
MasterValueSourceM2 : **MC_SOURCE** ;
BufferMode : **MC_BUFFER_MODE** ;
**END_VAR**

**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 23/46

<!-- page: 24 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **6 Warehousing example**
##### **_6.1. Application description_**

The purpose of this application is to automatically retrieve goods from a storage cabinet with shelves. The
goods are stored in pallets that can be retrieved with a fork system.

Overview of the warehousing example

The warehouse task is to move the fork with three axes to place or take the pallet:

  - Axis X moves along the floor;

  - Axis Y moves to the needed height;

  - Axis Z moves the fork into the shelf to fetch the pallet.
The sequence is to move the axes X and Y to the requested position. As soon as both axes have reached this
position, the Z axis moves into the shelf under the pallet, in this example for 1000 mm. Then the Y axis lifts
the pallet for another 100 mm to lift the pallet from the shelf, so it can be moved out of the shelf and to the
required position to deliver it.

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 24/46

<!-- page: 25 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

This example can be implemented in different ways. A straightforward approach is to use Part 1 Function
Blocks. Alternatively, a XYZ group could be defined in controllers supporting PLCopen Part 4, Coordinated
Motion, which can simplify and optimize the movements.

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 25/46

<!-- page: 26 -->
PLCopen
®
for efficiency in automation

TC2 Training – Application Example for Motion Control
 © PLCopen (2022)
V1.0
November 2, 2022

page 26/46

6.2. First programming example (using FBs from Part 1)
This could be implemented in the following way by only using Function Blocks from Part 1.
Axis
Execute
Axis
Done
MC_MoveAbsolute
MoveToPalletX
Position
Velocity
Active
CommandAborted
Jerk
Direction
Busy
Buffermode
Acceleration
Deceleration
Error
ErrorID
Axis
Execute
Axis
Done
MC_MoveAbsolute
MoveToPalletY
Position
Velocity
Active
CommandAborted
Jerk
Direction
Busy
Buffermode
Acceleration
Deceleration
Error
ErrorID
AND
Axis
Execute
Axis
Done
MC_MoveRelative
ForkLift
Position
Velocity
Active
CommandAborted
Jerk
Direction
Busy
Buffermode
Acceleration
Deceleration
Error
ErrorID
Axis_X
Axis_Y
Axis_Z
Axis_Y
100.0
Axis
Execute
Axis
Done
MC_MoveAbsolute
ForkOutWithPallet
Position
Velocity
Active
CommandAborted
Jerk
Direction
Busy
Buffermode
Acceleration
Deceleration
Error
ErrorID
Axis_Z
0.0
Axis_X
AND
Finished
0.0
0.0
Start
1000.0
Pos_X
40.0
Axis
Execute
Axis
Done
MC_MoveRelative
ForkInPallet
Position
Velocity
Active
CommandAborted
Jerk
Direction
Busy
Buffermode
Acceleration
Deceleration
Error
ErrorID
20.0
Pos_Y
40.0
10.0
20.0
40.0
Axis
Execute
Axis
Done
MC_MoveAbsolute
MoveToDeliveryX
Position
Velocity
Active
CommandAborted
Jerk
Direction
Busy
Buffermode
Acceleration
Deceleration
Error
ErrorID
40.0
Axis_Y
Axis
Execute
Axis
Done
MC_MoveAbsolute
MoveToDeliveryY
Position
Velocity
Active
CommandAborted
Jerk
Direction
Busy
Buffermode
Acceleration
Deceleration
Error
ErrorID

 First Program for warehousing example
Note: not all the specified inputs are shown in FBs above.

<!-- page: 27 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

##### **_6.3. Timing diagram_**

The following graphic shows the sequence to fetch a pallet from the storage system.

|ForkInPallet|kOutWithPa|
|---|---|
|ForkInPallet||

Timing diagram for warehousing example

##### **_6.4. Conversion to OOP_**

This example is now used to show the OO programming with the ST language. The programming is quite
straightforward for the PLC programmer. In the background, the standard PLCopen Motion Control library
part 1 (v2) is used. Usually, those FBs are called in a cyclic manner, which does not match so fine with the
OOP idea. If feedback is not necessary (Done, Error...) it might be OK, if the FB is not called cyclic. With
the method GetCommandStatus, there is a way to call the underlying FB (like MC_MoveAbsolute), and
with the GetCommandStatus (by internally calling MC_MoveAbsolute and other instances) the status
information (Done, Error, etc.) of the movement is returned. Based on this, the next command can be
started. The implementation of the methods is, of course, vendor specific.

The program uses a state machine, and the different states reflect the different stages of the whole trajectory.
With the use of the variables lastCommandX, lastCommandY and lastCommandZ, the program gets very
transparent (see Figure 7: variable declaration part on top and implementation of state machine as CASE
instruction at bottom). The resulting timing diagram is depicted in Figure 8: top, including a legend at the
bottom.

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 27/46

<!-- page: 28 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

Program example in OOP

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 28/46

<!-- page: 29 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

Timing Diagram of warehouse example implemented in OOP with legend

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 29/46

<!-- page: 30 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **7 Labeling example**
##### **_7.1. Application description_**

The task is to place a label at a particular position on a product. The application has two drives, one to feed
the product via a conveyor belt, the other to feed the labels and to place the labels on the products. The
labeling process is triggered by a position detection sensor (cf. Figure 9: top). From the detection of the
product to the start of the label movement, there is a delay depending on the velocity of the conveyor, the
position of the sensor and the position of the label on the product.

Labeling machine

##### **_7.2. Programming example_**

This example shows a way to solve this task in the programming language FBD in Figure 10:.

Both axes move with the same velocity setpoint. The delay for TON is calculated from the sensor distance
and the velocity. After a labeling step, the LabelDrive stops again and waits for the next trigger, while the
conveyor continuously moves.

MC_MoveRelative Axis Axis Execute  Done Position Velocity Active CommandAborted Jerk Direction Busy Buffermode Acceleration Deceleration Error ErrorID

|MC_MoveRelative<br>MC_MoveRelative<br>Product TON LabelDrive Axis Axis<br>IN Q Execute Done<br>Detection<br>PT ET LabelLength Position Busy<br>Velocity Active<br>Delay Acceleration CommandAborted<br>SensorDistance<br>DIV Deceleration Error<br>Jerk ErrorID<br>Velocity Direction<br>Buffermode<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Conveyor Axis Axis<br>Start Execute InVelocity<br>Busy<br>Velocity Active<br>Acceleration CommandAborted<br>Deceleration Error<br>Jerk ErrorID<br>Direction<br>Buffermode||
|---|---|
|Conveyor<br>LabelDrive<br>Axis<br>Execute<br>Axis<br>InVelocity<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>Product<br>Detection<br>TON<br>IN<br>PT<br>Q<br>ET<br>Velocity<br>Start<br>SensorDistance<br>DIV<br>Axis<br>Execute<br>Axis<br>Done<br>MC_MoveRelative<br>MC_MoveRelative<br>Position<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>LabelLength<br>Delay|Axis<br>Axis<br>MC_MoveVelocity|
|Conveyor<br>LabelDrive<br>Axis<br>Execute<br>Axis<br>InVelocity<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>Product<br>Detection<br>TON<br>IN<br>PT<br>Q<br>ET<br>Velocity<br>Start<br>SensorDistance<br>DIV<br>Axis<br>Execute<br>Axis<br>Done<br>MC_MoveRelative<br>MC_MoveRelative<br>Position<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>LabelLength<br>Delay|Execute<br><br>InVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID|
|Conveyor<br>LabelDrive<br>Axis<br>Execute<br>Axis<br>InVelocity<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>Product<br>Detection<br>TON<br>IN<br>PT<br>Q<br>ET<br>Velocity<br>Start<br>SensorDistance<br>DIV<br>Axis<br>Execute<br>Axis<br>Done<br>MC_MoveRelative<br>MC_MoveRelative<br>Position<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>LabelLength<br>Delay|Execute<br><br>InVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID|
|Conveyor<br>LabelDrive<br>Axis<br>Execute<br>Axis<br>InVelocity<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>Product<br>Detection<br>TON<br>IN<br>PT<br>Q<br>ET<br>Velocity<br>Start<br>SensorDistance<br>DIV<br>Axis<br>Execute<br>Axis<br>Done<br>MC_MoveRelative<br>MC_MoveRelative<br>Position<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>LabelLength<br>Delay|Execute<br><br>InVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID|
|Conveyor<br>LabelDrive<br>Axis<br>Execute<br>Axis<br>InVelocity<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>Product<br>Detection<br>TON<br>IN<br>PT<br>Q<br>ET<br>Velocity<br>Start<br>SensorDistance<br>DIV<br>Axis<br>Execute<br>Axis<br>Done<br>MC_MoveRelative<br>MC_MoveRelative<br>Position<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>LabelLength<br>Delay|Execute<br><br>InVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID|
|Conveyor<br>LabelDrive<br>Axis<br>Execute<br>Axis<br>InVelocity<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>Product<br>Detection<br>TON<br>IN<br>PT<br>Q<br>ET<br>Velocity<br>Start<br>SensorDistance<br>DIV<br>Axis<br>Execute<br>Axis<br>Done<br>MC_MoveRelative<br>MC_MoveRelative<br>Position<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>LabelLength<br>Delay|Execute<br><br>InVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID|
|Conveyor<br>LabelDrive<br>Axis<br>Execute<br>Axis<br>InVelocity<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>Product<br>Detection<br>TON<br>IN<br>PT<br>Q<br>ET<br>Velocity<br>Start<br>SensorDistance<br>DIV<br>Axis<br>Execute<br>Axis<br>Done<br>MC_MoveRelative<br>MC_MoveRelative<br>Position<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>LabelLength<br>Delay|Execute<br><br>InVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID|
|Conveyor<br>LabelDrive<br>Axis<br>Execute<br>Axis<br>InVelocity<br>MC_MoveVelocity<br>MC_MoveVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>Product<br>Detection<br>TON<br>IN<br>PT<br>Q<br>ET<br>Velocity<br>Start<br>SensorDistance<br>DIV<br>Axis<br>Execute<br>Axis<br>Done<br>MC_MoveRelative<br>MC_MoveRelative<br>Position<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID<br>LabelLength<br>Delay|Execute<br><br>InVelocity<br>Velocity<br>Active<br>CommandAborted<br>Jerk<br>Direction<br>Busy<br>Buffermode<br>Acceleration<br>Deceleration<br>Error<br>ErrorID|

Program example for labeling machine

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 30/46

<!-- page: 31 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

##### **_7.3. Conversion to OOP_**

Using the programming language ST and the introduced OOP elements for motion control, the labeling
example is converted to OOP. Similar to the warehouse example, the standard PLCopen Motion Control
Library part 1 (v2) is used in the background and the program uses a state machine to reflect the different
states of the process. See Figure 11:Figure 7: variable declaration part and Figure 12: implementation part of
the main program with a state machine. The resulting timing diagram is depicted in Figure 13: top,
including a legend at the bottom.

Variable declaration part of the main program

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 31/46

<!-- page: 32 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

Implementation part of the labeling example converted in OOP and implemented with a state

machine for each of the 2 axes

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 32/46

<!-- page: 33 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

Timing diagram of labeling example with legend

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 33/46

<!-- page: 34 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **8 Example with Cam and Gear**
##### **_8.1. Application description_**

This is a simple demonstration of an application with a master axis moving at a fixed speed, a second axis as
CAM slave and a third Gear slave to demonstrate the implementation of axes synchronization with OOP.
##### **_8.2. Classical Programming example_**

There are three drives, namely a MasterDrive, a CamDrive and a GearDrive. The first step is switching on
the power. The CamDrive is linked to the Master Drive via the CamTableSelect and CamIn. The GearDrive
is connected via the GearIn. Once both slave axes are ready (InSync and InGear with the master axis) as
well as the master axis, the master axis starts moving with the Velocity, and both slave axes follow. A
classical implementation of the example in FBD is depicted in Figure 14:.

Classical FBD implementation of a synchronization example with three drives

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 34/46

<!-- page: 35 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

##### **_8.3. Conversion to OOP_**

The synchronization example is converted to OOP using the interfaces, ENUMS and STRUCTs introduced
in this document. The declaration part of the main program is depicted in Figure 15: It contains the
hardware definitions, states of the drives and commands to enable the synchronization of the two slave axes
with the master axis. For the synchronization, the defined interface _itfSynchronizedAxisCommand_ is used for
controlling the CamDrive (CamIn) and GearDrive (GearIn). The implementation parts of the different drives
are depicted in Figure 16: MasterDrive at top, CamDrive in the middle and GearDrive at the bottom.

The example illustrates that it is relatively simple to implement synchronized drives with the commands
provided by the newly defined interface.

Variable declaration part of the synchronization example’s main program

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 35/46

<!-- page: 36 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

Implementation of the three drives (each with a state machine in ST)

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 36/46

<!-- page: 37 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **Appendix 1: Porting “Functions blocks for motion control: Part 4-** **Coordinated Motion” into OOP** **1 Goal**

This Appendix presents the OOP version of the “Part 4 – Coordinated motion”, Version 1.0, motion control standard. It follows the
same architecture and principles as the Part 1 & 2 conversion with the itfGroup interface and command interfaces. Please read the
porting document for Part 1 & 2 first.

##### **_1.1. Coordinate interface_**

The current group position is defined as an array. This is very good for two- or three-axes cartesian groups, but it is confusing and
possibly insufficient for larger groups. For example, a five-axes system will have distances and rotations in the same array, which
feels like mixing apples and oranges. A six-axes robot in PCS coordinate system needs a configuration information to uniquely
identify its status.
Using an interface for position, velocity and acceleration allows for extensions and different representations depending on the group.

**1.1.1.** **Coordinate system property**

To follow proper coding principles, interfaces should be independent and self-contained, so the coordinate interface has to contain
the coordinate system the position is represented in. Using a different coordinate system to a REAL ARRAY would change the
location completely.
So the coordinate system property has been removed from the itfGroup motion commands and transferred to the itfGroupPosition
and itfPath interfaces.

**1.1.2.** **Coordinate transformation**

It would be helpful for the itfGroupPosition to be able to transform itself into a different coordinate system. However, the
transformation requires the knowledge of the number of axes and transformation matrixes. Saving this information to the itfPosition
is not user-friendly as it would make the creation of an itfGroupPosition much more complex. And the GroupPosition instance
would save information that belongs to the group instead of the position.
It is easier to add a TransformPosition method in the itfGroup interface to transform a position from one coordinate system to
another.

##### **_1.2. Short overview of the Function Blocks of Part 4_**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 37/46

<!-- page: 38 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**Table 5: Short overview of the Function Blocks**

#### **2 Command interface definitions**
##### **_2.1. itfGroupCommand: Extends itfCommand_**

For group motion methods.

**2.1.1.** **Added Methods**

**METHOD** Update : **MC_ERROR**
**VAR_INPUT**
Position : **itfGroupPosition** ;
Velocity : **REAL** ;
Acceleration : **REAL** ;
Deceleration : **REAL** ;
Jerk : **REAL** ;
**END_VAR**
**END_METHOD**

##### **_2.2. itfSynchronizedGroupCommand : Extends itfGroupCommand_**

For the synchronized to axis motion.

**2.2.1.** **Added Properties**

|Name|Access|Type|Description|
|---|---|---|---|
|InSync|Read|BOOL||

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 38/46

<!-- page: 39 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **3 Coordinate interface definitions**
##### **_3.1. itfGroupPosition interface_**

The interface represents the position of a group in a specific coordinate system. It can be extended to define the names of the axes
more clearly or add configuration parameters for more complex groups such as robotic arms.

**3.1.1.** **Properties**

|Name|Access|Type|Description|
|---|---|---|---|
|Base|Read/Write|REAL ARRAY||
|CoordinateSystem|Read/Write|MC_COORDINATE_SYSTEM||
|Type|Read|MC_GROUP_POSITION_TYPE|To differentiate the base class from<br>derivates.|

##### **_3.2. itfGroupVelocity interface_**

The interface represents the velocity of the axes of a group in a specific coordinate system. It can be extended to define more
clearly the names of the axes for more complex groups such as robotic arms.

**3.2.1.** **Properties**

|Name|Access|Type|Description|
|---|---|---|---|
|Base|Read/Write|REAL ARRAY||
|CoordinateSystem|Read/Write|MC_COORDINATE_SYSTEM||
|Type|Read|MC_GROUP_POSITION_TYPE|To differentiate the base class from<br>derivates.|

##### **_3.3. itfGroupAcceleration interface_**

The interface represents the acceleration of the axes of a group in a specific coordinate system. It can be extended to define more
clearly the names of the axes for more complex groups such as robotic arms.

**3.3.1.** **Properties**

|Name|Access|Type|Description|
|---|---|---|---|
|Base|Read/Write|REAL ARRAY||
|CoordinateSystem|Read/Write|MC_COORDINATE_SYSTEM||
|Type|Read|MC_GROUP_POSITION_TYPE|To differentiate the base class from<br>derivates.|

##### **_3.4. itfPath interface definition_**

**3.4.1.** **Methods**

**METHOD** Select : **itfCommand**
**VAR_INPUT**
Data : **MC_PATH_DATA_REF** ;
Description: **MC_PATH_REF** ;
**END_VAR**
**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 39/46

<!-- page: 40 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

#### **4 itfGroup interface**
##### **_4.1. ENUMs_**

|No.|MC_GROUP_STATUS|
|---|---|
||mcErrorStop|
||mcDisabled<br>|
||mcStandstill(1)|
||mcHoming|
||mcStopping|
||mcMoving|

(1) The name Standby is switched to Standstill in order to use the same name as in the MC_AXIS_STATUS
ENUM
##### **_4.2. Properties_**

**4.2.1.** **Actual values**

|Name|Access|Type|
|---|---|---|
|AcsAxes|Read|itfAxis ARRAY|
|McsAxes|Read|itfAxis ARRAY|
|PcsAxes|Read|itfAxis ARRAY|
|AcsPosition|Read|itfGroupPosition|
|McsPosition|Read|itfGroupPosition|
|PcsPosition|Read|itfGroupPosition|
|AcsVelocity|Read|itfGroupVelocity|
|McsVelocity|Read|itfGroupVelocity|
|PcsVelocity|Read|itfGroupVelocity|
|PathVelocity|Read|REAL|
|AcsAcceleration|Read|itfGroupAcceleration|
|McsAcceleration|Read|itfGroupAcceleration|
|PcsAcceleration|Read|itfGroupAcceleration|
|PathAcceleration|Read|REAL|

**4.2.2.** **Status**

|Name|Access|Type|
|---|---|---|
|ErrorId|Read|MC_ERROR|
|Status|Read|MC_GROUP_STATUS|

**4.2.3.** **Transform**

|Name|Access|Type|
|---|---|---|
|KinTransform|Read|MC_KIN_TRANSFORM|
|CartesianTransform|Read|MC_CARTESIAN_TRANSFORM|
|CoordinateTransform|Read|MC_COORDINATE_TRANSFORM|

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 40/46

<!-- page: 41 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

##### **_4.3. Methods_**

**4.3.1.** **Transform**

**METHOD** SetKinTransformation : **MC_ERROR**
**VAR_INPUT**

KinTransform : **MC_KIN_TRANSFORM;**
ExecutionMode : **MC_EXECUTION_MODE;**
**END_VAR**
**END_METHOD**

**METHOD** SetCartesianTransform : **MC_ERROR**
**VAR_INPUT**

TransX : **REAL;**
TransY : **REAL;**
TransZ : **REAL;**
RotAngle1 : **REAL;**
RotAngle2 : **REAL;**
RotAngle3 : **REAL;**
ExecutionMode : **MC_EXECUTION_MODE;**
**END_VAR**
**END_METHOD**

**METHOD** SetCoordinateTransform : **MC_ERROR**
**VAR_INPUT**

CoordTransform : **MC_COORDINATE_TRANSFORM;**
ExecutionMode : **MC_EXECUTION_MODE;**
**END_VAR**
**END_METHOD**

**METHOD** TransformPosition : **itfGroupPosition**
**VAR_INPUT**

Position : **itfGroupPosition;**
TargetCoordSystem : **MC_CoordinateSystem;**
**END_VAR**
**END_METHOD**

**METHOD** TransformVelocity : **itfGroupVelocity**
**VAR_INPUT**

Velocity : **itfGroupVelocity;**
TargetCoordSystem : **MC_CoordinateSystem;**
**END_VAR**
**END_METHOD**

**METHOD** TransformAcceleration : **itfGroupAcceleration**
**VAR_INPUT**

Acceleration : **itfGroupAcceleration;**
TargetCoordSystem : **MC_CoordinateSystem;**
**END_VAR**
**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 41/46

<!-- page: 42 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**4.3.2.** **Control**

**METHOD** AddAxis : **MC_ERROR**
**VAR_INPUT**

IdentInGroup: **MC_IDENT_REF**
Axis: **itfAxis**
**END_VAR**
**END_METHOD**

**METHOD** RemoveAxis : **MC_ERROR**
**VAR_INPUT**

IdentInGroup: **MC_IDENT_REF**
**END_VAR**
**END_METHOD**

**METHOD** UngroupAllAxes : **MC_ERROR**
**END_METHOD**

**METHOD** Enable : **MC_ERROR**
**END_METHOD**

**METHOD** Disable : **MC_ERROR**
**END_METHOD**

**METHOD** SetPosition : **itfCommand**
**VAR_INPUT**

Position: **itfGroupPosition** ;
Relative : **BOOL** ;
BufferMode: **MC_BUFFER_MODE;**
**END_METHOD**

**METHOD** SetOverride : **MC_ERROR**
**VAR_INPUT**

VelFactor : **REAL;**
AccFactor : **REAL;**
JerkFactor : **REAL;**
**END_VAR_INPUT**
**END_METHOD**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 42/46

<!-- page: 43 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**4.3.3.** **Motion**

**METHOD** Home : **itfGroupCommand**
**VAR_INPUT**

Position : **itfGroupPosition;**
BufferMode: **MC_BUFFER_MODE;**
**END_VAR**
**END_METHOD**

**METHOD** Stop : **itfGroupCommand**
**VAR_INPUT**
Deceleration : **REAL;**
Jerk : **REAL;**
BufferMode: **MC_BUFFER_MODE;**
**END_VAR_INPUT**

**METHOD** Halt : **itfGroupCommand**
**VAR_INPUT**
Deceleration : **REAL;**
Jerk : **REAL;**
BufferMode: **MC_BUFFER_MODE;**
**END_VAR_INPUT**

**METHOD** Interrupt : **itfCommand**
**VAR_INPUT**
Deceleration : **REAL;**
Jerk : **REAL;**
**END_VAR_INPUT**

**METHOD** Continue : **itfCommand**
**VAR_INPUT**
**END_VAR_INPUT**

**METHOD** Reset : **itfCommand**
**VAR_INPUT**
**END_VAR_INPUT**

**METHOD** MoveLinearAbsolute : **itfGroupCommand**
**VAR_INPUT**

Position : **itfGroupPosition;**
Velocity : **REAL;**
Acceleration : **REAL;**
Deceleration : **REAL;**
Jerk : **REAL;**
BufferMode: **MC_BUFFER_MODE;**
TransitionMode : **MC_TRANSITION_MODE** ;
TransitionParameter : **REAL ARRAY** ;
**END_VAR_INPUT**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 43/46

<!-- page: 44 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** MoveLinearRelative : **itfGroupCommand**
**VAR_INPUT**

Distance : **itfGroupPosition;**
Velocity : **REAL;**
Acceleration : **REAL;**
Deceleration : **REAL;**
Jerk : **REAL;**
BufferMode: **MC_BUFFER_MODE;**
TransitionMode : **MC_TRANSITION_MODE** ;
TransitionParameter : **REAL ARRAY** ;
**END_VAR_INPUT**

**METHOD** MoveCircularAbsolute : **itfGroupCommand**
**VAR_INPUT**

CircMode : **MC_CIRC_MODE** ;
AuxPoint : **itfGroupPosition;**
EndPoint : **itfGroupPosition;**
PathChoice : **MC_CIRC_PATHCHOICE** ;
Velocity : **REAL;**
Acceleration : **REAL;**
Deceleration : **REAL;**
Jerk : **REAL;**
BufferMode: **MC_BUFFER_MODE;**
TransitionMode : **MC_TRANSITION_MODE** ;
TransitionParameter : **REAL ARRAY** ;
**END_VAR_INPUT**

**METHOD** MoveCircularRelative : **itfGroupCommand**
**VAR_INPUT**

CircMode : **MC_CIRC_MODE** ;
AuxPoint : **itfGroupPosition;**
EndPoint : **itfGroupPosition;**
PathChoice : **MC_CIRC_PATHCHOICE** ;
Velocity : **REAL;**
Acceleration : **REAL;**
Deceleration : **REAL;**
Jerk : **REAL;**
BufferMode: **MC_BUFFER_MODE;**
TransitionMode : **MC_TRANSITION_MODE** ;
TransitionParameter : **REAL ARRAY** ;
**END_VAR_INPUT**

**METHOD** MoveDirectAbsolute : **itfGroupCommand**
**VAR_INPUT**

Position : **itfGroupPosition;**
BufferMode: **MC_BUFFER_MODE;**
TransitionMode : **MC_TRANSITION_MODE** ;
TransitionParameter : **REAL ARRAY** ;
**END_VAR_INPUT**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 44/46

<!-- page: 45 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

**METHOD** MoveDirectRelative : **itfGroupCommand**
**VAR_INPUT**

Distance : **itfGroupPosition;**
BufferMode: **MC_BUFFER_MODE;**
TransitionMode : **MC_TRANSITION_MODE** ;
TransitionParameter : **REAL ARRAY** ;
**END_VAR_INPUT**

**METHOD** MovePath : **itfCommand**
**VAR_INPUT**

PathData : **itfPath** ;
BufferMode: **MC_BUFFER_MODE;**
TransitionMode : **MC_TRANSITION_MODE** ;
TransitionParameter : **REAL ARRAY** ;
**END_VAR_INPUT**

**METHOD** SyncToAxis : **itfSynchronizedGroupCommand**
**VAR_INPUT**

Master : **itfAxis** ;
PathData : **itfPath** ;
Mode : **MC_PATH_MODE** ;
TuCNumerator : **INT ARRAY** ;
TuCDenominator : **INT ARRAY** ;
Acceleration : **REAL;**
Deceleration : **REAL;**
Jerk : **REAL;**
BufferMode: **MC_BUFFER_MODE;**
**END_VAR_INPUT**

**METHOD** SetDynCoordTransform : **itfCommand**
**VAR_INPUT**

Master : **itfGroup** ;
Coordtransform : **MC_COORD_REF** ;
Mode : **MC_PATH_MODE** ;
CoordSystem **: MC_COORDINATE_SYSTEM** ;
BufferMode: **MC_BUFFER_MODE;**
**END_VAR_INPUT**

**METHOD** TrackConveyorBelt : **itfCommand**
**VAR_INPUT**

ConveyorBelt : **itfAxis** ;
ConveyorBeltOrigin : **itfGroupPosition** ;
InitialObjectPosition : **itfGroupPosition** ;
BufferMode: **MC_BUFFER_MODE;**
**END_VAR_INPUT**

**METHOD** TrackRotaryTable : **itfCommand**
**VAR_INPUT**

RotaryTable : **itfAxis** ;
RotaryTableOrigin : **itfGroupPosition** ;
InitialObjectPosition : **itfGroupPosition** ;
BufferMode: **MC_BUFFER_MODE;**
**END_VAR_INPUT**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 45/46

<!-- page: 46 -->
**®**
# **PLCopen**

_**for efficiency in automation**_

##### **_4.4. itfAxis Extension_**

**4.4.1.** **Added Methods**

**METHOD** SyncToGroup : **itfSynchronizedAxisCommand**
**VAR_INPUT**

Group : **itfGroup** ;
RatioNumerator : **INT** ;
RatioDenominator : **UINT** ;
Acceleration : **REAL;**
Deceleration : **REAL;**
Jerk : **REAL;**
BufferMode: **MC_BUFFER_MODE;**
**END_VAR_INPUT**

TC2 Training – Application Example for Motion Control © PLCopen (2022)
V1.0 November 2, 2022 page 46/46
