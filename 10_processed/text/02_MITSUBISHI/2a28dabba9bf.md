---
doc_id: 2a28dabba9bf
source: 00_raw/02_MITSUBISHI/sh080808engm_20136fa264f6.pdf
pages: 544
---

<!-- page: 1 -->
# Qn(H)/QnPH/QnPRHCPU User's Manual (Function Explanation, Program Fundamentals)

-Q00JCPU
-Q00CPU
-Q01CPU
-Q02CPU
-Q02HCPU
-Q06HCPU
-Q12HCPU
-Q25HCPU
-Q02PHCPU
-Q06PHCPU
-Q12PHCPU
-Q25PHCPU
-Q12PRHCPU
-Q25PRHCPU

<!-- page: 2 -->


<!-- page: 3 -->
## SAFETY PRECAUTIONS

(Read these precautions before using this product.)

Before using this product, please read this manual and the relevant manuals carefully and pay full attention
to safety to handle the product correctly.

serious consequences.
Observe the precautions of both levels because they are important for personal and system safety.
Make sure that the end users read this manual and then keep the manual in a safe place for future
reference.

#### A - 1

<!-- page: 4 -->
A - 2
[Design Precautions]
 WARNING
Configure safety circuits external to the programmable controller to ensure that the entire system
operates safely even when a fault occurs in the external power supply or the programmable
controller. Failure to do so may result in an accident due to an incorrect output or malfunction.
(1) Configure external safety circuits, such as an emergency stop circuit, protection circuit, and
protective interlock circuit for forward/reverse operation or upper/lower limit positioning.
(2) The programmable controller stops its operation upon detection of the following status, and the
output status of the system will be as shown below.
All outputs may turn on when an error occurs in the part, such as I/O control part, where the CPU
module cannot detect any error. To ensure safety operation in such a case, provide a safety
mechanism or a fail-safe circuit external to the programmable controller. For a fail-safe circuit
example, refer to the QCPU User's Manual (Hardware Design, Maintenance and Inspection).
(3) Outputs may remain on or off due to a failure of an output module relay or transistor. Configure
an external circuit for monitoring output signals that could cause a serious accident.
In an output module, when a load current exceeding the rated current or an overcurrent caused by a
load short-circuit flows for a long time, it may cause smoke and fire. To prevent this, configure an
external safety circuit, such as a fuse.
Configure a circuit so that the programmable controller is turned on first and then the external power
supply.
If the external power supply is turned on first, an accident may occur due to an incorrect output or
malfunction.
For the operating status of each station after a communication failure, refer to relevant manuals for
the network.
Incorrect output or malfunction due to a communication failure may result in an accident.
Q series model
AnS/A series model
All outputs are turned off.
All outputs are turned off.
All outputs are held or turned
off according to the parameter
setting.
Overcurrent or overvoltage protection of the
power supply module is activated.
The CPU module detects an error such as a
watchdog timer error by the self-diagnostic
function.
All outputs are turned off.
Status

<!-- page: 5 -->
A - 3
[Design Precautions]
[Design Precautions]
 WARNING
When changing data of the running programmable controller from a peripheral connected to the
CPU module or from a personal computer connected to an intelligent function module, configure an
interlock circuit in the sequence program to ensure that the entire system will always operate safely.
For program modification and operating status change, read relevant manuals carefully and ensure
the safety before operation.
Especially, in the case of a control from an external device to a remote programmable controller,
immediate action cannot be taken for a problem on the programmable controller due to a
communication failure.
To prevent this, configure an interlock circuit in the sequence program, and determine corrective
actions to be taken between the external device and CPU module in case of a communication
failure.
 CAUTION
Do not install the control lines or communication cables together with the main circuit lines or power
cables.
Keep a distance of 100mm or more between them.
Failure to do so may result in malfunction due to noise.
When a device such as a lamp, heater, or solenoid valve is controlled through an output module, a
large current (approximately ten times greater than normal) may flow when the output is turned from
off to on.
Take measures such as replacing the module with one having a sufficient current rating.
After the CPU module is powered on or is reset, the time taken to enter the RUN status varies
depending on the system configuration, parameter settings, and/or program size.
Design circuits so that the entire system will always operate safely, regardless of the time.

<!-- page: 6 -->
A - 4
[Installation Precautions]
 CAUTION
Use the programmable controller in an environment that meets the general specifications in the
QCPU User's Manual (Hardware Design, Maintenance and Inspection).
Failure to do so may result in electric shock, fire, malfunction, or damage to or deterioration of the
product.
To mount the module, while pressing the module mounting lever located in the lower part of the
module, fully insert the module fixing projection(s) into the hole(s) in the base unit and press the
module until it snaps into place.
Incorrect mounting may cause malfunction, failure or drop of the module.
When using the programmable controller in an environment of frequent vibrations, fix the module
with a screw.
Tighten the screw within the specified torque range.
Undertightening can cause drop of the screw, short circuit or malfunction.
Overtightening can damage the screw and/or module, resulting in drop, short circuit, or malfunction.
When using an extension cable, connect it to the extension cable connector of the base unit
securely.
Check the connection for looseness.
Poor contact may cause incorrect input or output.
When using a memory card, fully insert it into the memory card slot.
Check that it is inserted completely.
Poor contact may cause malfunction.
Shut off the external power supply for the system in all phases before mounting or removing the
module. Failure to do so may result in damage to the product.
A module can be replaced online (while power is on) on any MELSECNET/H remote I/O station or in
the system where a CPU module supporting the online module change function is used.
Note that there are restrictions on the modules that can be replaced online, and each module has its
predetermined replacement procedure.
For details, refer to the relevant sections in the QCPU User's Manual (Hardware Design,
Maintenance and Inspection) and in the manual for the corresponding module.
Do not directly touch any conductive parts and electronic components of the module.
Doing so can cause malfunction or failure of the module.
When using a Motion CPU module and modules designed for motion control, check that the
combinations of these modules are correct before applying power.
The modules may be damaged if the combination is incorrect.
For details, refer to the user's manual for the Motion CPU module.

<!-- page: 7 -->
A - 5
[Wiring Precautions]
[Wiring Precautions]
 WARNING
Shut off the external power supply (all phases) used in the system before installation and wiring.
Failure to do so may result in electric shock or damage to the product.
After wiring, attach the included terminal cover to the module before turning it on for operation.
Failure to do so may result in electric shock.
 CAUTION
Ground the FG and LG terminals to the protective ground conductor dedicated to the programmable
controller.
Failure to do so may result in electric shock or malfunction.
Use applicable solderless terminals and tighten them within the specified torque range. If any spade
solderless terminal is used, it may be disconnected when the terminal screw comes loose, resulting
in failure.
Check the rated voltage and terminal layout before wiring to the module, and connect the cables
correctly.
Connecting a power supply with a different voltage rating or incorrect wiring may cause a fire or
failure.
Connectors for external connection must be crimped or pressed with the tool specified by the
manufacturer, or must be correctly soldered.
Incomplete connections could result in short circuit, fire, or malfunction.
Do not install the control lines or communication cables together with the main circuit lines or power
cables.
Failure to do so may result in malfunction due to noise.
Tighten the terminal screw within the specified torque range.
Undertightening can cause short circuit, fire, or malfunction.
Overtightening can damage the screw and/or module, resulting in drop, short circuit, or malfunction.
Prevent foreign matter such as dust or wire chips from entering the module.
Such foreign matter can cause a fire, failure, or malfunction.

<!-- page: 8 -->
A - 6
[Wiring Precautions]
[Startup and Maintenance Precautions]
 CAUTION
A protective film is attached to the top of the module to prevent foreign matter, such as wire chips,
from entering the module during wiring.
Do not remove the film during wiring.
Remove it for heat dissipation before system operation.
Mitsubishi Electric programmable controllers must be installed in control panels.
Connect the main power supply to the power supply module in the control panel through a relay
terminal block.
Wiring and replacement of a power supply module must be performed by maintenance personnel
who is familiar with protection against electric shock. (For wiring methods, refer to the QCPU User's
Manual (Hardware Design, Maintenance and Inspection)).
 WARNING
Do not touch any terminal while power is on.
Doing so will cause electric shock or malfunction.
Correctly connect the battery connector.
Do not charge, disassemble, heat, short-circuit, solder, or throw the battery into the fire.
Doing so will cause the battery to produce heat, explode, or ignite, resulting in injury and fire.
Shut off the external power supply (all phases) used in the system before cleaning the module or
retightening the terminal screws, connector screws, or module fixing screws.
Failure to do so may result in electric shock or cause the module to fail or malfunction.
Undertightening can cause drop of the screw, short circuit or malfunction.
Overtightening can damage the screw and/or module, resulting in drop, short circuit, or malfunction.

<!-- page: 9 -->
A - 7
[Startup and Maintenance Precautions]
 CAUTION
Before performing online operations (especially, program modification, forced output, and operation
status change) for the running CPU module from the peripheral connected, read relevant manuals
carefully and ensure the safety.
Improper operation may damage machines or cause accidents.
Do not disassemble or modify the modules.
Doing so may cause failure, malfunction, injury, or a fire.
Use any radio communication device such as a cellular phone or PHS (Personal Handy-phone
System) more than 25cm away in all directions from the programmable controller.
Failure to do so may cause malfunction.
Shut off the external power supply for the system in all phases before mounting or removing the
module. Failure to do so may cause the module to fail or malfunction.
A module can be replaced online (while power is on) on any MELSECNET/H remote I/O station or in
the system where a CPU module supporting the online module change function is used.
Note that there are restrictions on the modules that can be replaced online, and each module has its
predetermined replacement procedure.
For details, refer to the relevant sections in the QCPU User's Manual (Hardware Design,
Maintenance and Inspection) and in the manual for the corresponding module.
After the first use of the product, do not perform each of the following operations more than 50 times
(IEC 61131-2/JIS B 3502 compliant).
Exceeding the limit may cause malfunction.
• Mounting/removing the module to/from the base unit
• Mounting/removing the terminal block to/from the module
Do not drop or apply shock to the battery to be installed in the module.
Doing so may damage the battery, causing the battery fluid to leak inside the battery.
If the battery is dropped or any shock is applied to it, dispose of it without using.
Before handling the module, touch a grounded metal object to discharge the static electricity from
the human body.
Failure to do so may cause the module to fail or malfunction.

<!-- page: 10 -->
A - 8
[Disposal Precautions]
[Transportation Precautions]
 CAUTION
When disposing of this product, treat it as industrial waste.
When disposing of batteries, separate them from other wastes according to the local regulations.
(For details of the battery directive in EU member states, refer to the QCPU User's Manual
(Hardware Design, Maintenance and Inspection).)
 CAUTION
When transporting lithium batteries, follow the transportation regulations.
(For details of the regulated models, refer to the QCPU User's Manual (Hardware Design,
Maintenance and Inspection).)

<!-- page: 11 -->
## CONDITIONS OF USE FOR THE PRODUCT

(1) Mitsubishi programmable controller ("the PRODUCT") shall be used in conditions;

i) where any problem, fault or failure occurring in the PRODUCT, if any, shall not lead to any major or serious accident;

and

ii) where the backup and fail-safe function are systematically or automatically provided outside of the PRODUCT for the

case of any problem, fault or failure occurring in the PRODUCT.

(2) The PRODUCT has been designed and manufactured for the purpose of being used in general industries.

MITSUBISHI SHALL HAVE NO RESPONSIBILITY OR LIABILITY (INCLUDING, BUT NOT LIMITED TO ANY AND ALL

RESPONSIBILITY OR LIABILITY BASED ON CONTRACT, WARRANTY, TORT, PRODUCT LIABILITY) FOR ANY

INJURY OR DEATH TO PERSONS OR LOSS OR DAMAGE TO PROPERTY CAUSED BY the PRODUCT THAT ARE

OPERATED OR USED IN APPLICATION NOT INTENDED OR EXCLUDED BY INSTRUCTIONS, PRECAUTIONS, OR

WARNING CONTAINED IN MITSUBISHI'S USER, INSTRUCTION AND/OR SAFETY MANUALS, TECHNICAL

BULLETINS AND GUIDELINES FOR the PRODUCT.

("Prohibited Application")

Prohibited Applications include, but not limited to, the use of the PRODUCT in;

  - Nuclear Power Plants and any other power plants operated by Power companies, and/or any other cases in which the

public could be affected if any problem or fault occurs in the PRODUCT.

  - Railway companies or Public service purposes, and/or any other cases in which establishment of a special quality

assurance system is required by the Purchaser or End User.

  - Aircraft or Aerospace, Medical applications, Train equipment, transport equipment such as Elevator and Escalator,

Incineration and Fuel devices, Vehicles, Manned transportation, Equipment for Recreation and Amusement, and

Safety devices, handling of Nuclear or Hazardous Materials or Chemicals, Mining and Drilling, and/or other

applications where there is a significant risk of injury to the public or property.

Notwithstanding the above restrictions, Mitsubishi may in its sole discretion, authorize use of the PRODUCT in one or

more of the Prohibited Applications, provided that the usage of the PRODUCT is limited only for the specific

applications agreed to by Mitsubishi and provided further that no special quality assurance or fail-safe, redundant or

other safety features which exceed the general specifications of the PRODUCTs are required. For details, please

contact the Mitsubishi representative in your region.

#### A - 9

<!-- page: 12 -->
A - 10
REVISIONS
*The manual number is given on the bottom left of the back cover.
Print date
Manual number
Revision
Dec., 2008
SH(NA)-080808ENG-A
First edition
Mar., 2009
SH(NA)-080808ENG-B
Partial correction
SAFETY PRECAUTIONS, INTRODUCTION, MANUALS, MANUAL PAGE
ORGANIZATION, Section 1.3, 1.6, 2.2.2, 2.2.3, 2.3, 2.3.4, 2.3.5, 3.3, 3.7,
3.8.1, 3.8.2, 4.1.1, 4.1.2, 4.2.2, 4.2.3, 5.1.1, 5.2.1, 5.2.5, 5.2.6, 5.2.8, 6.1,
6.3, 6.5, 6.6.1, 6.6.5, 6.11.3, 6.12.2, 6.13.3, 6.14, 6.15.2, 6.20, 6.22.2, 6.22.4,
CHAPTER 7, Section 7.1.2, 7.2, 8.2, 9.1, 9.2, 9.2.11, 9.3.3, 9.5.2, 9.7.4, 9.10,
10.1.1, 10.1.2, Appendix 1, Appendix 3
Nov., 2009
SH(NA)-080808ENG-C
Partial correction
SAFETY PRECAUTIONS, Section 4.2.2, 9.2.10, 9.7.4
Addition
CONDITIONS OF USE FOR THE PRODUCT
May, 2010
SH(NA)-080808ENG-D
Partial correction
SAFETY PRECAUTIONS, MANUALS, Section 1.5.1, 1.5.2, 2.1, 2.2.1, 2.2.3,
2.4, 3.7, 4.2.2, 5.1.1, 5.1.4, 5.2.9, 6.2, 6.5, 6.6.2, 6.6.3, 6.6.4, 6.11.2, 6.12.2,
6.13.1, 6.14, 6.17.1, 6.22, 6.24, 7.1.3, 8.1.1, 9.2.9, 9.2.10, 9.3.1, 9.5.1, 9.7,
9.8, 9.9, 9.10.1, 9.11.1, 9.11.2, 9.12.3, 9.13.2, 10.1.2, Appendix 2.1,
Appendix 2.2, Appendix 2.3, Appendix 2.4
May, 2011
SH(NA)-080808ENG-E
Partial correction
SAFETY PRECAUTIONS, GENERIC TERMS AND ABBREVIATIONS,
Section 3.1, 3.4, 3.6, 3.8.1, 3.8.2, 5.1.1, 5.1.2, 5.1.5, 5.2.1, 5.2.8, 5.2.9, 6.5,
6.25, 7.2, CHAPTER 8, Section 9.2, 9.2.4, 9.2.10, 9.3.2, 9.3.3, 9.10, 10.1.3
Deletion
CHAPTER 12
Sep., 2011
SH(NA)-080808ENG-F
Partial correction
SAFETY PRECAUTIONS, INTRODUCTION, MANUAL PAGE
ORGANIZATION, Section 2.4.5, 5.2.6, 6.24, 9.2, 9.2.10, 9.12.4
Oct., 2011
SH(NA)-080808ENG-G
Partial correction
GENERIC TERMS AND ABBREVIATIONS, Section 1.5.2, 3.8, 4.2.2, 6.22.2,
6.22.4, 10.1.2
May, 2012
SH(NA)-080808ENG-H
Partial correction
Section 5.2.8, 6.2, 6.12.3, 8.1.1, 8.1.2, 9.1, 9.2.13, 9.3.2, 9.3.3, 9.7, 9.7.4,
Appendix 1
Jan., 2014
SH(NA)-080808ENG-I
Partial correction
GENERIC TERMS AND ABBREVIATIONS, Section 4.2.1, 5.2.1, 5.2.5,
5.2.10, 6.12.3, 9.1, 9.7.2, 9.7.6, 10.1.3, Appendix 2.2, 2.3
Jul. 2014
SH(NA)-080808ENG-J
Partial correction
GENERIC TERMS AND ABBREVIATIONS, Section 1.5.2, 3.8, 4.2.2, 6.22.2,
6.22.4, 10.1.2

<!-- page: 13 -->
|Print date|Manual number|Revision|
|---|---|---|
|Dec., 2015|SH(NA)-080808ENG-K|Partial correction|
|Dec., 2017|SH(NA)-080808ENG-L|Partial correction|
|Apr., 2019|SH(NA)-080808ENG-M|Partial correction|

Japanese manual version SH-080803-O

This manual confers no industrial property rights or any rights of any other kind, nor does it confer any patent licenses.

Mitsubishi Electric Corporation cannot be held responsible for any problems involving industrial property rights which may

occur as a result of using the contents noted in this manual.

© 2008 MITSUBISHI ELECTRIC CORPORATION

#### A - 11

<!-- page: 14 -->
**INTRODUCTION**

This manual describes the memory maps, functions, programs, I/O number assignment, and devices of the Q series CPU
module.

Before using this product, please read this manual and the relevant manuals carefully and develop familiarity with the
functions and performance of the Q series programmable controller to handle the product correctly.
When applying the program examples introduced in this manual to the actual system, ensure the applicability and confirm that
it will not cause system control problems.

Relevant CPU module

This manual does not describe the specifications of the power supply modules, base units, extension cables, memory
cards, and batteries.
For details, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

For multiple CPU systems, refer to the following.

QCPU User's Manual (Multiple CPU System)

For redundant systems, refer to the following.

QnPRHCPU User's Manual (Redundant System)

#### A - 12

<!-- page: 15 -->
CHAPTER1 OVERVIEW 1-1 to 1-20

1.1 Processing Order in the CPU Module.................................................................................... 1 - 1

1.2 Storing and Executing Programs ........................................................................................... 1 - 2

1.3 Structured Programming........................................................................................................ 1 - 3

1.4 Devices and Instructions Useful for Programming................................................................. 1 - 6

1.5 Features................................................................................................................................. 1 - 11

1.5.1 Features of the Basic model QCPU ..................................................................................1 - 11

1.5.2 Features of the High Performance model QCPU..............................................................1 - 13

1.5.3 Features of the Process CPU ...........................................................................................1 - 15

1.5.4 Features of the Redundant CPU.......................................................................................1 - 17

1.6 Checking Serial Number and Function Version ..................................................................... 1 - 19

CHAPTER2 SEQUENCE PROGRAMS 2-1 to 2-51

2.1 Sequence Program Overview................................................................................................ 2 - 1

2.2 Sequence Program Configuration.......................................................................................... 2 - 3

2.2.1 Main routine program ........................................................................................................2 - 4

2.2.2 Subroutine program ..........................................................................................................2 - 5

2.2.3 Interrupt program ..............................................................................................................2 - 6

2.3 Settings When Program is Divided ....................................................................................... 2 - 14

2.3.1 Initial execution type program ...........................................................................................2 - 19

2.3.2 Scan execution type program ...........................................................................................2 - 22

2.3.3 Low-speed execution type program ..................................................................................2 - 23

2.3.4 Stand-by type program......................................................................................................2 - 31

2.3.5 Fixed scan execution type program ..................................................................................2 - 36

2.3.6 Changing the program execution type ..............................................................................2 - 40

2.4 Data Used in Sequence Programs ........................................................................................ 2 - 42

2.4.1 BIN (Binary Code) .............................................................................................................2 - 45

2.4.2 HEX (Hexadecimal)...........................................................................................................2 - 46

2.4.3 BCD (Binary-coded Decimal) ............................................................................................2 - 47

2.4.4 Real number (Floating-point data) ....................................................................................2 - 48

2.4.5 Character string data.........................................................................................................2 - 51

CHAPTER3 CPU MODULE OPERATION 3-1 to 3-16

3.1 Initial Processing.................................................................................................................... 3 - 1

3.2 I/O Refresh (Refresh Processing with Input/Output Modules)............................................... 3 - 2

#### A - 13

<!-- page: 16 -->
3.3 Program Operation ................................................................................................................ 3 - 2

3.4 END Processing..................................................................................................................... 3 - 3

3.5 Operation Processing in the RUN, STOP, or PAUSE Status ................................................. 3 - 4

3.6 Operation Processing during Momentary Power Failure ....................................................... 3 - 6

3.7 Data Clear Processing........................................................................................................... 3 - 7

3.8 I/O Processing and Response Delay..................................................................................... 3 - 9

3.8.1 Refresh mode....................................................................................................................3 - 10

3.8.2 Direct mode.......................................................................................................................3 - 14

CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER 4-1 to 4-17

4.1 Base Unit Assignment............................................................................................................ 4 - 1

4.1.1 Base mode ........................................................................................................................4 - 1

4.1.2 Base unit assignment setting ............................................................................................4 - 2

4.2 I/O Number Assignment......................................................................................................... 4 - 4

4.2.1 Concept of I/O number assignment ..................................................................................4 - 5

4.2.2 Setting I/O numbers ..........................................................................................................4 - 8

4.2.3 I/O number setting example ..............................................................................................4 - 14

4.2.4 Checking I/O numbers ......................................................................................................4 - 17

CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE 5-1 to 5-51

5.1 Memories Used for Basic Model QCPU................................................................................. 5 - 1

5.1.1 Memory composition and storable data ............................................................................5 - 1

5.1.2 Program memory ..............................................................................................................5 - 3

5.1.3 Standard ROM ..................................................................................................................5 - 6

5.1.4 Standard RAM...................................................................................................................5 - 7

5.1.5 Operating and writing programs in the standard ROM (boot operation) ...........................5 - 9

5.2 Memories Used for High Performance model QCPU, Process CPU, and Redundant CPU.. 5 - 13

5.2.1 Memory composition and storable data ............................................................................5 - 13

5.2.2 Program memory ..............................................................................................................5 - 16

5.2.3 Standard ROM ..................................................................................................................5 - 19

5.2.4 Standard RAM...................................................................................................................5 - 20

5.2.5 Memory card .....................................................................................................................5 - 22

5.2.6 Writing to the standard ROM and Flash card by GX Developer........................................5 - 26

5.2.7 Automatic all data write from memory card to standard ROM...........................................5 - 31

5.2.8 Operating the program in the standard ROM and memory card (boot operation).............5 - 34

5.2.9 Details of written files ........................................................................................................5 - 39

5.2.10 Specifying valid parameters (parameter-valid drive setting) .............................................5 - 40

5.3 Program File Structure........................................................................................................... 5 - 41

5.4 File Operations by GX Developer and Handling Precautions................................................ 5 - 43

5.4.1 File operations...................................................................................................................5 - 43

5.4.2 Precautions for handling files ............................................................................................5 - 44

5.4.3 File size .............................................................................................................................5 - 45

5.4.4 Units of file sizes ...............................................................................................................5 - 48

#### A - 14

<!-- page: 17 -->
A - 15
CHAPTER6  FUNCTIONS
6-1 to 6-151
6.1
Function List...........................................................................................................................6 - 1
6.2
Constant Scan .......................................................................................................................6 - 4
6.3
Latch Function .......................................................................................................................6 - 8
6.4
Output Mode at Operating Status Change (STOP to RUN)...................................................6 - 11
6.5
Clock Function .......................................................................................................................6 - 14
6.6
Remote Operation..................................................................................................................6 - 19
6.6.1
Remote RUN/STOP ..........................................................................................................6 - 19
6.6.2
Remote PAUSE.................................................................................................................6 - 22
6.6.3
Remote RESET.................................................................................................................6 - 25
6.6.4
Remote latch clear ............................................................................................................6 - 29
6.6.5
Relationship between remote operation and RUN/STOP status of the CPU module .......6 - 31
6.7
Q Series-compatible Module Input Response Time Selection (I/O Response Time).............6 - 32
6.8
Error Time Output Mode Setting ............................................................................................6 - 34
6.9
H/W Error Time PLC Operation Mode Setting .......................................................................6 - 35
6.10 Intelligent Function Module Switch Setting ............................................................................6 - 36
6.11
Monitor Function ....................................................................................................................6 - 38
6.11.1
Monitor condition setting ...................................................................................................6 - 39
6.11.2
Local device monitor/test ..................................................................................................6 - 45
6.11.3
External input/output forced on/off ...................................................................................6 - 48
6.12 Writing Programs While CPU Module is in RUN Status ........................................................6 - 54
6.12.1
Online change (ladder mode)............................................................................................6 - 54
6.12.2
Online change (files) ........................................................................................................6 - 58
6.12.3
Precautions for online change...........................................................................................6 - 60
6.13 Execution Time Measurement ...............................................................................................6 - 65
6.13.1
Program monitor list ..........................................................................................................6 - 65
6.13.2
Interrupt program monitor list ............................................................................................6 - 69
6.13.3
Scan time measurement ..................................................................................................6 - 70
6.14 Sampling Trace Function .......................................................................................................6 - 74
6.15 Debug Function from Multiple GX Developers.......................................................................6 - 87
6.15.1
Simultaneous monitoring from multiple GX Developers function ......................................6 - 87
6.15.2
Online change function from multiple GX Developers .....................................................6 - 89
6.16 Watchdog Timer (WDT) .........................................................................................................6 - 91
6.17 Self-diagnostic Function.........................................................................................................6 - 93
6.17.1
Interrupt caused by an error..............................................................................................6 - 102
6.17.2
LEDs indicating errors.......................................................................................................6 - 103
6.17.3
Error clear .........................................................................................................................6 - 104
6.18 Error History...........................................................................................................................6 - 105
6.18.1
Basic model QCPU ...........................................................................................................6 - 105
6.18.2
High Performance model QCPU, Process CPU, and Redundant CPU ............................6 - 106
6.19 System Protection..................................................................................................................6 - 107
6.19.1
Password registration........................................................................................................6 - 108
6.19.2
Remote password ............................................................................................................6 - 110
6.20 System Display of CPU Module with GX Developer..............................................................6 - 115
6.21 LED Display ...........................................................................................................................6 - 120

<!-- page: 18 -->
6.21.1 Methods for turning off the LEDs.......................................................................................6 - 121

6.21.2 LED indication priority .......................................................................................................6 - 122

6.22 High Speed Interrupt Function............................................................................................... 6 - 125

6.22.1 High speed interrupt program execution function .............................................................6 - 126

6.22.2 High speed I/O refresh and high speed buffer transfer functions......................................6 - 127

6.22.3 Processing time.................................................................................................................6 - 129

6.22.4 Restrictions .......................................................................................................................6 - 131

6.23 Interrupt from Intelligent Function Module ............................................................................. 6 - 134

6.24 Serial Communication Function............................................................................................. 6 - 135

6.25 Service Processing ................................................................................................................ 6 - 143

6.25.1 Module service interval time read .....................................................................................6 - 143

6.26 Initial Device Value................................................................................................................. 6 - 144

6.27 Memory Check Function........................................................................................................ 6 - 149

CHAPTER7 COMMUNICATIONS WITH INTELLIGENT FUNCTION MODULE

7-1 to 7-10

7.1 Communications between CPU Module and Intelligent Function Module ............................. 7 - 1

7.1.1 Initial setting and auto refresh setting by GX Configurator................................................7 - 2

7.1.2 Initial setting by initial device value ...................................................................................7 - 5

7.1.3 Communications with the FROM and TO instructions ......................................................7 - 5

7.1.4 Communications using the intelligent function module device..........................................7 - 6

7.1.5 Communications using the intelligent function module dedicated instruction ...................7 - 8

7.2 Access to the AnS/A Series Special Function Modules ......................................................... 7 - 10

CHAPTER8 PARAMETERS 8-1 to 8-34

8.1 PLC Parameters .................................................................................................................... 8 - 2

8.1.1 Basic model QCPU ...........................................................................................................8 - 2

8.1.2 High Performance model QCPU, Process CPU, and Redundant CPU ............................8 - 14

8.2 Redundant Parameters ......................................................................................................... 8 - 27

8.3 Network Parameters .............................................................................................................. 8 - 29

8.4 Remote Password.................................................................................................................. 8 - 34

CHAPTER9 DEVICES 9-1 to 9-109

9.1 Device List ............................................................................................................................. 9 - 1

9.2 Internal User Devices............................................................................................................. 9 - 5

9.2.1 Input (X) ............................................................................................................................9 - 8

9.2.2 Output (Y)..........................................................................................................................9 - 10

9.2.3 Internal relay (M) ...............................................................................................................9 - 11

9.2.4 Latch relay (L) ...................................................................................................................9 - 12

9.2.5 Annunciator (F) .................................................................................................................9 - 14

9.2.6 Edge relay (V) ...................................................................................................................9 - 20

9.2.7 Link relay (B) .....................................................................................................................9 - 21

#### A - 16

<!-- page: 19 -->
A - 17
9.2.8
Link special relay (SB) ......................................................................................................9 - 23
9.2.9
Step relay (S) ....................................................................................................................9 - 24
9.2.10
Timer (T)............................................................................................................................9 - 25
9.2.11
Counter (C) .......................................................................................................................9 - 34
9.2.12
Data register (D)................................................................................................................9 - 40
9.2.13
Link register (W)................................................................................................................9 - 41
9.2.14
Link special register (SW) .................................................................................................9 - 43
9.3
Internal System Devices ........................................................................................................9 - 44
9.3.1
Function devices (FX, FY, FD) ..........................................................................................9 - 44
9.3.2
Special relay (SM).............................................................................................................9 - 47
9.3.3
Special register (SD) .........................................................................................................9 - 48
9.4
Link Direct Device..................................................................................................................9 - 49
9.5
Module Access Devices.........................................................................................................9 - 53
9.5.1
Intelligent function module device .....................................................................................9 - 53
9.5.2
Cyclic transmission area device........................................................................................9 - 56
9.6
Index Register (Z) ..................................................................................................................9 - 57
9.6.1
Index register (Z)...............................................................................................................9 - 57
9.6.2
Switching between the scan execution type and low-speed execution type programs.....9 - 59
9.6.3
Switching from the scan execution type/low-speed execution type program to the
interrupt/fixed scan execution type program..........................................................9 - 60
9.7
File Register (R).....................................................................................................................9 - 64
9.7.1
File register data storage location .....................................................................................9 - 65
9.7.2
File register size ................................................................................................................9 - 65
9.7.3
Differences in available accesses by storage memory .....................................................9 - 66
9.7.4
Registration procedure for the file register ........................................................................9 - 67
9.7.5
Specification methods of the file register ..........................................................................9 - 73
9.7.6
Precautions for using the file register................................................................................9 - 74
9.8
Nesting (N).............................................................................................................................9 - 77
9.9
Pointer (P)..............................................................................................................................9 - 78
9.9.1
 Local pointer.....................................................................................................................9 - 79
9.9.2
Common pointer................................................................................................................9 - 81
9.10 Interrupt Pointer (I).................................................................................................................9 - 84
9.10.1
List of interrupt pointer numbers and interrupt factors ......................................................9 - 86
9.11
Other Devices ........................................................................................................................9 - 93
9.11.1
SFC block device (BL) ......................................................................................................9 - 93
9.11.2
SFC transition device (TR)................................................................................................9 - 93
9.11.3
Network No. specification device (J) .................................................................................9 - 93
9.11.4
I/O No. specification device (U).........................................................................................9 - 94
9.11.5
Macro instruction argument device (VD)...........................................................................9 - 95
9.12 Constants...............................................................................................................................9 - 96
9.12.1
Decimal constant (K).........................................................................................................9 - 96
9.12.2
Hexadecimal constant (H).................................................................................................9 - 96
9.12.3
Real number (E)................................................................................................................9 - 97
9.12.4
Character string (" ")..........................................................................................................9 - 98
9.13 Convenient Usage of Devices................................................................................................9 - 99
9.13.1
Global device ....................................................................................................................9 - 99
9.13.2
Local device ......................................................................................................................9 - 100

<!-- page: 20 -->
CHAPTER10 CPU MODULE PROCESSING TIME 10-1 to 10-22

10.1 Scan Time.............................................................................................................................. 10 - 1

10.1.1 Scan time structure ...........................................................................................................10 - 1

10.1.2 Time required for each processing included in scan time .................................................10 - 6

10.1.3 Factors that increase the scan time ..................................................................................10 - 15

10.1.4 Factors that shorten the scan time....................................................................................10 - 20

CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE

11-1 to 11-15

11.1 Basic Model QCPU................................................................................................................ 11 - 1

11.1.1 Items to be Considered for Creating Programs.................................................................11 - 1

11.1.2 Hardware Check ...............................................................................................................11 - 2

11.1.3 Procedure for writing a program........................................................................................11 - 4

11.1.4 Procedure for Boot Operation ...........................................................................................11 - 6

11.2 High Performance Model QCPU, Process CPU, and Redundant CPU ................................. 11 - 7

11.2.1 Items to be Considered for Creating Programs.................................................................11 - 7

11.2.2 Hardware Check ...............................................................................................................11 - 8

11.2.3 Procedure for Writing One Program..................................................................................11 - 10

11.2.4 Procedure for Writing Multiple Programs ..........................................................................11 - 12

11.2.5 Procedure for Boot Operation ...........................................................................................11 - 15

APPENDICES APPX-1 to APPX-13

Appendix 1 List of Parameter Numbers ......................................................................................... APPX- 1

Appendix 2 Upgrade by Function Addition..................................................................................... APPX- 5

Appendix 2.1 Upgrade of the Basic model QCPU...............................................................APPX- 5

Appendix 2.2 Upgrade of the High Performance model QCPU..............................................APPX- 8

Appendix 2.3 Upgrade of the Process CPU.......................................................................APPX- 10

Appendix 2.4 Upgrade of the Redundant CPU...................................................................APPX- 11

Appendix 3 Device Point Assignment Sheet.................................................................................. APPX- 12

INDEX INDEX-1 to INDEX-4

#### A - 18

<!-- page: 21 -->
## **MANUALS**

To understand the main specifications, functions, and usage of the CPU module, refer to the basic manuals.
Read other manuals as well when using a different type of CPU module and its functions.
Order each manual as needed, referring to the following list.

|Number (in the list below)|CPU module|
|---|---|
|1)|Basic model QCPU|
|2)|High Performance model QCPU|
|3)|Process CPU|
|4)|Redundant CPU|

: Basic manual, : Other CPU module manuals

|Manual name<br>< Manual number (model code) >|Description|Manual type||||
|---|---|---|---|---|---|
|**Manual name**<br>**< Manual number (model code) >**|**Description**|**1)**|**2)**|**3)**|**4)**|

User's manual

|QCPU User's Manual (Hardware Design,<br>Maintenance and Inspection)<br>< SH-080483ENG (13JR73) >|Specifications of the hardware (CPU modules, power<br>supply modules, base units, extension cables, and<br>memory cards), system maintenance and inspection,<br>troubleshooting, and error codes|
|---|---|
|Qn(H)/QnPH/QnPRHCPUCPU Users Manual<br>(Function Explanation, Program Fundamentals)<br>< SH-080807ENG (13JZ27) >|Functions, methods, and devices for programming|
|QCPU User's Manual (Multiple CPU System)<br>< SH-080485ENG (13JR75) >|Information for configuring a multiple CPU system<br>(system configuration, I/O numbers, communication<br>between CPU modules, and communication with the<br>input/output modules and intelligent function modules)|
|QnPRHCPU User's Manual (Redundant System)<br>< SH-080486ENG (13JR768) >|Information on redundant system configuration<br>(system configuration, functions, communication with<br>external devices, and troubleshooting)|

|Programming manual||
|---|---|
|MELSEC-Q/L Programming Manual (Common<br>Instruction)<br>< SH-080809ENG (13JW10) >|How to use sequence instructions, basic instructions,<br>and application instructions|
|MELSEC-Q/L/QnA Programming Manual (SFC)<br>< SH-080041 (13JF60) >|System configuration, performance specifications,<br>functions, programming, debugging, and error codes<br>for SFC (MELSAP3) programs|
|MELSEC-Q/L Programming Manual (MELSAP-L)<br>< SH-080076 (13JF61) >|Programming methods, specifications, and functions<br>for SFC (MELSAP-L) programs|
|MELSEC-Q/L Programming Manual (Structured<br>Text)<br>< SH-080366E (13JF68) >|Programming methods using structured languages|
|MELSEC-Q/L/QnA Programming Manual (PID<br>Control Instructions)<br>< SH-080040 (13JF59) >|Dedicated instructions for PID control|
|MELSEC-Q Programming/Structured Programming<br>Manual (Process Control Instructions)<br>< SH-080316E (13JF67) >|Dedicated instructions for process control|

#### A - 19

<!-- page: 22 -->
Other relevant manuals

|Manual name|Description|
|---|---|
|MELSEC-Q CC-Link IE Controller Network<br>Reference Manual<br>< SH-080668ENG (13JV16) >|Specifications, procedures and settings before system operation, parameter setting,<br>programming, and troubleshooting of the CC-Link IE Controller Network module|
|Q Corresponding MELSECNET/H Network System<br>Reference Manual (PLC to PLC network)<br>< SH-080049 (13JF92) >|Specifications, procedures and settings before system operation, parameter setting,<br>programming, and troubleshooting of a MELSECNET/H network system (PLC to PLC<br>network)|
|Q Corresponding MELSECNET/H Network System<br>Reference Manual (Remote I/O network)<br>< SH-080124 (13JF96) >|Specifications, procedures and settings before system operation, parameter setting,<br>programming, and troubleshooting of a MELSECNET/H network system (remote I/O<br>network)|
|Q Corresponding Ethernet Interface Module User's<br>Manual (Basic)<br>< SH-080009 (13JL88) >|Specifications, procedures for data communication with external devices, line<br>connection (open/close), fixed buffer communication, random access buffer<br>communication, and troubleshooting of the Ethernet module|
|MELSEC-Q/L Ethernet Interface Module User's<br>Manual (Application)<br>< SH-080010 (13JL89) >|E-mail function, programmable controller CPU status monitoring function,<br>communication via MELSECNET/H or MELSECNET/10, communication using the<br>data link instructions, and file transfer function (FTP server) of the Ethernet module|
|MELSEC-Q CC-Link System Master/Local Module<br>User's Manual<br>< SH-080394E (13JR64) >|System configuration, performance specifications, functions, handling, wiring, and<br>troubleshooting of the QJ61BT11N|
|Q Corresponding Serial Communication Module<br>User's Manual (Basic)<br>< SH-080006 (13JL86) >|Overview, system configuration, specifications, procedures before operation, basic<br>data communication method with external devices, maintenance and inspection, and<br>troubleshooting for using the serial communication module|
|MELSEC-Q/L Serial Communication Module User's<br>Manual (Application)<br>< SH-080007 (13JL87) >|Special functions (specifications, usage, and settings and data communication<br>method with external devices of the serial communication module|
|MELSEC Communication Protocol Reference<br>Manual<br>< SH-080008 (13JF89) >|Communication method using the MC protocol, which reads/writes data to/from the<br>CPU module via the serial communication module or Ethernet module|
|GX Developer Version 8 Operating Manual<br>< SH-080373E (13JU41) >|Operating methods of GX Developer, such as programming and printout|

#### A - 20

<!-- page: 23 -->
## **MANUAL PAGE ORGANIZATION**

*The above page illustration is for explanation purpose only, and is different from the actual page.

|Icons|||Description|
|---|---|---|---|
|**Basic model**<br>**QCPU**|**High**<br>**Performance**<br>**model QCPU**<br>**Process**|** CPU**<br>**Redundant CPU**||
|**Basic**|**High**<br>**performance**<br>**Proce**|**ss**<br>**Redundant**|Icons indicate that specifications<br>described on the page contain some<br>precautions.|

#### A - 21

<!-- page: 24 -->
In addition, this manual uses the following types of explanations.

In addition to description of the page, notes or functions that require special attention are described here.

The reference related to the page or useful information are described here.

#### A - 22

<!-- page: 25 -->
## **GENERIC TERMS AND ABBREVIATIONS**

Unless otherwise specified, this manual uses the following generic terms and abbreviations.

- indicates a part of the model or version.

(Example): Q33B, Q35B, Q38B, Q312 B Q3 B

**Generic term/abbreviation** **Description**

|CPU module type||
|---|---|
|CPU module|Generic term for the Basic model QCPU, High Performance model QCPU, Process CPU, and<br>Redundant CPU|
|Basic model QCPU|Generic term for the Q00JCPU, Q00CPU, and Q01CPU|
|High Performance model QCPU|Generic term for the Q02CPU, Q02HCPU, Q06HCPU, Q12HCPU, and Q25HCPU|
|Process CPU|Generic term for the Q02PHCPU, Q06PHCPU, Q12PHCPU, and Q25PHCPU|
|Redundant CPU|Generic term for the Q12PRHCPU and Q25PRHCPU|
|Motion CPU|Generic term for Mitsubishi Electric motion controllers, Q172CPUN, Q173CPUN, Q172HCPU,<br>Q173HCPU, Q172CPUN-T, Q173CPUN-T, Q172HCPU-T, Q173HCPU-T, Q172DCPU,<br>Q173DCPU, Q172DCPU-S1, Q173DCPU-S1, Q172DSCPU, and Q173DSCPU|
|PC CPU module|Generic term for MELSEC-Q series PC CPU modules, PPC-CPU852(MS)-512 manufactured<br>by CONTEC Co., Ltd.|
|C Controller module|Generic term for the Q06CCPU-V, and Q06CCPU-V-B, Q12DCCPU-V, and Q24DHCCPUV C<br>Controller modules|

|CPU module model||
|---|---|
|QnHCPU|Generic term for the Q02HCPU, Q06HCPU, Q12HCPU, and Q25HCPU|
|Qn(H)CPU|Generic term for the Q02CPU, Q02HCPU, Q06HCPU, Q12HCPU, and Q25HCPU|
|QnPHCPU|Generic term for the Q02PHCPU, Q06PHCPU, Q12PHCPU, and Q25PHCPU|
|QnPRHCPU|Generic term for the Q12PRHCPU and Q25PRHCPU|

|Redundant CPU||
|---|---|
|Control system|Primary system for control and network communication in the redundant system|
|Standby system|Backup system in the redundant system|
|System A|System to which the system A connector of tracking cable is connected|
|System B|System to which the system B connector of tracking cable is connected|

|Base unit type||
|---|---|
|Base unit|Generic term for the main base unit, extension base unit, slim type main base unit, redundant<br>power main base unit, redundant power extension base unit, and multiple CPU high speed<br>main base unit|
|Main base unit|Generic term for the Q3<br>B, Q3<br>SB, Q3<br>RB, and Q3<br>DB|
|Extension base unit|Generic term for the Q5<br>B, Q6<br>B, Q6<br>RB, Q6<br>WRB, QA1S5<br>B, QA1S6<br>B,<br>QA1S6ADP+A1S5<br>B/A1S6<br>B, QA6<br>B, and QA6ADP+A5<br>B/A6<br>B|
|Slim type main base unit|Another name for the Q3<br>SB|
|Redundant power main base unit|Another name for the Q3<br>RB|
|Redundant power extension base unit|Another name for the Q6<br>RB|
|Redundant type extension base unit|Another name for the Q6<br>WRB|
|Multiple CPU high speed main base<br>unit|Another name for the Q3<br>DB|
|Redundant base unit|Generic term for the Q3<br>RB, Q6<br>RB, and Q6<br>WRB|
|Redundant power supply base unit|Generic term for the Q3<br>RB and Q6<br>RB|

#### A - 23

<!-- page: 26 -->
**Generic term/abbreviation** **Description**

|Base unit model||
|---|---|
|Q3<br>B|Generic term for the Q33B, Q35B, Q38B, and Q312B main base units|
|Q3<br>SB|Generic term for the Q32SB, Q33SB, and Q35SB slim type main base units|
|Q3<br>RB|Another name for the Q38RB main base unit for redundant power supply system|
|Q3<br>DB|Generic term for the Q35DB, Q38DB and Q312DB multiple CPU high speed main base units|
|Q5<br>B|Generic term for the Q52B and Q55B extension base units|
|Q6<br>B|Generic term for the Q63B, Q65B, Q68B, and Q612B extension base units|
|Q6<br>RB|Another name for the Q68RB extension base unit for redundant power supply system|
|Q6<br>WRB|Another name for the Q65WRB extension base unit for redundant power supply system|
|QA1S5<br>B|Another name for the QA1S51B extension base unit|
|QA1S6<br>B|Generic term for the QA1S65B and QA1S68B extension base units|
|QA6<br>B|Generic term for the QA65B and QA68B extension base units|
|A5<br>B|Generic term for the A52B, A55B, and A58B extension base units|
|A6<br>B|Generic term for the A62B, A65B, and A68B extension base units|
|QA6ADP+A5<br>B/A6<br>B|Abbreviation for A large type extension base unit on which the QA6ADP is mounted|
|QA1S6ADP+A1S5<br>B/A1S6<br>B|Abbreviation for A small type extension base unit on which the QA1S6ADP is mounted|

|Power supply module||
|---|---|
|Power supply module|Generic term for the Q series power supply module, slim type power supply module, and redundant<br>power supply module|
|Q series power supply module|Generic term for the Q61P-A1, Q61P-A2, Q61P, Q61P-D, Q62P, Q63P, Q64P, and Q64PN power<br>supply modules|
|AnS series power supply module|Generic term for the A1S61PN, A1S62PN, and A1S63P power supply modules|
|A series power supply module|Generic term for the A61P, A61PN, A62P, A63P, A68P, A61PEU, and A62PEU power supply<br>modules|
|Slim type power supply module|Abbreviation for the Q61SP slim type power supply module|
|Redundant power supply module|Generic term for the Q63RP and Q64RP power supply modules for redundant power supply system|

|Network||
|---|---|
|MELSECNET/H|Abbreviation for the MELSECNET/H network system|
|Ethernet|Abbreviation for the Ethernet network system|
|CC-Link|Abbreviation for the Control & Communication Link|

|Memory card||
|---|---|
|Memory card|Generic term for the SRAM card, Flash card, and ATA card|
|SRAM card|Generic term for the Q2MEM-1MBSN, Q2MEM-1MBS, Q2MEM-2MBSN, Q2MEM-2MBS, and<br>Q3MEM-4MBS SRAM cards|
|Flash card|Generic term for the Q2MEM-2MBF and Q2MEM-4MBF Flash cards|
|ATA card|Generic term for the Q2MEM-8MBA, Q2MEM-16MBA, and Q2MEM-32MBA ATA cards|

|Others||
|---|---|
|GX Developer|Product name for SW<br>D5C-GPPW-E GPP function software package compatible with the Q<br>series|
|QA6ADP|Abbreviation for the QA6ADP QA conversion adapter module|
|QA1S6ADP|Abbreviation for the QA1S6ADP(-S1) Q-AnS base unit conversion adapter|
|Extension cable|Generic term for the QC05B, QC06B, QC12B, QC30B, QC50B, and QC100B extension cables|
|Tracking cable|Generic term for the QC10TR and QC30TR tracking cables for redundant systems|
|Battery|Generic term for the Q6BAT, Q7BATN, Q7BAT, and Q8BAT CPU module batteries, Q2MEM-BAT<br>SRAM card battery, and Q3MEM-BAT SRAM card battery|
|GOT|Generic term for Mitsubishi Electric Graphic Operation Terminal, GOT-A*** series, GOT-F*** series,<br>and GOT1000 series|

#### A - 24

<!-- page: 27 -->
### **Memo**

#### A - 25

<!-- page: 28 -->
### CHAPTER1 OVERVIEW

The CPU module performs sequence control by executing programs.

This chapter describes the processing order in the CPU module, locations where the created programs are stored, and

devices and instructions useful for programming.

#### 1.1 Processing Order in the CPU Module

The CPU module performs processing in the following order.

**Figure 1.1 Processing order in the CPU module**

The CPU module performs preprocessing required for program operations.

The preprocessing is performed only once when the module is powered on or reset.

The CPU module takes on/off data from the input module or intelligent function module and outputs on/off data to

the output module or intelligent function module.

The CPU module sequentially executes the program stored in the module from the step 0 to the END or FEND

instruction.

The CPU module performs refresh processing with network modules or communicates with external devices.

#### 1 - 1

<!-- page: 29 -->
CHAPTER1 OVERVIEW

#### 1.2 Storing and Executing Programs

This section describes where to store and how to execute the programs in the CPU module.

**(1)** **Programming**

Programs are created with GX Developer.

For details of program configuration and execution conditions, refer to CHAPTER 2.

**(2)** **Storing programs**

5.1, Section 5.2)

          - Program memory

          - Standard ROM

          - Memory card

**(3)** **Executing programs**

The CPU module executes the programs stored in the program memory.

CPU module

Program memory The CPU module executes
the programs stored here.

#### **1**

Comments are stored
separately from the program.

Parameter Program Device comment Initial device value

**Figure 1.2 Executing programs**

To execute the programs stored in the standard ROM or a memory card, the programs need to be booted to the

The CPU module executes the programs
booted from the standard ROM or
a memory card to here.

**Figure 1.3 Executing programs by performing a boot operation**

#### 1 - 2

<!-- page: 30 -->
#### 1.3 Structured Programming

The programs to be executed in the CPU module can be structured in the following two ways.

           - In one program

           - By dividing into multiple files Note1.1Note1

**(1)** **Structuring in one program**

Structured programming is available by creating one program as a collection of three program sections: main rou

Main routine
program

Subroutine
program 1

Subroutine
program 2

Interrupt program

Note1

Note1.1

#### 1 - 3

**Figure 1.4 Structuring in one program**

**Basic**

The Basic model QCPU cannot store multiple programs, structured programming by dividing into multiple files is not

available.

<!-- page: 31 -->
**(2)** **Structuring by dividing into multiple files**

A program is stored in a file.

Changing the file name allows the CPU module to store multiple programs.

CHAPTER1 OVERVIEW

Multiple programs can be stored
by changing the file name.

#### **1**

**Figure 1.5 Structuring by dividing into multiple files**

Dividing into multiple files according to the processes or functions enables simultaneous programming by two or

more designers. Managing the files separately eases reuse and utilization to other programs.

Structured programming is efficient in this way because only the corresponding file needs to be modified or

debugged in case of change in the specifications.

**(a)** **Dividing into multiple files according to the processes** **[*1]**

Processing contents
are divided according
to the processes.

**Figure 1.6 Dividing into multiple files according to the processes**

*1: The processing contents divided according to the processes can further be divided and managed according to the functions.

#### 1 - 4

<!-- page: 32 -->
1 - 5
(b) Dividing into multiple files according to the functions
*1:
The execution order and conditions can be set in the Program tab of the PLC parameter dialog box (
 Section
2.3(2))
Figure 1.7 Dividing into multiple files according to the functions
Communication
processing
Error processing
Processing contents
are divided according
to the functions.
Initial processing
Main processing
Program memory/standard ROM/memory card
Program A
Program B
Program C
Program D
The execution order
and conditions for
program A to D
can be set. *1

<!-- page: 33 -->
CHAPTER1 OVERVIEW

#### 1.4 Devices and Instructions Useful for Programming

The CPU module is provided with devices and instructions useful for programming.

This section describes the outline of these devices and instructions.

**(1)** **Various ways of device specification**

**(a)** **Using each bit of a word device as a contact or coil**

By specifying a bit of a word device, the bit can be used as a contact or coil.

#### **1**

A bit-specified word device (turns on
(switches to 1) the 5th bit (b5) of D0.)

A bit-specified word device (turns on/off depending
on the on/off (1/0) status of the 5th bit (b5) of D0.)

**Figure 1.8 Specifying a bit of a word device**

**(b)** **Easy direct processing in units of one point**

Use of the direct access input (DX ) and direct access output (DY ) enables easy direct processing (in units

|Direct access input||
|---|---|
|M0<br>DX10<br>~~DY100~~<br>||
||On/o<br>outp<br>instr<br>On/|

the input module when the
instruction is executed.

**Figure 1.9 Direct processing in units of one point**

**(c)** **No input pulse conversion required by using a differential contact**

).

edge of X0

**Figure 1.10 Use of a differential contact**

#### 1 - 6

<!-- page: 34 -->
1 - 7
(d) Direct access to the buffer memory of the intelligent function module
The buffer memory of the intelligent function module can be used as a device area in a program. (
 Section
9.5.1)
(e) Direct access to the link devices
The link devices (LX, LY, LB, LW, SB, or SW) in network modules can be directly accessed without the refresh
setting. (
 Section 9.4)
Figure 1.11 Direct access to the buffer memory of the intelligent function module
Figure 1.12 Direct access to the link devices
X0
D0
U4\G12*1
+P
*1:U4\G12
The CPU module can read the
data in the buffer memory
address 12 of the Q64AD.
I/O number: X/Y40 to X/Y4F
Specifying the buffer
memory address
Specifying the I/O number of
the intelligent function module
Power supply module
CPU module
Input module (16 points)
Input module (16 points)
Input module (16 points)
Q64AD (16 points)
Q64AD (16 points)
Q62AD (16 points)
Output module (16 points)
Output module (16 points)
M0
J5\W12
The CPU module can directly read the data in the
link register (LW12) of the number 5 network module.
Network number 5
Specifying the
link register
Specifying the
network number
D0
J5\W12
+P
Power supply module
CPU module
Input module (16 points)
Input module (16 points)
Q68AD (16 points)
Q68AD (16 points)
Q62AD (16 points)
Output module (16 points)
Output module (16 points)
QJ71LP21-25

<!-- page: 35 -->
CHAPTER1 OVERVIEW

**(2)** **Structural description of programs**

Use of the index register and edge relay enables easy structured programming including the pulse conversion

#### **1**

Multiple number (n) of
similar programs can
be executed by one
description.

**Figure 1.13 Structured programming including the pulse conversion processing**

**(3)** **Easy data processing**

**(a)** **Using real numbers and character string constants without conversion**

Real numbers (floating-point data) and character string constants can be used without conversion for program
ming.

Real number

data

Real number

Real number

data

E1.23 E3.45 E4.68

D1

R0

R1

Character
string data

Character
string data

Character

D11

D12

D13

"CPU"

D6

|string|data|
|---|---|
|"0"|"Q"|
|NULL<br>*1|"2"|

|"0"|"Q"|
|---|---|
|"C"|"2"|
|"U"|"P"|
|NULL *1||

**Figure 1.14 Structured programming including the pulse conversion processing**

*1: The NULL character represents "00H" (end of character strings)

**(b)** **High-speed processing of bulk data**

Extension of the data table operation instructions, such as the data table processing instruction, allows high
speed processing of bulk data.

R0

R1

R2

R3

Instruction for inserting data
to the table

|||FIF0 table|
|---|---|---|
||R0<br>R1|3<br>10<br>20<br>30<br>|
||R0<br>R1|3<br>10<br>20<br>30<br>|
|15|R2<br>R3<br>R4||

**Figure 1.15 Data processing with the table processing instruction**

#### 1 - 8

<!-- page: 36 -->
**(4)** **Flexible management of subroutine programs**

**(a)** **Subroutine program sharing**

The number of steps in a program can be reduced by sharing subroutine programs.

In addition, creating and managing programs become easier.

Subroutine programs can be created within the same program and called. Subroutine programs in other pro

grams can also be called by using the common pointer.

Program C

**Figure 1.16 Subroutine program sharing**

#### 1 - 9

<!-- page: 37 -->
**(b)** **Subroutine call instruction with argument passing**

Subroutine program that is called more than one time can be created easily

Main routine program

Argument specification

#### **1**

Destination data

0

100

P0

CHAPTER1 OVERVIEW

#### 1 - 10

|M0||A<br>A<br>A<br>A<br>A<br>A|
|---|---|---|
|M10<br><br><br><br><br><br>~~R0~~<br>~~K4X0~~<br>~~W0~~<br>~~P0~~<br>~~CALLP~~<br>Argument specification<br>Subroutine program<br>specification|||
|~~R10~~<br>~~K4X10~~<br>~~W10~~<br>~~P0~~<br>~~CALLP~~|||
|SM400<br><br><br><br>~~FEND~~<br>M0<br>Source data<br>Subroutine program|||
|~~FD2~~<br>~~FD1~~<br>~~MOV~~<br>~~FD2~~<br>~~FD0~~<br>~~MOV~~<br><br>M0<br>Always<br>on|~~FD2~~<br>~~FD0~~<br>~~MOV~~<br>M0<br>||
|~~RET~~<br>|||
|~~END~~|||

**Figure 1.17 Calling subroutine program with argument passing**

*1: For input and output conditions for an argument, refer to Section 9.3.1.

<!-- page: 38 -->
#### 1.5 Features

This section describes the features of the CPU modules.

##### 1.5.1 Features of the Basic model QCPU

The features specific to the Basic model QCPU are described below.

**(1)** **High cost performance for small-scale system**

The Basic model QCPU is suitable for controlling a small-scale system of simple and compact system.

The CPU module provides high cost performance for a small-scale system.

Basic model QCPU

GX Developer

Ethernet

CC-Link remote
device station

CC-Link IE Controller Network

CC-Link remote
I/O station

MELSECNET/H PLC-to-PLC network

**Figure 1.18 System example using the Basic model QCPU**

#### 1 - 11

<!-- page: 39 -->
CHAPTER1 OVERVIEW

**(2)** **Communication with the personal computer and HMI by the serial communica-**

The Q00CPU and Q01CPU can communicate using the MELSEC communication protocol (hereafter, MC proto
col) by connecting a RS-232 interface and personal computer or HMI.

Communication using the MC protocol

**Figure 1.19 Communication with the personal computer or HMI**

The CPU module functions are added at the update of serial number of CPU module or GX Developer version.
For functions added by the update of the Basic model QCPU, refer to Appendix 2.1.

#### 1 - 12

#### **1**

<!-- page: 40 -->
##### 1.5.2 Features of the High Performance model QCPU

The features specific to the High Performance model QCPU are described below.

**(1)** **High performance and large capacity**

The High Performance model QCPU has large capacity and allows high-speed processing suitable for any scale

system.

This allows configuration of optimum and high performance system.

GX Developer

Ethernet

CC-Link remote
device station

High Performance model QCPU

CC-Link remote I/O
station

CC-Link IE Controller Network
MELSECNET/H remote I/O network

MELSECNET/H PLC-to-PLC network

**Figure 1.20 System example using the High Performance model QCPU**

#### 1 - 13

<!-- page: 41 -->
CHAPTER1 OVERVIEW

**(2)** **AnS/A series I/O modules and special function modules are available.**

These modules can be used together with the High Performance model QCPU by mounting them on the AnS/A

series-compatible extension base unit (QA1S5 B, QA1S6 B, QA1S6ADP+A1S5 B/A1S6 B, QA6 B, and

QA6ADP+A5 B/A6 B).

The CPU module functions are added at the update of serial number of CPU module or GX Developer version.
For functions added by the update of the High Performance model QCPU, refer to Appendix 2.2.

#### 1 - 14

#### **1**

<!-- page: 42 -->
##### 1.5.3 Features of the Process CPU

The features specific to the Process CPU are described below.

**(1)** **Addition of 52 process control instructions**

Based on the instructions for the High Performance model QCPU, 52 instructions for high-level process control

have been added to the Process CPU.

For details of the added instructions, refer to the following.

QnPHCPU/QnPRHCPU Programming Manual (Process Control Instructions)

GX Developer
PX Developer

Ethernet

Process CPU Process CPU

Valve

Flow
sensor

Tank

Flow
sensor

Solenoid

valve

**Figure 1.21 Operations of the Process CPU**

Tank

**(2)** **Support of the two-degree-of-freedom PID control system**

This system allows optimum response independent of set value and disturbance changes.

**(3)** **Auto tuning function (PID constant initial value setting)**

This function enables automatic tuning with control parameters, reduction in tuning time, man-hour, and control

engineering, and elimination of gaps caused by manual tuning.

For details of the auto tuning function, refer to the following.

QnPHCPU/QnPRHCPU Programming Manual (Process Control Instructions)

#### 1 - 15

<!-- page: 43 -->
CHAPTER1 OVERVIEW

**(4)** **Module can be changed online. (Online module change)**

When a module fails, it can be changed without the system being stopped.

For details of the online module change, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

Manual for the module supporting the online module change

**(5)** **Configuration of MELSECNET/H multiplexed remote I/O system**

Installing a remote master station in the MELSECNET/H network system can configure the MELSECNET/H mul
tiplexed remote I/O system.

**(6)** **Support of software package dedicated to process control (PX Developer)**

Process control software package (PX Developer) easily creates PID control programs with function blocks.

The combination of the Process CPU and the process control software package (PX Developer) offers excellent

engineering environment.

  - For the Q12PHCPU and Q25PHCPU, use GX Developer Version 7.10L or later.
For the Q02PHCPU and Q06PHCPU, use GX Developer Version 8.68W or later.

  - Use PX Developer together with GX Developer Version 7.12N or later.
For the Q12PHCPU or Q25PHCPU, use PX Developer Version 1.00A or later.
For the Q02PHCPU or Q06PHCPU, use PX Developer Version 1.18U or later.
For details of PX Developer, refer to the manual for PX Developer.

  - The CPU module functions are added at the update of serial number of CPU module or GX Developer version.
For functions added by the update of the Process CPU, refer to Appendix 2.3.

#### 1 - 16

#### **1**

<!-- page: 44 -->
##### 1.5.4 Features of the Redundant CPU

The features specific to the Redundant CPUs are described below.

**(1)** **Support of the redundant system in addition to the Process CPU functions**

**(a)** **Redundant system using the Redundant CPU**

Using the Redundant CPU can configure a redundant system including base units, power supply modules, and

CPU modules (Redundant CPUs).

In case of a failure of the control system, the standby system takes over the control in the redundant system,

enabling high reliability of the system.

**Figure 1.22 Operation of the Redundant CPU**

#### 1 - 17

<!-- page: 45 -->
CHAPTER1 OVERVIEW

**(b)** **Redundant power supply system**

Using the redundant power main base unit (Q3 RB) and the redundant power supply module (Q63RP and

Q64RP) on the remote I/O station enables use of two power supply modules on the remote I/O station side.

This enables changing the power supply module without stopping the system even when the power supply

module on the remote I/O station side fails.

Control system Standby system

Tracking cable

MELSECNET/H remote I/O network

#### **1**

Use two power
supply modules on
remote I/O station.

Use two power
supply modules on
remote I/O station.

**Figure 1.23 Redundant power supply system**

 - Use PX Developer and GX Developer together with the following versions.

       - GX Developer Version 8.17T or later
       - PX Developer Version 1.05F or later

 - The CPU module functions are added at the update of serial number of CPU module or GX Developer version.
For functions added by the update of the Redundant CPU, refer to Appendix 2.4.

**Remark**

For details of the features, functions of the Redundant CPU, refer to the following.

QnPRHCPU User's Manual (Redundant System)

#### 1 - 18

<!-- page: 46 -->
#### 1.6 Checking Serial Number and Function Version

The serial number and function version of the CPU module can be checked on the rating plate, on the front of the

module, and on the System monitor screen in GX Developer.

**(1)** **Checking on the rating plate**

The rating plate is located on the side of the CPU module.

Serial number (first five digits)

Function version

Relevant regulation
standards

**Figure 1.24 Rating plate**

**(2)** **Checking on the front of the module**

The serial number on the rating plate is printed on the front (at the bottom) of the module. This applies only to the

CPU module manufactured in mid-September, 2007 or later.

**Figure 1.25 Front of the module**

#### 1 - 19

<!-- page: 47 -->
CHAPTER1 OVERVIEW

**(3)** **Checking on the System monitor (Product Information List) screen**

To open the screen for checking the serial number and function version, select [Diagnostics] [System monitor]

and click the Trace data setting button in GX Developer.

On the same screen, the serial number and function version of intelligent function modules can also be checked.

#### **1**

Serial
number

Function

version

**Figure 1.26 System monitor (Product Information List) screen**

[Serial number, function version, and product number]

  - The serial number of the module is displayed in the "Serial No." column.

  - The function version of the module is displayed in the "Ver." column.

The serial number displayed on the Product Information List screen of GX Developer may differ from that on the rating plate
and on the front of the module.

        - The serial number on the rating plate and on the front of the module indicates the management information of the

product.
        - The serial number displayed on the Product Information List screen indicates the functional information of the

product.
The functional information of the product will be updated when a function is added.

#### 1 - 20

<!-- page: 48 -->
### CHAPTER2 SEQUENCE PROGRAMS

#### 2.1 Sequence Program Overview

**(1)** **Definition**

Sequence program is one of the programs that can be executed in the CPU module.

A sequence program consists of instructions, such as sequence instructions, basic instruction, and application

instruction.

Sequence instruction

X0 M0 K100 T0 T0 X1 ~~Y30~~ X41 ~~BIN  K4X10    D0~~ ~~FROM   H5    K0   D10     K1~~

**Figure 2.1 Sequence program**

Basic instruction

Application instruction

Data indicating the execution status of an operation in a sequence program step is referred to as "signal flow".

For the instructions used in sequence programs, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 2 - 1

<!-- page: 49 -->
CHAPTER2 SEQUENCE PROGRAMS

**(2)** **Programming method**

There are two programming modes for sequence programs.

     - Ladder mode

     - List mode

**(a)** **Ladder mode**

Ladder mode is a mode based on the concept of sequential control by relay circuits.

A program in ladder mode is similar to a schematic for a set of relay circuits. Programming in units of ladder

blocks is available.

A ladder block, which starts from the left rail and ends at the right rail, is the minimum unit for operating

sequence programs.

#### **2**

Left rail

N/O

N/C

Right rail

Ladder block

|contact contact Coil (outp|put)|
|---|---|
|X0||
|~~Y20~~<br>X3<br>X1<br>X2||
|~~Y21~~<br>~~Y22~~<br>~~Y23~~<br><br>X4<br>X5||
|~~Y21~~<br>~~Y22~~<br>~~Y23~~<br><br>X4<br>X5||
|~~Y24~~<br>Y24||

            - X0 to X5: Input, Y20 to Y24: Output

**Figure 2.2 Ladder mode**

**(b)** **List mode**

List mode uses dedicated instructions for programming. The symbols, such as contacts and coils, used in

ladder mode are replaced with dedicated instructions.

The following instructions are used for normally open contacts, normally closed contacts, and coils.

     - Normally open contact LD, AND, OR

     - Normally closed contact LDI, ANI, ORI

     - Coil OUT

There are two other types of programs that can be executed in the CPU module: SFC programs and ST programs.
For details, refer to the following.

MELSEC-Q/L/QnA Programming Manual (SFC)

MELSEC-Q/L Programming Manual (MELSAP-L)

MELSEC-Q/L Programming Manual (Structured Text)

#### 2 - 2

<!-- page: 50 -->
**(3)** **Sequence program operation**

A sequence program is sequentially operated from the step 0 to the END or FEND instruction.

In ladder mode, a sequence program is operated from left to right and top to bottom in a ladder block.

[Ladder mode]

From left to right

[List mode]

0)
1)
2)
3)
4)
5)
6)
7)
8)
9)
10)
11)

1) 2)

7) 8) 9)

Program

0 LD    X0
1 AND  X1
2 LD    X2
3 AND  X3
4 ORB
5 OR   X4
6 AND  X5
7 AND  X6
8 AND  X7
9 OUT  Y10
10 END

From top
to bottom

- Program operations are executed in the
order of 1) to 11).

Step number

**Figure 2.3 Comparison between ladder mode and list mode**

#### 2.2 Sequence Program Configuration

Sequence programs are classified into the following three types.

           - Main routine program

           - Subroutine program

           - Interrupt program

File A [*1]

**Figure 2.4 Sequence program classification**

*1: Since the Basic model QCPU cannot execute multiple programs, the file name is fixed to "MAIN".

#### 2 - 3

<!-- page: 51 -->
CHAPTER2 SEQUENCE PROGRAMS

##### 2.2.1 Main routine program

**(1)** **Definition**

Main routine program is an entire program from the step 0 to the END or FEND instruction.

**(2)** **Program operation**

A main routine program executes its operations from the step 0 to the END or FEND instruction and then

performs END processing.

After the END processing, the program restarts its operations from the step 0.

Step 0

Indicates execution of
the program.

Main routine
program

The program operation
returns to the step 0.

END/FEND

END
processing

**Figure 2.5 Main routine program**

When multiple programs are executed, the main routine program operation after execution of the END or FEND instruction

#### **2**

For details of the END and FEND instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 2 - 4

<!-- page: 52 -->
##### 2.2.2 Subroutine program

**(1)** **Definition**

Subroutine program is a program from a pointer (P ) to the RET instruction.

This program is executed only when it is called by a subroutine program call instruction (such as CALL(P),

FCALL(P)) from a main routine program.

**(2)** **Application**

           - Programming a program which is executed two or more times in one scan as a subroutine program can

reduce the number of steps in the entire program.

           - Programming a program which is executed only when a certain condition is satisfied as a subroutine

program can shorten the scan time.

**(3)** **Programming of subroutine programs**

Create subroutine programs between the FEND and END instructions in the main routine program.

Program A [*1]

Subroutine
program

**Figure 2.6 Programming location of subroutine programs**

*1: Since the Basic model QCPU cannot execute multiple programs, the file name is fixed to "MAIN".
*2: The pointer numbers do not need to be specified in ascending order.

#### 2 - 5

<!-- page: 53 -->
CHAPTER2 SEQUENCE PROGRAMS

##### 2.2.3 Interrupt program

**(1)** **Definition**

Interrupt program is a program from an interrupt pointer (I ) to the IRET instruction.

Main routine
program

#### **2**

Indicates the end
of the main routine
program.

Interrupt
program (I0)

Interrupt
program (I29)

|~~EI~~||
|---|---|
|~~FEND~~||
|~~IRET~~||
||~~IRET~~<br>|
||~~END~~|

**Figure 2.7 Interrupt program**

When an interrupt factor occurs, the interrupt program of the interrupt pointer number corresponding to that factor

is executed. (Interrupt programs are executed only when the corresponding interrupt factor occurs.)

Occurrence of the
interrupt factor for I0

Occurrence of the
interrupt factor for I29

Main routine
program

Interrupt
program (I0)

Interrupt
program (I29)

IRET

**Figure 2.8 Interrupt program execution timing**

Time

#### 2 - 6

<!-- page: 54 -->
- A pointer dedicated to the high-speed interrupt function (I49) Note2.1 is available as an interrupt pointer.Note1
When using I49, do not execute the following:

      - Another interrupt pointer (interrupt pointer other than I49)
      - Interrupt program
      - Fixed scan execution type program

If any of the above pointer or program is executed, the interrupt program of I49 cannot be executed in the preset
interrupt cycles.

- Only one interrupt program can be created with one interrupt pointer number.

I0

Interrupt
program (I0)

I29
Interrupt
program (I29)

EI ~~EI~~ ~~FEND~~ ~~IRET~~

Note1

Note2.1

#### 2 - 7

For details of the interrupt factors and interrupt pointers, refer to Section 9.10.

**Basic** **performanceHigh** **Process** **Redundant**

The Basic model QCPU, Q02CPU, Process CPU, and Redundant CPU do not support the use of the pointer dedicated

to the high-speed interrupt function (I49).

<!-- page: 55 -->
CHAPTER2 SEQUENCE PROGRAMS

**(2)** **Programming of interrupt programs**

Create interrupt programs between the FEND and END instructions in the main routine program.

Program A [*1]

#### **2**

Interrupt
program

**Figure 2.9 Programming location of interrupt programs**

*1: Since the Basic model QCPU cannot execute multiple programs, the file name is fixed to "MAIN".
*2: The pointer numbers do not need to be specified in ascending order.

**(a)** **Before executing an interrupt program**

**1)** **Basic model QCPU**

Enable interrupts with the EI instruction.

**2)** **High Performance model QCPU, Process CPU, or Redundant CPU**

Enable interrupts with the IMASK or EI instruction for execution of the interrupt programs corresponding to

the interrupt pointers I32 to I47.

Enable interrupts with the EI instruction for execution of the interrupt programs corresponding to the interrupt

pointers I0 to I31 and I48 to I255.

For details of the IMASK and EI instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 2 - 8

<!-- page: 56 -->
**(b)** **Restrictions on programming**

**1)** **PLS and PLF instructions**

The PLS and PLF instructions perform off processing in the next scan of which the instruction is executed.

Therefore, the device which is turned on by the instruction remains on until the same instruction is

reexecuted.

ON

ON

**Figure 2.10 Device turned on by the PLS instruction in the interrupt program**

**2)** **EI and DI instructions**

During execution of an interrupt program, interrupts are disabled (DI) so that any other interrupt processing

will not be executed.

Do not execute the EI or DI instruction during interrupt program execution.

**3)** **Timer (T) and counter (C)**

Do not use the timer (T) and counter (C) in interrupt programs.

If more than one interrupts occur in one scan, the timer (T) and counter (C) in the interrupt program cannot

measure the time correctly.

The OUT C instruction status causes the counter (C) not to measure the number of interrupts correctly.

**4)** **Instructions not available in interrupt programs**

Refer to sections corresponding to each instruction in the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 2 - 9

<!-- page: 57 -->
CHAPTER2 SEQUENCE PROGRAMS

**(3)** **Operation when an interrupt factor occurs**

There are restrictions on interrupt programs depending on the interrupt factor occurrence timing.

**(a)** **When an interrupt factor occurs before the interrupt program execution status is**

**enabled**

The CPU module stores the interrupt factor occurred.

As soon as the interrupt program execution status is enabled, the CPU module executes the interrupt program

corresponding to the stored interrupt factor.

#### **2**

Interrupt
enabled (EI)

Main routine
program

Interrupt
program

Interrupt factor
occurrence

**Figure 2.11 When an interrupt factor occurs before interrupts are enabled**

When the same interrupt factor occurs more than one time before the interrupt program execution status is

enabled, the CPU module operates as follows:

**1)** **Basic model QCPU**

The CPU module stores the interrupt factors of I0 to I15, I28 to I31, and I50 to I127 only once.

**2)** **High Performance model QCPU, Process CPU, or Redundant CPU**

The CPU module stores the interrupt factors of I0 to I27, I28 to I31, I50 to I255, and fixed scan execution type

programs only once.

As for I32 to I41 and I49, the CPU module discards the interrupt factors occurred while interrupts are

disabled.

**(b)** **When an interrupt factor occurs in the STOP or PAUSE status**

The CPU module executes the interrupt program as soon as the interrupt program execution status is enabled

after the CPU module status is changed to RUN.

STOP/PAUSE

Main routine
program

Interrupt
program

|Interrupt factor|RUN Interrupt|
|---|---|
|occurrence|enabled (EI)|
|Not executed because<br>he CPU module is in<br>he STOP status.<br>Executed as soon as the i<br>program execution status<br>to enabled after the CPU<br>status is changed from<br>STOP/PAUSE to RUN.<br>Execution||

**Figure 2.12 When an interrupt factor occurs in the STOP or PAUSE status**

#### 2 - 10

<!-- page: 58 -->
**(c)** **When multiple interrupt factors occur simultaneously in the interrupt program**

**execution enabled status**

9.10.1)

Other interrupt programs have to wait until processing of the interrupt program being executed is completed.

Interrupt
enabled (EI)

Simultaneous occurrence of
multiple interrupt factors

Main routine
program

Interrupt
program (I50)

program (I100)

Interrupt
program (I150)

Wait to be processed

IRET

||I50||I100|
|---|---|---|---|
|<br>I150||<br>I150||

High Priority Low

**Figure 2.13 When multiple interrupt factors occur simultaneously**

**(d)** **When the same interrupt factor as that of the interrupt program being executed**

**occurs**

**1)** **Basic model QCPU**

The CPU module stores the interrupt factors of I0 to I15, I28 to I31, and I50 to I127 only once. Then, the CPU

module executes the interrupt program corresponding to the stored interrupt factor after completion of current

interrupt program execution.

Even if the same interrupt factor occurs more than one time, the CPU module stores only the first factor.

The second interrupt factor and later are ignored.

These interrupt factors are ignored.

Interrupt factor

Main routine
program

Interrupt program

These interrupt factors are stored. Therefore,
the corresponding interrupt programs are executed.

t1: Time from interrupt factor occurrence to interrupt program execution
t2: Interrupt program execution time

**Figure 2.14 Operation when the same interrupt factor as that of the interrupt program being executed occurs**

#### 2 - 11

<!-- page: 59 -->
CHAPTER2 SEQUENCE PROGRAMS

**2)** **High Performance model QCPU, Process CPU, or Redundant CPU**

      - The CPU module stores the interrupt factors of I0 to I27 and I50 to I255 only once. Then, the CPU

module executes the interrupt program corresponding to the stored interrupt factor after completion of

current interrupt program execution.

As for the I28 to I31 and fixed scan execution type programs, the CPU module stores all interrupt

factors. Then, the CPU module executes the interrupt program corresponding to the stored interrupt

factor after completion of current interrupt program execution.

      - The interrupt factors of I32 to I41 and I49 are discarded.

**(e)** **When an interrupt factor occurs during link refresh**

The link refresh is suspended and an interrupt program is executed.

Even if the Block data assurance per station setting is enabled in the CC-Link IE Controller Network or

MELSECNET/H network, this setting does not work when a device set as a refresh target is used in the

interrupt program.

In the interrupt program, do not use any refresh target device.

Interrupt factor

Interrupt program

execution

Link refresh execution

interrupt program is executed.

**Figure 2.15 When an interrupt factor occurs during link refresh**

#### **2**

For the Block data assurance per station setting, refer to the following.

Manual for each network module

**(f)** **Interrupt during END processing**

When the constant scan function is used and an interrupt factor occurs during the waiting time in END

processing, an interrupt program corresponding to the interrupt factor is executed.

**(g)** **When an interrupt factor occurs during access to another module**

When an interrupt factor occurs during access to another module (during service processing or instruction

processing), the interrupt program becomes standby status until the service processing or the instruction in

execution is completed.

To shorten the wait time of the interrupt, reduce the amount of data that access to other modules.

#### 2 - 12

<!-- page: 60 -->
**(4)** **Processing at program execution type change**

When the program execution type is changed from the scan execution type or low-speed execution type to the

      - Data in the index register

      - File register block number

Whether to save and restore the data above can be set in the PLC parameter dialog box.

If the data is not saved or restored, the overhead time of the corresponding interrupt program can be shortened.

**(5)** **Restrictions**

**(a)** **When the same device is used**

During execution of an instruction in a main routine program, an interrupt program may be executed,

suspending the processing of the instruction being executed.

If the same device is used for the main routine program and interrupt program, device data may become

inconsistent. In this case, take the following measures to prevent device data inconsistency.

**1)** **Moving device data to another device**

Do not directly specify the device where the data is written by the interrupt program in the main routine

program. Use the data in another device by moving the data with the transfer instruction.

**2)** **Disabling interrupts with the DI instruction**

**Disable interrupts with the DI instruction if instructions that may cause inconvenience for the main routine**

**program are used.**

**However, interrupts do not occur during access to the device of the corresponding argument of the instruction.**

**For this reason, data inconsistency will not occur in units of arguments.** Note2.2 **Note2**

Note2

Note2.2

#### 2 - 13

**Basic**

For the Basic model QCPU, data inconsistency may occur in units of argument.

<!-- page: 61 -->
CHAPTER2 SEQUENCE PROGRAMS

#### 2.3 Settings When Program is Divided

Note2.3

When one sequence program is divided into multiple programs, execution conditions, such as executing a program

only once at start-up or executing a program at fixed intervals, can be set for each program.Note3

**(1)** **Control by multiple programs dividing one program**

The CPU module can store multiple programs divided on the basis of each control unit.

This enables programming of one sequence program by two or more designers.

Control by one program

Program A

#### **2** **3**

Divide one program
into multiple
programs.

Control data A

Program B

Control data B

Program C

Control data C

The programs divided on
the basis of each control
data are registered.

Note3

Note2.3

**Figure 2.16 Control by multiple programs**

**Basic**

The Basic model QCPU cannot execute multiple programs.

#### 2 - 14

<!-- page: 62 -->
**(2)** **Settings required for execution of multiple programs**

To execute multiple programs in the CPU module, names (file names) and execution conditions of the programs

must be set.

Set them in the Program tab of the PLC parameter dialog box.

(a) (b) (b) 5)

Programs are executed
according to the setting
order.

(c) (d)

**Figure 2.17 Program setting**

**(a)** **Program name**

Enter the name (file name) of the program to be executed in the CPU module.

**(b)** **Execute type**

Select an execution type of the program set under "Program name".

The CPU module executes programs whose execution type has been set here according to the setting order.

**1)** **Initial execution type ("Initial")**

This program is executed only once when the CPU module is powered on or its status is switched from STOP

**2)** **Scan execution type ("Scan")**

This program is executed once in every scan, starting in the next scan of which the initial execution type

**3)** **Low-speed execution type program ("Low speed")** Note2.4 **Note4**

This program is executed only when the constant scan function is used or a low-speed program execution

**4)** **Stand-by type ("Wait")**

Note4

Note2.4

#### 2 - 15

**Redundant**

The Redundant CPU does not support the use of low-speed execution type programs. Therefore, "Low speed" cannot

be selected.

<!-- page: 63 -->
CHAPTER2 SEQUENCE PROGRAMS

**5)** **Fixed scan execution type ("Fixed scan")**

      - Fixed scan interval ("Fixed scan interval")

Enter the execution interval of fixed scan execution type program.

The setting range varies depending on the setting unit.

•When the unit is "ms" : 0.5 to 999.5ms (in increments of 0.5ms)

•When the unit is "s" : 1 to 60s (in increments of 1s)

      - Unit ("In unit")

Select the unit ("ms" or "s") of the fixed scan interval.

**(c)** **File usability setting**

For each program, determine whether to use the file specified for the file register, initial device value, device

comment, and local device in the PLC file tab of the PLC parameter dialog box.

**Figure 2.18 File usability setting**

The default is set to "Use PLC file setting".

Table2.1 shows the processing when "Not used" is selected.

**Table2.1 File usability setting item and processing when "Not used" is selected**

|Item|Processing|
|---|---|
|File register|The file register cannot be used in the program.|
|Initial device value|Initial device values are not set when the file name is same as the program file.|
|Device comment|Device comments cannot be used in the program.|
|Local device|Data in local devices cannot be saved or restored when program type is changed.|

#### 2 - 16

#### **2** **3**

<!-- page: 64 -->
**(d)** **I/O refresh setting**

The CPU module updates all inputs and outputs of the input/output modules and intelligent function modules by

I/O refresh setting allows I/O refresh to be performed for each program (within the specified range).

**Figure 2.19 I/O refresh setting**

**1)** **Application**

This setting is useful when fixed scan execution type programs are used. The CPU module takes in inputs (X)

before execution of each fixed scan execution type program and externally outputs the operation results

(outputs (Y).

Scan time of the program being executed (except for fixed scan execution type programs) can be checked on the Program

#### 2 - 17

<!-- page: 65 -->
CHAPTER2 SEQUENCE PROGRAMS

**(3)** **Program sequence in the CPU module**

Figure 2.20 shows the program sequence after the CPU module is powered on or its operating status is changed

from STOP to RUN.

#### **2** **3**

Executed only once when
the CPU module is
powered on or its status is
switched from STOP to
RUN.

Executed only when the
constant scan function is
used or a low-speed
program execution time
value is set.

Executed at specified
time intervals.

Executed only when
its execution is
requested.

Program execution sequence

Program execution when
any subroutine program or
interrupt program is called

**Figure 2.20 Program sequence**

Use initial execution type program, stand-by type program, and fixed scan execution type program as required.

#### 2 - 18

<!-- page: 66 -->
##### 2.3.1 Initial execution type program

**(1)** **Definition**

Initial execution type program is executed only once when the CPU module is powered on or its operating status

is changed from STOP to RUN.

This type of program can be used as a program that need not be executed from the next scan and later once it is

executed, like initial processing to an intelligent function module.

Control by one program

When an initial execution type program is used

Program A

Initial execution type
program

Program B

Scan execution type
program

One program can
be divided into two
programs.

**Figure 2.21 When processing performed only once is separated as an initial execution type program**

**(2)** **Processing**

**(a)** **Execution order**

After completion of all the initial execution type program execution, END processing is performed. In the next

scan and later, scan execution type programs are executed.

If there are multiple initial
execution type programs, the
CPU module executes them in
ascending order of the setting.

|Initial execution<br>type program A<br>Initial execution<br>type program B<br>Initial execution<br>type program n|||
|---|---|---|
|Initial execution<br>type program A<br>Initial execution<br>type program B<br>Initial execution<br>type program n|1 s|ca|
|Initial execution<br>type program A<br>Initial execution<br>type program B<br>Initial execution<br>type program n|||

**Figure 2.22 Execution order of the initial execution type programs**

#### 2 - 19

<!-- page: 67 -->
CHAPTER2 SEQUENCE PROGRAMS

**(b)** **Initial scan time**

Initial scan time is the execution time of initial execution type program.

When multiple programs are executed, the initial scan time will be the time required for completing all the initial

execution type program execution.

**1)** **Initial scan time storage location**

The CPU module measures the initial scan time and stores it into the special register (SD522 and SD523).

The initial scan time can be checked by monitoring SD522 and SD523.

#### **2** **3**

Example

Stores the initial scan time of 1ms or less (unit:  s).

Stores the initial scan time. (unit: ms).

**Figure 2.23 Initial scan time storage location**

If the stored values in SD522 and SD523 are 3 and 400 respectively, the initial scan time is

3.4ms.

**2)** **Accuracy and measurement of the initial scan time**

Accuracy of the initial scan time stored in the special register is 0.1ms.

Even if the WDT instruction (instruction that resets the watchdog timer) is executed in the sequence program,

the measurement of the initial scan time continues.

**3)** **Execution of an interrupt program or fixed scan execution type program**

When an interrupt program or fixed scan execution type program is executed before completion of the initial

execution type program execution, the execution time of the executed program will be added to the initial

scan time.

**(3)** **Precautions on programming**

Initial execution type programs do not support the instructions that require several scans (instructions with

completion device).

Example

SEND, RECV, and similar instructions

#### 2 - 20

<!-- page: 68 -->
**(4)** **Initial execution monitoring time setting**

Initial execution monitoring time is a timer for monitoring initial scan time.

Set a time value in the PLC RAS tab of the PLC parameter dialog box.

The setting range is 10 to 2000ms (in increments of 10ms).

No default value is set.

**Figure 2.24 PLC RAS setting (Initial execution monitoring time)**

**(a)** **When the initial scan time exceeds the preset initial execution monitoring time**

"WDT ERROR" occurs and the CPU module stops program operations.

Set a time value so that the initial execution monitoring time becomes longer than actual initial scan time.

    - When an initial execution type program and low-speed execution type program are to be executed, the low-speed

Set a time value so that the initial execution monitoring time becomes longer than total execution time required for both
programs.

    - An error of the measurement value is 10ms for the initial execution monitoring time setting.
If the initial execution monitoring time (t) parameter is set to 10ms, "WDT ERROR" occurs when actual initial scan time
is within the range of 10ms < t < 20ms.

#### 2 - 21

<!-- page: 69 -->
CHAPTER2 SEQUENCE PROGRAMS

##### 2.3.2 Scan execution type program

**(1)** **Definition**

Scan execution type program is executed once in every scan, starting in the next scan of which the initial

execution type program is executed and later.

STOP   RUN

Power supply ON   RUN

END processing

Initial execution type program

#### **2** **3**

Scan execution type program A

Scan execution type program B

Scan execution type program C

**Figure 2.25 Execution order of the scan execution type program**

**(2)** **Processing**

When multiple scan execution type programs are executed, the scan time will be the time required for completing

all the scan execution type program execution.

If an interrupt program or fixed scan execution type program is executed, execution time of the executed program

will be added to the scan time.

#### 2 - 22

<!-- page: 70 -->
##### 2.3.3 Low-speed execution type program

**(1)** **Definition**

Note2.5

Low-speed execution type program is executed only when the constant scan function is used or a low-speed

program execution time value is set.

This type of program can be used for programs that are not necessary to be executed in every scan (such as a

program for printer output).Note5

Constant
scan

Scan execution type
program

Low-speed
execution type
program

Scan time (1 scan) Scan time (1 scan)

Scan

Scan

Low-speed scan time Low-speed scan time

**Figure 2.26 Execution of a low-speed execution type program (When executed within the remaining time in each constant scan)**

**(2)** **Processing**

**(a)** **Program operation**

Program operation differs depending on the setting in the PLC RAS tab of the PLC parameter dialog box

Set the parameter as necessary.

**1)** **When keeping each scan time constant and giving priority to control accuracy**

Set a constant scan time value.

**2)** **When securing the time for execution of low-speed execution type programs**

Set a low-speed program execution time value.

Note5

Note2.5

#### 2 - 23

**Redundant**

The Redundant CPU does not support the use of low-speed execution type programs.

<!-- page: 71 -->
CHAPTER2 SEQUENCE PROGRAMS

**(b)** **When time is still remained in scan time after execution of all low-speed execution**

**type programs**

Processing performed after execution of all low-speed execution type programs differs depending on the on/off

status of the special relay (SM330) and the execution condition of low-speed execution type programs.

**1)** **Asynchronous mode (SM330 = off)**

Execution of low-speed execution type programs is continued within the remaining time.

**2)** **Synchronous mode (SM330 = on)**

Execution of low-speed execution type programs is not continued within the remaining time. Program

operations are started in the next scan.

**Table2.2 Processing depending on the operation mode and execution condition**

#### **2** **3**

**Low-speed execution**

**type program**

**operation mode**

**When a low-speed program execution time**

**value is set**

Low-speed execution type programs are re
executed. [*2]

Execution of scan execution type program is

started. [*4]

|Status of<br>SM330||
|---|---|
|**Status of**<br>**SM330**|**When a constant scan value is set**|
|Off|Low-speed execution type programs are re-<br>executed.*1|
|On|Waiting time remains in constant scan.*3|

*1: Low-speed execution type programs are repeatedly executed during the remaining time in each constant scan.

*2: Low-speed execution type programs are repeatedly executed for the period of time set for low-speed program execution time.

*3: Time remained after completion of low-speed END processing is regarded as the waiting time.
At the specified constant scan time interval, scan execution type programs are executed.

*4: Time remained after after completion of low-speed END processing is ignored and scan execution type programs are executed.

#### 2 - 24

<!-- page: 72 -->
**<<When a constant scan time value is set>>**

The following timing charts show the CPU module operation when low-speed execution type programs are executed

under the conditions given below.

           - Constant scan time value : 8ms

           - Total execution time of scan execution type programs : 4 to 5ms

           - Execution time of the low-speed execution type program A : 1ms

           - Execution time of the low-speed execution type program B : 3ms

           - END processing/low-speed END processing : 0ms (assumed to be 0ms for easy understanding)

END processing END processing END processing END processing

0 8 16 24 32 (ms)

Scan execution type
program

Low-speed execution
type program A

Low-speed execution
type program B

Waiting time in
constant scan

Scan execution type
program

Low-speed execution
type program A

Low-speed execution
type program B

Waiting time in
constant scan

#### 2 - 25

4ms 5ms

Low-speed
scan time

Low-speed
scan time

Low-speed
scan time

(13ms) (8.5ms) (8.5ms)

Low-speed END
processing

Low-speed END
processing

Low-speed END
processing

**Figure 2.27 Asynchronous mode (SM330: off)**

END processing END processing END processing END processing

|0 8|16 24 32 (ms)|
|---|---|
|4ms||

Low-speed scan time Low-speed scan time

(13ms) (15.5ms)

Low-speed END
processing

**Figure 2.28 Synchronous mode (SM330: on)**

Low-speed END
processing

<!-- page: 73 -->
CHAPTER2 SEQUENCE PROGRAMS

**<<When a low-speed program execution time value is set>>**

The following timing charts show the CPU module operation when low-speed execution type programs are executed

under the conditions given below.

          - Low-speed program execution time value : 3ms

          - Total execution time of scan execution type programs : 4 to 5ms

          - Execution time of the low-speed execution type program A : 1ms

          - Execution time of the low-speed execution type program B : 3ms

          - END processing/low-speed END processing : 0ms (assumed to be 0ms for easy understanding)

END processing END processing END processing END processing END processing

#### **2** **3**

Scan execution type
program

Low-speed execution
type program A

Low-speed execution
type program B

Scan execution type
program

Low-speed execution
type program A

Low-speed execution
type program B

|0|4|11.5||18|8.5|25|5.5|33.|.5(ms|
|---|---|---|---|---|---|---|---|---|---|
|4ms<br>1ms<br>2ms<br>4.5ms<br>1ms<br>4ms<br>2ms<br>1ms<br>1ms<br>1ms<br>1ms<br>4ms<br>5ms<br>3ms<br>(12.5ms)<br>(8ms)<br>(8ms)<br>Low-speed<br>scan time<br>Low-speed scan time<br>Low-speed<br>scan time||||||||||
|(12.5ms)|||(8ms)|||||||

Low-speed END
processing

Low-speed END
processing

Low-speed END
processing

**Figure 2.29 Asynchronous mode (SM330: off)**

END
processing

END
processing

END
processing

END
processing

END
processing

4ms 1ms 2ms 4.5ms 1ms 4ms 2ms 1ms 1ms 1ms 5ms 2ms 4ms (12.5ms) (12ms) Low-speed scan time Low-speed scan time (12.5ms)

Low-speed END
processing

Low-speed END
processing

**Figure 2.30 Synchronous mode (SM330: on)**

#### 2 - 26

<!-- page: 74 -->
**(c)** **When low-speed execution type programs were not processed within the remaining**

**time in each constant scan or the low-speed program execution time**

Program execution is stopped and the rest of the program is executed in the next scan.

**(d)** **Low-speed END processing**

When all the low-speed execution type programs are executed, the CPU module performs low-speed END

processing.

Low-speed END processing includes the following.

     - Setting of the special relay and special register for low-speed execution type programs [*1]

     - Online change of low-speed execution type programs

     - Measurement of low-speed scan time

     - Reset of a watchdog timer for low-speed execution type programs

If SM330 is on and there is still a remaining time in a constant scan, the CPU module reexecutes the first low
speed execution type program after the low-speed END processing.

*1: The special relay and special register for low-speed execution type programs are as follows.

          - SM330, SM404, SM405, SM510

          - SD430, SD510, SD528 to SD535, SD544 to SD547

When low-speed execution type programs are executed, the constant scan may increase by the maximum processing time
of the instructions being executed + the low-speed END processing time.

For differences between low-speed END processing and END processing, refer to Figure 2.26.

#### 2 - 27

<!-- page: 75 -->
CHAPTER2 SEQUENCE PROGRAMS

**(e)** **Low-speed scan time**

Low-speed scan time is a total of the execution time of all low-speed execution type programs and the low
speed END processing time.

For differences between the low-speed scan time and the scan time, refer to Figure 2.31.

**1)** **Low-speed scan time storage location**

The CPU module measures the low-speed scan time and stores it into the special register (SD528 to SD535).

The low-speed scan time can be checked by monitoring SD528 to SD535.

Stores the low-speed scan time of 1ms or less (unit:  s).

Stores the low-speed scan time. (unit: ms).

|SD528|SD529|
|---|---|
|SD532|SD533|
|SD534|SD535|

**Figure 2.31 Low speed scan time storage location**

#### **2** **3**

Example

If the stored values in SD528 and SD529 are 50 and 400 respectively, the low-speed scan time is

50.4ms.

The low-speed scan time and program execution time can be checked on the Program monitor list screen.

**2)** **Accuracy and measurement of low-speed scan time**

Accuracy of each low-speed scan time stored in the special register is 0.1ms.

Even if the WDT instruction (instruction that resets the watchdog timer) is executed in a sequence program,

the measurement of each low-speed scan time continues.

**3)** **Execution of an interrupt program or fixed scan execution type program**

The execution time of an interrupt program or fixed scan execution type program will be added to the low
speed scan time.

#### 2 - 28

<!-- page: 76 -->
**(3)** **Precautions on programming**

**(a)** **Low-speed program execution time value setting**

Setting a low-speed program execution time value increases the scan time since the set period of time is

secured.

Set a low-speed program execution time value so that the scan time becomes shorter than the watchdog timer

or increase the WDT setting value.

**(b)** **Unavailable instruction**

The COM instruction is not available for low-speed execution type programs.

**(c)** **Execution timing**

Low-speed execution type programs are executed even in the same scan where the initial execution type

program is executed.

To prevent low-speed execution type programs from being executed after the initial execution type program,

provide an interlock with the special relay (SM402 or SM403).

**(d)** **Setting range**

Set either a constant scan time value or low-speed program execution time value.

If both values are set, "PRG. TIME OVER" (error code: 5010) occurs under the following condition: (remaining

time in a constant scan) < (low-speed program execution time).

**(e)** **Processing at program execution type change**

For how to save and restore data in the index register when the program execution type is changed, refer to

Section 9.6.3.

#### 2 - 29

<!-- page: 77 -->
CHAPTER2 SEQUENCE PROGRAMS

**(4)** **Settings for low-speed execution type program execution**

Set the following in the PLC RAS tab of the PLC parameter dialog box.

        - Constant scan time value ("Constant scanning") Setting range: 0.5 to 2000ms (in increments of 0.5ms)

        - Low-speed program execution time value ("Low speed program execution time") Setting range: 1 to

2000ms (in increments of 1ms)

**Figure 2.32 PLC RAS setting (Constant scan, low-speed program execution time, and low-speed execution monitoring time)**

To execute low-speed execution type programs, make sure to set either a constant scan time value or low-speed program
execution time value.

To monitor the execution time of low-speed execution type programs, set a low-speed execution monitoring time

value.

The setting range is 10 to 2000ms (in increments of 10ms).

No default value is set.

**(a)** **When the low-speed scan time exceeds the preset low-speed execution monitoring**

**time**

"PRG TIME OVER" (error code: 5010) occurs.

When executing low-speed execution type programs and initial execution type programs, the low-speed execution type

Set an initial execution monitoring time value which is longer than a total of the initial scan time and the execution time of
low-speed execution type programs.

#### 2 - 30

#### **2** **3**

<!-- page: 78 -->
##### 2.3.4 Stand-by type program

**(1)** **Definition**

Stand-by type program is executed only when its execution is requested.

This type of program can be changed to any desired execution type by a sequence program instruction.

**(2)** **Application**

**(a)** **Program library**

Stand-by type program is used as a program library, a collection of subroutine programs and/or interrupt

programs, and managed separately from a main routine program.

Multiple subroutine programs and/or interrupt programs can be created and managed in a single stand-by type

program.

Scan execution type program Scan execution type program

**Figure 2.33 Program library using a stand-by type program**

**(b)** **Program type change**

Stand-by type program is used to create and store programs available in all systems. Only required programs

will be executed.

For example, a program preset as a stand-by ("Wait") type program in the PLC parameter dialog box can be

changed to a scan execution type program and executed in the sequence program.

#### 2 - 31

<!-- page: 79 -->
CHAPTER2 SEQUENCE PROGRAMS

**(3)** **Execution method**

Execute stand-by type programs in either of the following methods.

     - Create subroutine and/or interrupt programs in a stand-by type program and call them using a pointer or

when an interrupt occurs.

     - Change a stand-by type program to any other execution type using instructions.

**(a)** **Creating subroutine and/or interrupt programs in a single stand-by type program**

When creating subroutine and/or interrupt programs in a single stand-by type program, start the program from

the step 0.

The FEND instruction used in creation of a subroutine or interrupt program is not required after a main routine

program.

Program A

Main routine

program

#### **2** **3**

Program B (Stand-by type program) P508 ~~RET~~ ~~RET~~ ~~Y10~~ ~~RET~~ ~~END~~ ~~Y11~~ ~~Y12~~ P500 P501

Use common pointer.

**Figure 2.34 Creating subroutine programs in a single stand-by type program**

#### 2 - 32

<!-- page: 80 -->
**1)** **Executing a subroutine program and interrupt program in a stand-by type program**

After execution of the stand-by type program, the CPU module reexecutes the program that called a program

in the stand-by type program.

Figure 2.35 shows the operation when the subroutine and interrupt programs in the stand-by type program

are executed.

CALL P100
instruction execution

Interrupt factor
occurrence

Main routine program

Subroutine program within
a stand-by type program

Interrupt program within a
stand-by type program

**Figure 2.35 Operation when the subroutine and interrupt programs in the stand-by type program are executed**

  - For restrictions on programming of subroutine and interrupt programs, refer to the following.

If local pointers are used, subroutine programs in a stand-by type program cannot be executed from any other program.

#### 2 - 33

<!-- page: 81 -->
CHAPTER2 SEQUENCE PROGRAMS

**(b)** **Changing the program execution type using instructions**

Use the PSCAN, PSTOP, or POFF instruction to change a program execution type.

**1)** **Changing the execution type (in the case of scan execution type program)**

      - Set the programs "ABC" and "GHI" as scan execution type programs and the program "DEF" as a stand
by type program.

      - When the condition is established (the internal relay (M0) in Figure 2.36 turns on), the program "DEF" is

changed to a scan execution type program and the program "ABC" to a stand-by type program.

[Before execution of the PSCAN and PSTOP instructions]

#### **2** **3**

When M0 turns on

[After execution of the PSCAN and PSTOP instructions]

**Figure 2.36 Example of changing the execution type (in the case of scan execution type program)**

#### 2 - 34

<!-- page: 82 -->
**2)** **Execution type change timing**

The program execution type is changed in END processing.

Therefore, the execution type will not be changed in the middle of program execution.

If different types are set to the same program in the same scan, the program will be changed to the type

specified by the last instruction executed.

END processing END processing END processing

Program name

execution

type program.

**Figure 2.37 Execution type change timing**

*1: The programs "GHI" and "DEF" are executed in the order set in the Program tab of the PLC parameter dialog box.

**(4)** **Precautions on programming**

**(a)** **Unavailable devices**

Unavailable devices depend on the program type (subroutine program or interrupt program) or the execution

type changed by an instruction.

**(b)** **Use of local devices**

For execution of a subroutine program using a local device, refer to Section 9.13.2.

#### 2 - 35

<!-- page: 83 -->
CHAPTER2 SEQUENCE PROGRAMS

##### 2.3.5 Fixed scan execution type program

**(1)** **Definition**

Fixed scan execution type program is a program executed at specified time intervals.

This type of programs, unlike interrupt programs, can be interrupted in units of files without interrupt pointers or

the IRET instruction.

For the restrictions on programming, refer to Section 2.2.3(2)(b).

Fixed scan interval

#### **2** **3**

END processing

Scan execution
type program

Fixed scan execution
type program

**Figure 2.38 Execution of a fixed scan execution type program**

To execute a fixed scan execution type program, execute the EI instruction in the initial execution type program or scan
execution type program to enable interrupts.

#### 2 - 36

<!-- page: 84 -->
**(2)** **Processing**

**(a)** **When two or more fixed scan execution type programs exist**

Each fixed scan execution type program is executed at specified time intervals.

If two or more fixed scan execution type programs reach the specified time at the same timing, programs will be

executed in ascending order of the numbers set in the Program tab of the PLC parameter dialog box.

**(b)** **When both fixed scan execution type program and interrupt program exist**

When a fixed scan execution type program and an interrupt program (I28 to I31) reach the specified time at the

same timing, the interrupt program will be given priority.

**(c)** **When the execution condition is established during link refresh**

The link refresh is suspended and a fixed scan execution type program is executed.

Even if the Block data assurance per station setting is enabled in the CC-Link IE Controller Network or

MELSECNET/H network, this setting does not work when a device set as a refresh target is used in the fixed

scan execution type program.

In the fixed scan execution type program, do not use any refresh target device.

Interrupt factor

Fixed scan execution type

program execution

Link refresh execution

execution type program is executed.

**Figure 2.39 When the execution condition is established during link refresh**

For the Block data assurance per station setting, refer to the following.

Manual for each network module

#### 2 - 37

<!-- page: 85 -->
CHAPTER2 SEQUENCE PROGRAMS

**(d)** **When the execution condition is established during END processing**

When the execution condition is established during the waiting time of the constant scan execution or the END

instruction, a fixed scan execution type program is executed.

Constant scan

#### **2** **3**

Fixed scan interval

END processing

Scan execution
type program

Fixed scan execution
type program

*1: Waiting time
*2: If processing is not completed within the
waiting time, the scan time increases.

**Figure 2.40 When the execution condition is established during the waiting time**

**(3)** **Processing at program execution type change**

For how to save and restore data in the index register when the program execution type is changed, refer to

Section 2.2.3(4). (The method is the same as that for interrupt programs.)

#### 2 - 38

<!-- page: 86 -->
**(4)** **Precautions**

**(a)** **Execution interval of a fixed scan execution type program**

Execution interval of a fixed scan execution type program may increase from the preset interval depending on

the time set for disabling interrupts by the DI instruction (interrupt disabled time).

If the interrupt disabled time by the DI instruction becomes too long, use an interrupt program by fixed scan

interrupt (I28 to I31) instead of a fixed scan execution type program.

Highest common factor of fixed scan execution interval [*1] <

Interrupt disabled time Condition 1)

*1: This is the highest common factor of execution interval set to multiple fixed scan execution type programs

When the condition 1) is satisfied, the actual execution interval of a fixed scan execution type program may

increase from the preset interval by the time shown in the expression below.

Interrupt disabled time

Highest common factor of scan
execution interval

× Fixed scan execution interval set to
the corresponding program

The following shows an example of the increase in execution time of a fixed scan execution type program.

Example

- Fixed scan execution interval 10ms, 5ms, 1ms, 0.5ms

- Highest common factor of fixed scan execution interval 0.5ms

- Interrupt disabled time (DI) 5ms (Interrupt enabled time (EI) less than

0.5ms)

With the settings above, the condition 1) will be 0.5ms < 5ms.

Program execution
operation

disabled status

|~~n scan~~<br>EI<br>|||~~n+1 scan~~<br>EI<br>D<br>END<br>~~DI~~||||
|---|---|---|---|---|---|---|
|~~DI~~||EN|D<br>~~DI~~||END|led|
|Disabled<br>Less|Enabled||Disabled<br>Disab<br>Enabled<br>Interrupt disabled time = 5ms<br>Less than 0.5ms|Enabled|||
|Disabled<br>Less|Enabled||||Disab||
|Disabled<br>Less|Enabled|0.5ms|||.5ms||

**Figure 2.41 Program execution and interrupt enabled/disabled status**

The execution time of a fixed scan execution type program whose execution interval is set to 10ms increases

100ms (5 0.5 10 = 100) at the most.

#### 2 - 39

<!-- page: 87 -->
CHAPTER2 SEQUENCE PROGRAMS

##### 2.3.6 Changing the program execution type

**(1)** **Changing the execution type using instructions**

**(a)** **Instructions used to change the execution type**

The execution type of sequence programs can be changed using instructions even during execution.

Use the PSCAN, PLOW, Note2.6, PSTOP, or POFF instruction to change the execution type.Note6

#### **2** **3**

PSCAN

PSCAN

**Figure 2.42 Pattern of execution type change**

**Table2.3 Timing of execution type change**

|Execution type before<br>change|Instruction||||
|---|---|---|---|---|
|**Execution type before**<br>**change**|**PSCAN**|**PSTOP**|**POFF**|**PLOW**|
|Scan execution type|Remains unchanged.|Changes to the stand-by<br>type.|Turns off outputs in the next<br>scan.<br>Changes to the stand-by type<br>in two scans later.|Changes to the low-speed<br>execution type.|
|Initial execution type|Changes to the scan execution<br>type.|Changes to the stand-by<br>type.|Turns off outputs in the next<br>scan.<br>Changes to the stand-by type<br>in two scans later.||
|Stand-by type|Changes to the scan execution<br>type.|Remains unchanged.|No processing||
|Low-speed execution type|Stops execution of the low-<br>speed execution type program<br>and changes to the scan<br>execution type in the next scan.<br>(Executed from the step 0.)|Stops execution of the low-<br>speed execution type<br>program and changes to the<br>stand-by type.|Stops execution of the low-<br>speed execution type<br>program and turns off outputs<br>in the next scan.<br>Changes to the stand-by type<br>in two scans later.|Remains unchanged.|
|Fixed scan execution type|Changes to the scan execution<br>type.|Changes to the stand-by<br>type.|Turns off outputs in the next<br>scan.<br>Changes to the stand-by type<br>in two scans later.|Changes to the low-speed<br>execution type.|

Once the fixed scan execution type program is changed to another execution type, the type cannot be returned to the fixed
scan execution type.

Note6

Note2.6

**Redundant**

The Redundant CPU does not support the use of low-speed execution type programs.

#### 2 - 40

<!-- page: 88 -->
**(b)** **Execution type change example**

In a control program, a stand-by type program matching the preset condition is changed to a scan execution

type program in the course of program execution.

An unused scan execution type program can also be changed to a stand-by type program.

Figure 2.43 shows the case where the execution type of the stand-by type programs "ABC", "DEF", "GHI", and

"JKL" are changed in the control program.

Control program

When M0 turns on, the
program "ABC" is

type program.

When M1 turns on, the
program "ABC" is
changed from a scan
execution type to a
stand-by type program.

**Figure 2.43 Execution type change example**

**(2)** **Changing the execution type from the Program monitor list screen**

The execution type of programs can be changed on the screen opened by selecting [Online] [Monitor]

#### 2 - 41

<!-- page: 89 -->
CHAPTER2 SEQUENCE PROGRAMS

#### 2.4 Data Used in Sequence Programs

The CPU module represents numeric and alphabetic data using two symbols (states): 0 (off) and 1 (on).

Data represented using these two symbols is called binary number (BIN).

The CPU module can also use hexadecimal (HEX) (each hexadecimal digit represents four binary bits), binary-coded

decimal (BCD), or real numbers.

Table2.4 shows the numeric representations of BIN, HEX, BCD, and DEC (decimal).

**Table2.4 Numeric representations of BIN, HEX,BCD,and DEC**

|DEC (Decimal)|HEX (Hexadecimal)|BIN (Binary)||||BCD (Binary-coded decimal)||||
|---|---|---|---|---|---|---|---|---|---|
|0|||||0||||0|
|1|||||1||||1|
|2|||||10||||10|
|3|||||11||||11|
||||||||||<br> <br>|
|9|||||1001||||1001|
|10|A||||1010|||1|0000|
|11|B||||1011|||1|0001|
|12|C||||1100|||1|0010|
|13|D||||1101|||1|0011|
|14|E||||1110|||1|0100|
|15|F||||1111|||1|0101|
|16|10|||1|0000|||1|0110|
|17|11|||1|0001|||1|0111|
||||||<br> <br>||||<br> <br>|
|47|2F|||10|1111|||100|0111|
|32766|7FFE|0111|1111||1110|---||||
|32767|7FFF|0111|1111|||---||||
|-32768|8000|1000|0000|||1000|0000|||
|-32767|8001|1000|0000||0001|1000|0000||0001|
|-2|FFFE|1111|||1110|---||||
|-1|FFFF|1111||||---||||

#### 2 - 42

#### **2** **3**

<!-- page: 90 -->
**(1)** **Inputting numeric values externally to the CPU module**

When setting a numeric value to the CPU module externally using a digital switch, BCD (binary-coded decimal)

can be used as DEC (decimal) by the method given in (b).

**(a)** **Numeric values used inside the CPU module**

The CPU module performs program operations in binary.

If the value set in binary-coded decimal is used without conversion, the CPU module performs program

operations regarding the set value as binary.

**(b)** **Using any numeric data regardless of the data type**

To convert the data set in binary-coded decimal into binary, which can be used in the CPU module, use the BIN

instruction.

The BIN instruction allows the CPU module to use any external numeric data regardless of the data type.

CPU module

BIN data

**Figure 2.44 Inputting data from a digital switch to the CPU module**

For details of the BIN instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 2 - 43

<!-- page: 91 -->
CHAPTER2 SEQUENCE PROGRAMS

**(2)** **Outputting numeric values externally from the CPU module**

When externally displaying numeric values operated in the CPU module, a digital indicator can be used.

**(a)** **Outputting numeric values**

The CPU module performs program operations in binary.

If the binary values used in the CPU module are output to a digital indicator, the indicator does not show the

values correctly.

To convert the data set in binary into binary-coded decimal, which can be used in the external indicator, use the

BCD instruction.

The BCD instruction allows the external indicator to display values in decimal.

CPU module

#### **2** **3**

**Figure 2.45 Display of operation results in the CPU module by a digital indicator**

For details of the BCD instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 2 - 44

<!-- page: 92 -->
##### 2.4.1 BIN (Binary Code)

**(1)** **Definition**

Binary is a numeral system that represents numeric values using two symbols, 0 (off) and 1 (on).

Decimal notation uses the symbols 0 through 9. When the symbols for the first digit are exhausted (a digit

reaches 9), the next-higher digit (to the left) is incremented, and counting starts over at 0.

In binary notation, only the symbols 0 and 1 are used. After a digit reaches 1, an increment resets it to 0 and the

next digit (to the left) is incremented. (The numeric value becomes 10, which is equal to 2 in decimal.)

Table2.3 shows the numeric representations in BIN and DEC.

**Table2.5 Numeric representations in BIN and DEC**

|DEC (Decimal)|BIN (Binary)|
|---|---|
|0|0000|
|1|0001|
|2|0010|
|3|0011|
|4|0100|
|5|0101|
|6|0110|
|7|0111|
|8|1000|
|9|1001|
|10|1010|
|11|1011|

**(2)** **Numeric representation in BIN**

**(a)** **Bit configuration of BIN used in the CPU module**

Carry

Carry

Carry

Each register (such as the data register, link register) in the CPU module consists of 16 bits.

**(b)** **Numeric data available in the CPU module**

Each register in the CPU module can store numeric values in the range of -32768 to 32767.

Figure 2.46 shows the numeric representations for registers.

Most significant bit (sign bit)

b14 b13 b12 b11 b10 b9 b8 b7 b6 b5 b4 b3 b2 b1 b0

Bit name

Decimal value

2 [15] 2 [14] 2 [13] 2 [12] 2 [11] 2 [10] 2 [9] 2 [8] 2 [7] 2 [6] 2 [5] 2 [4] 2 [3] 2 [2] 2 [1] 2 [0]

-32768 16384 8192 4096 2048 1024 512 256 128 64 32 16 8 4 2 1

A value will be negative value when the most significant bit is "1".

b15

**Figure 2.46 Numeric representations for registers in the CPU module**

A numeric value of 2 [n] is assigned for each bit of registers.
Note that an unsigned binary number (0 to 65535) cannot be used in the most significant bit position since the most
significant bit is a sign bit.

      - The most significant bit is "0"...Positive
      - The most significant bit is "1"...Negative

#### 2 - 45

<!-- page: 93 -->
CHAPTER2 SEQUENCE PROGRAMS

##### 2.4.2 HEX (Hexadecimal)

**(1)** **Definition**

Hexadecimal (HEX) is a numeral system that represents four binary bits as one digit.

With four binary bits, sixteen different numeric values, 0 to 15, can be represented.

Hexadecimal notation uses 16 symbols to represent numeric values 0 to 15 in one digit, the symbols 0 to 9 to

represent values zero to nine, and AH to FH to represent values ten to fifteen. After a digit reaches FH, the next
higher digit (to the left) is incremented.

Table2.6 shows the numeric representations in BIN, HEX, and DEC.

**Table2.6 Numeric representations in BIN, HEX, and DEC**

#### **2** **3**

|DEC (Decimal)|HEX (Hexadecimal)|BIN (Binary)||
|---|---|---|---|
|0|||0|
|1|||1|
|2|||10|
|3|||11|
||||<br> <br>|
|9|||1001|
|10|A||1010|
|11|B||1011|
|12|C||1100|
|13|D||1101|
|14|E||1110|
|15|F||1111|
|16|10|1|0000|
|17|11|1|0001|
||||<br> <br>|
|47|2F|10|1111|

**(2)** **Numeric representation in HEX**

Each register (such as the data register, link register) in the CPU module consists of 16 bits.

In the 16-bit configuration register, 0 to FFFFH can be specified in hexadecimal.

Carry

#### 2 - 46

<!-- page: 94 -->
##### 2.4.3 BCD (Binary-coded Decimal)

**(1)** **Definition**

BCD is a numeral system that uses four binary bits to represent the decimal digits 0 through 9.

The difference from hexadecimal is that BCD does not use letters A to F.

Table2.7 shows the numeric representations in BIN, BCD, and DEC.

**Table2.7 Numeric representations in BIN, BCD, and DEC**

|DEC (Decimal)|BIN (Binary)|BCD (Binary-coded Decimal)||
|---|---|---|---|
|0|0000||0|
|1|0001||1|
|2|0010||10|
|3|0011||11|
|4|0100||100|
|5|0101||101|
|6|0110||110|
|7|0111||111|
|8|1000||1000|
|9|1001||1001|
|10|1010|1|0000|
|11|1011|1|0001|
|12|1100|1|0010|

**(2)** **Numeric representation in BCD**

Each register (such as the data register, link register) in the CPU module consists of 16 bits.

Carry

Therefore, the numeric values can be stored in each register are those in the range between 0 to 9999 in BCD.

#### 2 - 47

<!-- page: 95 -->
CHAPTER2 SEQUENCE PROGRAMS

##### 2.4.4 Real number (Floating-point data)

There are two types of real number data: single-precision floating-point data and double-precision

floating-point data.

**(1)** **Single-precision floating-point data**

**(a)** **Internal representation**

Internal representation of real numbers used in the CPU module is given below.

Real number data can be represented as follows, using two word devices.

[Sign] 1. [Mantissa] 2 [[Exponent]]

The bit configuration and the meaning of each bit are described below

b31 b30 to b23 b22 to b16 b15 to b0

b31 b30 to b23 b22 to b0
Sign Exponent (8 bits) Mantissa (23 bits)

**Figure 2.47 Bit configuration of real number data**

**1)** **Sign**

The most significant bit, b31, is the sign bit.

he most significant bit, b31, is the sign bit.

0: Positive

1: Negative

**2)** **Exponent**

The 8 bits, b23 to b30, represent the excess n of 2 [n] .

The following shows the excess n according to the binary values in b23 to b30.

#### **2** **3**

|b23 to b30|FFH|FEH|FDH|81H|80H|7FH|7EH|02H|01H|00H|
|---|---|---|---|---|---|---|---|---|---|---|
|n|Not used|127|126|2|1|0|-1|-125|-126|Not used|

**Figure 2.48 Relation between the exponent and excess n**

**3)** **Mantissa**

Each of the 23 bits, b0 to b22, represents the "XXXXXX..." portion when the data is represented in binary,

"1.XXXXXX...".

#### 2 - 48

<!-- page: 96 -->
**(b)** **Calculation example**

Calculation examples are shown below. (The "X" in (nnnnnn) indicates the numeral system used.)

**1)** **Storing "10"**

(10)10 (1010)2 (1.010000..... 2 [3] )2

Sign:        Positive 0

Exponent:    3 82H (10000010)2

Mantissa:    (010 00000 00000 00000 00000)2

In this case, the value will be encoded as 41200000H.

Sign Exponent Mantissa

4 1 2 0 0 0 0 0

**2)** **Storing "0.75"**

(0.75)10 (0.11)2 (1.100..... 2 [-1] )2

Sign:         Positive 0

Exponent: 1 7EH (01111110)2

Mantissa:      (100 00000 00000 00000 00000)2

In this case, the value will be encoded as 3F400000H.

Sign Exponent Mantissa

3 F 4 0 0 0 0 0

Values after the decimal point (in binary) is calculated as follows.

Example

(0.1101)2

0. 1 1 0 1

The bit represents

The bit represents
2 [-2] 2 [-3]

The bit represents
2 [-1] 2 [-2]

The bit represents
2 [-3] 2 [-4]

2 [-4]

(0.1101)2=2 [-1] +2 [-2] +2 [-4] =0.5+0.25+0.0625=(0.8125)10

#### 2 - 49

<!-- page: 97 -->
CHAPTER2 SEQUENCE PROGRAMS

**(c)** **Performing internal operations in double precision** Note2.7

Select the checkbox for the Floating-point arithmetic processing parameter in the PLC system tab of the PLC

parameter dialog box. (The checkbox is selected by default.)Note7

Deselect the checkbox
here if internal operations
are not necessary to be
performed in double precision.

**Figure 2.49 PLC system setting**

Operation results are represented in single-precision floating-point data regardless of the parameter setting.

When the parameter is selected, only internal operations are performed in double precision (64 bits).

Determine whether to select the "Perform internal arithmetic operations in double precision" checkbox

according to the purpose as described below.

**1)** **Selecting the checkbox**

Select the checkbox when accuracy is required to ensure compatibility with the existing models.

When instructions that perform many real number operations internally, such as the SIN or COM instruction,

are used, data accuracy increases by selecting this checkbox.

**2)** **Not selecting the checkbox**

Do not select the checkbox when the real number operation processing time needs to be reduced.

Since internal operations are performed in single precision (32 bits), the operation speed is improved.

However, data accuracy may decrease.

  - The real number data in the CPU module can be monitored by monitor operation from GX Developer.
Note that if the data to be monitored cannot be represented in real number (for example, "FFFFH"), "-" will be displayed.

  - To represent "0", all bits from b0 to b31 must be "0".

#### **2** **3**

Note7

Note2.7

**Basic** **Process** **Redundant**

The "Perform internal arithmetic operation in double precision" checkbox cannot be selected for the Basic model

QCPU, Process CPU, and Redundant CPU.

#### 2 - 50

<!-- page: 98 -->
##### 2.4.5 Character string data

**(1)** **Definition**

The CPU module uses shift JIS code character strings.

#### 2 - 51

<!-- page: 99 -->
CHAPTER3 CPU MODULE OPERATION

### CHAPTER3 CPU MODULE OPERATION

This chapter describes operation of the CPU module.

#### 3.1 Initial Processing

The CPU module performs preprocessing required for sequence program operations.

The preprocessing is executed only once when any of the operations described in Table3.1 is performed to the CPU

module.

When initial processing is completed, the CPU module will be placed in the operation status set by the RUN/STOP

**Table3.1 Initial processing list**

#### **3**

|Initial processing item|CPU module status|||
|---|---|---|---|
|**Initial processing item**|**Powered-on**|**Reset**|**Changed from STOP to**<br>**RUN*1**|
|The I/O module initialization||||
|Boot from a memory card||||
|PLC parameter check||||
|Multiple CPU system parameter consistency check||||
|Initialization of devices outside the latch range*2<br>(bit device: off, word device: 0)||||
|Automatic I/O number assignment of mounted modules||||
|CC-Link IE Controller Network and MELSECNET/H<br>information setting||||
|Intelligent function module switch setting||||
|CC-Link information setting||||
|Ethernet information setting||||
|Initial device value setting||||
|Serial communication function setting||||

:Performed, :Not performed

*1: The operation indicates that the status is changed back to RUN without resetting the module after any parameter or program was
changed in the STOP status.
The RUN/STOP switch (the RUN/STOP/RESET switch for the Basic model QCPU) is set from STOP to RUN (the RUN LED will flash),
then back to STOP and to RUN again.

Note that the PLS, P instruction (instruction for pulse conversion) may not be executed properly with the above operation. This is
because the previous information may not be inherited depending on the program changes.
*2: If the start mode is set to the hot-start mode in the Redundant CPU, devices outside the latch range are not initialized.
(Except some devices, such as the step relay and the index register.)

#### 3 - 1

<!-- page: 100 -->
- The switch for STOP, RUN, and RESET of the CPU module differs depending on the CPU module.

High Performance model QCPU, Process CPU, and
Basic model QCPU

Redundant CPU

    - If any parameter or program is changed in the STOP status, reset the CPU module using the switch.

#### 3.2 I/O Refresh (Refresh Processing with Input/Output Modules)

The CPU module performs the following before sequence program operations.

           - On/off data input from the input module or intelligent function module to the CPU module

           - On/off data output from the CPU module to the output module or intelligent function module

When the constant scan time is set, I/O refresh is performed after the constant scan waiting time has elapsed. (I/O

refresh is performed at each constant scan cycle.)

#### 3.3 Program Operation

The CPU module sequentially executes the program stored in the module from the step 0 to the END or FEND

#### 3 - 2

<!-- page: 101 -->
CHAPTER3 CPU MODULE OPERATION

#### 3.4 END Processing

The CPU module performs refresh processing with network modules and communication with external

devices.

END processing includes the following.

**Table3.2 END processing list**

#### **3**

|Item|CPU module||||Reference|
|---|---|---|---|---|---|
|**Item**|**Basic model**<br>**QCPU**|**High Performance**<br>**model QCPU**|**Process**<br>**CPU**|**Redundant**<br>**CPU**||
|Refresh with network modules|||||CHAPTER 10|
|Auto refresh with intelligent function module|||||Section 7.1.1|
|Intelligent function module dedicated<br>instruction processing|||||CHAPTER 10|
|Service processing|||||Section 6.25.1|
|Watchdog timer reset|||||Section 6.16|
|Auto refresh between multiple CPU modules|||||QCPU User's<br>Manual (Multiple<br>CPU System|
|Device data collection using the sampling<br>trace function (only when trace point is set to<br>every scan (after END instruction execution))|||||Section 6.14|
|Self-diagnostics processing|||||Section 6.17|
|Special relay/special register value setting<br>(only for those that should be set during END<br>processing)|||||QCPU User's<br>Manual (Hardware<br>Design,<br>Maintenance and<br>Inspection)|

: Executed, : Not executed

are held for the period between after END processing is completed and until the next scan starts.

- When the low-speed execution type program is executed, low-speed END processing is performed after all low-speed

#### 3 - 3

<!-- page: 102 -->
#### 3.5 Operation Processing in the RUN, STOP, or PAUSE Status

There are three types of operating status of the CPU module.

           - RUN status

           - STOP status

           - PAUSE status

This section describes program operation processing in the CPU module based on its operating status.

**(1)** **Operation processing in the RUN status**

RUN status is a status where sequence program operations are repeatedly performed in a loop between the step

0 and the END (FEND) instruction.

**(a)** **Output status when entering the RUN status**

The CPU module outputs either of the following according to the output mode parameter setting when its status

            - Output (Y) status saved immediately before entering the STOP status

            - Result of operations performed for one scan after entering the RUN status

**(b)** **Processing time required before operations**

The processing time required for the CPU module to start sequence program operations after its operating

status is changed from STOP to RUN varies depending on the system configuration and/or parameter settings.

(It takes one to three seconds normally.)

**(2)** **Operation processing in the STOP status**

STOP status is a status where sequence program operations are stopped by the RUN/STOP/RESET switch or

The CPU module status will be changed to STOP when a stop error occurs.

**(a)** **Output status when entering the STOP status**

When entering the STOP status, the CPU module saves data in the output (Y) and turns off all outputs.

The device memory other than that of the output (Y) will be held.

**(3)** **Operation processing in the PAUSE status**

PAUSE status is a status where sequence program operations are stopped by the remote PAUSE function (

Section 6.6.2) after operations are performed for one scan, holding the output and device memory status.

#### 3 - 4

<!-- page: 103 -->
CHAPTER3 CPU MODULE OPERATION

**(4)** **Operation processing in the CPU module when switch operation is performed**

**Table3.3 Operation processing when switch operation is performed**

#### **3**

|RUN/STOP<br>status|CPU module operation processing||||
|---|---|---|---|---|
|**RUN/STOP**<br>**status**|**Sequence program**<br>**operation**<br>**processing**|**External output**|**Device memory**||
|**RUN/STOP**<br>**status**|**Sequence program**<br>**operation**<br>**processing**|**External output**|**M,L,S,T,C,D**|**Y**|
|RUN <br> STOP|The CPU module<br>executes the program<br>until the END<br>instruction and stops.|The CPU module saves<br>the output (Y) status<br>immediately before its<br>status is changed to<br>STOP and turns off all the<br>outputs.|The CPU module holds the device<br>memory status immediately before its<br>status is changed to STOP.|The CPU module saves<br>the output (Y) status<br>immediately before its<br>status is changed to<br>STOP and turns off all the<br>outputs.|
|STOP <br> RUN|The CPU module<br>executes the program<br>from the step 0.|The CPU module outputs<br>data according to the<br>output mode parameter<br>setting.<br>(<br> Section 6.4)|The CPU module holds the device<br>memory status immediately before its<br>status is changed to STOP.<br>Note that the CPU module uses initial<br>device values if those values are<br>preset.<br>Local device data are cleared.|The CPU module outputs<br>data according to the<br>output mode parameter<br>setting.<br>(<br> Section 6.4)|

The CPU module performs the following in any of the RUN, STOP, or PAUSE status.

      - Refresh processing with I/O modules
      - Refresh processing with network modules
      - Auto refresh processing with intelligent function modules
      - Self-diagnostics processing
      - Service processing
      - Intelligent function module dedicated instruction processing (completion processing only)
      - Operation processing of Multiple CPU high speed transmission function

Even if the CPU module is in the STOP or PAUSE status, the following operations can be executed.

      - I/O monitor or test operation from GX Developer
      - Read/write data from/to external devices using the MC protocol
      - Communication with other stations using CC-Link IE Controller Network or MELSECNET/H
      - Communication with CC-Link remote stations

#### 3 - 5

<!-- page: 104 -->
#### 3.6 Operation Processing during Momentary Power Failure

When the input voltage supplied to the power supply module drops below the specified range, the CPU module detects

a momentary power failure and performs the following operation.

**(1)** **When a momentary power failure occurs for a period shorter than the**

**allowable power failure time**

The CPU module registers error data and suspends the operation processing.

The CPU module, however, continues measurement in the timer device and holds the output status.

**(a)** **When resume start is specified for the SFC program**

Data in the system is saved.

**(b)** **When power is recovered after a momentary power failure**

The CPU module restarts its operation processing.

**(c)** **Watchdog timer (WDT) measurement during a momentary power failure**

Even if operation processing is suspended due to a momentary power failure, the CPU module continues the

measurement of the watchdog timer (WDT).
For example, when the WDT setting of PLC parameter is 200ms and the scan time is 190ms, if a

momentary power failure occurs for 15ms, "WDT ERROR" occurs

Momentary power
failure occurrence Power recovery

The CPU module sus

its program operations.

**Figure 3.1 Operation processing during a momentary power failure**

**(2)** **When a momentary power failure occurs for a period longer than the allowable**

**power failure tim**

The CPU module starts its operations initially.

Operation processing will be the same as that when any of the following is performed.

           - Programmable controller is powered on.

           - The CPU module is reset by the RUN/STOP/RESET switch.

           - The CPU module is reset by GX Developer (the remote reset operation).

    - In a redundant power supply system, the CPU module does not suspend its operations if a momentary
power failure occurs in either of the power supply modules. However, if a momentary power failure occurs
under the condition where the power is supplied to only one of the power supply modules, operations are
suspended.

    - Information of a momentary power failure occurred in a redundant power supply system will be stored in
SM1782 to SM1783 and SD1782 to SD1783.
On the other hand, information of a momentary power failure occurred in a single power supply system
will be stored in SM53 and SD53.
For details of SM53 and SD53, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

#### 3 - 6

<!-- page: 105 -->
CHAPTER3 CPU MODULE OPERATION

#### 3.7 Data Clear Processing

This section describes how to clear data in the CPU module and the setting required for the latch data

clear.

**(1)** **Clearing data in the CPU module**

Data in the CPU module are cleared when the reset operation (by the RUN/STOP/RESET switch or by powering

the module off and then on) is performed.

However, data in (a) below cannot be cleared by the reset operation.

**(a)** **Data that cannot be cleared by the reset operation**

            - Data in the program memory

            - Data in the standard ROM

            - Data in a memory card

            - Data in the file register

**(b)** **Clearing data that cannot be cleared by the reset operation**

**1)** **Data in the program memory**

Data can be cleared by:

             - selecting the "Clear program memory" checkbox in the Boot file tab of the PLC parameter dialog box, or

Note3.1Note1

             - selecting [Online] [Delete PLC data] in GX Developer

**2)** **Data in the standard ROM**

Data can be cleared automatically when the data is written to the standard ROM.

**3)** **Data in a memory card**

Data can be cleared by selecting [Online] [Delete PLC data] in GX Developer.

**4)** **Data in latch-specified devices**

Refer to (2) in this section.

**5)** **Data in the file register**

Data can be cleared by:

             - resetting devices with the RST instruction,

             - transferring K0 with the MOV or FMOV instruction, or

MELSEC-Q/L Programming Manual (Common Instruction)

            - executing "Clear all file registers" from the screen opened by selecting [Online] [Clear PLC

memory] in GX Developer.

Note1

#### **3**

Note3.1

**Basic**

The "Clear program memory" checkbox cannot be selected in the Basic model QCPU.

#### 3 - 7

<!-- page: 106 -->
**(2)** **Latch specification of devices**

6.3(5))

**(a)** **Latch range setting**

Two kinds of latch range can be set by GX Developer.

**1)** **Latch clear operation enable range ("Latch (1) start/end")**

Data in this latch range can be cleared by the RESET/L.CLR switch Note3.2 or the remote latch clear

operation.Note2

**2)** **Latch clear operation disable range ("Latch (2) start/end")**

Data in this latch range cannot be cleared by the RESET/L.CLR switch Note3.2 or the remote latch clear

operation.

**(b)** **Clearing device data set in the latch clear operation enable range**

**(c)** **Clearing device data set in latch clear operation disable range**

Clear data by:

         - resetting devices with the RST instruction,

         - transferring K0 with the MOV or FMOV instruction, or

MELSEC-Q/L Programming Manual (Common Instruction)

         - executing "Clear device's whole memory (including latch)" from the screen opened by selecting [Online]

[Clear PLC memory] in GX Developer.

If the start mode is set to the hot-start mode in the Redundant CPU, device data outside the latch range are held as well.
(Except some devices, such as the step relay and the index register.)

Note2

Note3.2

#### 3 - 8

For the operation of GX Developer, refer to the following.

GX Developer Version 8 Operating Manual

**Basic**

The Basic model QCPU does not support the latch clear operation by the switch.

<!-- page: 107 -->
CHAPTER3 CPU MODULE OPERATION

#### 3.8 I/O Processing and Response Delay

The CPU module performs I/O processing in the refresh mode.

Using the direct access input/output in a sequence program, however, allows the CPU module to perform

I/O processing in the direct mode at the time of each instruction execution.

This section describes these I/O processing modes of the CPU module and response delays.

Refresh mode is a mode for the CPU module to access input/output modules and perform I/O processing

collectively before the start of sequence program operations.

Direct mode is a mode for the CPU module to access input/output modules and perform I/O processing at the

timing when each instruction is executed in a sequence program.

To access input/output modules in the direct mode, use the direct access input or direct access output in a

sequence program.

**(1)** **Differences between refresh mode and direct mode**

The direct mode directly accesses input/output modules at execution of an instruction. Therefore, data input is

faster than in refresh mode.

Processing time required for each instruction, however, is longer.

Table3.4 shows the availability of the refresh mode and the direct mode for each input and output.

**Table3.4 Availability of modes**

|Item|Refresh mode|direct mode|
|---|---|---|
|Input/output modules|Available|Not available|
|Input/output of intelligent function modules|||
|Input/output of the MELSEC-I/OLINK remote I/O system master module<br>(AJ51T64/A1SJ51T64)*1|||
|Remote input/output in CC-Link IE Controller Network, MELSECNET/H, or<br>CC-Link|Available|Not available|

*1: The module must be used with being mounted on the AnS/A series-compatible extension base unit (QA1S5 B, QA1S6 B,

QA1S6ADP+A1S5 B/A1S6 B, QA6 B, or QA6ADP+A5 B/A6 B). (The High Performance model QCPU only)

#### 3 - 9

#### **3**

<!-- page: 108 -->
##### 3.8.1 Refresh mode

**(1)** **Definition**

Refresh mode is a mode for the CPU module to access input/output modules and perform I/O processing

collectively before the start of sequence program operations

**Figure 3.2 Refresh mode**

**(2)** **Input**

On/off data of an input module are batch-input to the area for communication with the input module in the CPU

module before the start of sequence program operations.

The CPU module performs sequence program operations using the on/off data stored in the input (X) device

memory.

#### 3 - 10

<!-- page: 109 -->
CHAPTER3 CPU MODULE OPERATION

**(3)** **Output**

The operation results of the sequence program is output to the output (Y) device memory in the CPU

module every time program operation is performed. Then, the CPU module batch-outputs the on/off

data in the output (Y) device memory to an output module before the start of sequence program

operations.

#### **3**

|Remote<br>input refresh<br>CPU (operation<br>area *1<br>processing area)<br>Input (X)<br>3) GX Developer<br>device<br>input area *2<br>X0 memory<br>Input module<br>access area<br>4) *3<br>Output (Y)<br>Y22 device<br>Y20<br>5) memory|||
|---|---|---|
|3)<br>X0<br>Y22<br>Y20||GX Developer<br>input area*2|
|3)<br>X0<br>Y22<br>Y20||Input module<br>access area|
|3)<br>X0<br>Y22<br>Y20||Output (Y)<br>device<br>memory|
|3)<br>X0<br>Y22<br>Y20|5)||
|3)<br>X0<br>Y22<br>Y20|5)||
|3)<br>X0<br>Y22<br>Y20|5)||

**Figure 3.3 I/O data flow in refresh mode**

#### 3 - 11

<!-- page: 110 -->
*1: The remote input refresh area indicates the area to be used when auto refresh is set to the input (X) in the
CC-Link IE Controller Network, MELSECNET/H, or CC-Link.
Data in the remote input refresh area will be refreshed automatically during END processing.

*2: Data in the GX Developer input area can be turned on/off by the following operation.
  - Test operation by GX Developer
  - Writing data from a network module
  - Writing data from an external device using the MC protocol

*3: Data in the output (Y) device memory can be turned on/off by the following operation.
  - Test operation by GX Developer
  - Writing data from an external device using the MC protocol
  - Writing data from a network module

#### 3 - 12

<!-- page: 111 -->
3 - 13
CHAPTER3 CPU MODULE OPERATION
3
3.8  I/O Processing and Response Delay
3.8.1  Refresh mode
(4) Response delay
An output response which corresponds to the status change in the input module delays for two scans (maximum)
depending on the on timing of an external contact.
Examples
Figure 3.4 Y5E turns on the earliest
Figure 3.5 Y5E turns on the latest
55
X5
Y5E
A program that turns on the output
Y5E when the input X5 turns on.
Delay time
(Minimum 1 scan)
OFF
ON
0
END
END
0
0
: Input refresh
56
External contact
OFF
ON
X5
OFF
ON
Y5E
OFF
ON
External load
Devices in the
CPU module
: Output refresh
Delay time
(Maximum 2 scans)
OFF
ON
0
END
END
0
0
: Input refresh
56
External contact
OFF
ON
X5
OFF
ON
Y5E
OFF
ON
External load
Devices in the
CPU module
: Output refresh

<!-- page: 112 -->
##### 3.8.2 Direct mode

**(1)** **Definition**

The direct mode is a mode for the CPU module to access input/output modules and performs I/O processing at

the timing when each instruction is executed in a sequence program.

**Figure 3.6 Direct mode**

With this mode, the CPU module uses the direct access input (DX) and direct access output (DY) to perform I/O

processing.

#### 3 - 14

<!-- page: 113 -->
3 - 15
CHAPTER3 CPU MODULE OPERATION
3
3.8  I/O Processing and Response Delay
3.8.2  Direct mode
*1:
Data in the GX Developer input area can be turned on/off by the following operation.
 • Test operation by GX Developer
 • Writing data from a network module
 • Writing data from an external device using the MC protocol
*2:
Data in the output (Y) device memory can be turned on/off by the following operation.
 • Test operation by GX Developer
 • Writing data from an external device using the MC protocol
 • Writing data from a network module
• When a contact instruction for input is executed:
The CPU module performs a logical OR operation between input data from the input module 1) and
input data in the GX Developer input area 2) or data in the remote input refresh area.
Then, the module stores the result in the input (X) device memory and executes a sequence
program using the stored result as input data 3).
• When a contact instruction for output is executed:
The CPU module reads output data 4) from the output (Y) device memory and executes a sequence
program.
• When the OUT instruction for output is executed:
The CPU module outputs the operation result of the sequence program 5) to the output module and
also stores the result in the output (Y) device memory.
Figure 3.7 I/O data flow in direct mode
CPU module
CPU (operation
processing area)
3)
4)
*2
5)
DX0
Y20
Input (X)
device
memory
Output (Y)
device
memory
Input
module
Output
module
1)
2) Input area
for the GX
Developer
 *1
DY25

<!-- page: 114 -->
3 - 16
(2) Response delay
An output response which corresponds to the status change in the input module delays for one scan
(maximum) depending on the on timing of an external contact.
Examples
Figure 3.8 DY5E turns on the earliest
Figure 3.9 DY5E turns on the latest
55
DX5
DY5E
A program that turns on the output
DY5E when the input DX5 turns on
Delay time
OFF
ON
0
55
56
External contact
OFF
ON
OFF
ON
DX5
(External contact)
DY5E
(External load)
CPU module
devices
OFF
ON
0
55
56
OFF
ON
OFF
ON
END
0
55 56
: Input refresh
: Output refresh
External contact
DX5
(External
contact)
DY5E
(External
load)
Devices in the
CPU module
Delay time
(Maximum 1 scan)

<!-- page: 115 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

### CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

This chapter describes the base unit and I/O number assignment required for the CPU module to communicate data

with I/O modules and/or intelligent function modules.

#### 4.1 Base Unit Assignment

##### 4.1.1 Base mode

Use this mode when assigning the number of available slots to the main base unit and extension base units.

The following two modes are available.

          - Auto mode

          - Detail mode

**(1)** **Auto mode**

Use this mode when assigning the number of slots equal to that on the base unit used.

**(2)** **Detail mode**

Use the detail mode when assigning the number of slots for each base unit.

Any number of slots can be assigned irrespective of the actual number of slots on the base unit to be used.

**(a)** **Setting the number of slots greater than the actual one**

Slots are occupied by the number of slots set.

The slots after actually used ones are regarded as empty slots.

For example, three slots will be the empty slots when a 5-slot base unit is used and the number of available

slots are set to eight.

#### **4**

|base unit Actual number of slots||||||||||
|---|---|---|---|---|---|---|---|---|---|
|Number of slots set<br> <br>5B<br> upply<br>Actual number of slots<br>CPU<br>0<br>1<br>2<br>3<br>4<br>5<br>6<br>7<br>Empty<br>Empty<br>Empty||||||||||
|Number of slots set<br> <br>5B<br> upply<br>Actual number of slots<br>CPU<br>0<br>1<br>2<br>3<br>4<br>5<br>6<br>7<br>Empty<br>Empty<br>Empty|CPU|0|1|2|3|4|5|6|7|
||||||||Empty|||
|<br> upply||||||||||

**Figure 4.1 Setting the number of slots greater than the actual one**

The number of points for the empty slots will be either value set on the PLC system tab, or on the I/O

assignment tab in the PLC parameter dialog box. (The default is 16 points.)

#### 4 - 1

<!-- page: 116 -->
**(b)** **Setting the number of slots smaller than the actual one**

Set the smaller number than the actual number of slots when slots with no module mounted need not be

recognized.

For example, four slots from the right end of the base unit will be the prohibited slots when using a 12-slot base

unit and setting the number of available slots to eight.

(Mounting a module on a prohibited slot causes "SP.UNIT LAY ERR.".)

Main base unit

Slot number

module

|Actual number of slots<br>12B<br>CPU 0 1 2 3 4 5 6 7 8 9 10 11<br>Prohibited Prohibited Prohibited Prohibited<br>upply||||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|CPU<br>0<br>1<br>2<br>3<br>4<br>5<br>6<br>7<br>8<br>9<br>10<br>11<br>12B<br> upply<br> <br>Actual number of slots<br>Prohibited<br>Prohibited<br>Prohibited<br>Prohibited|CPU|0|1|2|3|4|5|6|7|8|9|10|11|
|||||||||||Prohibited||||
|upply<br>||||||||||||||

Number of slots set Mounting a module will result in an error.

**Figure 4.2 Setting the number of slots smaller than the actual one**

##### 4.1.2 Base unit assignment setting

Set base units on the I/O assignment tab of the PLC parameter dialog box.

(2) (3)

**Figure 4.3 I/O assignment setting**

**(1)** **Auto/Detail**

Select the mode for the base unit assignment either from auto mode or detail mode.

**(2)** **Base model name, Power model name, Extension cable**

Enter the model names of mounted base units, power supply modules, and extension cables to be used within 16

characters for user reference or when printing out parameters.

CPU modules do not use the entered model names.

#### 4 - 2

<!-- page: 117 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

**(3)** **Slots**

When "Detail" is set, select the number of slots on the base unit to use from the following.

2 (2 slots), 3 (3 slots), 5 (5 slots), 8 (8 slots), 10 (10 slots), or 12 (12 slots)

**(4)** **8 Slot Default/12 Slot Default**

When "Detail" is set, select either of these items for batch-setting the base units to the specified number of slots.

  - In auto mode, when any extension base number is skipped at the setting using the base number setting connector, an
empty extension base cannot be reserved.
To reserve empty extension bases for future extension, select detail mode.

  - In detail mode, set the number of slots to all base units used.
Failure to do so may result in incorrect I/O assignment setting.

#### 4 - 3

#### **4**

<!-- page: 118 -->
#### 4.2 I/O Number Assignment

The I/O number indicates addresses used for sequence programs in the following cases.

           - Input of on/off data to the CPU module

           - Output of on/off data from the CPU module to the external device

**(1)** **Input and output of on/off data**

The input (X) is used to input on/off data to the CPU module, and the output (Y) is used to output on/off data from

the CPU module.

**(2)** **I/O number representation**

I/O number representation

When a 16-point I/O module is used, the I/O number for each slot will be 16 point-sequence number from 0

to F as shown in Figure 4.4.

"X" and "Y" is prefixed to the I/O number of input modules and the I/O number of output modules, respectively.

||For the case of input module||||For the case of output module||
|---|---|---|---|---|---|---|
|16 input<br>points<br>X<br>X<br>0<br>F<br>0<br>0<br>0<br>0||16 input<br>points<br>X<br>X<br>1<br>1<br>F<br>0<br>0<br>0|16 input<br>points<br>X<br>X<br>2<br>2<br>F<br>0<br>0<br>0|16 output<br>points<br>Y<br>Y<br>3<br>3<br>F<br>0<br>0<br>0||<br>16 output<br>points<br>Y<br>Y<br>4<br>4<br>F<br>0<br>0<br>0|

**Figure 4.4 I/O numbers**

#### 4 - 4

<!-- page: 119 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

##### 4.2.1 Concept of I/O number assignment

The CPU module assigns I/O numbers at power on or reset, according to the I/O assignment setting.

**(1)** **I/O number assignment**

The Figure 4.5 shows an example of I/O number assignment to base units in the system where the CPU module

is mounted on the main base unit.

Q35B (5 slots occupied)

#### **4**

|CPU|0|1|2|3|4|
|---|---|---|---|---|---|
||X00 to 0F|X10 to 1F|X20 to 3F|X40 to 4F|X50 to 8F|

|5|6|7|8|9|
|---|---|---|---|---|
|90 to AF|B0 to CF|D0 to EF|YF0 to FF|Empty (100 to 10F)|

|CPU 0 1 2 3 4 Slot nu<br>0F 1F 3F 4F 8F<br>to to to to to<br>I/O num<br>X00 X10 X20 X40 X50<br>Assignment order I/O nu<br>Number of slot pointspo1 in6 ts po1 in6 ts po3 in2 ts po1 in6 tspo6 in4 ts Numb<br>Q65B (5 slots occupied)<br>5 6 7 8 9<br>10F)<br>AF CF EF FF to<br>to to to to (100<br>90 B0 D0 YF0<br>Empty<br>Assignment<br>order<br>Number of slot points 32 32 32 16 16<br>points points points pointspoints<br>Q68B (8 slots occupied)<br>10 11 12 13 14 15 16 17<br>11F 12F 19F 1AF 1BF<br>14F 16F 18F<br>to to to to to<br>to to to<br>X110 X120 Y190 Y1A0 Y1B0<br>130 150 170|||||||||
|---|---|---|---|---|---|---|---|---|
|Numb<br>Q65B (5 slots occupied)<br>Q68B (8 slots occupied)<br>CPU<br>0<br>1<br>2<br>3<br>4<br>5<br>6<br>7<br>8<br>9<br>10<br>11<br>12<br>13<br>14<br>15<br>16<br>17<br>Slot nu<br>I/O num<br>Assignment order<br>Number of slot points<br>Assignment<br>order<br>Number of slot points<br>I/O nu<br>X00 to 0F<br>X10 to 1F<br>X20 to 3F<br>X40 to 4F<br>X50 to 8F<br>90 to AF<br>B0 to CF<br>D0 to EF<br>YF0 to FF<br>X110 to 11F<br>X120 to 12F<br>130 to 14F<br>150 to 16F<br>170 to 18F<br>Y190 to 19F<br>Y1A0 to 1AF<br>Y1B0 to 1BF<br>Empty (100 to 10F)<br>16<br>points<br>16<br>points<br>32<br>points<br>16<br>points<br>64<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>16<br>points|10|11|12|13|14|15|16|17|
|Numb<br>Q65B (5 slots occupied)<br>Q68B (8 slots occupied)<br>CPU<br>0<br>1<br>2<br>3<br>4<br>5<br>6<br>7<br>8<br>9<br>10<br>11<br>12<br>13<br>14<br>15<br>16<br>17<br>Slot nu<br>I/O num<br>Assignment order<br>Number of slot points<br>Assignment<br>order<br>Number of slot points<br>I/O nu<br>X00 to 0F<br>X10 to 1F<br>X20 to 3F<br>X40 to 4F<br>X50 to 8F<br>90 to AF<br>B0 to CF<br>D0 to EF<br>YF0 to FF<br>X110 to 11F<br>X120 to 12F<br>130 to 14F<br>150 to 16F<br>170 to 18F<br>Y190 to 19F<br>Y1A0 to 1AF<br>Y1B0 to 1BF<br>Empty (100 to 10F)<br>16<br>points<br>16<br>points<br>32<br>points<br>16<br>points<br>64<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>16<br>points|X110 to 11F|X120 to 12F|130 to 14F|150 to 16F|170 to 18F|Y190 to 19F|Y1A0 to 1AF|Y1B0 to 1BF|
|Numb<br>Q65B (5 slots occupied)<br>Q68B (8 slots occupied)<br>CPU<br>0<br>1<br>2<br>3<br>4<br>5<br>6<br>7<br>8<br>9<br>10<br>11<br>12<br>13<br>14<br>15<br>16<br>17<br>Slot nu<br>I/O num<br>Assignment order<br>Number of slot points<br>Assignment<br>order<br>Number of slot points<br>I/O nu<br>X00 to 0F<br>X10 to 1F<br>X20 to 3F<br>X40 to 4F<br>X50 to 8F<br>90 to AF<br>B0 to CF<br>D0 to EF<br>YF0 to FF<br>X110 to 11F<br>X120 to 12F<br>130 to 14F<br>150 to 16F<br>170 to 18F<br>Y190 to 19F<br>Y1A0 to 1AF<br>Y1B0 to 1BF<br>Empty (100 to 10F)<br>16<br>points<br>16<br>points<br>32<br>points<br>16<br>points<br>64<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>16<br>points|||||||||

Assignment order
Number of slot points

16
points

16
points

32
points

32
points

32
points

16
points

16
points

16
points

X 0 to F: Input module
Y 0 to F: Output module

0 to F: Intelligent function module

**Figure 4.5 I/O number assignment example**

**(a)** **Assignment order**

For the main base unit, the I/O numbers are assigned to the modules from left to right in a sequential order,

starting from 0H assigned to the module on the right of the CPU module.

For extension base units, the I/O numbers are continued from the last number of the I/O number of the main

base unit.

**(b)** **I/O number of each slot**

Each slot on the base unit occupies I/O numbers by the number of I/O points of the mounted modules.

#### 4 - 5

<!-- page: 120 -->
**(2)** **I/O assignment on a remote I/O stations** Note4.1 **Note3**

CPU module device input (X) and output (Y) can be assigned to I/O modules and intelligent function modules,

which allows to control the modules in the remote I/O system such as MELSECNET/H remote I/O network and

CC-Link.

Also, inputs (X) and outputs (Y) can be used for the refresh target (devices on the CPU module side) of the

MELSECNET/H module link I/O (LX and LY).

**Figure 4.6 I/O number assignment on the remote station**

**(a)** **I/O numbers available on remote I/O stations**

When the input (X) and output (Y) of the CPU module are used for the I/O numbers in the remote station,

assign the I/O numbers later than those used for the I/O modules and intelligent function modules on the CPU

module side.

Example

When X/Y0 to X/Y3FF (1024 points) are used for the I/O modules and intelligent function modules

Note3

Note4.1

#### 4 - 6

on the CPU module side, X/Y400 and later can be used in the remote stations.

**Basic** **performanceHigh**

The basic model QCPU does not support the MELSECNET/H remote I/O network.

When using the MELSECNET/H remote I/O network for the High Performance model QCPU, check the versions of the

<!-- page: 121 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

**(b)** **Precautions for using remote station I/O numbers**

**1)** **Setting for future extension**

When the input (X) and output (Y) of the CPU module are used for the I/O numbers on the remote station,

consider future extension of I/O modules and/or intelligent function modules on the CPU module side.

Input/output (X/Y)

X/Y0

to

X/Y3FF

X/Y400

to

X/Y4FF

X/Y500

#### **4**

I/O numbers used by I/O modules/intelligent function
modules

For future expansion

I/O numbers that can be used by remote stations

to

X/Y1FFF

When X/Y0 to 3FF (1024 points) are used by I/O modules and/or intelligent function
modules and X/Y400 to 4FF (256 points) are secured for future extension

**Figure 4.7 Remote station I/O number assignment**

**2)** **When MELSECNET/H and CC-Link are used**

I/O numbers to the refresh target (CPU module side device) of MELSECNET/H and to the CC-Link remote I/

O system must be unique.

 - When network parameter setting has not been made in the CC-Link system, X/Y 1000 to 17FF (2048 points) are
assigned to the CC-Link system master/local modules of lower numbers.

 - There are no restrictions on the I/O number assignment order for the MELSECNET/H remote I/O networks, CC-Link, or
other networks.

 - Space can be provided between the I/O area for MELSECNET/H remote I/O station and the I/O area for CC-Link
remote station.

#### 4 - 7

<!-- page: 122 -->
##### 4.2.2 Setting I/O numbers

Set the I/O number on the I/O assignment tab.

**(1)** **Purpose of I/O number assignment**

**(a)** **Reserving points for future module changes**

The number of points can be flexibly set so that the I/O number modification can be avoided when changing the

current module to another in the future.

For example, 32 points can be assigned for future use to the slot where an input module with 16 points is

currently mounted.

**(b)** **Preventing I/O numbers from changing**

The change in the I/O numbers can be prevented when an I/O module or intelligent function module, whose

occupied I/O points are other than 16, is removed due to failure.

**(c)** **Changing the I/O numbers to those used in the program**

When the I/O numbers used in the actual system differ from those in the designed program, the I/O numbers of

each module on the base unit can be changed to the ones in the designed program.

    - If any of the I/O modules whose number of I/O points are other than 16 fails without I/O assignment setting, the I/O
numbers assigned following to the failed module may change, leading to a malfunction. For this reason, making the I/O
assignment setting is recommended.

    - I/O assignment setting allows the following settings as well.

The I/O assignment is required for the input response time and switch settings.

#### 4 - 8

<!-- page: 123 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

**(2)** **I/O assignment**

The I/O assignment is set on the I/O assignment tab of the PLC parameter dialog box.

On the I/O assignment tab, the following items can be set for each slot on the base unit.

     - "Type" (module type)

     - "Points" (I/O points)

     - "Start XY" (start I/O number)

For example, to change the I/O number of the specified slot, setting is allowed only to the number of points.

For other items that are not set, settings are completed based on the installation status of the base unit.

(a) (b) (c) (d) (e)

**Figure 4.8 I/O assignment**

**(a)** **Slot**

The slot number and location of the slot are displayed.

When the base unit is set in Auto mode, the base unit number is indicated in "*", and the slot number is counted

from slot 0 of the main base unit.

#### 4 - 9

#### **4**

<!-- page: 124 -->
**(b)** **Type**

Select the type of the mounted module from the following:

     - Empty (empty slot)

     - Input (input module)

     - Hi input (high-speed input module)

     - Output (output module)

     - I/O Mix (I/O combined module)

     - Intelli. (intelligent function module)

     - Interrupt (interrupt module)

If the type is not specified, the type of the actually mounted module is used.

**(c)** **Type**

Enter the model names of mounted modules within 16 characters.

CPU modules do not use entered model names. (Use the entered model names for user reference.)

**(d)** **Points**

When changing the number of I/O points for each slot, the selections are as follows.

0 points, 16 points, 32 points, 48 points, 64 points, 128 points, 256 points, 512 points, 1024 points

If the number of points is not selected, the points of the actually mounted module is used.

For empty slots, the points that are set on the PLC system tab of the PLC parameter dialog box is assigned.

(Default: 16 points)

**(e)** **Start XY**

When changing the I/O number for each slot, enter a new start I/O number.

If start XY is not specified for a slot, the I/O number continuing from the last number of the current setting is

assigned.

#### 4 - 10

<!-- page: 125 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

**(3)** **Precautions**

**(a)** **Type setting**

The type set to the I/O assignment tab must be the same as that of the mounted module.

Setting a different type may cause incorrect operation.

For the intelligent function module, the I/O points must also be the same in addition to the I/O assignment

setting.

Table4.1 shows the operations when the mounted module type differs from the one in the I/O assignment tab.

**Table4.1 Incorrect operation when the module type differs**

#### **4**

|Mounted module|I/O assignment setting|Result|
|---|---|---|
|Input module, output module,<br>I/O combined module|• Intelli.<br>• Interrupt|Error (SP.UNIT.LAY.ERR.)|
|Intelligent function module|• Input<br>• Hi. input<br>• Output<br>• I/O combined|Error (SP.UNIT.LAY.ERR.)|
|Empty slot|• Input<br>• Hi. input<br>• Output<br>• I/O combined<br>• Intelli.<br>• Interrupt|Empty slot|
|All modules|• Empty|Empty slot|
|Other combinations|–|No error but the system will not operate normally.|

**(b)** **I/O points of slots**

The number of I/O points for each slot selected in the I/O assignment tab is set in priority to those of mounted

modules.

**1)** **When the preset number of I/O points is less than those of mounted I/O modules**

The available points for the mounted I/O module will be decreased.

For example, when the number of I/O points is set to 16 points in the I/O assignment setting of PLC

parameter to the slot where a 32-point input module is mounted, the second half 16 points of the 32-point

input module becomes unavailable.

**2)** **When the preset number of I/O points exceeds those of mounted I/O modules**

The exceeded number of points will not be used in I/O modules.

**3)** **Last I/O number**

Set the last I/O number within the I/O point range.

Failure to do so causes an error ("SP. UNIT LAY ERR."). ("***" is displayed as an I/O address on the System

monitor screen of GX Developer.)

**4)** **When setting 0 points in empty slots**

Setting "Empty" and "0" to type and points respectively even occupies one slot.

To set any slots unoccupied after the specific slot number, set the number of slots in detail mode.

#### 4 - 11

<!-- page: 126 -->
**(c)** **Start XY setting**

When the start XY has not been entered, the CPU module automatically assigns it. The CPU module

automatically assigns the start XY if it is not set. For this reason, the start XY setting of each slot may be

duplicated with the one assigned by the CPU module in the case of 1) or 2) below.

1) Start XY values are not in the correct order.

2) Slots with and without the start XY setting (automatically assigned slot) are mixed

An example of start XY duplication is given in Figure 4.9 below.

**Figure 4.9 assignment setting with start XY duplication**

|Automatically assigned slot||||
|---|---|---|---|
|32 points 32 points 32 points<br>0<br>1<br>2<br>Number of I/O points<br>Slot number<br>Input module<br>Input module<br>Additional module||||
|32 points 32 points 32 points<br>0<br>1<br>2<br>Number of I/O points<br>Slot number<br>Input module<br>Input module<br>Additional module|0|1|2|
||32 points<br>Input module||32 points<br>Additional module|

X40 X20 X40

to to to I/O number

X5F X3F X5F

Start XYs are overlapped

**Figure 4.10 Start XY set by above (Figure 4.9) I/O assignment**

Do not set duplicated start XY for each slot.

Specify start XY in the additional module to prevent the duplication of start XY.

(Example: Input "0060" to "start XY" in slot2.)

In the High Performance model QCPU and Process CPU, mounting the slot for duplication of start XY to

modules will result in "SP. UNIT LAY ERR."

In the Basic model QCPU and Redundant CPU, duplication of start XY will result in "SP. UNIT LAY ERR." (An

error occurs even the module is not mounted.)

#### 4 - 12

<!-- page: 127 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

**(d)** **When using extension base units compatible with the AnS/A series** Note4.2 **Note4**

Take the following precautions when using the AnS/A series-compatible extension base units (QA1S5 B,

QA1S6 B, and QA6 B):

      - They should be connected in the order of Q5 B/Q6 B→QA1S5 B/QA1S6 B→QA6 B where the

Q5 B/Q6 B is the first extension base unit connected to the main base unit.

      - The QA1S51B does not have an extension cable connector (OUT) and therefore cannot be used in

combination with the QA6 B.

      - The I/O numbers of modules mounted on the base unit should be assigned by separating them into the

Q and A series.

Failure to follow this precaution will result in "SP.UNITLAY ERR."

When the QA6ADP+A1S5 B/A1S6 B is used, refer to the following:

QA6ADP QA Conversion Adapter Module User's Manual

When the QA1S6ADP+A1S5 B/A1S6 B is used, refer to the following:

QA1S6ADP Q-AnS Base Unit Conversion Adapter User's Manual

QA1S6ADP-S1 Q-AnS Base Unit Conversion Adapter User's Manual

#### **4**

Note4

Note4.2

**Basic** **Process** **Redundant**

The Basic model QCPU, Process CPU, and Redundant CPU do not support the AnS/A series extension base units.

#### 4 - 13

<!-- page: 128 -->
##### 4.2.3 I/O number setting example

I/O number setting examples are provided as follows.

**(1)** **Changing the number of points of an empty slot from 16 to 32**

Reserve 32 points for the currently empty slot (Slot 3) so that the I/O numbers of Slot No. 4 and later do not

change when a 32-point input module is mounted there in the future.

**(a)** **System configuration and I/O number assignment before I/O assignment using**

**GX Developer**

Q38B

Slot number

Number of I/O points

|0 1 2 3 4 5 6 7<br>module module module Empty module module module module<br>Input Input Input Output Output Output Output<br>32 points32 points 32 points 16 points 32 points 32 points 32 points 32 points<br>X00 X20 X40 60 Y70 Y90 YB0 YD0<br>to to to to to to to to<br>X1F X3F X5F 6F Y8F YAF YCF YEF<br>Q68B<br>8 9 10 11 12 13 14 15<br>function module function module function module function module Empty module module module<br>Intelligent Intelligent Intelligent Intelligent Output Output Output<br>32 points 32 points 32 points 32 points16 points 32 points 32 points 32 points|0|1|2|3|4|5|6|7|
|---|---|---|---|---|---|---|---|---|
|Q68B<br>32 points<br>32 points 32 points 32 points 32 points16 points 32 points 32 points 32 points<br>32 points 32 points 16 points 32 points 32 points 32 points 32 points<br>0<br>1<br>2<br>4<br>5<br>6<br>7<br>3<br>X00<br>X20<br>X40<br>Y70<br>Y90<br>YB0<br>YD0<br>60<br>X1F<br>X3F<br>X5F<br>Y8F<br>YAF<br>YCF<br>YEF<br>6F<br>8<br>9<br>10<br>12<br>13<br>14<br>15<br>11<br>Input module<br>Input module<br>Input module<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>Empty<br>Output module<br>Empty<br>Output module<br>Output module<br>Output module<br>Output module<br>Output module<br>Output module<br>Intelligent function<br>module<br>Intelligent function<br>module<br>Intelligent function<br>module<br>Intelligent function<br>module|32 points<br>Input module|||16 points<br>Empty|32 points<br>Output module||||
|Q68B<br>32 points<br>32 points 32 points 32 points 32 points16 points 32 points 32 points 32 points<br>32 points 32 points 16 points 32 points 32 points 32 points 32 points<br>0<br>1<br>2<br>4<br>5<br>6<br>7<br>3<br>X00<br>X20<br>X40<br>Y70<br>Y90<br>YB0<br>YD0<br>60<br>X1F<br>X3F<br>X5F<br>Y8F<br>YAF<br>YCF<br>YEF<br>6F<br>8<br>9<br>10<br>12<br>13<br>14<br>15<br>11<br>Input module<br>Input module<br>Input module<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>Empty<br>Output module<br>Empty<br>Output module<br>Output module<br>Output module<br>Output module<br>Output module<br>Output module<br>Intelligent function<br>module<br>Intelligent function<br>module<br>Intelligent function<br>module<br>Intelligent function<br>module|||||||||
|Q68B<br>32 points<br>32 points 32 points 32 points 32 points16 points 32 points 32 points 32 points<br>32 points 32 points 16 points 32 points 32 points 32 points 32 points<br>0<br>1<br>2<br>4<br>5<br>6<br>7<br>3<br>X00<br>X20<br>X40<br>Y70<br>Y90<br>YB0<br>YD0<br>60<br>X1F<br>X3F<br>X5F<br>Y8F<br>YAF<br>YCF<br>YEF<br>6F<br>8<br>9<br>10<br>12<br>13<br>14<br>15<br>11<br>Input module<br>Input module<br>Input module<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>Empty<br>Output module<br>Empty<br>Output module<br>Output module<br>Output module<br>Output module<br>Output module<br>Output module<br>Intelligent function<br>module<br>Intelligent function<br>module<br>Intelligent function<br>module<br>Intelligent function<br>module|||||||||
|Q68B<br>32 points<br>32 points 32 points 32 points 32 points16 points 32 points 32 points 32 points<br>32 points 32 points 16 points 32 points 32 points 32 points 32 points<br>0<br>1<br>2<br>4<br>5<br>6<br>7<br>3<br>X00<br>X20<br>X40<br>Y70<br>Y90<br>YB0<br>YD0<br>60<br>X1F<br>X3F<br>X5F<br>Y8F<br>YAF<br>YCF<br>YEF<br>6F<br>8<br>9<br>10<br>12<br>13<br>14<br>15<br>11<br>Input module<br>Input module<br>Input module<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>Empty<br>Output module<br>Empty<br>Output module<br>Output module<br>Output module<br>Output module<br>Output module<br>Output module<br>Intelligent function<br>module<br>Intelligent function<br>module<br>Intelligent function<br>module<br>Intelligent function<br>module|||||||||

|8|9|10|11|12|13|14|15|
|---|---|---|---|---|---|---|---|
|32 points<br>Intelligent function<br>module||||16 points<br>Empty|32 points<br>Output module|||

F0 110 130 150 170 Y18 Y1A Y1C

to to to to to to to to

10F 12F 14F 16F 17F Y19 Y1B Y1D

**Figure 4.11 I/O number assignment (Before changing points of the empty slot)**

#### 4 - 14

<!-- page: 129 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

**(b)** **I/O assignment**

Select "32 points" for the number of I/O points of Slot 3 in the I/O assignment setting of PLC parameter in GX

Developer.

Select 32 points. (When
the type is not selected,
the type of the mounted
module will be set.)

**Figure 4.12 I/O assignment setting (When changing points of Slot 3)**

**(c)** **I/O number assignment after the I/O assignment using GX Developer**

Q38B

#### **4**

changed from 16 points to
32 points.

|Input module|Empty<br>32<br>points|Output module<br>32<br>points|
|---|---|---|
|32<br>points|||

Q68B

X00 X20 X40 60 Y80 YA0 YC0 YE0

to to to to to to to to

X1F X3F X5F 7F Y9F YBF YDF YFF

|8|9|10|11|12|13|14|15|
|---|---|---|---|---|---|---|---|
|32<br>points<br>Intelligent<br>function module||||32<br>points<br>Empty|32<br>points<br>Output module|||

100 120 140 160 180 Y190 Y1B0 Y1D0
to to to to to to to to

11F 13F 15F 17F 18F Y1AF Y1CF Y1EF

**Figure 4.13 I/O numbers after I/O assignment (After changing points of the empty slot)**

Slot number

Number of I/O
points

I/O number

#### 4 - 15

<!-- page: 130 -->
**(2)** **Changing the I/O number of an empty slot**

Change the I/O number of the currently empty slot (Slot 3) to X200 through 21F so that the I/O numbers of Slot 4

and later do not change when a 32-point input module is mounted there in the future.

**(a)** **System configuration and I/O number assignment before the I/O assignment using**

**GX Developer**

Q38B

Slot number

Number of I/O
points

|0 1 2 3 4 5 6 7<br>module module module Empty module module module module<br>Input Input Input Output Output Output Output<br>32 32 32 16 32 32 32 32<br>points points points points points points points points<br>X00 X20 X40 60 Y70 Y90 YB0 YD0<br>to to to to to to to to<br>X1F X3F X5F 6F Y8F YAF YCF YEF<br>Q68B<br>8 9 10 11 12 13 14 15<br>Intelligent module Intelligent module Intelligent module Intelligent module Empty module module module<br>function function function function Output Output Output<br>32 32 32 32 16 32 32 32<br>pointspoints points points points points points points|0|1|2|3|4|5|6|7|
|---|---|---|---|---|---|---|---|---|
|Q68B<br>Input module<br>Input module<br>Input module<br>Empty<br>Output module<br>Output module<br>Output module<br>Output module<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>0<br>1<br>2<br>4<br>5<br>6<br>7<br>3<br>X00<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>X20<br>X40<br>Y70<br>Y90<br>YB0<br>YD0<br>60<br>X1F<br>X3F<br>X5F<br>Y8F<br>YAF<br>YCF<br>YEF<br>6F<br>Empty<br>Output module<br>Output module<br>Output module<br>8<br>9<br>10<br>12<br>13<br>14<br>15<br>11<br>Intelligent<br>function module<br>Intelligent<br>function module<br>Intelligent<br>function module<br>Intelligent<br>function module|Input module<br>32<br>points|||Empty<br>16<br>points|Output module<br>32<br>points||||
|Q68B<br>Input module<br>Input module<br>Input module<br>Empty<br>Output module<br>Output module<br>Output module<br>Output module<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>0<br>1<br>2<br>4<br>5<br>6<br>7<br>3<br>X00<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>X20<br>X40<br>Y70<br>Y90<br>YB0<br>YD0<br>60<br>X1F<br>X3F<br>X5F<br>Y8F<br>YAF<br>YCF<br>YEF<br>6F<br>Empty<br>Output module<br>Output module<br>Output module<br>8<br>9<br>10<br>12<br>13<br>14<br>15<br>11<br>Intelligent<br>function module<br>Intelligent<br>function module<br>Intelligent<br>function module<br>Intelligent<br>function module|||||||||
|Q68B<br>Input module<br>Input module<br>Input module<br>Empty<br>Output module<br>Output module<br>Output module<br>Output module<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>0<br>1<br>2<br>4<br>5<br>6<br>7<br>3<br>X00<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>X20<br>X40<br>Y70<br>Y90<br>YB0<br>YD0<br>60<br>X1F<br>X3F<br>X5F<br>Y8F<br>YAF<br>YCF<br>YEF<br>6F<br>Empty<br>Output module<br>Output module<br>Output module<br>8<br>9<br>10<br>12<br>13<br>14<br>15<br>11<br>Intelligent<br>function module<br>Intelligent<br>function module<br>Intelligent<br>function module<br>Intelligent<br>function module|||||||||
|Q68B<br>Input module<br>Input module<br>Input module<br>Empty<br>Output module<br>Output module<br>Output module<br>Output module<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>32<br>points<br>16<br>points<br>0<br>1<br>2<br>4<br>5<br>6<br>7<br>3<br>X00<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>to<br>X20<br>X40<br>Y70<br>Y90<br>YB0<br>YD0<br>60<br>X1F<br>X3F<br>X5F<br>Y8F<br>YAF<br>YCF<br>YEF<br>6F<br>Empty<br>Output module<br>Output module<br>Output module<br>8<br>9<br>10<br>12<br>13<br>14<br>15<br>11<br>Intelligent<br>function module<br>Intelligent<br>function module<br>Intelligent<br>function module<br>Intelligent<br>function module|||||||||

|8|9|10|11|12|13|14|15|
|---|---|---|---|---|---|---|---|
|32<br>points<br>Intelligent<br>function module||||16<br>points<br>Empty|32<br>points<br>Output module|||

F0 110 130 150 170 Y180 Y1A0 Y1C0

to to to to to to to to

10F 12F 14F 16F 17F Y19F Y1BF Y1DF

**Figure 4.14 I/O number assignment (Before changing slot I/O numbers)**

**(b)** **I/O assignment**

Set "200" for the start XY of Slot 3 and "70" to Slot 4 in the I/O assignment setting of PLC parameter in GX

Developer.

Set "200" to start XY.

Set "70" to start XY.
(If not set, the I/O
number following the
slot 3 will be set.)

**Figure 4.15 I/O assignment setting (When changing I/O numbers of Slot 3)**

#### 4 - 16

<!-- page: 131 -->
CHAPTER4 ASSIGNMENT OF BASE UNIT AND I/O NUMBER

**(c)** **I/O number assignment after the I/O assignment using GX Developer**

Q38B

Slot number

|0|1|2|3|4|5|6|7|
|---|---|---|---|---|---|---|---|
|32 points<br>Input module||||32 points<br>Output module||||

#### **4**

X00 X20 X40 X200 Y70 Y90 YB0 YD0

to to to to to to to to

X1F X3F X5F X21F Y8F YAF YCF YEF

I/O number

The I/O number is
not changed.

|8|9|10|11|12|13|14|15|
|---|---|---|---|---|---|---|---|
|32 points<br>Intelligent function<br>module||||16 points<br>Empty|32 points<br>Output module|||

F0 110 130 150 170 Y180 Y1A0 Y1C0

to to to to to to to to

10F 12F 14F 16F 17F Y19F Y1BF Y1DF

**Figure 4.16 I/O number assignment (After changing slot I/O numbers)**

##### 4.2.4 Checking I/O numbers

Information of mounted modules and their I/O numbers can be checked on the System monitor screen of GX

#### 4 - 17

<!-- page: 132 -->
### CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

#### 5.1 Memories Used for Basic Model QCPU

##### 5.1.1 Memory composition and storable data

This section describes the memories used for the Basic model QCPU and data that can be stored in the memories.

**(1)** **Memory composition**

**Figure 5.1 Memory composition of the Basic model QCPU**

*1: The Q00JCPU does not have the standard RAM.

This memory is for storing programs and parameters for CPU module operation.

This memory is for storing data such as programs and parameters.

Programs and parameters can be stored without battery backup.

This memory is for using file registers without a memory card.

#### 5 - 1

<!-- page: 133 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(2)** **Data that can be stored in each memory**

Table5.1 provides the data that can be stored in each memory.

**Table5.1 Data that can be stored in each memory**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|CPU module built-in memory|||File name and<br>extension|
|---|---|---|---|---|
|**Item**|**Program memory**|**Standard RAM**|**Standard ROM**||
|**Item**|**Drive 0**<br>***1**|**Drive 3**<br>***1**|**Drive 4**<br>***1**||
|Parameter||||PARAM.QPA|
|Intelligent function module parameter*2||||IPARAM.QPA|
|Program|*2||*3|MAIN.QPG|
|SFC Program|*2||*3|MAIN-SFC.QPG|
|File register||*4||MAIN.QDR|
|Device comment|*5||*5|MAIN.QCD|
|Initial device value||||MAIN.QDI|
|Label program*11||||PROJINFO.CAB|
|User setting system area *6||||-|

: Required, : Storable, : Not storable

*1: A drive number is used to specify a memory to be written/read by the external device using a sequence program or MC protocol.
Since the memory name is used to specify the target memory by GX Developer, the drive number needs not to be considered.
*2: Any of sequence program, ST program and SFC program data is necessary.
*3: To execute a program stored in the standard ROM, make the setting in the Boot file tab of the PLC parameter dialog box.

*5: The device comments cannot be read by instructions in a sequence program.

*7: Data that stores the label program configuration.
For the label program, refer to the following.

GX Developer Version8 Operating Manual

**(3)** **Memory capacities and necessity of formatting**

Table5.2 provides the memory capacities and necessity of formatting of each memory.

Format a memory requiring formatting by GX Developer beforehand.

**Table5.2 Memory capacities and necessity of formatting**

||Q00JCPU|Q00CPU|Q01CPU|Formatting|
|---|---|---|---|---|
|Program memory|58kbytes|94kbytes||Necessary|
|Standard ROM|58kbytes|94kbytes||Unnecessary|
|Standard RAM|Unavailable|128kbytes*1||Necessary*2|

*2: Formatting is unnecessary for the CPU module of function version B or later.
(Formatting the standard RAM from GX Developer to the CPU module of function version B or later displays the error code:
4150H on the GX Developer screen.)

When data are written to each memory, the unit of stored file size depends on the target CPU module and memory area.

#### 5 - 2

<!-- page: 134 -->
##### 5.1.2 Program memory

**(1)** **Definition**

This memory is for storing programs and parameters for CPU module operation.

If the total size of data to be stored exceeds the program memory capacity:

                  - reduce the user setting system area, or
                  - transfer data other than programs to the standard ROM.

**(2)** **Before using the program memory**

Format the program memory by GX Developer.

**(a)** **Formatting**

Select [Online] [Format PLC memory] in GX Developer.

Select "Program memory/Device memory" in "Target memory"

**Figure 5.2 Formatting the program memory**

#### 5 - 3

<!-- page: 135 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(b)** **Creating a user setting system area**

When formatting a program memory, set the capacity of user setting system area.

**1)** **Do not create a user setting system area (the necessary system area only)**

The user setting system area is not created during formatting.

**2)** **Create a user setting system area**

The user setting system area is created during formatting.

Table5.3 provides the type of user setting system area.

**Table5.3 Type of user setting system area**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|System area|Description|
|---|---|
|High speed monitor area from other station.|Setting this area increases the monitoring speed in the GX Developer connected to such<br>as a serial communication module.<br>When using RS-232 and USB together with GX Developer, this area is used to register<br>monitor data from GX Developer connected to such as a serial communication module.|
|Online change area of multiple blocks (Online<br>change area of FB definition/ST.)|Setting this area allows writing of multiple blocks to the CPU module in the RUN status.<br>For the number of blocks that can be written to the CPU module in the RUN status, refer<br>to the following.<br> GX Developer Version 8 Operating Manual|

When a user setting system area is created, the available area reduces by the number of steps created in the area.

**(c)** **Checking the memory capacity after formatting**

Select [Online] [Read from PLC] in GX Developer.

1) Select "Program memory/Device memory" in "Target memory" on the Read from PLC screen.

2) Click the Free space volume button.

3) The memory capacity appears in "Total free space volume".

Free space volume button.

value is shown.

**Figure 5.3 Procedure for checking the memory capacity**

#### 5 - 4

<!-- page: 136 -->
**(3)** **Writing to the program memory**

Select [Online] [Write to PLC] in GX Developer.

Select "Program memory/Device memory" in "Target memory" on the Write to PLC screen.

**Figure 5.4 Write to PLC screen**

The occupied memory capacity may be greater than the actual file size.
Note that as the number of files increases, the difference between the occupied memory capacity and the actual file size
increases.

#### 5 - 5

<!-- page: 137 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

##### 5.1.3 Standard ROM

**(1)** **Definition**

This memory is for storing data such as parameters and programs.

Programs and parameters can be stored without battery backup.

**(2)** **Checking the memory capacity**

Select [Online] [Read from PLC] in GX Developer.

1) Select "Standard ROM" in "Target memory" on the Read from PLC screen.

2) Click the Free space volume button.

3) The memory capacity appears in "Total free space volume".

#### **1** **2** **3** **4** **5** **6** **7** **8**

Free space volume button.

value is shown.

**Figure 5.5 Procedure for checking the memory capacity**

**(3)** **Writing to the standard ROM**

To write data, select [Online] [Write to PLC (Flash ROM)] [Write the program memory to ROM] in

The occupied memory capacity may be greater than the actual file size.
Note that as the number of files increases, the difference between the occupied memory capacity and the actual file size
increases.

#### 5 - 6

<!-- page: 138 -->
##### 5.1.4 Standard RAM

**(1)** **DefinitionNote1**

Note5.1

This memory is for file registers.

**(2)** **Before using the standard RAM**

Format the standard RAM by GX Developer for the Basic model QCPU of function version A.

For the Basic model QCPU of function version B or later, formatting the standard RAM is not required but clearing

standard RAM data is required. For how to clear the data (file register), refer to Section 9.7(3).

**(a)** **Formatting**

Select [Online] [Format PLC memory] in GX Developer.

Select "Standard RAM" in "Target memory".

**Figure 5.6 Formatting the standard RAM**

Note1

Note5.1

#### 5 - 7

**Basic**

The Q00JCPU does not have the standard RAM.

<!-- page: 139 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(b)** **Checking the memory capacity after formatting**

Select [Online] [Read from PLC] in GX Developer.

1) Select "Standard RAM" in "Target memory" on the Read from PLC screen.

2) Click the Free space volume button.

3) The memory capacity appears in "Total free space volume".

#### **1** **2** **3** **4** **5** **6** **7** **8**

Free space volume button.

value is shown.

**Figure 5.7 Procedure for checking the memory capacity**

**(3)** **Writing to the standard RAM**

Select [Online] [Write to PLC] in GX Developer.

Select "Standard RAM" in "Target memory" on the Write to PLC screen.

**Figure 5.8 Write to PLC screen**

The occupied memory capacity may be greater than the actual file size.
Note that as the number of files increases, the difference between the occupied memory capacity and the actual file size
increases.

#### 5 - 8

<!-- page: 140 -->
##### 5.1.5 Operating and writing programs in the standard ROM (boot operation)

Since a program stored in the standard ROM cannot be operated, boot the program to the program memory.

**Figure 5.9 Boot operation**

**(1)** **Program execution (boot operation)**

Boot a program by the following procedure.

**(a)** **Creating a program by GX Developer**

Create a program to be booted.

**(b)** **Setting for boot operation**

Select "Do boot from Standard ROM." in the Boot file tab of the PLC parameter dialog box.

**Figure 5.10 Boot file tab**

#### 5 - 9

<!-- page: 141 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(c)** **Writing to the standard ROM**

The following describes the operations before writing and the methods for writing.

**1)** **Before writing**

Writing a file to the standard ROM automatically deletes all files stored in the standard ROM.

Therefore, store the stored files again by “Read from PLC” before the writing.

**2)** **Writing procedure**

To write a file to the program memory, select [Online] [Write to PLC] in GX Developer.

To write the file written to the program memory to the standard ROM, select [Online] [Write to PLC (Flash

ROM)] [Write the program memory to ROM].

**Figure 5.11 Copy program memory data into ROM screen**

**(d)** **Program execution**

Resetting the CPU module starts boot operation from the standard ROM.

Whether the boot operation is normally completed or not can be checked by the special relay (SM660).

For details of the special relay (SM660), refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

**(2)** **Adding or changing a file in the standard ROM**

Add or change the file by the following method (stored files cannot be added or changed directly).

1) To read all files in the standard ROM, select [Online] [Read from PLC].

2) Add or change the read files.

3) Write the added or changed files to the program memory.

4) Select [Online] [Write to PLC (Flash ROM)] [Write the program memory to ROM] and write the files to

the standard ROM.

#### 5 - 10

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 142 -->
**(3)** **Operation for stopping boot operation**

To stop boot operation and operate parameters and programs written to the program memory, perform the

following operations.

1) Format the program memory.

2) Select [Online] [Write to PLC (Flash ROM)] [Write the program memory to ROM] in GX Developer

(programs and parameters in the standard ROM are deleted).

3) Write programs and parameters to the program memory.

**(4)** **Precautions**

**(a)** **Files stored to the standard ROM**

Before boot operation, store the following files to the standard ROM.

            - Parameter

            - Intelligent function module parameter

            - Program [*1]

            - Device comment

            - Initial device value

*1: Any of the sequence program, ST program, and SFC program is required.

**(b)** **Online change in boot operation**

When a program in the program memory is written in the RUN status during boot operation from the standard

ROM, the change cannot be updated to the program in the boot source standard ROM.

Set the CPU module to STOP and then write the program to the standard ROM.

**(c)** **When data in the program memory are changed after the CPU module is powered off**

**and then on or is reset**

If the program memory data are changed after the sequence program is written to the program memory and the

CPU module is powered off and then on or is reset, a boot operation may be active. Refer to (3) in this section

and stop the boot operation.

**(d)** **Setting the communication time check period in GX Developer**

If less than 180 seconds is set to "Check at communication time" in the Host station Detailed setting screen

when a file is written to the standard ROM, set it to 180 seconds.

If an error occurs, extend the communication time check period by the setting in the Transfer Setup screen.

#### 5 - 11

<!-- page: 143 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(e)** **Writing a file from GX Developer in another station via CC-Link**

Since writing a file to the standard ROM takes time, make the CPU monitoring time setting (SW0A) of CC-Link

to 180 seconds or longer.

CPU module that writes
files to the standard ROM

GX Developer in another station

**Figure 5.12 Writing a file from GX Developer in another station (via CC-Link)**

#### **1** **2** **3** **4** **5** **6** **7** **8**

For settings of the communication time check period and CPU monitoring time, refer to the following.

GX Developer Version8 Operating Manual

#### 5 - 12

<!-- page: 144 -->
#### 5.2 Memories Used for High Performance model QCPU, Process CPU, and Redundant CPU

##### 5.2.1 Memory composition and storable data

This section describes the memories used for the High Performance model QCPU, Process CPU, and Redundant

CPU and data that can be stored in the memories.

**(1)** **Memory composition**

**Figure 5.13 Memory composition of the High Performance model QCPU, Process CPU, and Redundant CPU**

This memory is for storing programs and parameters for CPU module operation.

This memory is for storing data such as parameters and programs.

Programs and parameters can be stored without battery backup.

This memory is for using file registers, local devices, and sampling trace files without a memory card.

This memory is for expansion of built-in memory in the CPU module.

Three types of memory cards are available: SRAM card, Flash card, and ATA card.

#### 5 - 13

<!-- page: 145 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(2)** **Data that can be stored in each memory**

Table5.4 provides the data that can be stored in each memory.

**Table5.4 Data that can be stored in each memory**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|CPU module built-in memory|||Memory<br>card (RAM)|Memory card (ROM)||File name and<br>extension|Remarks|
|---|---|---|---|---|---|---|---|---|
|**Item**|**Program**<br>**memory**|**Standard**<br>**RAM**|**Standard**<br>**ROM**|**SRAM card**|**Flash card**|**ATA**<br>**card**|||
|**Item**|**Drive 0**<br>***1**|**Drive 3**<br>***1**|**Drive 4**<br>***1**|**Drive 1**<br>***1**|**Drive 2**<br>***1**||||
|Parameter|||||||PARAM.QPA|1 data/drive|
|Intelligent function module<br>parameter*2|||||||IPARAM.QPA|1 data/drive|
|Program|||*3||||***.QPG|-|
|Device comment|*4||*5||||***.QCD|-|
|Initial device value|||||||***.QDI|-|
|Device data|||||||***.QST|-|
|File register||*6*7|||*8||***.QDR|-|
|Local device||*6|||||***.QDL|1 data/CPU<br>module|
|Sampling trace file||*6|||||***.QTD|-|
|Boot setting file|||||||AUTOEXEC.QBT|-|
|Remote password|||||||00000000.QTM|-|
|Error history data|||||||***.QFD|-|
|Programmable controller<br>user data||||||*9|***.CSV/BIN|-|
|Label program*11|||||||PROJINFO.CAB|-|
|User setting system area<br>*10|||||||-||

: Required, : Storable, : Not storable

*1: A drive number is used to specify a memory to be written/read by the external device using a sequence program or MC protocol.
Since the memory name is used to specify the target memory by GX Developer, the drive number needs not to be considered.
*2: Store the intelligent function module parameters in the same drive with the parameters.
When they are stored in different drives, the intelligent function module parameters do not become valid.
*3: A program stored in the standard ROM cannot be executed.
Store the program to the program memory before execution.
*4: The device comments cannot be read by instructions in a sequence program.
*5: Reading from a sequence program requires several scans.
*6: Only each one of file register, one local device, and/or sampling trace file can be stored in the standard RAM.
*7: For the number of storable file register points, refer to Section 9.7.
*8: A sequence program allows reading only. No data can be written from the sequence program.
*9: Data can be written or read with the following instructions.

   - SP.FREAD (batch-reads data from the specified file in the memory card.)

   - SP.FWRITE (batch-writes data to the specified file in the memory card.)

*11: Data that stores the label program configuration.
For the label program, refer to the following.

GX Developer Version8 Operating Manual

#### 5 - 14

<!-- page: 146 -->
**(3)** **Memory capacities and necessity of formatting**

Table5.5 provides the memory capacities and necessity of formatting of each memory.

Format a memory requiring formatting by GX Developer beforehand.

**Table5.5 Memory capacities and necessity of formatting**

|||Q02CPU*2|Q02HCPU*2|Q06HCPU*2|Q12HCPU*2|Q25HCPU*2|Formatting|
|---|---|---|---|---|---|---|---|
|Program memory||112k bytes<br>(28k steps)||240k bytes<br>(60k steps)|496k bytes<br>(124k steps)|1008k bytes<br>(252k steps)|Necessary*1|
|Standard ROM||112k bytes||240k bytes|496k bytes|1008k bytes|Unnecessary|
|Standard RAM||64k bytes|128k bytes||256k bytes||Necessary*1|
|Memory<br>card|SRAM<br>card|Q2MEM-1MBSN, Q2MEM-1MBS: 1M byte<br>Q2MEM-2MBSN, Q2MEM-2MBS: 2M bytes<br>Q3MEM-4MBS: 4M bytes|||||Necessary<br>(Use GX<br>Developer.)|
|Memory<br>card|Flash<br>card|Q2MEM-2MBF: 2M bytes<br>Q2MEM-4MBF: 4M bytes|||||Unnecessary|
|Memory<br>card|ATA<br>card|Q2MEM-8MBA: 8M bytes<br>Q2MEM-16MBA: 16M bytes<br>Q2MEM-32MBA: 32M bytes|||||Necessary<br>(Use GX<br>Developer.)|

|||Q02PHCPU|Q06PHCPU|Q12PHCPU|Q25PHCPU|Q12PRHCPU|Q25PRHCPU|Formatting|
|---|---|---|---|---|---|---|---|---|
|Program memory||112k bytes<br>(28k steps)|240k bytes<br>(60k steps)|496k bytes<br>(124k steps)|1008k bytes<br>(252k steps)|496k bytes<br>(124k steps)|1008k bytes<br>(252k steps)|Necessary*1|
|Standard ROM||112k bytes|240 bytes|496k bytes|1008k bytes|496k bytes|1008k bytes|Unnecessary|
|Standard RAM||128k bytes||256k bytes||||Necessary*1|
|Memory<br>card|SRAM<br>card|Q2MEM-1MBSN, Q2MEM-1MBS: 1M byte<br>Q2MEM-2MBSN, Q2MEM-2MBS: 2M bytes<br>Q3MEM-4MBS: 4M bytes||||||Necessary<br>(Use GX<br>Developer.)|
|Memory<br>card|Flash<br>card|Q2MEM-2MBF: 2M bytes<br>Q2MEM-4MBF: 4M bytes||||||Unnecessary|
|Memory<br>card|ATA<br>card|Q2MEM-8MBA: 8M bytes<br>Q2MEM-16MBA: 16M bytes<br>Q2MEM-32MBA: 32M bytes||||||Necessary<br>(Use GX<br>Developer.)|

*1: When the memory contents become indefinite in initial status or due to the end of battery life, the memory is automatically formatted after
the CPU module is powered off and then on or is reset.

    - When files are written to each memory, the unit of stored file size depends on the target CPU module and memory

    - In memory capacity calculation, 1 step is equal to 4 bytes.

#### 5 - 15

<!-- page: 147 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

##### 5.2.2 Program memory

**(1)** **Definition**

This memory is for storing programs and parameters for CPU module operation.

If the total size of data to be stored exceeds the program memory capacity:

                 - reduce the user setting system area, or
                 - transfer data other than programs to the standard ROM or memory card.

**(2)** **Before using the program memory**

Format the program memory by GX Developer.

**(a)** **Formatting**

Select [Online] [Format PLC memory] in GX Developer.

Select "Program memory/Device memory" in "Target memory".

**Figure 5.14 Formatting the program memory**

#### 5 - 16

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 148 -->
**(b)** **Creating a user setting system area**

When formatting a program memory, set the capacity of user setting system area.

**1)** **Do not create a user setting system area (the necessary system area only)**

The user setting system area is not created during formatting.

**2)** **Create a user setting system area**

The user setting system area is created during formatting.

Table5.6 provides the type of user setting system area.

**Table5.6 Type of user setting system area**

|System area|Description|
|---|---|
|High speed monitor area from other station.|Setting this area increases the monitoring speed in the GX Developer<br>connected to such as a serial communication module.<br>When using RS-232 and USB together with GX Developer, this area is used to register<br>monitor data from GX Developer connected to such as a serial communication module.|
|Online change area of multiple blocks (Online<br>change area of FB definition/ST.)|Setting this area allows writing of multiple blocks to the CPU module in the RUN status.<br>For the number of blocks that can be written to the CPU module in the RUN status, refer<br>to the following.<br> GX Developer Version 8 Operating Manual|

When a user setting system area is created, the available area reduces by the number of steps created in the area.

**(c)** **Checking the memory capacity after formatting**

Select [Online] [Read from PLC] in GX Developer.

1) Select "Program memory/Device memory" in "Target memory" on the Read from PLC screen.

2) Click the Free space volume button.

3) The memory capacity appears in "Total free space volume".

Free space volume button.

value is shown.

**Figure 5.15 Procedure for checking the memory capacity**

#### 5 - 17

<!-- page: 149 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(3)** **Writing to the program memory**

Select [Online] [Write to PLC] in GX Developer.

Select "Program memory/Device memory" in "Target memory" on the Write to PLC screen.

**Figure 5.16 Write to PLC screen**

The occupied memory capacity may be greater than the actual file size.
Note that as the number of files increases, the difference between the occupied memory capacity and the actual file size
increases.

#### 5 - 18

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 150 -->
##### 5.2.3 Standard ROM

**(1)** **Definition**

This memory is for storing data such as parameters and programs.

Programs and parameters can be stored without battery backup.

**(2)** **Checking the memory capacity**

Select [Online] [Read from PLC] in GX Developer.

1) Select "Standard ROM" in "Target memory" on the Read from PLC screen.

2) Click the Free space volume button.

3) The memory capacity appears in "Total free space volume".

Free space volume button.

value is shown.

**Figure 5.17 Procedure for checking the memory capacity**

**(3)** **Writing to the standard ROM**

The following three methods are available.

           - Batch-writing program memory data to the standard ROM by selecting [Online] [Write to PLC (Flash

           - Writing data by selecting [Online] [Write to PLC (Flash ROM)] [Write to PLC (Flash ROM)] in

5.2.7)

The occupied memory capacity may be greater than the actual file size.
Note that as the number of files increases, the difference between the occupied memory capacity and the actual file size
increases.

#### 5 - 19

<!-- page: 151 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

##### 5.2.4 Standard RAM

**(1)** **Definition**

This memory is for using file registers, local devices, and sampling trace files without a memory card.

Storing the file registers in the standard RAM allows fast access as data registers do.

    - If the size of files to be stored exceeds the standard RAM capacity:

                 - store the files in the memory card, or
                 - reduce the number of points of the file register, local device, or sampling trace.

Note when file registers are stored in the memory card, the access speed will be slower than when they are stored in
the standard RAM.

    - Before storing a sampling trace file to the standard RAM, check the versions of the CPU module and GX Developer.

**(2)** **Before using the standard RAM**

Format the standard RAM by GX Developer.

**(a)** **Formatting**

Select [Online] [Format PLC memory] in GX Developer.

Select "Standard RAM" in "Target memory".

**Figure 5.18 Formatting the standard RAM**

#### 5 - 20

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 152 -->
**(b)** **Checking the memory capacity after formatting**

Select [Online] [Read from PLC] in GX Developer.

1) Select "Standard RAM" in "Target memory" on the Read from PLC screen.

2) Click the Free space volume button.

3) The memory capacity appears in "Total free space volume".

Free space volume button.

value is shown.

**Figure 5.19 Procedure for checking the memory capacity**

**(3)** **Writing to the standard RAM**

Select [Online] [Write to PLC] in GX Developer.

Select "Standard RAM" in "Target memory" on the Write to PLC screen.

**Figure 5.20 Write to PLC screen**

The occupied memory capacity may be greater than the actual file size.
Note that as the number of files increases, the difference between the occupied memory capacity and the actual file size
increases.

#### 5 - 21

<!-- page: 153 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

##### 5.2.5 Memory card

**(1)** **Definition**

This memory is for expansion of a memory in the CPU module.

The following three types are available:

          - SRAM card

          - Flash card

          - ATA card

**(a)** **SRAM card**

File registers in the SRAM card can be written or read by the sequence program.

The SRAM card is used when:

            - the number of file register points is greater than the standard RAM capacity,

When storing file registers to the SRAM card, the file registers can be written or read by the sequence program

up to 1018K points.

**(b)** **Flash card**

Write data by GX Developer and read it by the sequence program. (Data can be read only by the sequence

program.)

Use the Flash card when data are not changed.

File registers can be stored up to 1018K points.

**(c)** **ATA card**

This card is used for programmable controller user data (general-purpose data).

With the file access instruction (such as the SP. FWRITE instruction) in the sequence program, access the

programmable controller user data in the ATA card in CSV format/binary format.

#### 5 - 22

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 154 -->
**(2)** **Before using the SRAM card or ATA card**

Format the SRAM card or ATA card by GX Developer.

**(a)** **Formatting**

Select [Online] [Format PLC memory] in GX Developer

       - When formatting the SRAM card, select "Memory card (RAM)" in "Target memory".

       - When formatting the ATA card, select "Memory card (ROM)" in "Target memory".

**Figure 5.21 Formatting the SRAM card or ATA card**

  - Use only GX Developer to format the ATA card.

If formatting the ATA card by such as the formatting function of Microsoft R, Windows R, the card may not be used with
the CPU module.

  - When formatting the SRAM card or ATA card, the memory card information area is automatically secured. Therefore,
the card capacity reduces by the area size.

Formatting is not required for the Flash card.

#### 5 - 23

<!-- page: 155 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(b)** **Checking the memory capacity after formatting**

Select [Online] [Read from PLC] in GX Developer.

1) Select "Memory card (RAM)" or "Memory card (ROM)" in "Target memory" on the Read from PLC screen.

2) Click the Free space volume button.

3) The memory capacity appears in "Total free space volume".

Free space volume button. value is shown.

**Figure 5.22 Procedure for checking the memory capacity**

**(3)** **Writing to the memory card**

The following describes the operations before writing and the methods for writing.

**(a)** **Writing to the SRAM card or the ATA card**

Select [Online] [Write to PLC] in GX Developer

       - When writing data to the SRAM card, select "Memory card (RAM)" in "Target memory" on the Write to PLC

screen.

       - When writing data to the ATA card, select "Memory card (ROM)" in "Target memory" on the Write to PLC

screen.

**Figure 5.23 Write to PLC screen**

#### 5 - 24

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 156 -->
**(b)** **Writing to the Flash card**

The following two methods are available.

The occupied memory capacity may be greater than the actual file size.
Note that as the number of files increases, the difference between the occupied memory capacity and the actual file size
increases.

**(4)** **How to use the program stored in the memory card**

#### 5 - 25

<!-- page: 157 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

##### 5.2.6 Writing to the standard ROM and Flash card by GX Developer

**(1)** **Methods for writing data to the standard ROM and Flash card and**

**applications**

Figure 5.24 provides the methods for writing data to the standard ROM and Flash card.

CPU module

Writing by "Write the program memory

Writing by "Write to PLC (Flash ROM)"

**Figure 5.24 Methods for writing data to the standard ROM and Flash card**

**(a)** **Writing by "Write the program memory to ROM"**

Data in the program memory are batch-written to the Flash card.

To batch-write the data, select [Online] [Write to PLC (Flash ROM)] [Write the program memory to ROM]

in GX Developer.

Use this method when:

     - debugging the program in the program memory and writing the debugged program to the Flash card

     - storing the data in the program memory to the Flash card without battery backup.

**(b)** **Writing by "Write to PLC (Flash ROM)"**

Files specified by GX Developer are batch-written to the Flash card.

To batch-write the files, select [Online] [Write to PLC (Flash ROM)] [Write to PLC (Flash ROM)] in GX

Developer.

Use this method when:

     - storing parameters, device initial values, or device comments whose size exceeds the program memory

capacity to the Flash card, or

     - using file registers storied in the Flash card.

#### 5 - 26

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 158 -->
**(2)** **Writing to the standard ROM and Flash card**

The following describes the operations before writing and the methods for writing.

**(a)** **Before writing**

Check the following.

**1)** **Preparing files to be written**

Writing a file to the standard ROM or Flash card automatically deletes all files stored in the standard ROM or

Flash card.

Also write all files same as the stored files together.

**2)** **Boot operation**

When storing parameters to the standard ROM or Flash card at boot operation, make the boot file setting

described in Section 5.2.8.

**(b)** **Writing procedure**

The following describes a procedure for writing a file to the standard ROM and Flash card.

**1)** **Procedure for [Write the program memory to ROM] in GX Developer**

             - Select [Online] [Write to PLC (Flash ROM)] [[Write the program memory to ROM].

             - The program memory data into ROM screen appears.

**Figure 5.25 Copy program memory data into ROM screen**

             - Select the memory to be written in "Target" to write the program memory file to the Flash card.

    - When files are written by "Write the program memory to ROM", the capacity of used target memory is equal to that of
used program memory.
To fully use the capacity of the target memory, write the files by "Write to PLC (Flash ROM)".

    - When writing data that cannot be stored to the program memory (file register) to the Flash card, write it by "Write to
PLC (Flash ROM)".

#### 5 - 27

<!-- page: 159 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**2)** **Procedure using [Write to PLC (Flash ROM)] in GX Developer**

         - Select [Online] [Write to PLC (Flash ROM)] [Write to PLC (Flash ROM)].

         - The Write to PLC (Flash ROM) screen appears.

**Figure 5.26 Write to PLC (Flash ROM) screen**

         - Select the target memory.

         - Select a file to be written and write it to the Flash card.

**(3)** **Adding or changing a file in the standard ROM and Flash card**

Add or change the file by either of the following methods (stored files cannot be added or changed directly).

**(a)** **When writing files using [Write the program memory to ROM] in GX Developer**

       - To read all files in the program memory, select [Online] [Read from PLC].

       - Add or change the read files.

       - Write the added or changed files to the program memory.

       - Select [Online] [Write to PLC (Flash ROM)] [Write the program memory to ROM] and write the files to

the standard ROM or Flash card.

**(b)** **When writing files using [Write to PLC (Flash ROM)] in GX Developer**

       - To read all files in the Flash card, select [Online] [Read from PLC].

       - Add or change the read files.

       - Select [Online] [Write to PLC (Flash ROM)] [Write to PLC (Flash ROM)] and write the files to the

standard ROM or Flash card.

#### 5 - 28

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 160 -->
**(4)** **Precautions**

**(a)** **Setting the communication time check period in GX Developer**

Since writing a file to the standard ROM or Flash card takes time, set "Check at communication time" in GX

Developer to 60 seconds or longer.

If the set time is short, GX Developer may time out.

**Figure 5.27 Check at communication time setting**

**(b)** **Writing a file from GX Developer in another station via CC-Link**

Since writing a file to the standard ROM or Flash card takes time, make the CPU monitoring time setting

(SW000A) of CC-Link to 60 seconds or longer.

(The default value of 90 seconds can be used.)

CPU module that writes files to the

standard ROM or Flash card

GX Developer in another station

**Figure 5.28 Writing a file from GX Developer in another station(via CC-Link)**

For settings of the communication time check period and CPU monitoring time, refer to the following.

GX Developer Version8 Operating Manual

#### 5 - 29

<!-- page: 161 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(c)** **Time required for “Write to PLC (Flash ROM)”**

Using "Write to PLC (Flash ROM)” writes data to the entire space in the Flash card.

Therefore, even if a program having the small number of steps is written to the Flash card, the processing
takes time.
(Writing using the Q2MEM-4MBF at a communication speed of 115.2Kbps with an RS-232 interface requires
14 minutes.)
When writing data to the Flash card, increase the transmission speed or use an USB.
Communication time takes time when “Write to PLC (Flash ROM)” is executed from another station.

**(d)** **Online change**

If "Write to PLC (Flash ROM)" is executed during the RUN status in the situations described below, an error
may occur and the CPU module may stop. To avoid this, execute "Write to PLC (Flash ROM)" after setting the
RUN/STOP/RESET switch to STOP.

1) File registers stored in the Flash card are used in the sequence program, or

2) although "Not used" is set to the file registers by the PLC parameter dialog box, they are used in the

sequence program.

**(e)** **Writing/reading data during execution of “Write to PLC (Flash ROM)”**

While “Write to PLC (Flash ROM)” is executed, data cannot be read from/written to other modules.
Therefore, time-out may occur in other modules.

**(f)** **When “Write to PLC (Flash ROM)” is executed during the STOP status**

Do not set the RUN/STOP/RESET switch to RUN during the writing.

The CPU module may not enter the RUN status normally during execution of "Write to PLC (Flash ROM)".

Set the RUN/STOP/RESET switch to RUN after the writing.

#### 5 - 30

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 162 -->
##### 5.2.7 Automatic all data write from memory card to standard ROM

**(1)** **Definition**

Note5.2

The automatic all data write from memory card to standard ROM function (hereafter, automatic write to standard

ROM) automatically writes parameters and programs written to a memory card to the standard ROM.Note2

As shown in Figure 5.29, this function boots programs and parameters from a memory card to the program

memory and writes the booted programs and parameters from the program memory to the standard ROM.

**Figure 5.29 Automatic write to standard ROM**

**(2)** **Applications of automatic write to standard ROM**

Using this function can write programs and parameters in a memory card to the standard ROM without GX

Developer (personal computer).

This function is useful when:

      - the same parameters and programs are written to multiple CPU modules, or

      - the same environment is configured at a remote site.

Note2

Note5.2

#### 5 - 31

**High**
**performance**

When using the automatic write to standard ROM function for the High Performance model QCPU, check the versions

When set memory card is mounted to the High Performance model QCPU that does not support the automatic write to

standard ROM function, boot operation is performed from the standard ROM.

<!-- page: 163 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(3)** **Execution procedure for automatic write to standard ROM**

Perform this function by the following procedure.

**(a)** **Setting with GX Developer**

1) Select "Clear program memory" and "Auto Download all Data from Memory card to Standard ROM" in the

Boot file tab of the PLC parameter dialog box.

Set the programs and parameters to be booted in the Boot file tab.

(Select "Standard ROM" in "Transfer from".)

Select "Clear program memory".

Select "Auto Download all Data from
Memory card to Standard ROM".

**Figure 5.30 Auto Download all Data from Memory card to Standard ROM setting**

2) Store the set parameters and programs to be booted to the memory card.

**(b)** **Operation on the CPU module side**

1) Power off the CPU module.

2) Mount the memory card storing the parameters and programs to be booted to the CPU module.

3) Set the parameter-valid drive with the DIP switches on the CPU module to the mounted memory card.

         - SRAM card •••••• SW2: on, SW3: off

         - Flash card and ATA card •••••• SW2: off, SW3: on

**Figure 5.31 DIP switch setting when the SRAM card is mounted**

#### 5 - 32

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 164 -->
4) Power on the CPU module.

Boot the files in the memory card to the program memory.

After boot operation, write the program memory data to the standard ROM.

5) After automatic write to standard ROM, the BOOT LED and ERR. LED start flashing and the CPU module

enters stop error status.

6) Power off the CPU module.

7) Remove the memory card and set the parameter-valid drive with the DIP switches on the CPU module to

the standard ROM.

   - Standard ROM •••••• SW2: on, SW3: on

**Figure 5.32 When setting the parameter-valid drive to the standard ROM with the DIP switches**

8) Powering on the CPU module starts boot operation from the standard ROM to the program memory and can

start actual operation.

**(4)** **Precautions**

The following describes precautions for automatic write to standard ROM.

**(a)** **When a file with the same name exists in the program memory**

When the program memory has a file whose name is the same as that of the one to be booted from the

memory card, the file is overwritten by the data in the memory card.

When the program memory does not have the same file name, the file to be booted from the memory card is

added to the program memory.

If the program memory capacity is exceeded then, "FILE SET ERROR” (error code: 2401) is detected.

**(b)** **Program memory clear at boot operation**

Whether files are booted after program memory clear or booted without program memory clear can be

selected.

For automatic write to standard ROM, setting boot operation after program memory clear can prevent the

program memory capacity from being exceeded at boot operation.

**(c)** **Parameter-valid drive setting with the DIP switches when using this function**

The automatic write to standard ROM setting becomes valid only when the parameter-valid drive are set to the

memory card with the DIP switches.

Therefore, when starting actual operation after the automatic write to standard ROM, deselecting "Auto

Download all Data from Memory card to Standard ROM” in the Boot file tab is unnecessary.

#### 5 - 33

<!-- page: 165 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

##### 5.2.8 Operating the program in the standard ROM and memory card (boot operation)

This section describes methods for operating the program stored in the standard ROM and memory card.

**(1)** **Operating the program in the standard ROM and memory card**

To execute the boot operation, set the names of files to be booted in the Boot file tab of the PLC parameter dialog

The program stored in the standard ROM and memory card, whose file name is specified in the Boot file tab, is

booted with the program memory after the CPU module is powered off and then on or is reset.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Memory card

**Figure 5.33 Boot operation**

**(2)** **Bootable files, transfer source, and transfer destination**

Table5.7 provides the combinations of bootable file, transfer source, and transfer destination.

**Table5.7 Combinations of bootable file, transfer source, and transfer destination**

|File type|Transfer source||Transfer destination|
|---|---|---|---|
|**File type**|**Standard ROM**|**Memory card**||
|Parameter*1|||Program memory|
|Sequence program||||
|Device comment||||
|Initial device value||||

*1: The intelligent function module parameter is included.

: Bootable, : Cannot be booted

#### 5 - 34

<!-- page: 166 -->
**(3)** **Procedure before boot operation**

The following explains the procedures to store the files to be booted in the standard ROM or memory card and

start boot operation.

**(a)** **Creating a program**

Create a program.

**(b)** **Boot file setting**

Set the files ("Type", "Data name", and "Transfer from") to be booted to the program memory in the Boot file tab

of the PLC parameter dialog box.

**Figure 5.34 Boot file tab**

**(c)** **Hardware setting for boot operation**

Set the parameter-valid drive to a memory where parameters are to be stored with the DIP switches.

For boot operation, set the storage location of the parameters to the standard ROM or memory card.

**Figure 5.35 When setting the parameter-valid drive to the SRAM card with the DIP switches**

#### 5 - 35

<!-- page: 167 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(d)** **Installing a memory card (when the boot source is a memory card)**

Mount the memory card to the CPU module.

**(e)** **Writing parameters to the standard ROM or memory card**

Write the parameters to a memory set as the parameter-valid drive with the DIP switches.

Also, write the files set in the Boot file tab in (b) to the transfer source memory.

**(f)** **Executing the program**

Set the RESET/L.CLR switch to RESET.

The BOOT LED turns on after a boot from the specified memory is completed.

**(g)** **Checking whether a boot is normally completed**

The following status indicates normal completion of boot operation.

       - The BOOT LED turns on.

       - The special relay (SM660) turns on.

       - The data written to the transfer source memory and the data in the program memory are found the same

by verification made by selecting [Online] [Verify with PLC] in GX Developer.

**(4)** **Operation for stopping boot operation**

To stop boot operation and operate the CPU module by the parameters and program files written to the program

memory, perform the following operations.

1) Write the parameters for which the boot file setting is not configured to the program memory.

Set the parameter-valid drive to the program memory (SW2: off, SW3: off) with the DIP switches on the

CPU module.

**Figure 5.36 When setting the parameter-valid drive to the program memory with the DIP switches**

2) Power on again or reset the CPU module.

#### 5 - 36

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 168 -->
**(5)** **Changing a program file in the RUN status** Note5.3 **Note3**

**(a)** **Methods**

Use the following instructions.

       - PLOADP instruction (program transfer from memory card to program memory)

       - PUNLOADP instruction (program deletion from program memory)

       - PSWAPP instruction (program deletion from program memory and program transfer from memory card to

program memory)

For details of each instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

**(b)** **Program setting when a program file is changed**

Even if a program file has been changed in the RUN status, the settings configured in the Program tab of the

PLC parameter dialog box are not changed.

When setting the CPU module to STOP, correct the settings in the Program tab of the PLC parameter dialog

box to the settings configured in the RUN status (addition/change/deletion of program name).

Otherwise, an error will occur when the CPU module is set from STOP to RUN.

**(6)** **Boot operation precautions**

**(a)** **Storage location of parameters**

Store the parameters set in the Boot file tab of the PLC parameter dialog box to the standard ROM or memory

card.

If the parameters are stored in the program memory, the CPU module ignores the parameter settings even if

Note3

Note5.3

#### 5 - 37

**Redundant**

The Redundant CPU does not support the program file change in the RUN status.

<!-- page: 169 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(b)** **Online change in boot operation**

**1)** **SRAM card, ATA card**

updated to the program in the boot source SRAM card or ATA card.

**2)** **Standard ROM, Flash card**

Even if data are written to a program in the program memory in the RUN status, the change is not updated to

the program in the boot source standard ROM or flash card.

Therefore, write the same file whose program was written to the program memory to the standard ROM or

**(c)** **Maximum number of settable boot files**

Set the maximum number of settable boot files in the Boot file tab of the PLC parameter dialog box so that it

may be the same with the number of files storable to the program memory.

However, the number of boot files reduces by 1 when:

     - a heading is set, or

     - the parameters set in the Boot file tab of the PLC parameter dialog box and stored in the standard ROM or

memory card is booted.

**(d)** **Boot operation when the ATA card is used**

When data are booted in the following status, the processing time of maximum 200ms may be required per 1K

step (4K bytes).

     - Boot from the ATA card

     - Boot from the standard ROM with the ATA card mounted

**(e)** **When data in the program memory are changed after the CPU module is powered off**

**and then on or is reset**

If the program memory data are changed after the sequence program is written to the program memory and the

CPU module is powered off and then on or is reset, a boot operation may be active.

While the BOOT LED on the front of the CPU module is on, the boot operation is active. Refer to (4) in this

section and stop the boot operation.

**(f)** **Size after a boot from the memory card**

The size unit of a file stored in each memory differs between the memory card and the program memory.

Therefore, note that files transferred from the memory card to the program memory differ in memory capacity

between before and after the transfer.

**(g)** **Program written to the memory card**

Set the programmable controller type (model name of the CPU module) for the program written to the memory

card (program set in the Boot file tab) and the model name of the CPU module to be booted to the same.

#### 5 - 38

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 170 -->
##### 5.2.9 Details of written files

For each file written to the CPU module, its name, size, and created date and time set at the file creation are

appended.

The file is displayed on the Read from PLC screen, opened by selecting [Online] [Read from PLC] in GX Developer,

as shown below.

**Figure 5.37 Displaying the details of a file**

**(a)** **File name**

**1)** **File name structure and file specification**

Each file name is composed of a name (up to 8 characters in one byte/4 characters in double bytes) [*1] and an

extension (3 characters).

Create a file name with upper-case characters only.

An extension is automatically appended according to the type set when the file was created.

*1: Only ASCII characters can be used for a name of the file stored in a memory card.
Also, characters other than ASCII may not be used for a name of the file stored in memories other than a memory card.
For ASCII characters that can be used, refer to the following.

Operating manual for the programming tool used

**2)** **Characters that cannot be used for a file name**

he following reserved words for Microsoft R, Windows R cannot be used as a file name.

COM1 to COM9, PRN, LPT1 to LPT9, NULL, AUX, CLOCK$, CON

**3)** **How to specify a file name in the sequence program**

In single-byte characters, an upper-case character and lower-case character are distinguished. Name a file

by an upper-case character.

*"ABC" and "abc" are distinguished.

In double-byte characters, an upper-case character and lower-case character are distinguished.

Name a file by an upper-case character.

*"ABC" and "abc" are distinguished.

#### 5 - 39

<!-- page: 171 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(b)** **Date and time**

The date and time when a file was written to the CPU module is shown.

The date and time are appended according to the clock set on the GX Developer (personal computer) side.

**(c)** **Size**

The file size when the file was written from GX Developer to the CPU module is shown in units of bytes (To

display the latest data, select [Online] [Read from PLC] and click the Refresh view button). At least 64

bytes (136 bytes for a program) are added to the file created by an user except a file register file. (

Section 5.4.3)

##### 5.2.10Specifying valid parameters (parameter-valid drive setting)

The drive (memory) storing parameters to be valid can be selected with the DIP switches on the CPU module.

**(1)** **Selection method of parameter-valid drive**

Select the drive with the DIP switches (SW2 and SW3).

**Table5.8 Drive specification with SW2 and SW3**

|SW2|SW3|Parameter-valid drive|
|---|---|---|
|Off||Drive 0 (program memory)|
|On|Off|Drive 1 (memory card RAM)|
|Off|On|Drive 2 (memory card ROM)|
|On||Drive 4 (standard ROM)|

**(2)** **When to determine valid parameters**

The CPU module determines whether to validate the parameters when:

            - the CPU module is powered off and then on, or

            - it is reset.

The CPU module automatically enables parameters stored in the drive set with SW2 and SW3 at the above

timing and operates by the parameter settings.

#### 5 - 40

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 172 -->
#### 5.3 Program File Structure

A program file consists of a file header, execution program, and reserved area for online change.

Program file structure

34 steps

(By default)

500 steps

These areas are reserved in units

**Figure 5.38 Program file structure**

**(1)** **Details of each structure**

The capacity of the programs stored in the CPU module program memory is the total of above three areas.

**(a)** **File header**

This area stores the name, size, and created date of files.
The file header size ranges from 25 to 35 steps (100 to 140 bytes) depending on the setting made in the Device
tab of the PLC parameter dialog box (34 steps is set by default).

**(b)** **Execution program**

This area stores the created program.

**(c)** **Reserved area for online change**

This area is used when the number of steps is increased after writing data in the RUN status from GX

Developer.

When such operation is performed, the remaining reserved area for online change is shown.

**1)** **Default**

500 steps (2000 bytes) is set by default.

**2)** **Setting change**

To change the number of steps, select [Online] [Write to PLC] <<Program>> tab in GX Developer.

#### 5 - 41

<!-- page: 173 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(2)** **Displaying the program capacity on the GX Developer screen**

During programming by GX Developer, the program size (total of the file header size and the number of steps in

the created program) is displayed by the number of steps as shown in Figure 5.39.

The program size is displayed.

**Figure 5.39 Displaying the program size**

  - The program size displayed during programming by GX Developer is the total of the file header and execution program,
and the capacity of the reserved area for online change (500 steps) is not included.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Example

The size of program having the execution program area of 491 steps is displayed on the GX Developer
screen as shown below (The file header is fixed to 34 steps).

34 steps

491 steps

Display on the GX Developer screen:
34 steps + 491 steps = 525 steps

**Figure 5.40 File status displayed on the GX Developer screen**

- Since files are stored in units of file sizes in the program memory, the program size displayed during programming by

#### 5 - 42

<!-- page: 174 -->
#### 5.4 File Operations by GX Developer and Handling Precautions

##### 5.4.1 File operations

Table5.9 shows the functions can be performed to files stored in the program memory, standard ROM, and memory

card by the online functions of GX Developer.

However, the executable operations depend on the password registration setting by GX Developer, status of the

system protect switch of the CPU module, and the CPU module status.

**Table5.9 File operations executable from GX Developer**

|File operation|Operation detail|Operability*1|||||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**File operation**|**Operation detail**|**Basic model**<br>**QCPU**|||**High Performance**<br>**model QCPU**||||**Process CPU**||||**Redundant CPU**||||
|**File operation**|**Operation detail**|**A**|**B**|**C**|**A**|**B**|**C**|**D**|**A**|**B**|**C**|**D**|**A**|**B**|**C**|**D**|
|Read from PLC|Reads a file from the target memory.||||||||||||||||
|Write to PLC|Writes a file to the program memory or<br>SRAM card.||||||||||||||||
|Write to PLC|Writes a file to the standard ROM.||||||||||||||||
|Verify with PLC|Verifies the file in the target memory and<br>the file of GX Developer.||||||||||||||||
|Write the program<br>memory to ROM|Batch-writes files stored in the program<br>memory to the Flash card.||||||||||||||||
|Write the program<br>memory to ROM|Batch-writes the files stored in the<br>program memory to the standard ROM.||||||||||||||||
|Write to PLC (Flash<br>ROM)|Batch-writes specified files from GX<br>Developer to the Flash card.||||||||||||||||
|Write to PLC (Flash<br>ROM)|Batch-writes the specified files to the<br>standard ROM by GX Developer.||||||||||||||||
|Delete PLC data|Deletes the files stored on the memory.||||||||||||||||
|Format PLC<br>memory|Formats a memory.||||||||||||||||
|Arrange PLC<br>memory|Rearranges files stored in a memory at<br>random.||||||||||||||||
|Online change<br>(ladder mode)|Writes data changed in the ladder mode<br>to the program memory.||||||||||||||||

: Executable, : Executable when entered password matches, : Cannot be executed.

*1: The following shows definitions of the alphabets in the Operability field.
A: A password for write protection is set to the file.
B: A password for read and write protections are set to the file.
C: The CPU module is in the RUN status.
D: The system protect switch of the CPU module is on.

#### 5 - 43

<!-- page: 175 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

##### 5.4.2 Precautions for handling files

**(1)** **Power-off or reset at file operation**

When the CPU module is powered off or reset during file operation, files in each memory will be the status as

shown in Table5.10.

**Table5.10 File status when the CPU module is powered off or reset during file operation**

When the programmable controller is powered off during an operation in which a file is moved, the data in operation are held
in the internal memory of the CPU module.
The held data are recovered at power-on.
To hold the internal memory data, battery backup is required.

**(2)** **Concurrent writing from multiple GX Developers to one file**

GX Developers other than the one writing data to a file cannot access the file until the writing ends.

Also, GX Developers other than the one accessing a file cannot write data to the file until the access ends.

Therefore, write data to one file from multiple GX Developers one by one.

**(3)** **Concurrent access from multiple GX Developers to different files**

Except the currently viewed GX Developer, maximum 10 GX Developers can access to different files in one CPU

module concurrently.

#### 5 - 44

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 176 -->
##### 5.4.3 File size

The size of a file used for the CPU module depends on the file type.

When a file is written to the memory area, the unit of the stored file depends on the CPU module and memory area to

**(1)** **Basic model QCPU**

When using the program memory, standard RAM, or standard ROM, calculate the rough size of each file with

reference to Table5.11.

**Table5.11 Calculation of file size (Basic model QCPU)**

|CC-Link setting|Mode setting|||
|---|---|---|---|
|CC-Link setting|Ver.1 mode|Ver.2 mode|Ver.2 additional mode|
|1st module|550 bytes|572 bytes|624 bytes|
|2nd to 4th modules|536 bytes|558 bytes|610 bytes|
|5th module|550 bytes|566 bytes|618 bytes|
|6th to 8th modules|536 bytes|558 bytes|610 bytes|

|Function|Rough file size (unit: Byte)|
|---|---|
|Drive heading|64|
|Parameter|Default:522 (can be increased by parameter setting.)<br>Reference<br>  Boot setting <br> 94<br>• With CC-Link IE Controller Network setting<br> Increase up to 7214<br>• With the MELSECNET/H setting<br> Increase up to 6180<br>• With the Ethernet setting<br> Increase up to 922<br>• With the CC-Link setting<br> Increase up to the values in the following table (The values indicate an<br>increment of each module).<br>• With the remote password setting <br> 64 + 20 + (number of target modules<br> 10), increase up to 164<br>CC-Link setting<br>Mode setting<br>Ver.1 mode<br>Ver.2 mode<br>Ver.2 additional mode<br>1st module<br>550 bytes<br>572 bytes<br>624 bytes<br>2nd to 4th modules<br>536 bytes<br>558 bytes<br>610 bytes<br>5th module<br>550 bytes<br>566 bytes<br>618 bytes<br>6th to 8th modules<br>536 bytes<br>558 bytes<br>610 bytes|
|Sequence program|136*1+ (4<br> ( (number of steps) + (number of steps of reserved area for online change)))|
|Device comment|74 + (total comment data size of each device)<br>Comment data size per device = 10 + 10250<br> a + 40<br> b<br>• a: Quotient of ((number of device points)/256)<br>• b: remainder of ((number of device points)/256)|
|File register|2 <br> (number of file register points)|
|Initial device value|66 + 44<br> n + 2<br> (total number of device points set to the initial device value)<br>• n: number of settings of the initial device value|
|Intelligent parameter|68 + (24<br> number of set modules) + parameter size of each utility|
|User setting area|Setting value at formatting (0 to 3K)|
|Online change (multiple<br>blocks) setting|Setting value at formatting (0/1.25K/2.5K)|

*1: 136 is set by default (This value depends on the parameter setting).

For calculation example of memory capacity, refer to Section 5.4.4.

#### 5 - 45

<!-- page: 177 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**(2) High Performance model QCPU, Process CPU, and Redundant CPU**

When using the program memory, standard RAM, standard ROM, or memory card, calculate the rough size of

each file with reference to Table5.12.

**Table5.12 Calculation of file size (High Performance model QCPU, Process CPU, and Redundant CPU)**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|CPU module|File size|
|---|---|
|High Performance model QCPU<br>|**564**<br>|
|Process CPU<br>|**558**<br>|
|Redundant CPU|**764**|

|CC-Link setting|Mode setting|||
|---|---|---|---|
|CC-Link setting|Ver.1 mode|Ver.2 mode|Ver.2 additional mode|
|1st module<br>|550 bytes<br>|572 bytes<br>|624 bytes<br>|
|2nd to 4th modules<br>|536 bytes<br>|558 bytes<br>|610 bytes<br>|
|5th module<br>|550 bytes<br>|566 bytes<br>|618 bytes<br>|
|6th to 8th modules|536 bytes|558 bytes|610 bytes|

|Function|Rough file size (unit: Byte)|
|---|---|
|Drive heading|64|
|Parameter|Default (can be increased by parameter setting.)<br>Reference<br>     Boot setting<br> 70 + (18<br> (number of files))<br>• With CC-Link IE Controller Network setting<br> Increase up to 7214/module<br>• With the MELSECNET/H setting<br> Increase up to 6180/module<br>• With the Ethernet setting<br> Increase up to 922/module<br>• With the CC-Link setting<br> Increase up to the values in the following table (The values indicate an<br>increment of each module.)<br>• With the remote password setting<br> 64 + 20 + (number of target modules<br> 10), increase up to 164<br>**CPU module**<br>**File size**<br>High Performance model QCPU<br>**564**<br>Process CPU<br>**558**<br>Redundant CPU<br>**764**<br>CC-Link setting<br>Mode setting<br>Ver.1 mode<br>Ver.2 mode<br>Ver.2 additional mode<br>1st module<br>550 bytes<br>572 bytes<br>624 bytes<br>2nd to 4th modules<br>536 bytes<br>558 bytes<br>610 bytes<br>5th module<br>550 bytes<br>566 bytes<br>618 bytes<br>6th to 8th modules<br>536 bytes<br>558 bytes<br>610 bytes|
|Sequence program|<br> <br> <br>136*1 + (4<br> ((number of steps) + (number of steps of reserved area for online change)))|
|Device comment|74 + (total comment data size of each device)<br>Comment data size per device = 10 + 10250<br> a + 40<br> b<br>• a: Quotient of ((number of device points)/256)<br>• b: remainder of ((number of device points/256)|
|Initial device value|66 + 44<br> n + 2<br> (total number of device points set to the initial device value)<br>• n: number of settings of the initial device value|
|User setting area|Setting value at formatting (0 to 15K)|
|Online change (multiple<br>blocks) setting|Setting value at formatting (0/2K/4K)|
|File register|2 <br> (number of file register points)|
|Sampling trace file*6|362 + (number of word device points + number of bit device points)<br>12 + (N1 + N2 + N3 + number of word<br>device points<br> 2 + (number of bit device points/16)<br> 2)<br> the number of traces (total number of<br>executions)*2<br>• Apply the following values to N1 to N3 according to the items set in "Trace additional information" of the<br>Trace condition settings screen. (<br> Section 6.14(4)(b))<br>      N1: When "Time" is set, apply "4".<br>      N2: When "Step no." is set, apply "10".<br>      N3: When "Program name" is set, apply "8".|
|Error history data|72 + 54<br> (number of failures stored)|

(To the next page)

#### 5 - 46

<!-- page: 178 -->
5 - 47
*1:
136 is set by default (This value depends on the parameter setting).
*2:
After the decimal point of a value found by the number of bit device points/16 is rounded up.
Remark
For calculation example of memory capacity, refer to Section 5.4.4.
Table5.12 Calculation of file size (High Performance model QCPU, Process CPU, and Redundant CPU) (continued)
Function
Rough file capacity (unit: Byte)
Local device
72 + 6
 (set device type) + (2
 ((total number of M and V points)/16 + (number of D points)
       + 18
 (total number of T, ST, and C points)/16))
 (number of programs)
• M, V, D, T, ST, and C indicate the following set devices.
       M: internal relay
       V: edge relay
       D: data register
       T: timer
       ST: retentive timer
       C: counter

<!-- page: 179 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

##### 5.4.4 Units of file sizes

**(1)** **Definition**

When a file is written to the memory area, the unit of the stored file depends on the CPU module and memory
area to be written. This unit is referred to as a file size unit.

**(a)** **File size unit for each memory area**

The following table shows the file size unit depending on the CPU module and memory area to be written.

**Table5.13 File size unit for each CPU module and memory area**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|CPU module model|Memory area||
|---|---|---|
|**CPU module model**|**Program memory, standard ROM, Flash card*1**|**Standard RAM**|
|Q00JCPU|1 step/4 bytes|-|
|Q00CPU, Q01CPU||4 bytes|
|Q02CPU, Q02HCPU, Q06HCPU|128 steps/512 bytes*2|512 bytes|
|Q12HCPU|256 steps/1024 bytes*2|1024 bytes*3|
|Q25HCPU|512 steps/2048 bytes*2||
|Q02PHCPU, Q06PHCPU|128 steps/512 bytes|512 bytes|
|Q12PHCPU|256 steps/1024 bytes*4|1024 bytes|
|Q25PHCPU|512 steps/2048 bytes*4||
|Q12PRHCPU|256 steps/1024 bytes||
|Q25PRHCPU|512 steps/2048 bytes||

*1: The file size unit of the Flash card is applied when a file is written to the Flash card by [Online] [Write the program

*2: For the High Performance model QCPU, if the serial number (first five digits) is "04121" or earlier, the file size unit will be
1024 steps/4096 bytes.
*3: For the Q12HCPU or Q25HCPU, if the serial number (first five digits) is "02091" or earlier, the file size unit will be 512
bytes.
*4: For the Process CPU, if the serial number (first five digits) is "07031" or earlier, the file size unit will be 1024 steps/4096
bytes.

**(b)** **File size unit for each memory card**

**Table5.14 File size unit for each memory card**

|Type|Memory card model|File size unit<br>(cluster size)|
|---|---|---|
|SRAM card|Q2MEM-1MBSN, Q2MEM-1MBS|512 bytes|
|SRAM card|Q2MEM-2MBSN, Q2MEM-2MBS|1024 bytes|
|Flash card*1|Q2MEM-2MBF|1024 bytes|
|Flash card*1|Q2MEM-4MBF|1024 bytes|
|ATA card|Q2MEM-8MBA|4096 bytes|
|ATA card|Q2MEM-16MBA|4096 bytes|
|ATA card|Q2MEM-32MBA|2048 bytes|

*1: The file size unit of the Flash card is applied when:
  - a file is written to the Flash card by [Online] [Write to PLC (Flash ROM)] in GX Developer, or

  - a file is written to the Flash card by GX Developer without accessing the CPU module.

#### 5 - 48

<!-- page: 180 -->
**(2)** **Calculation example of memory capacity**

The following shows an calculation example of memory capacity when the parameters and sequence program

are written to the program memory.

**(a)** **Conditions**

1) CPU module to be written: Q25HCPU

2) Writing file

**Table5.15 File sizes**

*1: For the file size, refer to Section 5.4.3.

5.3)

3) Reserved area for online change: 500 steps/2000 bytes

**(b)** **Memory capacity calculation**

The memory capacity is calculated in units of file sizes of the CPU module to be written.

**1)** **Calculation of parameter file size**

Since files are stored in units of file sizes to the program memory, the parameter file size is 564 bytes.

However, the file occupies 512 steps/2048 bytes.

<In program memory>

564 bytes

Parameter

564 bytes

The parameter file
occupies 2048 bytes
(512 steps).

**Figure 5.41 Occupation in units of the file size (parameter file)**

#### 5 - 49

<!-- page: 181 -->
CHAPTER5 MEMORIES AND FILES USED FOR CPU MODULE

**2)** **Calculation of program size**

The program size is found by the formula: sequence program size + reserved area for online change.

Since files are stored in units of file sizes to the program memory, the parameter file size is 525 steps + 500

steps = 1025 steps. However, the file occupies 1536 steps/6144 bytes.

<In program memory>

525 steps

525 steps

The parameter file
occupies1536 steps
(6144 bytes).

500 steps

**Figure 5.42 Occupation in units of the file size (program file)**

**3)** **Result**
The calculation results of the memory capacities are as shown below.

**Table5.16 Calculation results of memory capacities**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|File name|File size||Memory capacity|
|---|---|---|---|
|PARAM.QPA|564 bytes||512 steps (2048 bytes)|
|MAIN.QPG|Sequence program size|525 steps|1536 steps (6144 bytes)<br>|
|MAIN.QPG|Reserved area for online<br>change|500 steps||
|MAIN.QPG|Total<br>|1025 steps||
|Total memory capacity|||2048 steps (8192 bytes)|

#### 5 - 50

<!-- page: 182 -->
The file size unit of the following CPU modules has been changed.

      - High Performance model QCPU having the serial number (first five digits) "04122" or later
      - Process CPU having the serial number (first five digits) "07032" or later

Note the following.

1) Due to difference of file capacity, a file operated by the CPU module having the serial number equal to or later than the
one mentioned above may not be stored to the CPU module having the serial number earlier than the one mentioned above.

2) The following table shows restrictions depending on combination of the CPU module and GX Developer versions when a
file read from the CPU module to GX Developer is written to another CPU module.

**Table5.17 High Performance model QCPU**

|CPU module to be written|GX Developer that writes a file||||
|---|---|---|---|---|
|**CPU module to be written**|**GX Developer Version 8**||**GX Developer Version 7**||
|**CPU module to be written**|**File operated by the CPU**<br>**module having the serial**<br>**number “04122” or later**|**File operated by the CPU**<br>**module having the serial**<br>**number “04121” or earlier**|**File operated by the CPU**<br>**module having the serial**<br>**number “04122” or later**|**File operated by the CPU**<br>**module having the serial**<br>**number “04121” or earlier**|
|Serial number "04122" or later|||*2||
|Serial number "04121" or earlier|*1||*1 *2|*2|

: Can be performed. : Can be performed with restrictions.

*1: Since the file size unit differs, a file may not be stored to the CPU module depending on the file size.
*2: Unless the number of steps of the reserved area for online change is reduced, a file may not be stored to the CPU module depending on
the file size.

**Table5.18 Process CPU**

|CPU module to be written|GX Developer that writes a file||||
|---|---|---|---|---|
|**CPU module to be written**|**GX Developer Version 8**||**GX Developer Version 7**||
|**CPU module to be written**|**File operated by the CPU**<br>**module having the serial**<br>**number “07032” or later**|**File operated by the CPU**<br>**module having the serial**<br>**number “07031” or earlier**|**File operated by the CPU**<br>**module having the serial**<br>**number “07032” or later**|**File operated by the CPU**<br>**module having the serial**<br>**number “07031” or earlier**|
|Serial number "07032" or later|||*2||
|Serial number "07031" or earlier|*1||*1 *2|*2|

: Can be performed. : Can be performed with restrictions.

*1: Since the file size unit differs, a file may not be stored to the CPU module depending on the file size.
*2: Unless the number of steps of the reserved area for online change is reduced, a file may not be stored to the CPU module depending on
the file size.

#### 5 - 51

<!-- page: 183 -->
CHAPTER6 FUNCTIONS

### CHAPTER6 FUNCTIONS

This chapter describes the functions of the CPU module.

#### 6.1 Function List

Table6.2 lists the functions of the CPU module.

Each number in the "CPU module" column corresponds to the CPU module listed in Table6.1.

**Table6.1 Number in the column and the corresponding CPU module**

|Number|CPU module|
|---|---|
|1)|Basic model QCPU|
|2)|High Performance model QCPU|
|3)|Process CPU|
|4)|Redundant CPU|

**Table6.2 Function list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|CPU module||||Reference|
|---|---|---|---|---|---|---|
|**Item**|**Description**|**1)**|**2)**|**3)**|**4)**||
|Constant scan|Executes a program in a set time interval regardless of its scan<br>time.|||||Section 6.2|
|Latch function|Holds the device data even at power OFF or reset.|||||Section 6.3|
|Output status selection<br>when the status changed<br>from STOP to RUN|Selects the output (Y) status (outputting the same status prior to<br>STOP or clearing the status) when the CPU module status is<br>switched from STOP to RUN.|||||Section 6.4|
|Clock function|Reads the internal clock data of the CPU module to use it for time<br>management.|||||Section 6.5|
|Remote RUN/STOP|Runs or stops the program operations in the CPU module<br>externally.|||||Section<br>6.6.1|
|Remote PAUSE|Stops the program operations in the CPU module externally,<br>holding the status of outputs (Y).|||||Section<br>6.6.2|
|Remote RESET|Resets the CPU module externally when the CPU module is in a<br>STOP status.|||||Section<br>6.6.3|
|Remote latch clear|Clears the latch data in the CPU module when the CPU module is<br>in a STOP status.|||||Section<br>6.6.4|
|Input response time<br>selection|Selects input response time values for the Q series-compatible<br>input modules, I/O combined modules, high-speed input modules,<br>and interrupt modules.|||||Section 6.7|
|Error time output mode<br>setting|Sets whether to clear or retain the output to the Q series<br>compatible output modules, I/O combined modules, intelligent<br>function modules, and interrupt modules at the time of a stop error<br>of the CPU module.|||||Section 6.8|
|H/W error time PLC<br>operation mode setting|Sets whether to stop or continue operations in the CPU module<br>when a hardware error has occurred in an intelligent function<br>module or interrupt module.|||||Section 6.9|

: Supported, : Partly supported, : Not supported

(To the next page)

#### 6 - 1

<!-- page: 184 -->
**Table6.2 Function list (continued)**

|Item|Description|CPU module||||Referenc<br>e|
|---|---|---|---|---|---|---|
|**Item**|**Description**|**1)**|**2)**|**3)**|**4)**||
|Intelligent function module<br>switch setting|Makes settings for the intelligent function modules and interrupt<br>modules. (Refer to manuals of intelligent function modules and<br>interrupt modules for setting details.)|||||Section<br>6.10|
|Monitor function|Reads the status of programs and devices in the CPU module by<br>GX Developer.|||||Section<br>6.11|
|Monitor condition setting|Specifies the monitoring timing of the CPU module with device<br>condition or step number.|||||Section<br>6.11.1|
|Local device monitor/test|Monitors and/or tests the local devices of the specified program by<br>GX Developer.|||||Section<br>6.11.2|
|External input/output forced<br>on/off|Forcibly turns on/off the external input/output of the CPU module<br>by GX Developer.||*4|||Section<br>6.11.3|
|Online change|Changes a device value within the specified step of a sequence<br>program.|*5||||Section<br>6.12|
|Program monitor list|Displays the scan time and execution status of the program being<br>executed.|||||Section<br>6.13.1|
|Interrupt program monitor list|Displays the number of executions of interrupt programs.|||||Section<br>6.13.2|
|Scan time measurement|Measures the execution time of the area specified by the steps in<br>a program.|||||Section<br>6.13.3|
|Sampling trace function|Continuously samples the specified device data at a preset timing.|||||Section<br>6.14|
|Debug function from multiple<br>GX Developers|Enables simultaneous debugging by multiple GX Developers.|||||Section<br>6.15|
|Watchdog timer|Monitors operational delays caused by hardware failure or<br>program error of the CPU module.|||||Section<br>6.16|
|Self-diagnostic function|Self-diagnoses the CPU module to see whether an error exists or<br>not.|||||Section<br>6.17|
|Error history|Stores the result of self-diagnostics to the memory as error history<br>data.|||||Section<br>6.18|
|System protection|Prevents the programs from being modified from GX Developer,<br>serial communication module, and Ethernet module.|*1||||Section<br>6.19|
|Password registration|Prohibits writing/reading data to/from each file in the CPU module<br>using GX Developer.|||||Section<br>6.19.1|
|Remote password|Prevents unauthorized access from external devices such as<br>serial communication module and Ethernet module.|*4||||Section<br>6.19.2|
|System display|Monitors the system configuration using GX Developer.|||||Section<br>6.20|
|LED indication|Displays the operating status of the CPU module with LEDs on<br>the front of the module.|||||Section<br>6.21|
|LED indication priority|Sets the priority of error messages stored in the LED display data<br>(SD220 to SD227) in case of an error.<br>LED indication can be set to non-display.|||||Section<br>6.21.2|
|High-speed interrupt function|Executes an interrupt program at fixed intervals of 0.2ms to 1.0ms<br>using the interrupt pointer (I49).||*3|||Section<br>6.22|
|Interrupt from intelligent<br>function module|Executes an interrupt program at the time of interrupt request<br>from the intelligent function module.|*4||||Section<br>6.23|

#### 6 - 2

: Supported, : Partly supported, : Not supported

(To the next page)

<!-- page: 185 -->
#### **1** **2** **3** **4** **5** **6** **7** **8**

**Table6.2 Function list (continued)**

CHAPTER6 FUNCTIONS

|Item||Description|CPU module||||Reference|
|---|---|---|---|---|---|---|---|
|**Item**||**Description**|**1)**|**2)**|**3)**|**4)**||
|Serial communication function||Connects the RS-232 interface of the CPU module and the<br>personnel computer or HMI with RS-232 cable and<br>communicates in the MC protocol.|*2||||Section 6.24|
|Module service interval time<br>read||Monitors the service interval time (time from service<br>acceptance to next service acceptance) of the<br>intelligent function module, network module, or GX<br>Developer.|||||Section 6.25.1|
|Initial device value||Registers data used in programs with devices and<br>the buffer memories of the intelligent function<br>modules and special function modules without<br>programs.|*4||||Section 6.26|
|Memory check function||Checks whether the data in memories of the CPU<br>module are changed or not due to such as<br>excessive electric noise.|||*4||Section 6.27|
|Online module change||Changes the Q series input/output modules or<br>intelligent function modules of function version C<br>mounted on the main base unit, extension base unit,<br>or MELSECNET/H remote I/O station.<br>In a redundant power supply system, the power<br>supply module can also be changed online.|||||QCPU User's Manual<br>(Hardware Design,<br>Maintenance and<br>Inspection)|
|Auto tuning function||Makes initial settings of PID constants.<br>This function can be used for the PID control that<br>uses the S.PID or S.2PID instruction (for example, a<br>process with relatively slow response such as<br>temperature control).|||||QnPHCPU/<br>QnPRHCPU<br>Programming Manual<br>(Process Control<br>Instructions)|
|Redundant system function<br>System switching function<br>(switching between the<br>control system and standby<br>system)<br>Operation mode change<br>Tracking function<br>Online change for<br>redundancy||Configures a redundant system with CPU modules,<br>power supply modules, network modules, and main<br>base units.|||||QnPRHCPU User's<br>Manual (Redundant<br>System)|
|Redundant system function<br>System switching function<br>(switching between the<br>control system and standby<br>system)<br>Operation mode change<br>Tracking function<br>Online change for<br>redundancy|System switching function<br>(switching between the<br>control system and standby<br>system)|Switches the systems between the control system<br>and standby system.<br>The systems can be switched either by the system<br>or by the user.||||||
|Redundant system function<br>System switching function<br>(switching between the<br>control system and standby<br>system)<br>Operation mode change<br>Tracking function<br>Online change for<br>redundancy|Operation mode change|Switches the operation mode between the separate<br>mode and backup mode.||||||
|Redundant system function<br>System switching function<br>(switching between the<br>control system and standby<br>system)<br>Operation mode change<br>Tracking function<br>Online change for<br>redundancy|Tracking function|Has the standby system CPU module share the<br>same data with the control system CPU module<br>(transfers data in the control system CPU module to<br>the standby system CPU module).<br>Control can be continued with the same data even<br>after the systems are switched due to a failure or<br>error in the control system.||||||
|Redundant system function<br>System switching function<br>(switching between the<br>control system and standby<br>system)<br>Operation mode change<br>Tracking function<br>Online change for<br>redundancy|Online change for<br>redundancy|Transfers data written to the control system CPU<br>module by the write to PLC or online change<br>operations to the standby system CPU module.||||||

: Supported, : Partly supported, : Not supported

*1: The Basic model QCPU does not support the system protection with DIP switches.
*2: The Q00JCPU does not support this function.
*3: The Q02CPU does not support this function.

*5: Online change (files) is not supported.

#### 6 - 3

<!-- page: 186 -->
#### 6.2 Constant Scan

**(1)** **Definition**

Scan time of the CPU module is not constant because the processing time varies depending on the execution

status of instructions used in a sequence program.Note1

This function allows sequence programs to be executed repeatedly, maintaining its scan time constant.

**(2)** **Application**

I/O refresh is performed before every sequence program execution.

This function is used to maintain I/O refresh intervals constant even if the execution time of each sequence

program differs.

Note1

Note6.1

#### 6 - 4

**Figure 6.1 Constant scan operation**

**Basic**

Since the Basic model QCPU cannot execute multiple programs, it is not necessary to be conscious of the scan time

taken for execution of multiple programs.

<!-- page: 187 -->
CHAPTER6 FUNCTIONS

**(3)** **Constant scan time setting**

Set a constant scan time value in the PLC RAS tab of the PLC parameter dialog box.

The setting range varies depending on the CPU module.

     - Basic model QCPU: 1 to 2000ms (in increments of 1ms)

     - High Performance model QCPU, Process CPU, or Redundant CPU:

0.5 to 2000ms (in increments of 0.5ms)

When not executing the constant scan function, leave the constant scan time setting box blank.

**Figure 6.2 When the constant scan time is set to 10ms**

#### 6 - 5

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 188 -->
**(a)** **Condition**

The constant scan time needs to satisfy the following relational expression.

(WDT setting time) > (Constant scan setting time) >

(Sequence program maximum scan time)

If the sequence program scan time is longer than the constant scan setting time, the CPU module detects

"PRG. TIME OVER" (error code: 5010).

In this case, the constant scan setting will be ignored and the sequence program scan time will be applied.

Constant scan setting (4ms)

5 1 2 3 4 1 2 3 4 ms

1

2 3 4 1 2 3 4

Constant
scan

Sequence
program

0 1 2 3 4 1 2 3 4

0 END 0 END 0

END 0 END 0

|3.5ms|0.5ms<br>5.3ms|3.5ms|3.4ms|0.6|
|---|---|---|---|---|
|4ms|||||

Scan where the constant scan setting is not applied

**Figure 6.3 Operation when the scan time is longer than the constant scan setting time**

If the sequence program scan time is longer than the WDT setting time, the CPU module detects "WDT

ERROR".

In this case, the program execution will be stopped.

**(4)** **Waiting time from when END processing is executed until next scan starts**

Sequence program processing is stopped during the waiting time from when END processing of a sequence

program is executed until next scan starts.

**(a)** **When a low-speed execution type program is executed**

Execution of the low-speed execution type program will be stopped when the time reaches the following point.

**(Constant scan) - 0.5ms**

**(b)** **When an interrupt factor occurs during waiting time**

Either of the following programs is executed.

            - Interrupt program

            - Fixed scan execution type program

#### 6 - 6

<!-- page: 189 -->
#### **1** **2** **3** **4** **5** **6** **7** **8**

**(5)** **Constant scan accuracy**

Table6.3 shows the constant scan accuracy.

**Table6.3 Constant scan accuracy**

CHAPTER6 FUNCTIONS

|CPU module|Without<br>monitor,<br>without user<br>interrupt|With monitor,<br>without user<br>interrupt|Without monitor, with user<br>interrupt|With monitor, with user<br>interrupt|
|---|---|---|---|---|
|Q00JCPU|0.20ms|0.90ms|Interrupt program execution<br>time (refer to Section<br>10.1.2(4)(a))|Total of the following:<br>1) Time given under the "With<br>monitor, without user<br>interrupt" column<br>2)Total of interrupt program<br>execution times|
|Q00CPU|0.12ms|0.60ms|||
|Q01CPU|0.10ms|0.50ms|||
|Q02CPU|0.02ms||||
|High Performance model QCPU,<br>Process CPU, Redundant CPU|0.01ms||||

                  - With monitor: Indicates the status where monitor operation is performed by GX Developer connected or

communication with an external device is performed using the serial communication

function.

                 - Without monitor: Indicates the status where no operation by GX Developer or no communication using

the serial communication function is performed.

However, the constant scan time may increase in the following cases.

**(a)** **When low-speed execution type program is executed**

There is a waiting time of 0.5ms.

           - When maximum processing time of one instruction is within 0.5ms

A constant scan error will be the same as the constant scan accuracy shown in Table6.3.

           - When maximum processing time of one instruction exceeds 0.5ms

The constant scan time may increase by the time exceeding 0.5ms.

Also, the CPU module detects "PRG, TIME OVER" (error code: 5010).

For the maximum processing time of one instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

**(b)** **When interrupt program or fixed scan execution type program is executed**

Interrupts are disabled while an interrupt program or fixed scan execution type program is executed.

Even if the constant scan time runs out during execution of an interrupt program or fixed scan execution type

program, the constant scan cannot be finished.

In this case, the constant scan time may exceed the time set and increase by the time of the program

executed.

**(c)** **When service processing is performed just before the end of constant scan**

The constant scan time may exceed the time set and increase.

#### 6 - 7

<!-- page: 190 -->
#### 6.3 Latch Function

**(1)** **Definition**

This function holds data in each device of the CPU module when:

           - the CPU module is powered off and then on,

           - the CPU module is reset, or

           - power failure occurs exceeding the allowable momentary power failure time.

Data in each device of the CPU module is cleared and set back to its default (bit device: off, word device: 0)

without using the latch function.

**(2)** **Application**

This function is used to hold the data managed by sequential control and continue control operation especially

when the CPU module is powered off and then on.

**(3)** **Program operation when the latch function is used**

Program operation is the same, regardless of the latch status.

**(4)** **Devices that can be latched**

The following devices can be latched.

(By default, only the latch relay is enabled for latch.)

           - Latch relay (L)

           - Link relay (B)

           - Annunciator (F)

           - Edge relay (V)

           - Timer (T)

           - Retentive timer (ST)

           - Counter (C)

           - Data register (D)

           - Link register (W)

#### 6 - 8

<!-- page: 191 -->
CHAPTER6 FUNCTIONS

**(5)** **Latch range setting**

Set a latch range in the Device tab of the PLC parameter dialog box.

There are two types of latch range settings: the latch clear operation enable range setting (Latch (1)) and the latch

clear operation disable range setting (Latch (2)).

**Figure 6.4 Latch range setting**

**(6)** **Device data latch method and influence on the scan time**

Data will be latched at the same time when the data is written to a device in the latch range.

There is no influence on the scan time since no latch processing is performed.

**(7)** **Device data latch clear**

Table6.4 shows the status of device data when the latch clear operation is performed.

**Table6.4 Status when the latch clear operation is performed**

*1: For the clearing method, refer to Section 3.7.

Data in the file register (R or ZR) will not be cleared by the latch clear operation.

To clear data in the file register (R or ZR), perform data clear operation by a sequence program or GX Developer. (
Section 9.7.6(3))

#### 6 - 9

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 192 -->
**(8)** **Precautions**

**(a)** **When a local device or initial device value is specified**

Device data cannot be latched even if the device has been latch-specified.

**(b)** **Use of battery**

Device data in the latch range are held with the battery installed to the CPU module.

            - Even for the boot operation, the battery is required to latch device data.

            - Note that if the battery connector is disconnected from the connector of the CPU module while the power

supply for the programmable controller is off, device data in the latch range will not be held and will

become undefined.

**(c)** **When the start mode is set to the hot-mode in the Redundant CPU**

Device data outside the latch range are held as well. (Except some devices, such as the step relay and the

index register.)

#### 6 - 10

<!-- page: 193 -->
CHAPTER6 FUNCTIONS

#### 6.4 Output Mode at Operating Status Change (STOP to RUN)

**(1)** **Definition**

When the operating status is changed from RUN to STOP, the CPU module internally stores the outputs (Y) in the

RUN status and then turns off all the outputs (Y).

The status of the outputs (Y) when the operating status of the CPU module is changed back from STOP to RUN

can be selected from the following two options in the parameter setting in GX Developer.

          - Output the output (Y) status prior to STOP. ("Previous state")

          - Clear the output (Y) status. ("Recalculate (output is 1 scan later)")

**(2)** **Application**

This function is used to determine the status of outputs (whether to resume the outputs from the previous status

or not) when the operating status is changed from STOP to RUN in the holding circuit.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Start

Stop

**Figure 6.5 Holding circuit**

- When outputting the output (Y) status prior to STOP

X20

X21

Y0

ON RUN   STOP STOP   RUN OFF OFF ON ON OFF

**Figure 6.6 Timing chart when the parameter is set to "Previous state"**

- When clearing the output (Y) status

X20

X21

Y0

|RUN|STOP STOP|RUN|
|---|---|---|
|OFF<br>OFF<br>ON<br>RUN|STOP<br>STOP|RUN|
|OFF<br>OFF<br>ON<br>RUN|||
|ON<br>OFF|||
|ON<br>OFF|||

**Figure 6.7 Timing chart when the parameter is set to "Recalculate (output is 1 scan later)"**

#### 6 - 11

<!-- page: 194 -->
**(3)** **Operation when the operating status is changed from STOP to RUN**

**(a)** **Previous state (Default)**

The CPU module outputs the output (Y) status immediately before changing to the STOP status and then

performs sequence program operations.

**(b)** **Recalculate (output is 1 scan later)**

All outputs are turned off.

The CPU module outputs the output (Y) status after sequence program operations are completed.

For the operation of the CPU module when the output (Y) status is forcibly turned on in the STOP status, refer

to (5) in this section.

NO ("Recalculate (output is 1 scan later)" Is "Previous state" set? YES ("Previous state" is set.) The output (Y) status immediately before changed to the STOP status is output. The output (Y) status immediately before changed to the STOP status is output.

**Figure 6.8 Operation when the operating status is changed from STOP to RUN**

**(4)** **Setting the output mode when the operating status is changed from STOP to**

**RUN**

Set the output mode when the operating status is changed from STOP to RUN in the PLC system tab of the PLC

parameter dialog box.

Set the output
mode here.

**Figure 6.9 PLC system setting**

#### 6 - 12

<!-- page: 195 -->
CHAPTER6 FUNCTIONS

**(5)** **Precautions**

Table6.5 shows the output status of the CPU module when the operating status is changed from STOP to RUN

after the outputs (Y) are forcibly turned on in the STOP status.

**Table6.5 Output status when the operating status is changed from STOP to RUN after the output forced on operation is**

**performed**

#### **1** **2** **3** **4** **5** **6** **7** **8**

#### 6 - 13

<!-- page: 196 -->
#### 6.5 Clock Function

**(1)** **Definition**

This function reads the internal clock data of the CPU module by a sequence program and uses it for time

management.

The clock data is used for time management required for some functions in the system, such as storing date into

the error history.

**(2)** **Clock operation at power off and momentary power failure**

Clock operation continues by the internal battery of the CPU module even when the programmable controller is

powered off or power failure occurs exceeding the allowable momentary power failure time.

**(3)** **Clock data**

Table6.6 shows the details of clock data, which is used internally in the CPU module.

**Table6.6 Clock data details**

|Data name|Description||
|---|---|---|
|Year|Four digits*1 (from 1980 to 2079)||
|Month|1 to 12||
|Day|1 to 31 (Automatic leap year detection)||
|Hour|0 to 23 (24 hours)||
|Minute|0 to 59||
|Second|0 to 59||
|Day of the week|0|Sunday|
|Day of the week|1|Monday|
|Day of the week|2|Tuesday|
|Day of the week|3|Wednesday|
|Day of the week|4|Thursday|
|Day of the week|5|Friday|
|Day of the week|6|Saturday|
|1/1000 seconds*2|0 to 999||

*1: Storing in SD213 for the first two digits and SD210 for the last two digits of the year.
*2: Use only the expansion clock data read (S(P).DATERD) to read.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 6 - 14

<!-- page: 197 -->
CHAPTER6 FUNCTIONS

**(4)** **Changing and reading clock data**

**(a)** **Changing clock data**

Clock data can be changed either by GX Developer or a program.

**1)** **Changing clock data by GX Developer**

Select [Online] [Set time] to open the Set time screen and change the clock data.

**Figure 6.10 Set time screen**

**2)** **Changing clock data by a program**

Use the DATEWR instruction (instruction for writing clock data) to change the clock data.

Figure 6.11 shows a program for writing the set clock data to D0 to D6.

Write request

#### **1** **2** **3** **4** **5** **6** **7** **8**

0

MOVP K1999 DO

MOVP K8 D1

MOVP K10 D2

MOVP K11 D3

MOVP K35 D4

MOVP K24 D5

MOVP K2 D6

DATEWR DO

Year 1999

Month 8

Day 10

Hour 11

Minute 35

Second 24

Day of the week
Tuesday: 2

**Figure 6.11 Program example for writing clock data**

For details of the DATEWR instruction, refer to the following.

MELSEC Communication Protocol Reference Manual

- When clock data is changed, the clock of 1/1000 second is reset to 0.

- Year data settable by GX Developer is up to 2037.

#### 6 - 15

<!-- page: 198 -->
**(b)** **Reading clock data**

To read clock data to the data register, use either of the following instructions in the program.

     - DATERD (instruction for reading clock data)

     - S(P).DATERD (instruction for reading extended clock data)

Figure 6.12 shows a program for storing the clock data read with the DATERD instruction to D10 to D16.

Read request

Stores clock data to D10
DATERD D10
to D16. [*1]

**Figure 6.12 Program example for storing clock data**

*1: Figure 6.13 shows the clock data stored in D10 to D16.

Year (four digits)

Month

Date

Hour

Minute
Second

Day of the week

D10

D11

D12

D13

D14

D15

D16

**Figure 6.13 Clock data stored**

For details of the DATERD and S(P).DATERD instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

Clock data can also be written or read by the special relay (SM210 to SM213) and special register (SD210 to SD213).
For details of the special relay and special register, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

#### 6 - 16

<!-- page: 199 -->
CHAPTER6 FUNCTIONS

**(5)** **Precautions**

**(a)** **Initial clock data setting**

No clock data is set at the factory.

Clock data is required for some functions of the CPU module used in the system, such as error history storage,

or for intelligent function modules.

Before using the CPU module for the first time, set the time correctly.

**(b)** **Clock data correction**

If a part of the clock data is corrected, rewrite the entire clock data to the CPU module.

**(c)** **Clock data setting range**

When changing clock data, write data within the range given in (3) in this section.

If data outside of clock range is written to the CPU module, the clock function does not operate normally.

However, the CPU module does not detect an error if the clock data is out of the range.

**Table6.7 Example of clock data**

#### **1** **2** **3** **4** **5** **6** **7** **8**

||Write operation to the CPU<br>module|CPU module operation|
|---|---|---|
|February 30|Executed|An error is not detected.|
|32 of month 13|Not executed|When the DATEWR instruction is executed, "OPERATION ERROR" (error code:<br>4100) is detected.<br>When SM210 is turned on, SM211 turns on.|

**(d)** **Use for clock data of 1/1000 sec.**

**1)** **Function that clock data of 1/1000 sec. can be used**

Only the following instructions can use the clock data of 1/1000 sec.

      - S(P).DATERD

      - S(P).DATE+

      - S(P).DATE

Other instructions cannot use the clock data of 1/1000 sec.

(Such as for reading data by SM/SD, storing the time of error occurrence as error history data, reading data

by GX Developer, or reading data by dedicated instructions of other modules.)

**2)** **When clock data is changed**

When clock data is changed by GX Developer or instructions (including dedicated instruction of other

modules), the clock of 1/1000 sec. is reset to 0.

#### 6 - 17

<!-- page: 200 -->
**(6)** **Clock data accuracy**

Accuracy of the clock data varies depending on the ambient temperature as shown below.

**Table6.8 Clock data accuracy**

||Accuracy (Day difference, S)|
|---|---|
|**Basic model QCPU**|**High Performance model QCPU,**<br>**Process CPU**|
|-3.2 to +5.27 (TYP.+1.98)|-3.18 to +5.25 (TYP.+2.12)|
|-2.57 to +5.27 (TYP.+2.22)|-3.93 to +5.25 (TYP.+1.9)|
|-11.68 +3.65 (TYP.-2.64)|-14.69 to +3.53 (TYP.-3.67)|

**(7)** **Clock data comparison**

To compare clock data in a sequence program, read the clock data with the DATERD instruction (instruction for

reading clock data).

Since the DATERD instruction reads the year data in four digits, the data can be compared by the comparison

instruction without any modifications.

#### 6 - 18

<!-- page: 201 -->
CHAPTER6 FUNCTIONS

#### 6.6 Remote Operation

Remote operation allows to change the operating status of the CPU module externally (by GX Developer or external

devices using the MC protocol, with link dedicated instructions of the CC-Link IE Controller Network module or

MELSECNET/H module, or using remote contacts).

There are four types of remote operations:

##### 6.6.1 Remote RUN/STOP

**(1)** **Definition**

This operation changes the operating status of the CPU module externally to RUN or STOP, keeping the RUN/

STOP switch of the CPU module (the RUN/STOP/RESET switch for the Basic model QCPU) in the RUN position.

**(2)** **Application**

This operation is useful to run or stop the CPU module remotely when:

          - the CPU module is inaccessible, or

          - the CPU module is in a control panel.

**(3)** **Program operation**

The program operation will be as follows when the remote RUN/STOP operation is performed.

**(a)** **Remote STOP**

The CPU module executes a program until the END instruction and changes its operating status to STOP.

**(b)** **Remote RUN**

The CPU module changes its operating status to RUN and executes a program from the step 0. (The remote

RUN operation must be performed to the CPU module whose operating status has been changed to STOP by

the remote STOP operation.)

#### 6 - 19

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 202 -->
**(4)** **Executing method**

There are three methods for performing the remote RUN/STOP operation.

      - Using a RUN contact

      - By GX Developer or an external device using the MC protocol

      - With link dedicated instructions of the CC-Link IE Controller Network module or MELSECNET/H module

**(a)** **Using a RUN contact**

Set a RUN contact in the PLC system tab of the PLC parameter dialog box.

The settable device range differs depending on the CPU module.

       - Basic model QCPU: Input X0 to X7FF

       - High Performance model QCPU, Process CPU, or Redundant CPU: Input X0 to X1FFF

The remote RUN/STOP operation can be performed by turning on/off the set RUN contact.

       - When the RUN contact is turned off, the CPU module status changes to RUN.

       - When the RUN contact is turned on, the CPU module status changes to STOP.

END

0

RUN contact

RUN/STOP status

Step 0 END Step 0

ON

OFF STOP

STOP status

**Figure 6.14 Remote RUN/STOP using a RUN contact**

**(b)** **By GX Developer or an external device using the MC protocol**

Select [Online] [Remote operation] in GX Developer.

To perform the remote RUN/STOP operation from an external device, use the MC protocol command.

MELSEC Communication Protocol Reference Manual

Step 0 END Step 0

END

END

GX Developer

or
External device

Remote STOP
command

Remote RUN
command

RUN/STOP status

|ON||0|
|---|---|---|
|ON<br>OFF<br>OFF||0|
||STOP<br>ON||
|RUN|||

STOP status

**Figure 6.15 Remote RUN/STOP by GX Developer or an external device**

#### 6 - 20

<!-- page: 203 -->
CHAPTER6 FUNCTIONS

**(c)** **With link dedicated instructions of the CC-Link IE Controller Network module or**

**MELSECNET/H module**

The remote RUN/STOP operation by link dedicated instructions of the CC-Link IE Controller Network module

or MELSECNET/H module can change the RUN/STOP status of the CPU module.

For details, refer to the following.

Manual for each network module

**(5)** **Precautions**

Pay attention to the following since the STOP status is given priority over the RUN status.

**(a)** **Timing of changing to the STOP status**

The operating status of the CPU module is changed to STOP when the remote STOP operation is performed

from any one of the following: RUN contact, GX Developer, or an external device using the MC protocol.

**(b)** **When changing the status back to RUN**

To change the operating status back to RUN after the CPU module status was changed to STOP by the remote

STOP operation, perform the remote RUN operation in the same order for the remote STOP operation.

**(c)** **In a redundant system where the Redundant CPU is used**

**1)** **When the "Both systems" item is not selected on the Remote operation screen**

Remote RUN or STOP operation is performed for only the CPU module in the system specified in the

connection target settings.

**2)** **When the "Both systems" item is selected on the Remote operation screen**

Remote RUN or STOP operation is performed for both CPU modules in the control system and standby

system.

Make sure to set the Redundant CPUs in both systems in backup mode.

  - The definitions of the RUN/STOP status are described below.

            - RUN status•••A status where sequence program operations are repeatedly performed in a loop between the step

0 and the END or FEND instruction.
            - STOP status•••A status where sequence program operations are stopped. All outputs (Y) are turned off.

  - After being reset, the operating status of the CPU module becomes the one set with the RUN/STOP switch (the RUN/
STOP/RESET switch for the Basic model QCPU).

#### 6 - 21

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 204 -->
##### 6.6.2 Remote PAUSE

**(1)** **Definition**

This operation changes the operating status of the CPU module externally to PAUSE, keeping the RUN/STOP

switch of the CPU module (the RUN/STOP/RESET switch for the Basic model QCPU) in the RUN position.

PAUSE status is a status where sequence program operations in the CPU module are stopped, holding the status

(on or off) of all outputs (Y).

**(2)** **Application**

This operation is useful, especially during the process control, to hold the on status of outputs (Y) even after the

operating status of the CPU module is switched from RUN to STOP.

**(3)** **Executing method**

There are two methods for performing the remote PAUSE operation.

           - Using a PAUSE contact

           - By GX Developer or an external device using the MC protocol

**(a)** **Using a PAUSE contact**

Set a PAUSE contact in the PLC system tab of the PLC parameter dialog box.

The settable device range differs depending on the CPU module.

            - Basic model QCPU: Input X0 to X7FF

            - High Performance model QCPU, Process CPU, or Redundant CPU: Input X0 to X1FFF

1) The PAUSE contact (SM204) turns on during END processing of the scan where both the PAUSE contact

and PAUSE enable coil (SM206) turn on.

The CPU module executes one more scan until the END instruction after the scan where the PAUSE

contact turns on, and then changes its operating status to PAUSE. In the PAUSE status, the program

operations are stopped.

2) When the PAUSE contact or SM206 is turned off, the PAUSE status will be canceled and the CPU module

will restart the sequence program operation from the step 0.

PAUSE
contact

0 END END END

SM206

SM204

RUN/PAUSE
status

|0 END 0 0<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>Turns on when the<br>PAUSE conditions<br>are established<br>RUN PAUSE RUN|||
|---|---|---|
|OFF|||
|OFF<br>ON<br>OFF|||
|OFF<br>ON<br>OFF|ON||
||Turns on when the<br>PAUSE conditions<br>are established||
|RUN||RUN|

PAUSE status

**Figure 6.16 Remote PAUSE using a PAUSE contact**

#### 6 - 22

<!-- page: 205 -->
CHAPTER6 FUNCTIONS

Setting of only a PAUSE contact is not allowed.
When setting a PAUSE contact, set a RUN contact as well.

**(b)** **By GX Developer or an external device using the MC protocol**

Select [Online] [Remote operation] in GX Developer.

To perform the remote PAUSE operation from an external device, use the MC protocol command.

MELSEC Communication Protocol Reference Manual

1) The PAUSE contact (SM204) turns on during END processing of the scan where the remote PAUSE

command is executed.

The CPU module executes one more scan until the END instruction after the scan where the PAUSE

contact turns on, and then changes its operating status to PAUSE. In the PAUSE status, the program

operations are stopped.

2) Upon execution of the remote RUN command, the CPU module will restart the sequence program

operations from the step 0.

#### **1** **2** **3** **4** **5** **6** **7** **8**

END

0

END

0

Remote PAUSE
command

Remote RUN
command

SM204

RUN/PAUSE
status

|0|||0 END||
|---|---|---|---|---|
||ON||0<br>END<br>ON<br>RUN<br>PAUSE||
||OFF||||
||OFF|||ON|
||OFF|ON|||
||OFF|Turns on when the<br>PAUSE conditions<br>are established|PAUSE||
||RUN|||RUN|

PAUSE status

**Figure 6.17 Remote PAUSE by GX Developer or an external device**

#### 6 - 23

<!-- page: 206 -->
**(4)** **Precautions**

**(a)** **When forcibly keeping output status**

To forcibly keep the output status (on or off) in the PAUSE status, provide an interlock with the PAUSE contact

(SM204).

The on/off status of Y70 is determined by the
on/off status of M20 in the PAUSE status.

Y71 turns off in the PAUSE status.

Y72 turns on in the PAUSE status.

**Figure 6.18 Program example for forcibly keeping output status in the PAUSE status**

**(b)** **In a redundant system where the Redundant CPU is used**

**1)** **When the "Both systems" item is not selected on the Remote operation screen**

Remote PAUSE operation is performed for only the CPU module in the system specified in the connection

target settings.

**2)** **When the "Both systems" item is selected on the Remote operation screen**

Remote PAUSE operation is performed for both CPU modules in the control system and standby system.

Make sure to set the Redundant CPUs in both systems in backup mode.

#### 6 - 24

<!-- page: 207 -->
CHAPTER6 FUNCTIONS

##### 6.6.3 Remote RESET

**(1)** **Definition**

This operation resets the CPU module externally when the CPU module is in the STOP status.

Even if the RUN/STOP switch (the RUN/STOP/RESET switch for the Basic model QCPU) is in the RUN position,

this operation can be performed when the module is stopped due to an error detected by the self-diagnostic

function.

**(2)** **Application**

This operation is useful to reset the CPU module remotely when an error occurs in the CPU module placed in an

inaccessible location.

**(3)** **Executing method**

This operation can only be performed by GX Developer or an external device using the MC protocol.

          - Select [Online] [Remote operation] in GX Developer.

          - To perform the remote RESET operation from an external device, use the MC protocol command.

MELSEC Communication Protocol Reference Manual

Before performing the remote RESET operation, select the "Allow" checkbox for the remote RESET operation in the PLC
system tab of the PLC parameter dialog box, and then write the parameter setting to the CPU module.
Without the preset parameter setting, the operation cannot be performed.

Select the checkbox
here to enable the
remote RESET
operation.

**Figure 6.19 Parameter setting required for the remote RESET operation**

#### 6 - 25

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 208 -->
**(4)** **Precautions**

**(a)** **Remote RESET in the RUN status**

When the CPU module is in the RUN status, the remote RESET operation cannot be performed.

To perform the operation, change the operating status of the CPU module to STOP by the remote STOP or

similar operation.

**(b)** **Status after reset processing**

After reset processing of the remote RESET operation is completed, the CPU module will be placed in the

operating status set by the RUN/STOP switch (the RUN/STOP/RESET switch for the Basic model QCPU).

If the switch is set to STOP, the CPU module will be in the STOP status. If the switch is set to RUN, the CPU

module will be in the RUN status.

    - If the remote RESET operation is performed to the CPU module which is stopped due to an error, note that the CPU
module will be placed in the operating status set by the RUN/STOP/RESET switch after reset processing is completed.

    - If the CPU module cannot be reset by the remote RESET operation from GX Developer, check that the "Allow"
checkbox for the remote RESET operation in the PLC system tab of the PLC parameter dialog box is selected.
If the checkbox is not selected, the CPU module cannot be reset even after the remote RESET processing from GX
Developer is completed.

**(c)** **When an error occurs due to noise**

Note that the CPU module may not be reset by the remote RESET operation from GX Developer.

In this case, reset the CPU module using the RUN/STOP switch (the RUN/STOP/RESET switch for the Basic

model QCPU) or power off and then on the CPU module.

#### 6 - 26

<!-- page: 209 -->
CHAPTER6 FUNCTIONS

**(d)** **In a redundant system where the Redundant CPU is used**

Remote RESET operation is performed for the control system CPU module in backup mode. As a result, the

CPU modules in both systems are reset.

When the CPU module is in separate mode or debug mode, the operation is performed for only the CPU

module in the system specified in the connection target settings.

**1)** **When the Redundant CPUs are in backup mode**

Perform the remote RESET operation for the control system CPU module. (The CPU modules in both

systems are reset.)

If the operation is performed for the standby system CPU module, an error (error code: 4240H) occurs.

**2)** **When RUN/STOP status differs between the CPU modules (in backup mode) in two**

**systems**

When performing the remote RESET operation, if the control system CPU module is in the STOP status, set

the standby system CPU module to the same status.

If the operation is performed with the control system CPU module in the STOP status and the standby system

CPU module in the RUN status, the systems will be switched.

In the case with the control system CPU module in the RUN status and the standby system CPU module in

the STOP status, only the standby system CPU module is reset.

**3)** **When a WDT error has occurred in the standby system CPU module (in backup**

**mode)**

The standby system CPU module cannot be reset even when the remote RESET operation is performed for

the control system CPU module.

In this case, perform the operation using the following path (communication path where the tracking cable is

not relayed).

      - Directly connect a personal computer (GX Developer) to the standby system CPU module.

      - Perform the operation via a module in the standby system (such as use of the MC protocol).

#### 6 - 27

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 210 -->
**4)** **When remote operation is being performed for the CPU module (in backup mode)**

**using a different path**

No remote operation can be performed from another GX Developer for the CPU module where remote

operation is being performed.

In the case where remote operation is being performed using different paths for each CPU module in the

control system and the standby system as shown in Figure 6.20, the standby system CPU module may not

be reset, even when the remote RESET operation is performed for the control system CPU module.

GX Developer

GX Developer

**Figure 6.20 Remote operation using different paths**

If remote operation is being performed for the standby system CPU module from different GX Developer,

cancel the remote operation for the standby system CPU module and then perform the remote RESET

operation for the control system CPU module.

#### 6 - 28

<!-- page: 211 -->
CHAPTER6 FUNCTIONS

##### 6.6.4 Remote latch clear

**(1)** **Definition**

This function resets the latched device data from GX Developer or an external device when the CPU module is in

the STOP status.

**(2)** **Application**

This function is useful in the following cases if used together with the remote RUN/STOP operation.

          - When the CPU module is inaccessible

          - To clear latched device data in the CPU module in a control panel externally

**(3)** **Executing method**

This operation can only be performed by GX Developer or an external device using the MC protocol.

          - Select [Online] [Remote operation] in GX Developer.

          - To execute the remote latch clear operation from an external device, use the MC protocol command.

MELSEC Communication Protocol Reference Manual

To perform the remote latch clear operation, follow the following steps.

1) Change the operating status of the CPU module to STOP by the remote STOP operation.

2) Clear the latched device data in the CPU module by the remote latch clear operation.

3) After remote latch clear processing is completed, perform the remote RUN operation to return the operating

status to RUN.

#### 6 - 29

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 212 -->
**(4)** **Precautions**

**(a)** **Latch clear in the RUN status**

The latch clear operation cannot be performed when the CPU module is in the RUN status.

**(b)** **Latch clear enabled range**

There are two kinds of latch range can be set in the Device tab of the PLC parameter dialog box: latch clear

operation enable and disable range.

Remote latch clear operation resets only the data set in the "Latch (1)" (latch clear operation enable range).

For the method for resetting the device data in the latch clear operation disable range, refer to Section

3.7(2)(c).

**(c)** **Devices that are reset by the remote latch clear operation**

Devices that are not latched are also reset when the remote latch clear operation is performed.

**(d)** **In a redundant system where the Redundant CPU is used**

**1)** **When the "Both systems" item is not selected on the Remote operation screen**

Remote latch clear operation is performed for only the CPU module in the system specified in the connection

target settings.

**2)** **When the "Both systems" item is selected on the Remote operation screen**

Remote latch clear operation is performed for both CPU modules in the control system and standby system.

Make sure to set the CPU modules in both systems in backup mode.

#### 6 - 30

<!-- page: 213 -->
CHAPTER6 FUNCTIONS

##### 6.6.5 Relationship between remote operation and RUN/STOP status of the CPU module

**(1)** **Relationship between remote operation and RUN/STOP status of the CPU**

**module**

Table6.9 shows the operating status of the CPU module according to the combination of remote operation and

RUN/STOP status.

**Table6.9 Operating status of the CPU module**

|RUN/STOP status|Remote operation|||||
|---|---|---|---|---|---|
|**RUN/STOP status**|**RUN*1**|**STOP**|**PAUSE*2**|**RESET*3**|**Latch clear**|
|RUN||STOP|PAUSE|Operation<br>disabled*4|Operation disabled*4|
|STOP||||RESET*5|Latch clear|

*1: When performing the operation using a RUN contact, "RUN-PAUSE contact" must be set in the PLC system tab of the PLC
parameter dialog box.
*2: When performing the operation using a PAUSE contact, "RUN-PAUSE contact" must be set in the PLC system tab of the
PLC parameter dialog box.
In addition, the PAUSE enable coil (SM206) must be turned on.
*3: The "Allow" checkbox for the remote RESET operation must be selected in the PLC system tab of the PLC parameter
dialog box.
*4: The remote RESET and remote latch clear operations are enabled if the CPU module status is changed to STOP by the
remote STOP operation.
*5: The STOP status includes a case where the CPU module is stopped due to an error.

**(2)** **Remote operations from a single GX Developer**

When remote operations are performed from a single GX Developer, the operating status of the CPU module will

be the status of the last remote operation performed.

**(3)** **Remote operations from multiple GX Developers**

Any remote operation from other GX Developers via other stations cannot be performed to the CPU module

where remote operations are being performed from GX Developer connected.

To perform any remote operations from another GX Developer, cancel the remote operation by performing the

remote RUN operation from the same GX Developer that is performing the current remote operation.

For example, even if the remote STOP or RUN operation is performed from another GX Developer to the CPU

module where the remote PAUSE operation has been performed by GX Developer connected, the CPU module

remains in the PAUSE status.

Once after the remote RUN operation is performed from the same GX Developer that is performing the remote

PAUSE operation, remote operations from another GX Developer will be enabled.

#### 6 - 31

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 214 -->
#### 6.7 Q Series-compatible Module Input Response Time Selection (I/O Response Time)

**(1)** **Definition**

This function changes the input response time for each Q series-compatible module.

Table6.10 shows the modules available for input response time change and selectable time settings.

**Table6.10 Modules available for input response time change**

The Q series-compatible modules in the table above take in external inputs within the set time here.

ON

External input

Q series-compatible module

|OFF|ON|
|---|---|
|OFF||
|OFF||

Input response time

**Figure 6.21 Input response time**

**(2)** **Input response time setting**

Set input response time values in the I/O assignment tab of the PLC parameter dialog box.

1) Make I/O assignment for the target module.

2) Click the Detailed setting button.

3) On the screen opened, select an input response time value ("I/O response time").

**Figure 6.22 Input response time setting**

#### 6 - 32

<!-- page: 215 -->
CHAPTER6 FUNCTIONS

**(3)** **Precautions**

**(a)** **Restrictions on GX Developer version**

When changing the input response time of the following modules, use GX Developer shown below.

       - High-speed input module: GX Developer Version 5 (SW5D5C-GPPW-E) or later

       - Interrupt module: GX Developer Version 6 (SW6D5C-GPPW-E) or later

When GX Developer version earlier than the version above is used, a default time value is used.

**(b)** **When input response time is shortened**

The shorter the input response time is, the more the CPU module is susceptible to noise.

Consider the operating environment when setting input response time values.

**(c)** **When an AnS/A series-compatible module is used**

An input response time value cannot be changed.

If any input response time value is set for the slot where an AnS/A series-compatible input module or interrupt

module is mounted, the setting is ignored.

**(d)** **Enabling the setting**

The input response time setting will be enabled when:

       - the CPU module is powered off and then on, or

       - the CPU module is reset.

#### 6 - 33

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 216 -->
#### 6.8 Error Time Output Mode Setting

**(1)** **Definition**

This function determines the output mode (clear or hold) from the CPU module to the Q series-compatible output

modules, I/O combined modules, intelligent function modules, and/or interrupt module when a stop error occurs in

the CPU module.

**(2)** **Error time output mode setting**

Set the error time output mode in the I/O assignment tab of the PLC parameter dialog box.

1) Make I/O assignment for the target module.

2) Click the Detailed setting button.

3) On the screen opened, select "Clear" or "Hold". (Default: "Clear")

3) Select "Clear" or "Hold" for

**Figure 6.23 Error time output mode setting**

**(3)** **Precautions**

The error time output setting will be enabled when:

           - the CPU module is powered off and then on, or

           - the CPU module is reset.

Failure to perform either of the operations above after changing the error time output mode setting will result in

"PARAMETER ERROR" (error code: 3000).

#### 6 - 34

<!-- page: 217 -->
CHAPTER6 FUNCTIONS

#### 6.9 H/W Error Time PLC Operation Mode Setting

**(1)** **Definition**

This function determines the program operation mode (stop or continue) of the CPU module when a hardware

error occurs in an intelligent function module or interrupt module.

**(2)** **H/W error time PLC operation mode setting**

Set the H/W error time PLC operation mode in the I/O assignment tab of the PLC parameter dialog box.

1) Make I/O assignment for the target module.

2) Click the Detailed setting button.

3) On the screen opened, select "Stop" or "Continue". (Default: "Stop")

3) Select "Stop" or "Continue" for

**Figure 6.24 H/W error time PLC operation setting**

**(3)** **Precautions**

The H/W error time PLC operation setting will be enabled when:

          - the CPU module is powered off and then on, or

          - the CPU module is reset.

#### 6 - 35

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 218 -->
#### 6.10 Intelligent Function Module Switch Setting

**(1)** **Definition**

This function sets the switches of each Q series-compatible intelligent function module and interrupt module in

GX Developer.

**(2)** **Writing the switch settings**

The switch settings will be written from the CPU module to each intelligent function module and interrupt module

when:

           - the CPU module is powered off and then on, or

           - the CPU module is reset.

2) The settings are written when the CPU module
is powered off and then on or reset.

**Figure 6.25 Writing the switch settings to each intelligent function module**

#### 6 - 36

<!-- page: 219 -->
CHAPTER6 FUNCTIONS

**(3)** **Switch settings**

Set the switch details for each intelligent function module and interrupt module in the I/O assignment tab of the

PLC parameter dialog box.

1) Make I/O assignment for the target module.

2) Click the Switch setting button.

3) Set the switch details for each module.

3) Set the switch details of each intelligent
function module and interrupt module.

**Figure 6.26 Switch settings**

**(4)** **Precautions**

**(a)** **When an AnS/A series-compatible module is used** Note6.2 **Note6**

Do not set the switch details for AnS/A series-compatible special function modules.

Even if values are input, the setting is ignored.

**(b)** **Switch setting details of each module**

For the switch setting details of each intelligent function module or interrupt module, refer to the manual for the

intelligent function module or interrupt module used.

**(c)** **Setting differences between GX Developer versions**

Set the following type for interrupt modules depending on the version of GX Developer.

       - GX Developer Version 6 (SW6D5C-GPPW-E) or later: "Interrupt"

       - GX Developer Version 5 (SW5D5C-GPPW-E) or earlier: "Intelli."

**(d)** **Enabling the setting**

The switch settings of each intelligent function module or interrupt module will be enabled when:

       - the CPU module is powered off and then on, or

       - the CPU module is reset.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Note6

Note6.2

**Basic** **Process** **Redundant**

The Basic model QCPU, Process CPU and Redundant CPU do not support the use of AnS/A series-compatible input

modules or interrupt modules.

#### 6 - 37

<!-- page: 220 -->
#### 6.11 Monitor Function

**(1)** **Definition**

This function reads program and device data in the CPU module, and intelligent function module status using GX

Developer.

**Table6.11 List of monitor functions and availability**

|Monitor function|Availability||||Reference|
|---|---|---|---|---|---|
|**Monitor function**|**Basic model**<br>**QCPU**|**High Performance**<br>**model QCPU**|**Process CPU**|**Redundant**<br>**CPU**||
|Ladder monitor|||||GX Developer<br>Version 8<br>Operating Manual|
|Device/buffer memory batch monitor||||||
|Entry data monitor||||||
|Device test||||||
|Entry ladder monitor||||||
|Monitor condition setting|||||Section 6.11.1|
|Local device monitor/test|||||Section 6.11.2|
|External input/output forced on/off|*1||||Section 6.11.3|

: Available, : Available with restrictions, : Not available

*1: External input/output can forcibly be turned on/off only by device test.

**(2)** **Monitor request timing and displayed data**

The CPU module processes monitor requests from GX Developer during END processing.

For this reason, the data in the CPU module at the time of END processing will be displayed in GX Developer.

**(3)** **Monitor with monitor condition settings**

By setting the monitor condition in GX Developer during debugging, the program operation status in the CPU

module can be monitored under the specified condition.

Besides, the monitoring status under the specified condition can be held by setting the monitoring stop condition.

**(4)** **Local device monitor**

If multiple programs are executed and local devices are used, data in local devices of each program can also be

monitored.

#### 6 - 38

<!-- page: 221 -->
CHAPTER6 FUNCTIONS

##### 6.11.1Monitor condition setting

Note6.3

This function is used to monitor data in the CPU module under the specified condition.Note7

**(1)** **Monitor condition setting for ladder monitor**

Switch GX Developer into monitor mode.

Select [Online] [Monitor] [Monitor condition setup] to open the Monitor condition screen.

Set the condition as shown below to monitor data on the rising edge of Y70.

Select to use a device as
a monitor condition.

Select to use a step
number as a monitor
condition.

Monitoring starts
when the condition is
established.
(An operation status
when the condition
is established is
displayed.)

**Figure 6.27 Monitor condition setting screen**

#### **1** **2** **3** **4** **5** **6** **7** **8**

Note7

Note6.3

**Basic**

The Basic model QCPU cannnot perform monitor operation under the specified condition.

#### 6 - 39

<!-- page: 222 -->
**(a)** **When only a step number is specified**

Monitor data is collected when the status immediately before execution of the specified step becomes the

specified status.

The following status can be specified.

     - When the operation of the specified step changes from the non-execution status to the execution status:

<-P->

     - When the operation of the specified step changes from the execution status to the non-execution status:

<-F->

     - Always only when the operation of the specified step is in execution: <ON>

     - Always only when the operation of the specified step is in non-execution: <OFF>

     - Always regardless of the status of the operation of the specified step: <Always>

  - If a step between the AND/OR blocks is specified as a monitor condition, monitor data is collected when the status
previous to execution of the specified step is specified by the LD instruction.
The monitor timing depends on the step specified as a monitor condition.
The following shows examples of monitoring when the step 2 is on (Step No. [2] = <ON>).

          - When the step 2 is connected by the AND instruction:

In Figure 6.28, the monitor execution condition is established when both X0 and X1 are on.

Ladder mode List mode

Step 2

0

0 LD XO
1 AND X1
2 AND X2
3 OUT Y2

**Figure 6.28 When the step 2 is connected by the AND instruction**

- When the step 2 is connected in the middle of the AND/OR block:

In Figure 6.29, the monitor execution condition is established when X1 turns on. (The on/off status of X0 does not
affect the establishment of the monitor execution condition.)

Ladder mode List mode

0 LD XO
1 LD X1
2 AND X2
3 OR X3
4 ANB
5 OUT Y20

**Figure 6.29 When the step 2 is connected in the middle of the AND/OR block**

- If the start of a ladder block other than the step 0 is specified for the step number as a detailed condition, monitor

data is collected when the execution status of the instruction immediately before execution becomes the specified
status.
If (Step No. [2] = <ON>) is specified in the following ladder, monitor data is collected when OUT Y10 turns on.

Ladder mode List mode

0 LD XO
1 OUT Y10
2 LD X1
3 OUT Y11

**Figure 6.30 When the start of a ladder block other than the step 0 is specified for the step number**

- Be sure to set the condition of the step set as step No.0 to "Always".

#### 6 - 40

<!-- page: 223 -->
CHAPTER6 FUNCTIONS

**(b)** **When only a device is specified**

Either word device or bit device can be specified.

**1)** **When a word device is specified**

Monitor data is collected when the current value of the specified word device becomes the specified value.

Enter the current value (in decimal or hexadecimal).

**2)** **When a bit device is specified**

Monitor data is collected when the execution status of the specified bit device becomes the specified status.

Select the execution condition (on the rising edge or falling edge).

**(c)** **When a step number and device are specified**

Monitor data is collected when the status previous to execution of the specified status or the status (current

value) of the specified bit device (word device) becomes the specified value.

When "Step No.[100]=<-P->, Word device [D1]=[K5]" is specified as an execution condition, a monitor execution condition is
established on the rising edge of the step 100 and also D1=5.

#### **1** **2** **3** **4** **5** **6** **7** **8**

|X0 M0 Step 100||
|---|---|
|X0<br>M0<br>Step 100||
|~~Y20~~<br>~~INC D1~~|~~Y20~~<br>|

**Figure 6.31 When the rising edge of the step 100 and D1=5 are specified**

The monitor interval of GX Developer depends on the processing speed of GX Developer.
For the monitor execution conditions established at the interval shorter than the monitor interval of GX Developer, monitor is
executed only when the monitor execution condition is established at the monitor timing of GX Developer.

Step No.

M0

X0

D1=5

Monitor timing
(CPU module)

**Figure 6.32 Monitor timing of GX Developer**

#### 6 - 41

<!-- page: 224 -->
**(2)** **Monitor stop condition setting**

Set a monitor stop condition on the screen opened by selecting [Online] [Monitor] [Monitor stop condition

setup].

Set the condition as shown in Figure 6.33 to stop a monitor operation on the rising edged of Y71.

**Figure 6.33 Monitor stop condition screen**

**(a)** **When a device is specified**

Either word device or bit device can be specified.

**1)** **When a word device is specified**

A monitor operation is stopped when the current value of the specified word device becomes the specified

value.

Enter the current value (in decimal, hexadecimal, 16-bit integer, 32-bit integer, or real number).

**2)** **When a bit device is specified**

A monitor operation is stopped when the execution status of the specified bit device becomes the specified

status.

Select the execution condition (on the rising edge or falling edge).

**(b)** **When a step number is specified**

A monitor operation is stopped when the execution status of the step specified as a monitor condition becomes

the specified status.

The following status can be specified.

         - When the operation of the specified step changes from the non-execution status to the execution status:

<-P->

         - When the operation of the specified step changes from the execution status to the non-execution status:

<-F->

         - Always only when the operation of the specified step is in execution: <ON>

        - Always only when the operation of the specified step is in non-execution: <OFF>

         - Always regardless of the status of the operation of the specified step: <Always>

If a step number is not specified, a monitor operation is stopped after END processing of the CPU module.

#### 6 - 42

<!-- page: 225 -->
CHAPTER6 FUNCTIONS

**(3)** **Precautions**

**(a)** **Files to be monitored**

When monitor conditions are set, GX Developer monitors the file displayed on the screen.

Select [Online] {Read from PLC] in GX Developer and read data from the CPU module so that the file name

in the CPU module to be monitored matches the file named displayed on the screen of GX Developer.

**(b)** **No file register setting**

If the file register is monitored when there is no file register used, "FFFFH" is displayed.

**(c)** **Device assignment**

For monitor operation, device assignment in the CPU module and GX Developer must be the same.

**(d)** **Monitoring the buffer memory of an intelligent function module**

When monitoring the buffer memory of an intelligent function module, the scan time increases for the same

reason for execution of the FROM/TO instructions.

**(e)** **Monitoring by multiple users**

When multiple users are performing monitoring at the same time, pay attention to the following.

       - High speed monitor can be performed by increasing 1K step per monitor file of other stations in the system

area when formatting the program memory or setting a parameter in the Boot file tab of the PLC parameter

dialog box.

Up to 15 stations can be set as the station monitor file, but the program space will be reduced.

       - If the monitor condition or monitor stop condition is set, only one user can perform monitoring.

**(f)** **Setting a monitor stop condition**

A monitor stop condition can be set only in the ladder monitor.

**(g)** **Specifying the same device as a condition**

When specifying the same device as a monitor condition or monitor stop condition, set the on/off status as well.

**(h)** **Specifying a step number as a monitor condition**

If an instruction in the specified step is not executed in such cases described below, the monitor condition will

not be established.

       - The specified step is skipped with the CJ, SCJ, or JMP instruction.

       - The specified step is the END instruction and never be executed because the FEND instruction also exists

in the program.

#### 6 - 43

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 226 -->
**(i)** **During monitor condition registration**

Do not reset the CPU module while monitoring conditions are being registered.

**(j)** **Monitor operation with monitor condition setting**

When monitor operation with monitor condition setting is performed, other applications on the same personal

computer cannot execute any online function using the same route for the monitor operation. The following

applications must be noted.

     - GX Developer

     - Application using MX Component

     - MX Sheet

If any online function is executed by other applications using the same route for the monitor operation, the

following situations may occur.

     - No response is returned from the CPU module for the online function executed. (An online communication

function time-out occurs.)

     - The CPU module detects an error (error code: 4109) for the online function executed.

     - Even when the monitor condition is established in the CPU module, monitoring results cannot be updated

for the monitor operation with monitor condition setting.

#### 6 - 44

<!-- page: 227 -->
CHAPTER6 FUNCTIONS

##### 6.11.2Local device monitor/test

Note6.4

monitored by GX Developer.Note8

**(1)** **Monitoring a local device**

Table6.12 shows the monitor operation when the CPU module executes three programs "A", "B", and "C" and D0

to D99 are set as a local device.

(Three programs are to be executed in the order of A B C (END processing) A B....)

**Table6.12 Data displayed when three programs are executed**

*1: When "Not used" has been set for "Local device" in "File usability setting" of the Program tab of the PLC parameter dialog
box, the D0 value after execution of the specified program is monitored.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Note8

Note6.4

**Basic**

For the Basic model QCPU, there is no conceptual distinction between the global and local devices. Monitor settings

for local devices are not necessary.

#### 6 - 45

<!-- page: 228 -->
6 - 46
When local devices are set to be monitored and the program "B" is displayed for monitoring, the local device(s)
used in the program "B" can be monitored.
Figure 6.34 Local device monitor example
GX Developer
Local devices are set to be
monitored and the
program "B" is monitored.
The local device data of the
program B is displayed.
(Example)
If D0 to D99 are set as a local device,
D0=4 is displayed when X10 is on and
D99=8 is displayed when X11 is on.
X0
X1
X10
X11
X20
X21
MOVP K2 DO
MOVP K3 D99
MOVP K4 DO
MOVP K8 D99
MOVP K3 DO
MOVP K6 D99
Program: A
Program: B
Program: C
CPU module
Program execution (A    B    C)

<!-- page: 229 -->
CHAPTER6 FUNCTIONS

**(2)** **Monitoring procedure**

The following shows the local device monitoring procedure.

Switching to the
monitor mode

Setting of the local
device monitor

Select [Local device monitor] from the monitor window.

**Figure 6.35 Local device monitoring procedure**

**(3)** **Precautions**

**(a)** **Local devices that can be monitored/tested by a single GX Developer**

A single GX Developer can monitor or test local devices in one program at a time.

Local devices in multiple programs cannot be monitored or tested simultaneously.

**(b)** **Number of programs that can be monitored/tested**

Local devices in 16 programs can be monitored or tested simultaneously from multiple GX Developers

connected to the RS-232 interface of the CPU module or the serial communication module.

**(c)** **Monitoring local devices in a stand-by type program**

When local devices in a stand-by type program are monitored, data in local devices are saved and restored.

**(d)** **Monitoring local devices in a fixed scan execution type program**

When local devices in a fixed scan execution type program are monitored, data in local devices cannot be

acquired and "0" is displayed.

#### 6 - 47

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 230 -->
##### 6.11.3External input/output forced on/off

Note6.5

The external input/output can forcibly be turned on/off on the screen opened by selecting [Online] [Debug]

[Forced input output registration/cancellation] in GX Developer.Note9

The information registered for forced on/off can be cancelled by an operation from GX Developer.

**Figure 6.36 Forced input output registration/cancellation screen**

**(1)** **Input/output operation when a forced on/off operation is performed**

There are three kinds of forced on/off operations: forced on ("Set forced ON"), forced off ("Set forced OFF"), and

forced on/off cancellation ("Cancel it").

Table6.13 shows the CPU module operation when a forced on/off operation is performed.

**Table6.13 Input/output operation when a forced on/off operation is performed**

*1: When the Redundant CPU modules in redundant systems are in backup mode, output (Y) of the standby system CPU
module cannot forcibly be turned on/off.

Note9

Note6.5

#### 6 - 48

**Universal**

When performing an external input/output forced on/off operation for the Q02UCPU, Q03UDCPU, Q04UDHCPU,

Q06UDHCPU, Q13UDHCPU, or Q26UDHCPU, check the versions of the CPU module and GX Developer. (

Appendix 2.2)

<!-- page: 231 -->
CHAPTER6 FUNCTIONS

Figure 6.37 shows the input/output operation when a forced on/off operation is performed.

#### **1** **2** **3** **4** **5** **6** **7** **8**

**Figure 6.37 Input/output operation when a forced on/off operation is performed**

**(2)** **Specifications**

**(a)** **CPU module status where input/output can forcibly be turned on/off**

Forced on/off can be registered regardless of the operating status (RUN/STOP) of the CPU module.

Note, however, that only input can be forcibly turned on/off during a stop error.

The CPU module outputs on/off data only to Y device.

When the systems are switched in the redundant system, the new control system CPU module continues the forced on/off
operation using the data registered in the old control system CPU module.

**(b)** **Registerable devices**

Forced on/of can be registered as many as the number of I/O device points in the CPU module.

**(c)** **Target input/output**

The following input/output are targeted for a forced on/off operation.

       - Input (X) and output (Y) of modules mounted on the base unit

       - Input (X) and output (Y) of the CPU module to be refreshed from LX/LY of a CC-Link IE Controller Network

or MELSECNET/H module

       - Input (X) and output (Y) of the CPU module to be refreshed from RX/RY of a CC-Link module

When forcibly turning on/off the devices outside the above refresh ranges (for example, empty slots), only

input/output in the CPU module device memory are turned on/off and the results are not output externally.

#### 6 - 49

<!-- page: 232 -->
In multiple CPU systems, inputs and outputs of control modules can forcibly turned on/off.
Even when inputs and outputs of non-control modules are registered for forced on/off, the input/output devices in other CPU
modules and inputs and outputs of modules controlled by other CPU modules cannot be forcibly turned on/off. (The input/
output devices in the host CPU module can forcibly turned on/off.)

**(d)** **Cancelling on/off registration data**

The registered forced ON/OFF data can be canceled by GX Developer.

Once the registered data is canceled, the status of the forced on/off registered devices will be as follows.

**Table6.14 Status of devices after forced on/off registration data is canceled**

|Forced on/off registered device||Sequence program operations<br>(on/off) performed|Sequence program operations<br>(on/off) not performed|
|---|---|---|---|
|Input|Input from modules mounted on the base unit|Uses the on/off status input from modules.||
|Input|Input of the CPU module to be refreshed from LX<br>of a CC-Link IE Controller Network or<br>MELSECNET/H module|Used the on/off status refreshed via CC-Link IE Controller Network or<br>MELSECNET/H.||
|Input|Input of the CPU module to be refreshed from<br>RX of a CC-Link module|Uses the on/off status refreshed via CC-Link.||
|Input|Input other than above (outside of the refresh<br>range)|Uses the results of sequence<br>program operations.|Holds the forced on/off status.|
|Output|Output from modules mounted on the base unit|Outputs the results of sequence<br>program operations.|Holds the registered on/off status.|
|Output|Output of the CPU module to be refreshed from<br>LY of a CC-Link IE Controller Network or<br>MELSECNET/H module|||
|Output|Output of the CPU module to be refreshed from<br>RY of a CC-Link module|||
|Output|Output other than above (outside of the refresh<br>range)|Outputs the results of sequence<br>program operations. (The results<br>are not output externally.)|Holds the forced on/off status.|

#### 6 - 50

Forced on/off setting can be cleared by:

 - powering off and then on the CPU module,

 - resetting the CPU module by the RUN/STOP/RESET switch, or

 - resetting the CPU module by the remote RESET operation.

<!-- page: 233 -->
CHAPTER6 FUNCTIONS

**(e)** **External input/output forced on/off timing**

Table6.15 shows the external input/output forced on/off timing.

**Table6.15 Forced on/off timing**

|Refresh area|Input|Output|
|---|---|---|
|Input and output of modules<br>mounted on the base unit|• During END processing (input refresh)<br>• At execution of the COM instruction (input refresh)<br>• At execution of an instruction using direct access<br>input (DX) (LD, LDI, AND, ANI, OR, ORI, LDP, LDF,<br>ANDP, ANDF, ORP, ORF)<br>• At execution of the RFS or MTR instruction<br>• At execution of an instruction used for a system<br>interrupt (UDCNT1, UDCNT2, SPD)|• During END processing (output refresh)<br>• At execution of the COM instruction (output<br>refresh)<br>• At execution of an instruction using direct access<br>input (DX) (OUT, SET, DELTA, RST, PLS, PLF,<br>FF, MC, SFT)<br>• At execution of the RFS or MTR instruction<br>• At execution of an instruction used for a system<br>interrupt (PLSY, PWM)|
|Input and output of the CPU<br>module to be refreshed from<br>LX/LY of a CC-Link IE<br>Controller Network or<br>MELSECNET/H module|• During END processing (refresh via CC-Link IE Controller Network or MELSECNET/H)<br>• At execution of the COM instruction<br>• At execution of the ZCOM instruction||
|Input and output of the CPU<br>module to be refreshed from<br>RX/RY of a CC-Link module|• During END processing (auto refresh)<br>• At execution of the COM instruction (auto refresh)<br>• At execution of the ZCOM instruction (auto refresh)||

**(f)** **Number of registerable devices**

Forced on/off can be registered for 32 devices in total.

**(g)** **When output Y contact is used in a sequence program**

On/off operations in a sequence program are given priority.

**(h)** **Checking forced on/off registration status**

Forced on/off execution status can be checked by:

     - reading the forced on/off registration status by GX Developer,

     - flashing of the MODE LED (green), (The MODE LED flashes in green when at least one forced on/off is

registered.) or

     - the on status of the 1st bit in SD840 (Debug function usage).

**(i)** **Forcibly turning input or output on/off from multiple GX Developers**

Forced on/off can be registered to a single CPU module from multiple GX Developers connected via network.

In this case, the last registration will be effective.

For this reason, the forced on/off status which is different from the status actually registered in the CPU module

may be displayed on the screen of GX Developer that registered forced on/off earlier.

When the forced on/off registration is performed from multiple GX Developers, click the "Update status" button

to update the registered data and execute the function.

#### 6 - 51

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 234 -->
**(3)** **Operating procedure**

Operating procedure is described below.

      - To register forced on/off for a device, select [Online] [Debug] [Forced input output registration/

cancellation] in GX Developer.

      - On the screen opened, specify a device and click the "Set forced ON" or "Set forced OFF" button.

5)
1)

4)

2)

3)

6)

**Figure 6.38 Forced input output registration/cancellation screen**

**Table6.16 Items on the Forced input output registration/cancellation screen**

|No.|Item|Description|
|---|---|---|
|1)|Device|Select the I/O number for which forced on/off is to be registered or cancelled.|
|2)|Registration status display<br>area|Displays the forced on/off registration status.|
|3)|Update status|Reads the forced on/off registration status from the CPU module.|
|4)|Set forced ON/OFF|Registers forced on/off for a device specified.|
|5)|Cancel it|Cancels forced on/off registered for the device specified.|
|6)|Clear all|Cancels all forced on/off registration.|

#### 6 - 52

<!-- page: 235 -->
CHAPTER6 FUNCTIONS

**(4)** **Precautions in a redundant system where the Redundant CPU is used**

**(a)** **CPU module for which forced on/off is registered or cancelled**

In redundant systems, register or cancel forced on/off for the control system CPU module. (Forced on/off

cannot be registered or cancelled for the CPU modules in both systems individually.)

After the systems are switched, register or cancel forced on/off for the CPU module in the new control system

(the system that was switched from the standby system to the control system).

If forced on/off is registered or cancelled for the standby system CPU module, an error (error code: 4240H)

occurs.

**(b)** **When the CPU modules are in separate mode**

When the control system CPU module is powered off and then on or reset, the registered forced on/off is

cancelled.

Input and output operations of the CPU module after cancellation will be the same as those described for

"Forced on/off cancellation (no operation)" in Table6.13.

Note that the output operation of the module on the MELSECNET/H remote I/O station will be as follows.

**1)** **While the CPU module is powered off or reset**

The CPU module holds the output status in the control system.

**2)** **When the CPU module is powered off and then on or reset**

The CPU module outputs the results of sequence program operations. (Same operation for "Forced on/off

cancellation (no operation).)

#### 6 - 53

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 236 -->
#### 6.12 Writing Programs While CPU Module is in RUN Status

There are two ways of writing programs in the RUN status.

For online change in the Redundant CPU system (order of writing to the control system and standby system and enable/
disable setting of execution of tracking transfer during online change), refer to the following.

QnPRHCPU User's Manual (Redundant System)

##### 6.12.1Online change (ladder mode)

**(1)** **Definition**

This function writes programs to the CPU module in the RUN status.

This function enables the program to be changed without stopping the program operation in the CPU module.

||X0 X2|
|---|---|
||X0<br>X2<br>|
||X1|
||<br>X3 X4|
||X5|
|~~END~~||

Change a program with GX Developer and
write it to the CPU module in the RUN status.

GX Developer

**Figure 6.39 Outline of online change (ladder mode)**

#### 6 - 54

<!-- page: 237 -->
CHAPTER6 FUNCTIONS

This function also can write programs by GX Developer connected to another station on the network.

#### **1** **2** **3** **4** **5** **6** **7** **8**

write it to the CPU module in the RUN status.

**Figure 6.40 Outline of online change via network**

**(2)** **Memory for online change**

Online change can be performed to the program memory only.

**(3)** **Number of steps that can be batch-written by online change**

Up to 512 steps can be batch-written.

#### 6 - 55

<!-- page: 238 -->
**(4) Execution timing in low-speed execution type program** Note6.6 **Note10**

In the low-speed execution type program, data are written in the RUN status at END processing in the scan

following the scan where execution of all the programs are completed.

Note that the execution of the programs is suspended during online change.

1) 2) 3)

4)

1 scan 1 scan 1 scan 1 scan

**Figure 6.41 Online change at execution of low-speed execution type program**

1): Online change command of scan execution type program

2): Online change execution of scan execution type program

3): Online change command of low-speed execution type program

4): Online change execution of low-speed execution type program

**(5)** **Online change during execution of the PLOADP, PUNLOADP, or PSWAPP**

**instruction** Note6.7

Online change is suspended until execution of these instructions are completed.

If any of the instructions is executed during online change, the processing does not start until the online change is

completed.

Note10

Note6.6

Note6.7

#### 6 - 56

**Basic** **Redundant**

For the Basic model QCPU and Redundant CPU, the low-speed execution type program cannot be used.

**Basic** **Redundant**

The Basic model QCPU and Redundant CPU cannot change a program file in the RUN status with the PLOAP,

PUNLOADP, or PSWAPP instruction.

<!-- page: 239 -->
CHAPTER6 FUNCTIONS

**(6)** **Changing the reserved area for online change**

A program file has an area designated as reserved area for online change to support the online change that

changes program file size.

The following provides precautions when changing the size of reserved area for online change.

**(a)** **Size of a program file**

The size of a program file is addition of created program size and reserved area for online change.

**(b)** **When program file size is increased from the secured capacity**

If the size secured for the program file (size including reserved area for online change) is exceeded after a

program is written in the RUN status, the reserved area for online change can be re-set before the writing if the

user memory area has space.

**(c)** **Increase in the scan time**

The scan time is increased when reserved area for online change is re-set when programs are written in the

RUN status.

For increase in the scan time, refer to Section 10.1.3.

**(7)** **Instructions that do not operate normally when programs are written to the**

**CPU module in the RUN status**

Refer to Section 6.12.3(2).

#### 6 - 57

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 240 -->
##### 6.12.2Online change (files)

**(1)** **Definition**

Note6.8

This function batch-writes files shown in Table6.17 to the CPU module in the RUN status by online operation from

GX Developer.Note11

**Table6.17 Files that can be written to the CPU module in the RUN status**

|File type|Memory<br>CPU module built-in memory<br>(RAM|||card<br>Memory card (ROM)<br>)||
|---|---|---|---|---|---|
|**File type**|**Program memory**|**Standard**<br>**RAM**|**Standard**<br>**ROM**<br>**SRAM**|** card**<br>**Flash card**|**ATA card**|
|Parameter||||||
|Intelligent function module<br>parameter||||||
|Program||||||
|Device comment|||*1<br>*1||*1|
|Initial device value||||||
|File register||*1||||
|Local device||||||
|Sampling trace file||||||
|Programmable controller user<br>data||||||

: Can be written. : Partially restricted. : Cannot be written.

*1: The file can be written if not being accessed by a sequence program.

Note11

Note6.8

#### 6 - 58

**Figure 6.42 Outline of online change (files)**

**Basic**

The Basic model QCPU does not support the online change (files) function.

<!-- page: 241 -->
CHAPTER6 FUNCTIONS

**(2)** **Availability**

Table6.18 shows whether online change (files) can be performed or not depending on memory area.

**Table6.18 Execution of online change (files) depending on memory status**

*1: When "Trailing edge instructions are not executed" is selected in "Instruction operational settings for online change/file
online change" in the Options tab of GX Developer, if the program file to be written contains the fall instruction, it cannot be
written in the RUN status.
Note when a program to be written is a SFC program, even if the program file to be written contains the fall instruction, it
can be written in the RUN status.
(For operation when "Trailing edge instructions are not executed" is selected, refer to Section 6.12.3.)

**(3)** **Increase in the scan time**

The scan time increases when a program file is written to the CPU module in the RUN status.

For increase in the scan time, refer to Section 10.1.3.

**(4)** **When a file is accessed by a sequence program instruction**

An instruction in a program cannot access to the file being written to the CPU module in the RUN status.

If doing so, the instruction will not be executed.

The relevant instructions are as follows:

      - PLOADP instruction

      - PUNLOADP instruction

      - PSWAPP instruction

**(5)** **Online change (files) from multiple locations**

Do not simultaneously write files to one CPU module in the RUN status from multiple locations.

Doing so may delete program files.

**(6)** **Online change (files) of SFC programs** Note6.9 **Note12**

SFC programs cannot be written in units of files to the CPU module in the RUN status.

**(7)** **Instructions that do not operate normally when files are written to the CPU**

**module in the RUN status**

Refer to Section 6.12.3(2).

#### **1** **2** **3** **4** **5** **6** **7** **8**

Note12

Note6.9

**performanceHigh** **Process**

When writing a SFC program file in the RUN status to the High Performance model QCPU or Process CPU, check the

#### 6 - 59

<!-- page: 242 -->
##### 6.12.3Precautions for online change

The following shows precautions for online change.

**(1)** **Online change during boot operation**

The status of a boot source program when data are written in the RUN status during boot operation depends on

the CPU module and boot source memory used.

**Table6.19 Status of boot source program when data are written in the RUN status**

Memory card

||Basic model QCPU|High Performance<br>model QCPU|Process CPU|
|---|---|---|---|
||Not changed*2|||
|• SRAM card<br>• ATA card|-|Changed*1||
|Flash card|-|Not changed*2||

*1: Clicking "Yes" in the following message box changes a boot source program.
In this case, the online change processing takes time.

Clicking "No" does not change a boot source program.
Before powering off or resetting the CPU module after online change, write data in the program memory to the standard ROM or memory
card.
*2: Before powering off or resetting the CPU module after online change, write data in the program memory to the standard ROM or memory
card.
*3: When a boot source memory is the standard ROM or Flash card, files in the boot source are deleted and replaced by the ones in the
program memory.
Configure setting in the Boot file tab of the PLC parameter dialog box so that the files in the boot source memory are to be transferred to
the program memory.

#### 6 - 60

<!-- page: 243 -->
CHAPTER6 FUNCTIONS

**(2)** **Instructions do not operate normally during online change**

If the following instructions are executed during online change, they do not operate normally.

     - Fall instruction

     - Rise instruction

     - SCJ instruction

     - STMR instruction

**(a)** **Fall instruction**

The fall instruction within the program targeted for online change will be executed even though the execution

condition of the instruction (off on) is not met at the completion of online change.

To prevent the fall instruction from being executed during online change, refer to POINT in this section.

Completion of

#### **1** **2** **3** **4** **5** **6** **7** **8**

XO

[ PLF MO ]

END

0 A END 0 A END 0

X0 status

XO

OFF  OFF

ON

OFF

ON

MO

OFF

XO

ON  ON

ON

OFF

ON

MO

OFF

ON

XO

OFF

ON  OFF

ON

MO

OFF

1 scan The fall in even if the exe

**Figure 6.43 Operation of the fall instruction**

The corresponding fall instructions are LDF, ANDF, ORF, MEF, PLF, FCALLP, and EFCALLP.

#### 6 - 61

<!-- page: 244 -->
**(b)** **Rise instruction**

The rise instruction within the program targeted for online change will not be executed even though the

execution condition of the instruction (off on) is met at the completion of online change.

Completion of

XO

[ PLS MO ]

X0 status

XO

OFF  OFF

MO

XO

ON  ON

MO

XO

ON

OFF

ON

OFF

ON

ON

ON

OFF

OFF

|END 0 A|END 0 A A|END 0 A|
|---|---|---|
||1 scan||
|||The rise i<br>if the exe|

**Figure 6.44 Operation of the rise instruction**

ON  OFF

MO

The corresponding rise instructions are PLS and P.

**(c)** **SCJ instruction**

When the SCJ instruction is used within the program targeted for online change and the execution condition of

the instruction is on at the completion of online change, the program jumps to the specified pointer without

waiting for one scan.

Completion of

[ SCJ PO ]

X0 status

XO

ON

OFF

OFF  OFF

SCJ

ON

XO

OFF

ON  ON

SCJ

ON

XO

ON  OFF

OFF

Jumps to the specified pointer.

Jumps to the specified pointer.

|END 0 A|END 0 A A|END 0 A|
|---|---|---|
||1 scan||
|Jumps to th<br> <br>|||

**Figure 6.45 Operation of the SCJ instruction**

SCJ

#### 6 - 62

<!-- page: 245 -->
CHAPTER6 FUNCTIONS

**(d)** **STMR instruction**

Note that when the STMR instruction is used in the program targeted for online change, the instruction is

executed.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Adding M10 online

The STMR instruction will be executed because
the data in the ladder block has been changed online.

STMR T0 K10 M100

STMR T1 K10 M200

Completion of online change

M10

The STMR instruction will not be executed because the data
in the ladder block has not been changed online.

STMR T0 K10 M100

STMR T1 K10 M200

0 END 0

M0

M10

M20

1

2

|ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br> n<br> n|1 scan||
|---|---|---|
|ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br> n<br> n|||
|ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br> n<br> n|||
|ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br> n<br> n|||
|ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br> n<br> n|The instruction is exec<br>and the M10 status is o|uted even if the M0 status is off<br>   ff.|
|ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br> n<br> n|||
|ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br>ON<br>OFF<br> n<br> n|The instruction is not e|xecuted.|

**Figure 6.46 Operation of the STMR instruction**

#### 6 - 63

<!-- page: 246 -->
To avoid execution of the fall instruction even when the execution condition (on off) is not met after data are written to the
CPU module in the RUN status, select "Trailing edge instructions are not executed" in the Options screen in GX Developer.

Note6.10Note13
The fall instruction whose execution condition is off is executed by default.

Selecting this option avoids
execution of the fall instruction
whose execution condition is "off".

**Figure 6.47 Options screen**

Figure 6.48 shows operations of the fall instruction depending on the setting of "Trailing edge instructions are not executed"
in GX Developer.

Completion of

XO

[ PLF MO ]

XO

[ PLF MO ]

Completion of

online change

XO

ON

OFF

ON

OFF

ON

OFF

END

0 A END 0 A END 0

The fall instruction is not executed
when the timing of completion of
online change and execution
condition of on  off are met.

X0 status

ON

OFF

ON

OFF

ON

OFF

X0 status

XO

OFF  OFF

MO

OFF  OFF

MO

XO

XO

ON  OFF
ON

MO

OFF

1 scan The fall i even if the exe

(a) Operation when deselecting "Trailing

edge instructions are not executed"

ON  OFF
ON

END END END 0 0 0 A A 1 scan The ris execute conditio

(b) Operation when "Trailing edge instructions are not executed" is checked.

MO

OFF

Note13

Note6.10

#### 6 - 64

**Figure 6.48 Operation comparison of the fall instruction**

**Basic** **performanceHigh** **Process** **Redundant**

The Basic model QCPU does not support the selection function whether to execute the fall instruction during online

change.

To use the selection function for the High Performance model QCPU, Process CPU, or Redundant CPU, check the

<!-- page: 247 -->
CHAPTER6 FUNCTIONS

#### 6.13 Execution Time Measurement

**(1)** **Definition**

This function displays the processing time of the program being executed.

**(2)** **Application and types**

This function can be used to know the effect of processing time of each program on the total scan time when the

system is adjusted.

There are following three types.

##### 6.13.1Program monitor list

**(1)** **Definition**

This function displays the processing time of the program being executed.

The scan time, number of execution times, and processing time by item can be displayed for each program.

**(2)** **Execution**

Selecting [Online] [Monitor] [Program monitor list] displays the Program monitor list screen. [*1]

Figure 6.49 shows an example of executing the program monitor list.

(b)

(a)

(c)

**Figure 6.49 Program monitor list screen**

*1: During execution of a fixed scan execution type program, the scan time of the fixed scan execution type program is not
displayed.
"-" is displayed in the Scan time column.

#### 6 - 65

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 248 -->
**(a)** **Total Scan Time**

The monitoring time set in "WDT (Watchdog timer) setting" of the PLC RAS tab of the PLC parameter dialog

box and total scan time for each program type during execution by the CPU module are displayed.

**1)** **Monitor time**

The monitoring time of each program is displayed.

If the scan time exceeds this time, the CPU module detects "WDT ERROR".

**2)** **Sum of scan time**

The total time of each item in "Scan execution part, detailed scan time" is displayed.

When constant scan time is set, the constant scan time is displayed.

**(b)** **Scan execution part, detailed scan time**

The details of the scan time are displayed.

**1)** **Program**

The total execution time of the scan execution type program is displayed.

**2)** **END operation time**

The END processing time is displayed.

**3)** **Low speed program**

      - High Performance model QCPU and Process CPU

The total execution time of a low-speed execution type program, or when the constant scan time is set,

the total execution time of a low-speed execution type program and constant scan is displayed.

      - Basic model QCPU and Redundant CPU

Since a low-speed execution type program is not used "0.000" is displayed.

**4)** **Constant waiting**

The constant scan waiting time is displayed when the constant scan time is set.

**(c)** **Execution status of each program**

The execution status of a program selected at the program tab of the PLC parameter dialog box is displayed.

**1)** **Program**

The program name is displayed in the order set in the PLC parameter dialog box.

**2)** **Execution**

The program type set in the PLC parameter dialog box is displayed.

**3)** **Scan time**

The actual scan time (current value) is displayed.

When a program is in stop (standby) status, the scan time is displayed as 0.000 ms.

**4)** **Execute count**

The number of execution times of programs before monitoring is displayed, setting the measurement start as

"0". The number of execution times is displayed up to 65535 and returns to 0 when the 65536 is measured.

The execution times is held even when the program is stopped.

#### 6 - 66

<!-- page: 249 -->
CHAPTER6 FUNCTIONS

When the POFF instruction is executed, a non-execution processing is performed for one scan. The number of execution
times displayed is the addition of the execution times of the non-execution processing.

For details of the POFF instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

**(3)** **Program start** Note6.11 **Note14**

program screen.

(a)

(b)

**Figure 6.50 Startup program screen**

**(a)** **Program name**

Select a program set in the Program tab of the PLC parameter dialog box.

A program name cannot be entered as desired.

**(b)** **Startup mode**

Set any of the following programs as a start-up program for a stand-by type program.

       - "Scan execution": Scan execution type program

       - "Low speed execution": Low-speed execution type program Note6.12

       - "Fixed scan execution": Fixed scan execution type program

The value set in the Program tab of the PLC parameter dialog box is displayed as the default value of fixed

scan execution type program.

The unit can be selected from ms or s.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Note14

Note6.11

Note6.12

**Basic**

The Basic model QCPU does not support program start from the Program monitor list screen.

**Redundant**

Since the Redundant CPU does not support the use of low-speed execution type programs, "Low speed execution"

cannot be selected in “Startup mode”.

#### 6 - 67

<!-- page: 250 -->
**(4)** **Program stop** Note6.13 **Note15**

Stop program screen.

(a)

(b)

**Figure 6.51 Stop program screen**

**(a)** **Program name**

Select a program set in the Program tab of the PLC parameter dialog box.

A program name cannot be entered as desired.

**(b)** **Stop mode**

Executing "After stop, output stop" to the following programs operates as follows.

       - Scan execution type program

Outputs are turned off (non-execution) in the next scan.

The program enters the standby status after the next scan (This operation is the same when the POFF

instruction is executed).

       - Low-speed execution type program

The low-speed execution type program is suspended and outputs are turned off in the next scan.

The program enters the standby status after the next scan (This operation is the same when the POFF

instruction is executed).

     - Stand-by type program

The program is not executed (This operation is the same when the POFF instruction is executed).

Therefore, "Execute count" is not increased by 1.

Even if "After stop, output stop" is executed, the output may not turn off depending on an instruction.
For details, refer to the section for the POFF instruction in the following.

MELSEC-Q/L Programming Manual (Common Instruction)

Note15

Note6.13

#### 6 - 68

**Basic**

The Basic model QCPU does not support program stop from the program monitor list screen.

<!-- page: 251 -->
CHAPTER6 FUNCTIONS

##### 6.13.2Interrupt program monitor list

**(1)** **Definition**

This function displays the number of executions of an interrupt program.

This function is used to check the execution status of the interrupt program.

**(2)** **Execution**

Selecting [Online] [Monitor] [Interrupt program monitor list] of GX Developer opens the Interrupt program

monitor list screen.

Figure 6.52 shows an execution example of the interrupt program monitor list.

(b)

(a)

**Figure 6.52 Interrupt program monitor list screen**

**(a)** **Execute count**

The number of executions of an interrupt program is displayed.

This function starts counting after the CPU module is in the RUN status.

When the counting reaches 65536 times, it is reset to 0.

**(b)** **Common comment**

Device comments created to an interrupt pointer are displayed.

#### 6 - 69

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 252 -->
##### 6.13.3Scan time measurement Note6.14 Note16

**(1)** **Definition**

This function displays the processing time of set program section during ladder monitoring.

The time required for the subroutine and interrupt programs can be measured.

**(2)** **Range specification of scan time measurement**

There are following two types for specifying a scan time measurement range.

           - Setting on the ladder monitor screen

           - Setting on the scan time measurement screen

**(3)** **When the subroutine program call instruction is in the measurement range**

When the subroutine program call instruction (CALL) is in the range of scan time measurement, the scan time

includes the time required for processing a subroutine program.

Measurement range

Main
program

Subroutine
program

Measurement range

**Figure 6.53 When subroutine program is in measurement range**

**(4)** **When interrupt programs/fixed scan execution type programs are executed in**

**the scan time measurement range**

The execution time of interrupt programs and fixed scan execution type programs are added.

Note16

Note6.14

#### 6 - 70

**Basic**

The Basic model QCPU does not support the scan time measurement.

<!-- page: 253 -->
CHAPTER6 FUNCTIONS

**(5)** **Execution**

Measure the scan time by the following procedure.

     - Display the start of the ladder program where scan time is measured in GX Developer and set the monitor

mode.

     - Select [Online] [Monitor] [Scan time measurement] to open the Scan time measurement screen.

#### **1** **2** **3** **4** **5** **6** **7** **8**

- Enter the start and end steps and click the Start button.

Example

When the start step is 52 and the end step is 105

**Figure 6.54 Scan time measurement screen**

When displaying the Scan time measurement screen after specifying the scan time measurement rage in the monitor
mode, the start and end steps are set in the specified range.
To specify the range, press the "Shift" key and click the mouse. (The specified part is inverted).

**Figure 6.55 Measurement range specification**

#### 6 - 71

<!-- page: 254 -->
**(6)** **Precautions**

**(a)** **Measurement range setting**

Set the measurement range so that "Start step < End step" is satisfied.

**(b)** **Minimum unit of measurement time**

The minimum unit of measurement time is 0.100ms.

If the measurement time is less than 0.100ms, 0.000ms is displayed.

**(c)** **When between the FOR and NEXT instructions is specified**

The execution time of one scan between the specified steps is displayed.

**(d)** **When scan time cannot be measured**

Scan time cannot be updated on the Scan time measurement screen in the following cases.

       - When the branch instruction is specified the to end step

Example

The JMP instruction is specified to the end step.

0

3

5

7

P0 10

- When only the start step is executed

Example

The specified end step is not executed by the JMP instruction.

#### 6 - 72

<!-- page: 255 -->
CHAPTER6 FUNCTIONS

- When the end step is executed before the start step

#### **1** **2** **3** **4** **5** **6** **7** **8**

Example

The start step is specified as the next step of the CALL instruction and the end step is

specified in a subroutine program executed by the CALL instruction.

- When the start step is executed continuously

Example

Only the start step is specified between the FOR and NEXT instructions.

- When the end step is specified the IRET instruction, the FEND instruction, the BREAK instruction, or the

RET instruction

Example

When the end step is specified the IRET instruction on an interrupt program by I31.

I31

When the scan time in an
interrupt program is measured,
do not specify the IRET
instruction for the end step.

0

1

3

4

7

10

12

13

|End step: 12||
|---|---|
||IRET|

#### 6 - 73

<!-- page: 256 -->
#### 6.14 Sampling Trace Function

**(1)** **Definition**

Note6.15

This function samples the data of the specified device at a preset timing and at a preset interval (sampling cycle),

and then stores the trace results in the sampling trace file.Note17

**(2)** **Application**

This function is useful to check the change of the device data used in the program during debugging at a preset

timing.

In addition, this function is used to read the device data at trigger condition establishment.

**(3)** **Sampling trace file**

This file stores the trace setting necessary for executing the function and trace results.

  - When storing a sampling trace file in the standard RAM, check the versions of the CPU module and GX Developer.

Note17

Note6.15

#### 6 - 74

**Basic**

The Basic model QCPU does not support the sampling trace function.

<!-- page: 257 -->
CHAPTER6 FUNCTIONS

**(4)** **Sampling trace operation**

**(a)** **Operation of the CPU module**

When a sampling trace trigger is issued by GX Developer, the CPU module executes traces for the preset

number of times.

The sampling trace area can store data up to 60K bytes.

The number of traces will be a value of which the number of bytes for the sampling trace area divided by the

number of bytes of the specified device (N1 + N2 + N3 + word device points 2 + (bit device points/16)

2). [*1 *2]

*1: Round up the result of "bit device points/16" in the expression to the right of the decimal point.
*2: Add the following values to N1 to N3 according to the items selected under the trace additional information of the trace
condition setting.

      - N1: When "Time(sec)" is selected, add "4".

      - N2: When "Step no." is selected, add "10".

      - N3: When "Program name" is selected, add "8".

CPU module

#### **1** **2** **3** **4** **5** **6** **7** **8**

1st trace data 2nd trace data 3rd trace data 4th trace data 5th trace data 6th trace data (n-1)th trace data n th trace data

**Figure 6.56 Sampling trace operation**

*3: When the trigger is issued, the CPU module samples data for the preset number of times and latches the data in the
sampling trace area.

#### 6 - 75

<!-- page: 258 -->
**(b)** **Operation of the special relay**

**1)** **When the sampling trace is executed normally**

The execution status of the sampling trace can be checked in the special relay listed in Table6.20.

**Table6.20 Execution status of the sampling trace**

|Number|Name|Description|
|---|---|---|
|SM800|Trace preparation|Turns on when the trace setting in GX Developer is written to the CPU module.<br>The relay is used to check the sampling trace enable status.|
|SM801|Trace start|Turns on when the sampling trace is started.|
|SM802|Trace execution in<br>progress|Turns on during sampling trace execution.<br>The relay is used to check the sampling trace execution status.|
|SM803|Trace trigger|A trigger turns on upon the status change of the relay (off <br> on).|
|SM804|After trace trigger|Turns on when any of the following condition is established.<br>• A trigger is issued by GX Developer.<br>• The TRACE instruction is executed.<br>• SM803 turns on.<br>• Detailed setting (Device and Step No.)<br>The relay is used to check the trigger condition establishment status.|
|SM805|Trace completed|Turns on when the sampling trace is completed.|
|SM826|Trace error|Turns on when an error occurs during sampling trace execution.|

Figure 6.57 shows the operation flow chart of the special relay for sampling trace execution.

Trace start requested

Trigger condition
established Trace completed

SM80

|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|Total number of traces|Number of traces after trigger|
|---|---|---|
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||
|1<br> start)<br>2<br> execution in progress)<br>3<br> trigger)<br>4<br> trace trigger)<br>5<br> <br> ready)|||

**Figure 6.57 Operation flow chart of the special relay (for sampling trace execution)**

#### 6 - 76

<!-- page: 259 -->
CHAPTER6 FUNCTIONS

**2)** **When the sampling trace is interrupted**

If SM801 (Trace start) is turned off during sampling trace, execution of the sampling trace will be interrupted.

When the sampling trace is interrupted, the trace count is cleared.

The sampling trace restarts by turning on SM801.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Trigger
executed

SM801 SM801 Trigger

off on executed

off

*1 SM801

Trace
completed

on

|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>|Number of<br>traces<br>after trigger|The trace count is cleared.|Number of<br>traces<br>after trigger|
|---|---|---|---|
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||
|M800<br>race preparation)<br>M801<br>race start)<br>M802<br>race execution in progress)<br>M803<br>race trigger)<br>M804<br>fter trace trigger)<br>M805<br>||||

**Figure 6.58 Operation flow chart of the special relay (for sampling trace interruption)**

*1: SM801 also turns off when the sampling trace is interrupted by GX Developer.

#### 6 - 77

<!-- page: 260 -->
**(5)** **Operating procedure**

Select [Online] [Trace] [Sampling trace...] in GX Developer.

On the screen opened, select the method for operating the sampling trace.

           - "Wizard setting/execution"

           - "Individual setting/execution"

**(a)** **Setting "Trace data (setting + result) storage" and "Trace execution method"**

On the screen opened, set the trace data storage location and trace execution method.

2)

1)

**Figure 6.59 Sampling trace screen**

**1)** **Trace data (setting + result) storage**

Select the memory for storing the trace data and the file for writing the trace conditions.

Select either "Standard RAM" or "Memory card (RAM)" for the target memory setting.

Trace results will be stored in the memory set here under the selected file name.

**2)** **Trace execution method**

Select either of the following trace execution method.

             - "Execute trace after overwriting the current trace setting to the PLC":

The CPU module executes the sampling trace after the trace settings are overwritten to the existing

sampling trace file.

             - "Execute trace for the settings written in PLC":

The CPU module executes the sampling trace with the trace settings in the sampling trace file selected

for "Trace data (setting + result) storage".

#### 6 - 78

<!-- page: 261 -->
CHAPTER6 FUNCTIONS

**(b)** **Setting trace conditions**

Set trace conditions on the screen opened by clicking the Trace condition setting button on the screen

shown in Figure 6.59.

On the Trace condition settings screen, set the following items.

     - Number of traces ("No. of traces", "After trigger number of times")

     - Trace point setting ("Trace point setup")

     - Trigger point setting ("Trigger point setup")

     - Additional information ("Trace additional information")

     - Auto start setting ("Auto start trace")

**Figure 6.60 Trace condition settings screen**

**1)** **No. of traces**

There are two items need to be set: "No. of times" and "After trigger number of times".

      - No. of times: Select the number of executions from the start to the end of sampling trace.

      - After trigger number of times: Select the number of executions from the trigger point to the end of

sampling trace.

|Trace started|Trigger point|
|---|---|
|Trace started|Trigger point|
|Number of traces<br>after trigger<br>Total number of traces||

**Figure 6.61 Relationship between two setting items**

Set the numbers for each items within the following setting range.

("After trigger number of times") ("No. of times") (8192)

#### 6 - 79

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 262 -->
**2)** **Trace point setup**

Select the timing for collecting trace data from the items listed in Table6.21.

**Table6.21 Trace point setup item**

|Item|Description|
|---|---|
|Each scan|Collects trace data during END processing of each scan.|
|Interval|Collects trace data at specified time intervals.|
|Detail|A trace point (device and/or step number) needs to be set.<br>The following devices can be set as a trace point.<br>• Bit device: X(DX), Y(DY), M, L, F, SM, V, B, SB, T(contact), ST(contact), C(contact),<br>         FX, FY, J<br>\X, J<br>\Y, J<br>\B, J<br>\SB, BL<br>\S<br>• Word device: T(current value), ST(current value), C(current value), D, SD, W, SW, R, Z, ZR, FD, U<br>\G,<br>J<br>\W, J<br>\SW<br>The following modifications are available for the above devices.<br>• Digit specification of bit device<br>• Bit specification of word device<br>• Indirect specification of word device<br>• Index modification<br>When the set conditions are met, data collection is performed. The following shows the conditions of setting<br>items.<br>The collection timing for trace data when "Step No." is selected is the same as when setting the monitor<br>conditions. (<br> Section 6.11.1)<br>**Device**<br>**Conditional formula**<br>**Description**<br>Bit device<br>Data are collected on the rising edge of the specified device/label.<br>Data are collected on the falling edge of the specified device/label.<br>Word device<br>When values match<br>Data are collected when the current value of the specified device/<br>label is equal to the condition value.<br>When values are<br>changed<br>Data are collected when the current value of the specified device/<br>label is changed.|

#### 6 - 80

|items.|||
|---|---|---|
|**Device**|**Conditional formula**|**Description**|
|Bit device||Data are collected on the rising edge of the specified device/label.|
|Bit device||Data are collected on the falling edge of the specified device/label.|
|Word device|When values match|Data are collected when the current value of the specified device/<br>label is equal to the condition value.|
|Word device|When values are<br>changed|Data are collected when the current value of the specified device/<br>label is changed.|

**3)** **Trace additional information**

Set the information added for each trace.

Select one or more items from the following. (If not necessary, do not select any item.)

     - Time(sec.): Stores the time when the trace was executed.

     - Step no.: Stores the step number where the trace was executed.

     - Program name: Stores the program name where the trace was executed.

<!-- page: 263 -->
CHAPTER6 FUNCTIONS

**4)** **Trigger point setup**

Select the trigger point from the items listed in Table6.22.

**Table6.22 Trigger point setup item**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Device|Conditional formula|Description|
|---|---|---|
|Bit device||A trigger occurs at the rising edge of the specified device/label.|
|Bit device||A trigger occurs at the falling edge of the specified device/label.|
|Word device|When values match|A trigger occurs when the current value of the specified device/<br>label is equal to the condition value.|
|Word device|When writing into<br>devices|<br>A trigger occurs when a value is written into the specified device/<br>label.|

|Item|Description|
|---|---|
|At the time of TRACE<br>instruction execution|The time of execution of the TRACE instruction is set as a trigger.|
|At the time of trigger<br>operation<br>from GX Developer|The time when a trigger is issued by GX Developer is set as a trigger.|
|Detail|A trace point (device and/or step number) needs to be set.<br>The following devices can be set as a trace point.<br>• Bit device: X(DX), Y(DY), M, L, F, SM, V, B, SB, T(contact), ST(contact), C(contact), FX, FY<br>• Word device: T(current value), ST(current value), C(current value), D, SD, W, SW, R, ZR<br>The following modification is available for the above devices.<br>• Bit specification of word device<br>Indirectly-specified devices cannot be set.<br>A trigger point is set as the timing of when the set conditions are met. The following shows the conditions of setting<br>items.<br>The collection timing for trace data when "Step No." is selected is the same as when setting the monitor conditions.<br> (<br> Section 6.11.1)<br>**Device**<br>**Conditional formula**<br>**Description**<br>Bit device<br>A trigger occurs at the rising edge of the specified device/label.<br>A trigger occurs at the falling edge of the specified device/label.<br>Word device<br>When values match<br>A trigger occurs when the current value of the specified device/<br>label is equal to the condition value.<br>When writing into<br>devices<br>A trigger occurs when a value is written into the specified device/<br>label.|

#### 6 - 81

<!-- page: 264 -->
**(c)** **Setting trace data**

Set trace data on the screen opened by clicking the Trace data setting button on the screen shown in

Figure 6.59.

Table6.23 shows the devices can be set as trace data.

**Figure 6.62 Trace data settings screen**

**Table6.23 Devices can be set as trace data**

|Item|Description|
|---|---|
|Bit device|The following bit devices can be set up to 50 points.<br>   X, DX, Y, DY, M, L, F, SM, V, B, SB, T(contact), T(coil), ST(contact), ST(coil), C(contact),<br>C(coil), J<br>X, J<br>\Y, J<br>\B, J<br>\SB, BL<br>\S|
|Word device|The following word devices can be set up to 50 points.<br>   T (current value), ST (current value), C (current value), D*1, SD, W*2,SW, R, Z, ZR, U<br>\G,<br>J<br>\W, J<br>\SW<br>The following modifications are available for the above devices.<br>• Digit specification of bit device<br>• Bit specification of word device<br>• Index modification<br>Indirectly-specified devices cannot be set.|

#### 6 - 82

<!-- page: 265 -->
CHAPTER6 FUNCTIONS

**(d)** **Writing the trace condition settings and trace data settings**

Write the set trace conditions and trace data to the memory selected as a sampling trace file for "Trace data

(setting + result) storage".

Click the Write to PLC button on the screen shown in Figure 6.59 to write the settings.

When storing the sampling trace file into a memory card (SRAM card), more than one sampling trace files can be stored by
changing the file name.
For the standard RAM, only one sampling trace file can be stored.
When multiple sampling trace files are used, use the memory card (SRAM card).

**(e)** **Executing the sampling trace**

Click the Trace execution button on the screen shown in Figure 6.59 to open the Execute sampling trace

screen.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Select an item shown in Table6.24 and click the Execute button.

**Figure 6.63 Execute sampling trace screen**

**Table6.24 Trace point setting**

Displayed only when status
display is selected

|Item|Description|
|---|---|
|Start trace|Starts the function, and starts counting the number of sampling trace executions.|
|Stop trace|Stops the function, and clears the total sampling trace execution count and the<br>execution count after trigger.<br>(To restart the function, select "Start trace" again.)|
|Execute trigger|Executes a trigger, and starts counting the number of sampling trace executions after<br>trigger.<br>The function will be ended when the trace execution count after trigger reaches the<br>preset count.|
|Registry trace (For start trace from Program)|Registers trace data when a program is executed.|

#### 6 - 83

<!-- page: 266 -->
**(f)** **Displaying trace results**

Read trace results form the CPU module and display the data.

1) Click the Trace result PLC read button on the screen shown in Figure 6.63 to read trace results.

2) Click the Trace result button on the same screen to display the trace results read.

The trace results shows the on/off status of each bit device for every sampling cycle and the current value of

each word device.

**Figure 6.64 Trace result screen**

Specified devices are read when the condition selected in "Trigger point setup" (trigger condition) is established.
Therefore, when devices are sampled in every scan and the sampling is finished by trigger operation from a peripheral, the
data is sampled twice because timing of the sampling is the same with that of the establishment of trigger condition.

Data when the trigger
conditions are satisfied. Data when trigger condition is met

**Figure 6.65 Trace result**

#### 6 - 84

<!-- page: 267 -->
CHAPTER6 FUNCTIONS

**(6)** **Method for clearing trace execution status**

The trace execution status can be cleared by latch clear using the RESET/L.CLR switch or the remote latch clear

To perform the sampling trace again after latch clear, select "Start trace" or "Registry trace".

**(7)** **Precautions**

**(a)** **Areas where sampling trace can be performed**

The sampling trace can be performed from other stations on the network or serial communication module.

However, it cannot be performed from multiple devices simultaneously.

It can be performed from one device to the CPU module.

**(b)** **Holding and clearing the trace setting**

The trace setting (sampling trace file) registered with the CPU module is latched.

Even if the CPU module is powered off and then on or is reset, the sampling trace can be performed again with

the trace setting at registration.

However, the previous trace result cannot be read.

Also in the following cases, even when the trigger condition of the sampling trace is established, the latched

trace setting will be cleared since the condition is not recognized as the trigger condition (SM800 (Trace

preparation) turns off).

Register the trace setting again with GX Developer.

1) When selecting "Standard RAM" in "Target memory", configuring the setting that changes the local device

size in the standard RAM*1, writing parameters to the CPU module, and then performing any of the

following operations.

         - The CPU module is powered off and then on

         - The CPU module is reset.

         - The CPU module is set from STOP to RUN.

*1: The operation includes when a local device is created.

2) When selecting "Standard RAM" in "Target memory" and the sampling trace file is corrupt, either of the

following operations were performed.

         - The CPU module is powered off and then on.

         - The CPU module is reset.

To keep the trace result to the personal computer even after configuring the setting that changes the local device size,
perform the following operations.

            - Click the Trace result PLC read button on the screen shown in Figure 6.63 to read the trace result to the
personal computer.

            - Click the Trace result button on the screen shown in Figure 6.63 to display the trace result.

            - Click the Create CSV file button on the screen shown in Figure 6.64 to save the trace result in CSV format.

#### 6 - 85

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 268 -->
3) When selecting "Memory card (RAM)" in "Target memory" while the SRAM card where the sampling trace

file has been registered is not mounted, either of the following operations were performed.

      - The CPU module is powered off and then on.

      - The CPU module is reset.

4) When selecting "Memory card (RAM)" in "Target memory" and the sampling trace file is corrupt, either of the

following operations were performed.

      - The CPU module is powered off and then on.

      - The CPU module is reset.

**(c)** **Reading trace result in the STOP status**

The trace result cannot be read while the CPU module is in the STOP status.

When reading the trace result, read it while the CPU module is in the RUN status.

**(d)** **Sampling trace registration while the trigger condition is established**

When registering the sampling trace setting, the trigger condition set for the trigger point must not to be

established.

If the condition is established, the setting cannot be registered.

**(e)** **When a file register is selected as a specified device by the detail setting of trace**

**conditions**

When a file register is selected as a specified device by the detail setting of trace point setting and trigger point

setting, do not change the block numbers of file register file and file register after trace registration.

Trace data may not be normally sampled.

**(f)** **Trace point setting**

When setting the trace point setting per each time, pay attention to the sampling interval and sampling

processing time for one sampling since the sampling trace is performed as interrupt processing.

If the sampling processing time for one sampling is long, "WDT ERROR" may be detected.

**(g)** **Performing sampling trace during execution of another sampling trace**

The first sampling trace is performed normally.

The second sampling trace cannot be performed.

**(h)** **Executing online change**

When sampling trace and online change are performed simultaneously, they operate as follows.

**1)** **Performing sampling trace during online change**

      - The trace point or trigger point is specified by the step number:

The online change is completed normally but the sampling trace is not performed.

      - The trace point and trigger point are specified by except the step number:

Both the online change and sampling trace can be performed.

**2)** **Performing online change during execution of sampling trace**

      - The trace point or trigger point is specified by the step number:

The sampling trace is suspended but the online change is normally performed.

      - The trace point and trigger point are specified by except the step number:

Both the online change and sampling trace can be performed.

#### 6 - 86

<!-- page: 269 -->
CHAPTER6 FUNCTIONS

#### 6.15 Debug Function from Multiple GX Developers

**(1)** **Definition**

This function allows debugs from multiple GX Developers connected to such as a CPU module or serial

communication module.

When files are divided according to the processes or functions, this function can be used when multiple GX

Developers debug different files.

**(2)** **Description**

Table6.25 shows combinations of the debug functions executable from multiple GX Developers.

**Table6.25 Combinations of the debug functions**

|Function in execution|Function executed later<br>Execution time<br>Monitor Online change Sampling trace<br>measurement|||
|---|---|---|---|
|**Function in execution**|**Function executed later**<br>**Monitor**<br>**Online change**<br>**Execution time**<br>**measurement**<br>**Sampling trace**|** change**<br>**Execution time**<br>**measurement**|**Sampling trace**|
|Monitor|*1|*2||
|Online change|*2|*3||
|Scan measurement||||
|Sampling trace||||

: Can be executed simultaneously. : Can be executed from one GX Developer.

them.
*2: The monitoring with monitor conditions and online change cannot be performed simultaneously.
*3: For how to perform online change to a file from multiple GX Developers, refer to Section 6.15.2.

##### 6.15.1Simultaneous monitoring from multiple GX Developers function

**(1)** **Definition**

This function allows simultaneous monitoring from multiple GX Developers connected to such as a CPU module

or serial communication module.

GX Developer

**Figure 6.66 Simultaneous monitoring**

Creating a user setting system area allows high-speed monitoring from multiple GX Developers (Setting a

monitoring file for the host station is unnecessary).

#### 6 - 87

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 270 -->
**(2)** **Setting for simultaneous monitoring from multiple GX Developers**

Create a user setting system area in the following procedure.

      - Select [Online] [Format PLC memory] in GX Developer to open the screen shown in Figure 6.67.

      - Select "Program memory/Device memory" in "Target Memory".

      - Select "Create a user setting system area" in "Format Type".

      - Set the number of steps for the system area (in increments of 1K step).

**Figure 6.67 System area setting (when 1K step is set)**

Table6.26 shows the maximum number of steps settable in the system area.

1K step is available for a monitoring file from another station.

**Table6.26 Maximum size of steps settable in the system area**

|CPU module|Maximum size of settable step|System area for monitoring from<br>another station|
|---|---|---|
|Basic model QCPU|Maximum 3K steps|Maximum 3|
|High Performance model QCPU,<br>Process CPU,<br>Redundant CPU|Maximum 15K steps|Maximum 15|

#### 6 - 88

<!-- page: 271 -->
CHAPTER6 FUNCTIONS

**(3)** **Precautions**

**(a)** **Monitor condition setting**

The monitor conditions can be set from one GX Developer. Note6.16Note18

**(b)** **Necessity of system area setting**

Although multiple GX Developers in other stations can simultaneously monitor a CPU module without the user

setting system area, the monitor speed will be slow.

Since the system area is set in the program memory, the area for storing programs reduces by the size of set

system area.

**(c)** **The number of GX Developers for which high-speed monitoring can be set**

The number of GX Developers that can simultaneously monitor a CPU module at high-speed is "the number of

user setting system areas (the number of K steps) + 1".

For example, when user setting system area of 15K steps is created, maximum 16 GX Developers can

simultaneously monitor a CPU module at high-speed.

#### **1** **2** **3** **4** **5** **6** **7** **8**

##### 6.15.2Online change function from multiple GX Developers

**(1)** **Definition**

Note6.17

This function allows multiple GX Developers to perform online change to one file or different files

  - Online change to one file:

Select "Relative step No. by pointer".

  - Online change to different files:

The writing can be executed without selecting "Relative step No. by pointer".

Personal computer A Personal computer B

(GX Developer) (GX Developer)

Personal computer B

(GX Developer)

Note18

Note6.16

Note6.17

**Figure 6.68 Simultaneous online change from multiple GX Developers**

**Basic**

The Basic model QCPU does not support monitoring with monitor condition setting.

**Basic**

When multiple GX Developers write to one file in the Basic model QCPU in the RUN status, check the versions of the

#### 6 - 89

<!-- page: 272 -->
**(2)** **Operating procedure for performing online change to one file**

Select [Tools] [Options] <Program common> tab in GX Developer.

Set a pointer for Write during RUN beforehand.

**(a)** **Setting "After conversion writing behavior" and "Step No. specification used in**

**writing"**

Set them as follows:

1) Select "Write during RUN (while PLC is running)" in "After conversion writing behavior".

2) Select "Absolute step No. (default)" or "Relative step No. by pointer" in "Step No. specification used in

writing".

1)

2)

**Figure 6.69 Options screen**

**(b)** **Performing online change**

Display the ladder including the specified pointer and write the changed ladder during RUN.

**(3)** **Precautions**

Precautions for online change from multiple GX Developers are the same as those for usual online change.

#### 6 - 90

<!-- page: 273 -->
CHAPTER6 FUNCTIONS

#### 6.16 Watchdog Timer (WDT)

**(1)** **Definition**

This function serves as an CPU module internal timer to detect errors of CPU module hardware and sequence

programs.

**(2)** **Setting and resetting**

**(a)** **Setting**

The watchdog timer setting can be changed in the PLC RAS setting of PLC parameter.

The default is set to 200 ms.

The setting range is 10 to 2000 ms (in increments of 10ms).

**(b)** **Reset**

The CPU module resets the watchdog timer during END processing.

            - The watchdog timer does not time up when the CPU module operates normally and the END/FEND

instruction is executed within the setting value of watchdog timer.

            - The watchdog timer times up when the scan time of the sequence program is extended and the END/

FEND instruction could not be executed within the setting value of watchdog timer due to the hardware

failure of the CPU module or execution of an interrupt program/fixed scan execution type program.

**(3)** **When the watchdog timer times up**

"WDT ERROR" is detected and the following status occurs:

1) The CPU module turns off all outputs.

2) The RUN LED on the front of the CPU module turns off and the ERR. LED starts flashing.

3) SM1 turns on and the error codes 5000 and 5001 are stored in SD0.

**(4) Precautions**

**(a)** **Watchdog timer error**

An error is observed within the range of 0 to 10ms.

Set a watchdog timer while considering such an error.

#### 6 - 91

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 274 -->
**(b)** **Resetting a watchdog timer when a program is repeatedly executed between the**

**FOR and NEXT instructions**

The watchdog timer can be reset by executing the WDT instruction in the sequence program.

To avoid the time up of watchdog timer while a program is repeatedly executed between the FOR and NEXT

instructions, reset the watchdog timer by the WDT instruction.

Repeated in
1,000 times

WDT reset

**Figure 6.70 Resetting a watchdog timer when the program is executed between the FOR and NEXT instructions**

**(c)** **Scan time when using the WDT instruction**

The scan time value is not reset even if the watchdog timer is reset in the sequence program.

The scan time value is measured up to the END instruction.

Internal processing time Sequence program

Internal
processing time

Scan execution

Scan execution

Scan execution

|EN|ND||0|type program A 0|type program B EN|ND||0|type program 0|
|---|---|---|---|---|---|---|---|---|---|
||||||||Next scan time|||
|||Scan time||||||||

WDT reset
(CPU module internal
processing)

WDT reset
(CPU module internal
processing)

WDT measurement time

**Figure 6.71 Watchdog timer reset**

- A scan time is time required for the CPU module to operate the sequence program from step 0 and return to the step 0
in the sequence program with the same file name.
The scan time depends on the execution status of the following:

      - Instructions used in the program
      - Interrupt program and fixed scan execution type program

#### 6 - 92

<!-- page: 275 -->
CHAPTER6 FUNCTIONS

#### 6.17 Self-diagnostic Function

**(1)** **Definition**

This function allows the CPU module to diagnose itself to check for errors.

This function aims to preventive measures and prevention of malfunction of the CPU module.

**(2)** **Self-diagnostic timing**

When an error occurs at power-on or during the RUN or STOP status of the CPU module, the error is detected

and displayed by the self-diagnostic function, and the CPU module stops an operation.

Note that errors cannot be detected by the function depending on error status or an instruction executed.

When the operation is not stopped by the function, configure a safety circuit external to the programmable

controller so that the entire system operates safely.

**(3)** **Checking errors**

**(a)** **LED status**

When the CPU module detects an error, the ERR. LED turns on.

**(b)** **Storage location of error information and error check**

When the CPU module detects an error, the special relays (SM0, SM1) turn on and the error information (error

code) are stored in the special register (SD0).

When several errors are detected, the latest error code is stored in SD0.

Use the special relays and special register in a program as an interlock for the programmable controller and

mechanical system.

    - When the Redundant CPU is used, the details of an error occurred in the other system are stored in the special relays
(SM1610 to SM1626) and special registers (SD1610 to SD1636) except when:

                 - the other system is during off, reset, or hardware failure,
                 - "WDT ERROR" (error code: 5000, 5001) is detected, or
                 - tracking cable has an error (not connected, disconnection, or failure).

    - The details of the following errors that indicate the CPU module status are not stored in the special relays (SM0 and
SM1) and special registers (SD0 to SD26), and the ERR. LED does not turn on.

                 - System switching from standby system to control system... "CONTROL EXE." (error code: 6200)
                 - System switching from control system to standby system... "STANDBY" (error code: 6210)

**(4)** **Checking error history**

To check the latest error code, select [Diagnostics] [PLC diagnostics] "Error log" in GX Developer.

The error history data are backed up using a battery even after the programmable controller is powered off.

#### 6 - 93

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 276 -->
**(5)** **CPU module operation at error detection**

**(a)** **Mode at error detection**

When an error is detected by the self-diagnostic function, the CPU module enters either of the following modes.

**1)** **Mode that stops CPU module operation**

When an error is detected, the CPU module stops an operation and turns off all external outputs of the

module set to "Clear" in "Error time output mode" in "Detailed setting" of the I/O assignment tab of the PLC

parameter dialog box (Outputs (Y) in the device memory are held).

Note that the external outputs of the module set to "Hold" in "Error time output mode" are held (Outputs (Y) in

the device memory are held).

**2)** **Mode that continues CPU module operation**

When an error is detected, the CPU module operates programs other than the one (instruction) where an

error occurred.

**(b)** **Errors whether to continue or stop an operation can be selected**

Whether to continue or stop an operation can be selected in the following errors.

**1)** **Errors whether to continue or stop an operation can be selected in the PLC RAS**

**tab of the PLC parameter dialog box**

         - Computation error (including SFC program)

         - Expanded command error (setting for future extension)

         - Fuse blown

         - Module verify error

         - Intelligent module program execution error

         - File access error Note6.18

         - Memory card operation error Note6.18

         - External power supply OFF (setting for future extension) Note6.18Note19

For example, when "Module verify error" is set to "Continue", an operation is continued from the I/O number

before an error.

**2)** **Error whether to continue or stop an operation can be selected in "Detailed**

**setting" in the I/O assignment tab of the PLC parameter dialog box**

         - Intelligent function module error

Note19

Note6.18

#### 6 - 94

**Basic**

The file access error, memory card operation error, and turn-off of external power supply cannot be selected for the

Basic model QCPU.

<!-- page: 277 -->
CHAPTER6 FUNCTIONS

**(6)** **Error check options**

Whether to check the following errors or not can be selected in the PLC RAS tab of the PLC parameter dialog box

(All the options are selected (executed) by default).

1) Carry out battery check

2) Carry out fuse blown check

3) Verify module

#### 6 - 95

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 278 -->
**(7)** **Self-diagnostics list**

The following table shows the self-diagnostics performed by the CPU module.

To check the error messages in the "Error message" column of Table6.27, select [Diagnostics] [PLC

diagnostics] of GX Developer.

**Table6.27 Self-diagnostics list**

|Diagnostics||Error<br>message|Diagnostic timing|CPU<br>module<br>status|LED status||Basic<br>model<br>QCPU|High<br>Performance<br>model QCPU|Process<br>CPU|Redundant<br>CPU|
|---|---|---|---|---|---|---|---|---|---|---|
|**Diagnostics**||**Error**<br>**message**|**Diagnostic timing**|**CPU**<br>**module**<br>**status**|**RUN**|**ERR.**|||||
|Hardware<br>failure|CPU error|MAIN CPU<br>DOWN|• Always|Stop|Off|Flashing|||||
|Hardware<br>failure|END<br>instruction<br>not executed|END NOT<br>EXECUTE|• Execution of the END<br>instruction|Stop|Off|Flashing|||||
|Hardware<br>failure|SFC program<br>execution<br>error|SFCP. END<br>ERROR|• Execution of a SFC<br>program|Stop|Off|Flashing|||||
|Hardware<br>failure|RAM check|RAM<br>ERROR|• Power-on/reset|Stop|Off|Flashing|||||
|Hardware<br>failure|Tracking<br>memory and<br>tracking<br>hardware<br>error|TRK. CIR.<br>ERROR|• Power-on/reset<br>• During operation|Stop|Off|Flashing|||||
|Hardware<br>failure|Operation<br>circuit check|OPE.CIR-<br>CUIT ERR.|• Power-on/reset<br>• Execution of the END<br>instruction|Stop|Off|Flashing|||||
|Hardware<br>failure|Fuse blown<br>*1 *2|FUSE<br>BREAK<br>OFF|• Always|Stop/<br>Continue|Off/<br>On|Flashing/<br>On|||||
|Hardware<br>failure|I/O interrupt<br>error|I/O INT.<br>ERROR|• Occurrence of an<br>interrupt|Stop|Off|Flashing|||||
|Hardware<br>failure|Intelligent<br>function<br>module error<br>*1|SP.UNIT<br>DOWN|• Power-on/reset<br>• Execution of the FROM/<br>TO instructions<br>• Execution of the<br>intelligent function<br>module dedicated<br>instruction<br>• Execution of the END<br>instruction|Stop/<br>Continue|Off/<br>On|Flashing/<br>On|||||
|Hardware<br>failure|Control bus<br>error|CONTROL-<br>BUS ERR.|• Power-on<br>• Execution of END<br>processing<br>• Execution of the FROM/<br>TO instructions<br>• Execution of the<br>intelligent function<br>module dedicated<br>instruction<br>• Always|Stop|Off|Flashing|||||
|Hardware<br>failure|Momentary<br>power failure|AC/DC<br>DOWN|• Always|Continue|On|Off|||||
|Hardware<br>failure|Voltage drop<br>of power<br>supply for<br>redundant<br>base unit|SINGLE PS.<br>DOWN|• Always|Continue|On|||*3|||

: Self-diagnostics is performed, : Self-diagnostics is not performed

(To the next page)

#### 6 - 96

<!-- page: 279 -->
CHAPTER6 FUNCTIONS

**Table6.27 Self-diagnostics list (continued)**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Diagnostics||Error<br>message|Diagnostic timing|CPU<br>module<br>status|LED status||Basic<br>model<br>QCPU|High<br>Performance<br>model QCPU|Process<br>CPU|Redundant<br>CPU|
|---|---|---|---|---|---|---|---|---|---|---|
|**Diagnostics**||**Error**<br>**message**|**Diagnostic timing**|**CPU**<br>**module**<br>**status**|**RUN**|**ERR.**|||||
|Hardware<br>failure|Redundant<br>power supply<br>module<br>failure|SINGLE PS.<br>ERROR|• Always|Continue|On|||*3|||
|Hardware<br>failure|Battery low*2|BATTERY<br>ERROR|• Always|Continue|On|BAT.ALM<br>LED On|||||
|Handling<br>error|Module<br>verification*1*<br>2|UNIT<br>VERIFY<br>ERR.|• Execution of the END<br>instruction|Stop/<br>Continue|Off/<br>On|Flashing/<br>On|||||
|Handling<br>error|Base<br>assignment<br>error|BASE LAY<br>ERROR|• Power-on/reset|Stop|Off|Flashing|||||
|Handling<br>error|Intelligent<br>function<br>module<br>assignment<br>error|SP.UNIT<br>LAY ERR.|• Power-on/reset<br>• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Handling<br>error|Intelligent<br>program<br>execution<br>error*1|SP.UNIT<br>ERROR|• Execution of the FROM/<br>TO instructions|Stop/<br>Continue|Off/<br>On|Flashing/<br>On||*4|||
|Handling<br>error|Intelligent<br>function<br>module<br>version error|SP.UNIT<br>VER.ERR|• Power-on/reset|Stop|Off|Flashing|*4||||
|Handling<br>error|No parameter|MISSING<br>PARA.|• Power-on/reset<br>• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Handling<br>error|Boot error|BOOT<br>ERROR|• Power-on/reset|Stop|Off|Flashing|||||
|Handling<br>error|Memory card<br>operation<br>error*1|ICM.OPE.<br>ERROR|• Mounting/removal of the<br>memory card|Stop/<br>Continue|Off/<br>On|Flashing/<br>On|||||
|Handling<br>error|File setting<br>error|FILE SET<br>ERROR|• Power-on/reset<br>• Writing to programmable<br>controller|Stop|Off|Flashing|||||
|Handling<br>error|File access<br>error*1|FILE OPE.<br>ERROR|• Execution of an<br>instruction|Stop/<br>Continue|Off/<br>On|Flashing/<br>On|||||
|Handling<br>error|Instruction<br>execution<br>disabled|CAN'T<br>EXE.PRG.|• Power-on/reset<br>• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Paramete<br>r error|Parameter<br>setting check|PARAMETE<br>R ERROR|• Power-on/reset<br>• Switching from STOP to<br>RUN<br>• Writing to programmable<br>controller|Stop|Off|Flashing|||||
|Paramete<br>r error|Link<br>parameter<br>error|LINK<br>PARA.ERR<br>OR|• Power-on/reset<br>• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||

: Self-diagnostics is performed, : Self-diagnostics is not performed

(To the next page)

#### 6 - 97

<!-- page: 280 -->
**Table6.27 Self-diagnostics list (continued)**

|Diagnostics||Error<br>message|Diagnostic timing|CPU<br>module<br>status|LED status||Basic<br>model<br>QCPU|High<br>Performance<br>model QCPU|Process<br>CPU|Redundant<br>CPU|
|---|---|---|---|---|---|---|---|---|---|---|
|**Diagnostics**||**Error**<br>**message**|**Diagnostic timing**|**CPU**<br>**module**<br>**status**|**RUN**|**ERR.**|||||
|Parame-<br>ter error|SFC<br>parameter<br>error|SFC<br>PARA.ERR<br>OR|• Switching from STOP to<br>RUN<br>• Writing to programmable<br>controller|Stop|Off|Flashing|||||
|Parame-<br>ter error|Intelligent<br>function<br>module<br>parameter<br>error|SP.PARA.<br>ERROR|• Power-on/reset|Stop|Off|Flashing|||||
|Password error||REMOTE<br>PASS.ERR|• Power-on/reset<br>• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Instruction code check||INSTRUCT.<br>CODE ERR|• Power-on/reset<br>• Switching from STOP to<br>RUN<br>• Execution of an<br>instruction|Stop|Off|Flashing|||||
|No END instruction||MISSING<br>END INS.|• Power-on/reset<br>• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Pointer setting error||CAN'T<br>SET(P)|• Power-on/reset<br>• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Pointer setting error||CAN'T<br>SET(I)|• Power-on/reset<br>• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Program<br>error|Operation<br>error*1 *3|OPERA-<br>TION<br>ERROR|• Execution of an<br>instruction|Stop/<br>Continue|Off/<br>On|Flashing/<br>On|||||
|Program<br>error|FOR to NEXT<br>instructions<br>structure<br>error|FOR NEXT<br>ERROR|• Execution of an<br>instruction|Stop|Off|Flashing|||||
|Program<br>error|CALL to RET<br>instructions<br>structure<br>error|CAN'T<br>EXECUTE<br>(P)|• Execution of an<br>instruction|Stop|Off|Flashing|||||
|Program<br>error|Interrupt<br>program error|CAN'T<br>EXECUTE<br>(I)|• Execution of an<br>instruction|Stop|Off|Flashing|||||
|Program<br>error|Instruction<br>execution<br>disabled|INST.<br>FORMAT<br>ERR.|• Execution of an<br>instruction|Stop|Off|Flashing|||||
|Program<br>error|SFC program<br>structure<br>error|SFCP.COD<br>E ERROR|• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Program<br>error|SFC block<br>configuration<br>error|CAN'T<br>SET(BL)|• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||

: Self-diagnostics is performed, : Self-diagnostics is not performed

(To the next page)

#### 6 - 98

<!-- page: 281 -->
CHAPTER6 FUNCTIONS

**Table6.27 Self-diagnostics list (continued)**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Diagnostics||Error<br>message|Diagnostic timing|CPU<br>module<br>status|LED status||Basic<br>model<br>QCPU|High<br>Performance<br>model QCPU|Process<br>CPU|Redundant<br>CPU|
|---|---|---|---|---|---|---|---|---|---|---|
|**Diagnostics**||**Error**<br>**message**|**Diagnostic timing**|**CPU**<br>**module**<br>**status**|**RUN**|**ERR.**|||||
|Program<br>error|SFC step<br>configuration<br>error|CAN'T<br>SET(S)|• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Program<br>error|SFC<br>execution<br>error|SFC EXE.<br>ERROR|• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Program<br>error|SFC syntax<br>error|SFCP.<br>FORMAT<br>ERR.|• Switching from STOP to<br>RUN|Stop|Off|Flashing|||||
|Program<br>error|SFC<br>operation<br>check error*1|SFCP.OPE.<br>ERROR|• Execution of an<br>instruction|Stop/<br>Continue|Off/<br>On|Flashing/<br>On|||||
|Program<br>error|SFC program<br>execution<br>error|SFCP.EXE.<br>ERROR|• Switching from STOP to<br>RUN|Continue|On||||||
|Program<br>error|SFC block<br>execution<br>error|BLOCK<br>EXE.ERRO<br>R|• Execution of an<br>instruction|Stop|Off|Flashing|||||
|Program<br>error|SFC step<br>execution<br>error|STEP<br>EXE.ERRO<br>R|• Execution of an<br>instruction|Stop|Off|Flashing|||||
|CPU error|Watchdog<br>error<br>supervision|WDT<br>ERROR|• Always|Stop|Off|Flashing|||||
|CPU error|Program<br>time-out|PRG.TIME<br>OVER|• Always|Continue|On||||||
|Redun-<br>dant sys-<br>tem error|Program,<br>parameter, or<br>DIP switch<br>mismatch|FILE DIFF.|• Always<br>• Power-on/reset<br>• Mounting of tracking<br>cable<br>• Backup mode change<br>• Online change<br>• System switching<br>• Switching the both CPU<br>modules to the RUN<br>status|Stop|Off|Flashing|||||
|Redun-<br>dant sys-<br>tem error|Operating<br>status or key<br>switch<br>mismatch|OPE.MODE<br>DIFF.|• Power-on/reset<br>• Always|Continue<br>/stop|Off/<br>on|Flashing<br>/on|||||
|Redun-<br>dant sys-<br>tem error|Module<br>mounting<br>configuration<br>mismatch|UNIT LAY.<br>DIFF.|• Always<br>• Power-on/reset<br>• Mounting of tracking<br>cable<br>• Operation mode change|Stop|Off|Flashing|||||
|Redun-<br>dant sys-<br>tem error|Memory card<br>mounting<br>status<br>mismatch|CARD<br>TYPE DIFF.|• Power-on/reset|Stop|Off|Flashing|||||
|Redun-<br>dant sys-<br>tem error|Function<br>disable<br>during current<br>mode|CAN'T EXE.<br>MODE|• Always|Continue|On||||||

: Self-diagnostics is performed, : Self-diagnostics is not performed

(To the next page)

#### 6 - 99

<!-- page: 282 -->
**Table6.27 Self-diagnostics list (continued)**

|Diagnostics||Error<br>message|Diagnostic timing|CPU<br>module<br>status|LED status||Basic<br>model<br>QCPU|High<br>Performance<br>model QCPU|Process<br>CPU|Redundant<br>CPU|
|---|---|---|---|---|---|---|---|---|---|---|
|**Diagnostics**||**Error**<br>**message**|**Diagnostic timing**|**CPU**<br>**module**<br>**status**|**RUN**|**ERR.**|||||
|Redun-<br>dant sys-<br>tem error|Both systems<br>file<br>consistency<br>error<br>Parameter-<br>valid drive<br>consistency<br>error|CPU MODE<br>DIFF.|• Power-on/reset<br>• Execution of the END<br>instruction<br>• Mounting of tracking<br>cable|Stop|Off|Flashing|||||
|Redun-<br>dant sys-<br>tem error|Tracking data<br>communicati<br>on error|TRK.TRAN<br>S. ERR.|• Always|Continue|On||||||
|Redun-<br>dant sys-<br>tem error|Tracking<br>capacity<br>excess error|TRK.SIZE<br>ERROR|• Execution of the END<br>instruction|Continue|On||||||
|Redun-<br>dant sys-<br>tem error|Tracking<br>cable error or<br>tracking<br>transfer<br>hardware<br>failure|TRK.CABL<br>E ERR.|• Power-on/reset|Stop|Off|Flashing|||||
|Redun-<br>dant sys-<br>tem error|Tracking<br>cable not<br>connected,<br>failure, or<br>tracking<br>transfer<br>hardware<br>failure|TRK.<br>DISCON-<br>NECT|• Always|Continue|On||||||
|Redun-<br>dant sys-<br>tem error|Tracking<br>transfer initial<br>error|TRK.INIT.<br>ERROR|• Power-on/reset|Stop|Off|Flashing|||||
|Redun-<br>dant sys-<br>tem error|System<br>switching<br>from standby<br>system to<br>control<br>system*5|CONTROL<br>EXE.|• Always|Continue|On|Off|||||
|Redun-<br>dant sys-<br>tem error|System<br>switching<br>from control<br>system to<br>standby<br>system*5|STANDBY|• Always|Continue|On|Off|||||
|Redun-<br>dant sys-<br>tem error|System<br>switching<br>error|CAN'T<br>SWITCH|• System switching|Continue|On||||||
|Redun-<br>dant sys-<br>tem error|Standby<br>system not<br>started or<br>stop error|STANDBY<br>SYS.DOWN|• Always|Continue|On||||||
|Redun-<br>dant sys-<br>tem error|Control<br>system not<br>started or<br>stop error|CONTROL<br>SYS.DOWN|• Always|Stop|Off|Flashing|||||
|Redun-<br>dant sys-<br>tem error|Program<br>memory clear|PRG.MEM.<br>CLEAR|• Execution of the program<br>memory copy function|Stop|Off|Flashing|||||

: Self-diagnostics is performed, : Self-diagnostics is not performed

(To the next page)

#### 6 - 100

<!-- page: 283 -->
CHAPTER6 FUNCTIONS

**Table6.27 Self-diagnostics list (continued)**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Diagnostics||Error<br>message|Diagnostic timing|CPU<br>module<br>status|LED status||Basic<br>model<br>QCPU|High<br>Performance<br>model QCPU|Process<br>CPU|Redundant<br>CPU|
|---|---|---|---|---|---|---|---|---|---|---|
|**Diagnostics**||**Error**<br>**message**|**Diagnostic timing**|**CPU**<br>**module**<br>**status**|**RUN**|**ERR.**|||||
|Redunda<br>nt system<br>error|Memory copy<br>function<br>execution|MEM.COPY<br>EXE.|• Execution of the memory<br>copy function|Continue|On||||||
|Redunda<br>nt system<br>error|Tracking<br>setting<br>parameter<br>error|TRK.PARA.<br>ERROR|• Power-on/reset|Stop|Off|Flashing|||||
|Redunda<br>nt system<br>error|Multiple CPU<br>system not<br>configurable|CPU LAY<br>ERROR|• Power-on/reset|Stop|Off|Flashing|||||
|Multiple<br>CPU<br>system<br>error|Another CPU<br>major error|MULTI CPU<br>DOWN|• Always<br>• Power-on/reset|Stop|Off|Flashing|||||
|Multiple<br>CPU<br>system<br>error|Multiple CPU<br>systems<br>execution<br>error|MULTI<br>EXE.ERRO<br>R|• Power-on/reset|Stop|Off|Flashing|||||
|Multiple<br>CPU<br>system<br>error|Multiple CPU<br>systems<br>consistency<br>error|CPU<br>LAY.ERRO<br>R|• Power-on/reset|Stop|Off|Flashing|||||
|Multiple<br>CPU<br>system<br>error|Another CPU<br>minor error|MULTI CPU<br>ERROR|• Always|Continue|On||||||
|Annunciator check||F****|• Execution of an<br>instruction|Continue|On|USER<br>LED turns<br>on.|||||
|CHK instruction check||<CHK>ERR<br>***-***|• Execution of an<br>instruction|Continue|On|USER<br>LED turns<br>on.|||||
|Boot OK||BOOT OK|• Power-on/reset|Stop|Off|Flashing|||||

: Self-diagnostics is performed, : Self-diagnostics is not performed

*1: The operation status can be changed to "Continue" with the parameter setting in GX Developer.
(The default is set to "Stop".)
*2: This option can be set "not checked" (set "checked" by default) with the parameter setting of GX Developer.
*3: In multiple CPU systems, when the serial numbers of all the CPU modules (first five digits) are "07032" or later, this error is detected from
the CPU No.1 only.
*4: The CPU module function version B or later supports the detection of this error.
*5: Since this diagnostics indicates CPU module status, the error message is not displayed in the "Current Error" field on the PLC
diagnostics screen of GX Developer.
This error is displayed in the Error history field only.

When the Redundant CPU is used, the details of an error occurred in the other system are stored in the special relays
(SM1610 to SM1626) and special registers (SD1610 to SD1636) except when:

                 - the other system is during off, reset, or hardware failure,
                 - "WDT ERROR" (error code: 5000, 5001) is detected, or
                 - tracking cable has an error (not connected, disconnection, or failure).

#### 6 - 101

<!-- page: 284 -->
##### 6.17.1Interrupt caused by an error

Note6.19

The CPU module can execute an interrupt program for the interrupt pointer of the error occurred.

**(1)** **Interrupt by an error that can be set to "Continue" or "Stop" in the PLC RAS tab**

For an error that is set to "Continue" in the PLC RAS tab of the PLC parameter dialog box, an interrupt can be

executed only for the error.

For an error that is set to "Stop", an interrupt program for all of stop errors (I32) is executed.

**(2)** **Errors corresponding to interrupt pointers** Note6.20 **Note20**
Figure 6.72 shows the errors corresponding to respective interrupt pointers.

|Interrupt pointer|Error message|
|---|---|
|I32|All of stop errors*1|
|I33|SINGLE PS.DOWN*2|
|I34|UNI<br>VERIF ER<br>FUS BREA OFF<br>SP.UNI<br>ERRO<br>MULTI CPU ERROR|
|I35|OPERATI ERRO<br>SFC OPE.ERR<br>SFC<br>EX.POWER<br>EXE.ERRO|
|I36|ICM.OPE.ERR<br>FIL<br>OPE.ERR|
|I37|N/A|
|I38|PRG.TI<br>OVE|
|I39|CHK instruction<br>Annunciator detection|
|I40|CAN'<br>SWIT|
|I41|STAND|

**Figure 6.72 List of the error-interrupt pointers**

*1: If any of the following serious errors occurs, the interrupt program of I32 is not executed.

  - MAIN CPU DOWN

  - END NOT EXECUTE

  - RAM ERROR

  - OPE CIRCUIT ERR.
*2: In the case of a multiple CPU system that includes any High Performance model QCPU or Process CPU, this is applicable
to CPU No.1 only.

Note20

Note6.19

Note6.20

#### 6 - 102

**Basic**

Since no interrupt pointers for errors are provided for the Basic model QCPU, even if an error due to a fault of the CPU

module itself occurs, no interrupt can be executed.

**performanceHigh** **Process**

For the High Performance model QCPU and Process CPU, interrupt pointers I40 and I41 cannot be used.

Also, I33 is applicable to the module whose serial number (first five digits) is "07032" or later.

<!-- page: 285 -->
CHAPTER6 FUNCTIONS

Execution of interrupt pointers, I32 to I48, are disabled when the system is powered on or when the CPU module is reset.
To use any of I32 to I41, enable the interrupt with the IMASK and EI instructions.
For details of the IMASK and EI instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

**(3)** **Precautions when using the Redundant CPU**

**(a)** **When using the interrupt program of interrupt pointer I41**

I41 is an interrupt pointer that is used when the control system is switched to the standby system.

Note that the interrupt program of I41 is executed in the new standby system (the former control system) after

the system switching. Therefore, pay attention to the following.

**1)** **Control system judgment flag and Standby system judgment flag in the special**

**relay (SM1515 and SM1516)**

The Control system judgment flag and Standby system judgment flag indicate the standby system (SM1515:

OFF, SM1516: ON).

**2)** **When changing tracking target devices**

When change of tracking target devices has been programmed for the interrupt program of I41, devices of

the new standby system are overwritten with device data of the new control system (which is the system

switched from the standby system) by tracking transfer.

To change the tracking transfer devices in the interrupt program of I41, perform the following.

devices from the tracking transfer target.

             - Create a program so that the tracking target device data will be transferred to other devices for the

change.

**3)** **Outputs to the modules on the main base unit and network modules**

Because the interrupt program of I41 is executed in the new standby system, the following outputs are not

performed.

             - Output (Y) to the modules mounted on the main base unit

             - Output (Y) to the MELSECNET/H remote I/O network

             - Transmission from the link relay (B) and link register (W) to other stations on the MELSECNET/H remote

I/O network and MELSECNET/H PLC to PLC network

##### 6.17.2LEDs indicating errors

#### 6 - 103

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 286 -->
##### 6.17.3Error clear

The CPU module can clear an error by a program if the error does not stop program operation.

**(1)** **Procedures for error clear**

Clear an error by the following procedures.

           - Resolve the error cause.

           - Store the code of the error to be cleared in the special register SD50.

           - Turn off and then on the special relay SM50.

           - The error is cleared.

**(a)** **Procedures for error clear in case of multiple errors**

When the latest error (error stored in the special register SD0) is cleared, error information stored in special

relays and special registers (SM0, SM1, SM5, SM16, SD0 to SD26) are cleared and therefore information on

errors that have not been cleared cannot be obtained from the special relays and special registers.

For the errors that have not been cleared, obtain the past errors from the error history.

**(2)** **Status after error clear**

When the CPU module is recovered by clearing the error, the special relay, special register, and LEDs affected by

the error return to the status before the error.

If the same error occurs after clearing the error, it is logged in the error history again.

**(3)** **Clear of annunciator**

    - When an error is cleared by storing the code of the error to be cleared in SD50, the last digit of the code number is
ignored.

Example

When the error code 2410, 2411, or 2412 occurs, clearing the error by storing 2412 in SD50 also clears
the error codes 2410 and 2411.

- If the CPU module is not an error cause, the error cannot be resolved by using the special relay (SM50) and special
register (SD50).

Example

Since "SP. UNIT DOWN" indicates an error occurred to the Q bus, the error cannot be resolved by using
the special relay (SM50) and special register (SD50).

To resolve the error cause, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspecting)

#### 6 - 104

<!-- page: 287 -->
CHAPTER6 FUNCTIONS

#### 6.18 Error History

This function stores an error detected by the self-diagnostic function and the detection time as an error history in a

memory.

Select [Diagnostics] [PLC diagnostics] of GX Developer to check the history.

The detection time is based on the clock in the CPU module. Make sure to set the correct time before the first use of the
CPU module.

##### 6.18.1Basic model QCPU

**(1)** **Storage area**

16 latest error logs are stored in the latched error history storage memory of the Basic model QCPU.

**(2)** **Storage data**

If the same error occurs several times while the CPU module is on, the error logs are stored in the error history

storage memory once.

**(3)** **How to clear error history**

To clear the storage memory for error history, select [Diagnostics] [PLC diagnostics] in GX Developer and click

the Clear log button.

This method clears all data stored in the storage memory for error history of the Basic model QCPU.

#### 6 - 105

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 288 -->
##### 6.18.2High Performance model QCPU, Process CPU, and Redundant CPU

**(1)** **Storage area**

16 latest error logs are stored in the latched error history storage memory of the CPU module.

When more than 16 error logs are stored, the logs can be stored in a file in a memory card by the setting in the

PLC RAS tab of the PLC parameter dialog box.

**Table6.28 Storage area for error history file**

*1: When the number of storable logs are exceeded, the latest error log is stored by deletion of the oldest error log.

**(2)** **Storage data**

Clear the history file in a memory card and transfer the 16 logs in the error history storage memory of the CPU

module to the history file when:

           - The number of logs in the parameter history file is changed during operation or

           - The number of logs in mounted memory card differs from the ones set in the parameter.

Even if a memory card does not contain an error history file set in the parameter, the CPU module will not cause an error.
In this case, the CPU module stores the latest error in the error history storage memory of the CPU module only.

**(3)** **How to clear error history**

To clear the storage memory for error history and error history file, select [Diagnostics] [PLC diagnostics] in

GX Developer and click the Clear log button.

This method clears all data stored in the storage memory for error history of the CPU module and error history file

in a memory card.

#### 6 - 106

<!-- page: 289 -->
CHAPTER6 FUNCTIONS

#### 6.19 System Protection

Note6.21

The CPU module has protection functions (system protection) to prevent programs being modified by a third party

other than the designer with GX Developer or serial communication module.

**Table6.29 System protection types**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Protection target|File that can be<br>protected|Description|Method|Valid<br>timing|Reference|
|---|---|---|---|---|---|
|Entire CPU module*1|All files<br>(devices are also<br>protected.)|Prohibits all remote<br>operation directions from<br>such as GX Developer to<br>the CPU module.|Turn on the dip switch of the<br>CPU module (SW1).|Always|-|
|In units of memory<br>cards*1|All files|Prohibits writing to a<br>memory card.|Turn on the write protect<br>switch of a memory card.|Always|-|
|In units of files|• Program<br>• Device comment<br>• Initial device value|• Changes the attribute<br>for each file to either of<br>the following.<br>• Read/write (reading/<br>writing to programs)<br>prohibition<br>• Write prohibition<br>(operations regarding<br>writing such as writing<br>to programs and tests)|Make setting in the<br>Password registration<br>screen.|Always|Section<br>6.19.1|

*1: The Basic model QCPU does not support the system protection in units of memory cards and for entire CPU module since it cannot use
a memory card.

The following functions set in the PLC parameter dialog box or with the dip switches of the CPU module are performed even

when the dip switch of the CPU module (SW1) is turned on and the system protection is activated. Note6.21Note21
                 - Boot from the standard ROM and memory card
                 - Auto writing to the standard ROM

Note21

Note6.21

**Basic**

The Basic model QCPU does not support the system protection with the dip switch.

#### 6 - 107

<!-- page: 290 -->
##### 6.19.1Password registration

This function prohibits reading and writing data such as a programs and device comments in the CPU module with

GX Developer.

**(1)** **Valid password range**

The password can be registered with program, device comment, and initial device values files in the specified

memory (program memory, standard ROM, and memory card). Note6.22Note22

**(2)** **Operations that can be prohibited**

The following two operations can be prohibited.

           - Reading and writing a file

           - Writing a file

When a password has been registered with a file, GX Developer cannot operate the file unless entered password

does not match with the registered password.

**(3)** **Setting method**

Select [Online] [Password setup] or click the Password setup button on the Write to PLC screen in GX

Developer.

(a)

(e)
(f)

Note22

Note6.22

#### 6 - 108

(c)

**Figure 6.73 Password registration/change screen**

**Basic**

The valid password range of the Basic model QCPU can be set for program files, device comment files, and initial

device values in the program memory.

The range cannot be set for the standard ROM and memory card.

<!-- page: 291 -->
CHAPTER6 FUNCTIONS

**(a)** **Target memory**

Select a memory storing a file where a password is to be registered.

**(b)** **Data type**

Displays the type of a file stored in the target memory.

**(c)** **Data name**

Displays the name of a file stored in the target memory.

**(d)** **Registration**

Displays "*" when a password has been set to the target file.

**(e)** **Password**

Enter current password or a password to be registered.

The Registration Condition column can be set after setting a password.

**(f)** **Registration Condition**

**1)** **Write protect**

Writing to a password-protected file is prohibited (reading is allowed).

**2)** **Read/Write protect**

Reading and writing to a password-protected file is prohibited.

**3)** **Clear**

The set password is cleared (entering the current password is necessary).

**(4)** **Precautions**

A password registered with a file cannot be read from the file.

Forgetting the registered password disables the following operations.

**(a)** **Basic model QCPU**

       - Program memory: Format PLC memory

       - Standard ROM: Write the program memory to ROM

**(b)** **High Performance model QCPU, Process CPU, and Redundant CPU**

       - Program memory and memory card: Format PLC memory

       - Standard ROM: Batch-writing

Make sure to record the registered password and store the recording paper.

#### 6 - 109

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 292 -->
##### 6.19.2Remote password

**(1)** **Definition**

Note6.23

This function prevents unauthorized remote access to the CPU module.Note23

If a remote password has been set and the CPU module is remotely accessed, entering a remote password is

required.

**(2)** **Settable modules and the number of settable modules**

Table6.30 shows the modules for which the remote password can be set and the number of settable modules.

**Table6.30 Settable modules and the number of settable modules**

*1: When GX Developer Version 6 or 7 is used, the number of settable modules is 4.

  - The number of settable modules in the above table indicates the number of modules for which the remote password
can be set, not the number of mountable modules in the system using the CPU module.
For the number of mountable modules in the system, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

  - For details of the remote password of each module, refer to the following.

Manual for each module

Note23

Note6.23

#### 6 - 110

**Basic** **performanceHigh**

When using a remote password for the Basic model QCPU or High Performance model QCPU, check the versions of

<!-- page: 293 -->
CHAPTER6 FUNCTIONS

**(3)** **Flow from remote password setting to reflection of the password**

The remote password is transferred to the target module when the CPU module is powered off and then on or is

#### **1** **2** **3** **4** **5** **6** **7** **8**

GX Developer

Sets,
changes, or

clears

the remote password and writes
the result to the CPU module.

**Figure 6.74 Outline of a remote password**

#### 6 - 111

<!-- page: 294 -->
**(4)** **Remote password lock/unlock**

Unlock the remote password of a serial communication module via a modem or the Ethernet module via Ethernet.

When entered remote password matches with the registered password, the module can access the CPU module.

**Figure 6.75 Outline of locking/unlocking a remote password with an Ethernet module**

#### 6 - 112

<!-- page: 295 -->
CHAPTER6 FUNCTIONS

**(5)** **Procedures for setting/changing/clearing a remote password**

**(a)** **Setting a remote password**

           - In the project data list of GX Developer, select [Parameter] [Remote pass]

Remote password setting

For the
QJ71E71, configure
setting in "Detail".

**Figure 6.76 Remote password settings screen**

**Table6.31 Setting items on the Remote password settings screen**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|||Description|Setting range/option|
|---|---|---|---|---|
|Password settings|||Enter a remote password.|Four characters or less (alphanumeric<br>characters, special symbols)|
|Password active<br>module settings||Model name|Select a model name.|• QJ71E71<br>• QJ71C24/CMO|
|Password active<br>module settings||Start X/Y|Set the start address of the module.|• Basic model QCPU:<br>0000H to 03E0H<br>• High Performance model QCPU, Process<br>CPU, and Redundant CPU: 0000H to<br>0FE0H|
|Detail<br>User connection No.<br>System<br>connection<br>Auto open UDP port<br>FTP transmission port<br>(TCP/IP)<br>GX Developer transmission<br>port (TCP/IP)<br>GX Developer transmission<br>port (UDP/IP)<br>HTTP port|||-||
|Detail<br>User connection No.<br>System<br>connection<br>Auto open UDP port<br>FTP transmission port<br>(TCP/IP)<br>GX Developer transmission<br>port (TCP/IP)<br>GX Developer transmission<br>port (UDP/IP)<br>HTTP port|User connection No.||Select user connection No.|Connection 1 to Connection 16|
|Detail<br>User connection No.<br>System<br>connection<br>Auto open UDP port<br>FTP transmission port<br>(TCP/IP)<br>GX Developer transmission<br>port (TCP/IP)<br>GX Developer transmission<br>port (UDP/IP)<br>HTTP port|System<br>connection|Auto open UDP port|Select a valid port of the remote<br>password.|-|
|Detail<br>User connection No.<br>System<br>connection<br>Auto open UDP port<br>FTP transmission port<br>(TCP/IP)<br>GX Developer transmission<br>port (TCP/IP)<br>GX Developer transmission<br>port (UDP/IP)<br>HTTP port|System<br>connection|FTP transmission port<br>(TCP/IP)|||
|Detail<br>User connection No.<br>System<br>connection<br>Auto open UDP port<br>FTP transmission port<br>(TCP/IP)<br>GX Developer transmission<br>port (TCP/IP)<br>GX Developer transmission<br>port (UDP/IP)<br>HTTP port|System<br>connection|GX Developer transmission<br>port (TCP/IP)|||
|Detail<br>User connection No.<br>System<br>connection<br>Auto open UDP port<br>FTP transmission port<br>(TCP/IP)<br>GX Developer transmission<br>port (TCP/IP)<br>GX Developer transmission<br>port (UDP/IP)<br>HTTP port|System<br>connection|GX Developer transmission<br>port (UDP/IP)|||
|Detail<br>User connection No.<br>System<br>connection<br>Auto open UDP port<br>FTP transmission port<br>(TCP/IP)<br>GX Developer transmission<br>port (TCP/IP)<br>GX Developer transmission<br>port (UDP/IP)<br>HTTP port|System<br>connection|HTTP port|||

- Connect GX Developer to the CPU module.

Write a set remote password to the CPU module.

In multiple CPU systems, write a remote password to the control CPU of the module to which the remote

password is to be set.

#### 6 - 113

<!-- page: 296 -->
- After setting a remote password, store the parameters to the program memory (drive 0). Note6.24Note24
If not, the remote password function does not work properly.

  - For boot operation, store the parameter file to the standard ROM or memory card and make setting in the Boot file tab

of GX Developer so that the parameter file is transferred to the program memory. Note6.24
Then, set the parameter-valid drive of the dip switch to the standard ROM or memory card storing the parameter file (If
setting the parameter-valid drive to the program memory, the boot operation does not normally operate).

**(b)** **Changing a remote password**

Change set password in the Remote password settings screen and write a new password to the CPU module.

**(c)** **Clearing a remote password**

     - To delete set remote password, click the Clear button in the Remote password settings screen.

     - Write a remote password with GX Developer.

Note24

Note6.24

#### 6 - 114

**Basic**

The Basic model QCPU always stores parameters in the program memory.

<!-- page: 297 -->
CHAPTER6 FUNCTIONS

#### 6.20 System Display of CPU Module with GX Developer

When the CPU module is connected to GX Developer, this function can check the following items of the modules

on the base unit in the System Monitor screen.

          - Installed status

          - Parameter status

          - Module's Detailed Information

          - Product information

#### **1** **2** **3** **4** **5** **6** **7** **8**

(1)

(2)

(3)

(4)

(5)
(6)

(7)

(8)

**Figure 6.77 System Monitor screen**

(10)

(11)

(2)

(4)

(5)
(6)
(7)

(8)
(9)

**Figure 6.78 System Monitor screen (Redundant CPU)**

#### 6 - 115

<!-- page: 298 -->
**(1)** **Installed status**

The following information of the module mounted on the selected base unit can be checked.

      - Control CPU (except the Basic model QCPU)

      - Model name [*1]

      - Number of points

"Unmounting" is displayed in the field of a number of slot where a module is not mounted.

When using a redundant base unit, mounted status of the power supply module is also displayed (not displayed

for the Basic model QCPU).

*1: The model name of a module on a slot to which "Empty" is set in the I/O assignment tab of the PLC parameter dialog box
is not displayed.

**(2)** **Parameter status**

The following information on the module on each slot of the selected base unit can be displayed.

      - I/O number

      - Module type

      - Number of points

If setting configured in the I/O assignment tab of the PLC parameter dialog box and the mounted status differ,

“None 0 pt” or an assignment error is displayed.

Therefore, change the I/O assignment setting so that it may match with the mounted status.

When using a redundant base unit, operating status of the power supply module is also displayed. (not displayed

for the Basic model QCPU).

**(3)** **Base**

The status of the base unit and modules on the base unit can be checked.

When there is even one faulty module, the "Module" field color changes according to the status described at the

bottom of the screen.

**(4)** **Mode** Note6.25 **Note25**

Use this option for online module change.

For online module change, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

Manual for the module supporting the online module change

**(5)** **Diagnostics**

Click this button to check an error and status of the selected module.

Note25

Note6.25

#### 6 - 116

**Basic** **performanceHigh**

Since the Basic model QCPU and High Performance model QCPU cannot be changed online, "Mode" cannot be

<!-- page: 299 -->
CHAPTER6 FUNCTIONS

**(6)** **Module's Detailed Information**

Click this button to check the details of the selected module.

For details of the intelligent function module, refer to the manual for the intelligent function module used.

**(7)** **Base Information**

The "Overall Information" and "Base Information" can be checked.

**(a)** **Overall Information**

The number of base units and the number of modules on the base units can be checked.

**(b)** **Base Information**

The name, the number of slots, type, and the number of modules of the selected base unit can be checked.

**(8)** **Product Inf. List**

Individual information (Type, Series, Model name, Points, I/O No., Master PLC, Serial No., and Ver.) of the

mounted CPU module, I/O modules, and intelligent function module can be checked.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Serial
number

Function

version

**Figure 6.79 Product Information List screen**

#### 6 - 117

<!-- page: 300 -->
**(9)** **Detailed information of power supply module**

This screen displays "ON/OFF status", "Error existence", and "Number of momentary power failures" of the power

supply module.

This screen can be displayed when using the power supply module supporting a redundant base unit and this

screen.

**Figure 6.80 Detailed information of power supply module screen**

**Table6.32 Description of the Detailed information of power supply module screen**

|Item|Description|
|---|---|
|ON/OFF status|Displays the status of an input power supply to the redundant power supply module.|
|Error existence|Displays whether a failure (error) occurs in the redundant power supply module.|
|Number of momentary<br>power failures|• When the redundant power supply module of redundant main base unit is selected Displays<br>the number of momentary power failures of the redundant power supply module on the<br>redundant main base unit (display range: 0 to 65535).<br>• When the redundant power supply module of redundant extension base unit is selected<br>Displays "-" and the number of momentary power failures is not counted.|

- In multiple CPU systems, the Detailed information of power supply module screen can be displayed only:

      - when GX Developer is connected to CPU No. 1, or
      - when serial numbers of all CPU modules (first five digits) are "07032" or later.

- Double-clicking the area of power supply module in "Installed status" can also display the screen.

Double-click

Displays the detailed screen
of power supply module

#### 6 - 118

<!-- page: 301 -->
CHAPTER6 FUNCTIONS

**(10)Memory copy status**

This item indicates the execution status of memory copy from the control system CPU module to standby system

CPU module.

     - During normal operation

     - During memory copy from the control system CPU module to standby system CPU module

     - Tracking cable error

**Figure 6.81 Memory copy status**

**(11)Status of the other system**

This item indicates the status of the other system.

     - During normal operation

     - When an error occurs

**Figure 6.82 Status of the other system**

When the Redundant CPU is in the debug mode, however, this item indicates normal operation status even if an

error has occurred in the other system (error status is not indicated).

#### **1** **2** **3** **4** **5** **6** **7** **8**

For details of the system monitor of GX Developer, refer to the following.

GX Developer Version 8 Operating Manual

#### 6 - 119

<!-- page: 302 -->
#### 6.21 LED Display

Operating status of the CPU module can be checked by the LEDs on the front of the CPU module.

For details of LED indications, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

1) 2) 3) 4)

1): Basic model QCPU (Q00JCPU)
2): Basic model QCPU (Q00CPU, Q01CPU)
3): High Performance model QCPU and Process CPU
4): Redundant CPU

**Figure 6.83 LEDs on the front of the CPU module**

#### 6 - 120

<!-- page: 303 -->
CHAPTER6 FUNCTIONS

##### 6.21.1Methods for turning off the LEDs

**(1)** **Methods**

**(a)** **Basic model QCPU**

To turn off the ERR.LED, remove the error cause and then operate the special relay SM50 and special register

SD50 to clear the error (except for reset operation).

**(b)** **High Performance model QCPU, Process CPU, and Redundant CPU**

The LEDs can be turned off by the following operations (except for reset operation.)

**Table6.33 Methods for turing off the LEDs**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Method for turning off the LED|Applicable LED||||
|---|---|---|---|---|
|**Method for turning off the LED**|**ERR.**|**USER**|**BAT.**|**BOOT**|
|Execute the LEDR instruction after resolving the error.|||||
|After resolving the error, clear the error by the special relay SM50 and special<br>register SD50*1(operation continuation error only).|||||
|Turn off the LED by the special relay SM202 and special register SD202.*1|||||

*1: Description of special relays and special registers

: Valid, : Invalid

      - SM50 : Clears an error of the error code stored in SD50 when the CPU module is powered off and then on.

      - SD50 : Stores an code of an error to be cleared.

For details of error codes, refer to the following.

QCPU User's Manual (Hardware Design/Maintenance and Inspection)

      - SM202 : Turns off the LED corresponding to each bit of SD202 when the CPU module is powered off and then on.

      - SD202 : Set an LED to be turned off.

|b15|b8|b4|b0|
|---|---|---|---|
||1/0|1/0||

BOOT LED USER LED

0: Not turn on.
1: Turns on.

**Figure 6.84 Bit structure of the special register SD202**

Configure setting to turn off each LED as follows:

       - Turning off both the Boot LED and USER LED : SD202 = 110H
       - Turning off only the BOOT LED        : SD202 = 100H
       - Turning off only the USER LED        : SD202 = 10H

**(2)** **Methods for not turning on the ERR. LED, USER LED, and BAT. LED**

When an cause number of an LED is deleted in the priority, the LED will not turn on even if an error with the cause

number occurs.

#### 6 - 121

<!-- page: 304 -->
##### 6.21.2LED indication priority

This section describes a priority for error messages stored in the LED display data (SD220 to SD227) in case of an

error.

**(1)** **Displayed error messages and their priorities**

In case of multiple errors, the error messages are displayed with the following conditions.

           - A stop error is always set to the LED display data (SD220 to SD227).

           - An operation continuation error is displayed according to the priority cause number described in this section.

The priority can be changed (set it to the special registers SD207 to SD209).

           - When errors having the same priority occur simultaneously, the error detected first is displayed.

The priority is determined with the special registers SD207 to SD209 as follows.

Basic model QCPU

Default value of cause number

0 bit

0 bit

SD207

SD208

SD209

15 to

SD207

SD208

SD209

15 to 12 11 to 8 7 to 4 3 to

Cause number setting area

Cause number setting area

Ignored

Cause number setting area

High Performance model QCPU and Process CPU

Default value of cause number

15 to 12 11 to 8 7 to 4 3 to 0 bit 15 to 0 bit

15 to

15 to 12 11 to 8 7 to 4 3

to 12 11 to 8 7 to 4 3 to

0 bit

SD208

SD209

Cause number setting area

Cause number setting area

Ignored

Redundant CPU

Cause number setting area

to 12 11 to 8 7 to 4 3 to

0 bit

SD207

SD208

SD209

SD207

SD208

SD209

Default value of cause number

15 to 0 bit

15 to 12 11 to 8 7 to 4 3

Cause number setting area

SD208

SD209

#### 6 - 122

Cause number setting area

Ignored

Cause number setting area

**Figure 6.85 Special registers and bit structure regarding a priority**

<!-- page: 305 -->
CHAPTER6 FUNCTIONS

**(2)** **Priorities and cause numbers**

The following table shows the description and priority of the cause numbers set to the special registers SD207 to
SD209.

**Table6.34 List of cause numbers and priorities**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Priority|Cause<br>number*1<br>(Hexadecimal)|Displayed error message|Remarks|
|---|---|---|---|
|1||• AC/DC DOWN<br>• SINGLE PS.DOWN*2<br>• SINGLE PS.ERROR*2|• Power-off<br>• Redundant base unit power supply voltage drop<br>• Redundant power supply module fault|
|2||• UNIT VERIFY ERR.<br>• FUSE BREAK OFF<br>• SP.UNIT ERROR<br>• SP.UNIT DOWN|• I/O module verification error<br>• Fuse blown<br>• Intelligent function module verification error|
|3||• OPERATION ERROR<br>• SFCP OPE.ERROR<br>• SFCP EXE.ERROR|• Operation error<br>• SFC instruction operation error<br>• SFC program execution error|
|4||• ICM.OPE.ERROR<br>• FILE OPE.ERROR<br>• OPE. MODE DIFF.*3<br>• CAN'T EXE.MODE*3<br>• TRK.TRANS.ERR.*3<br>• TRK.SIZE ERROR*3<br>• TRK.DISCONNECT*3|• Memory card operation error<br>• File access error<br>• Operating status or key switch mismatch<br>• Function disable during current mode<br>• Tracking data communication error<br>• Tracking capacity excess error<br>• Tracking cable not connected, failure, or tracking<br>transfer hardware failure|
|5||• PRG.TIME OVER<br>• MULTI CPU ERROR|• Constant scan setting time-out error<br>• Low-speed execution monitoring time-out error<br>• Another CPU error in multiple CPU systems|
|6||• CHK instruction*4|-|
|7||• Annunciator|-|
|8||-||
|9||• BATTERY ERROR|-|
|10|A|-||
|11|B|• CAN'T SWITCH*3<br>• STANDBY SYS.DOWN*3<br>• MEM.COPY EXE*3|• System switching error<br>• Standby system not started or stop error<br>• Memory copy function execution|

*1: The Basic model QCPU can set the cause number 7 (annunciator) only.

*3: The Basic model QCPU, High Performance model QCPU, and Process CPU cannot display the error message.
*4: The Basic model QCPU cannot use the CHK instruction.

#### 6 - 123

<!-- page: 306 -->
- To remain the LED off even in case of an error, set the cause number setting area (each 4 bits) of SD207 to SD209 that
stores the corresponding cause number to "0".

[Example]

To remain the ERR. LED off even when a fuse blown error is detected, set the cause number setting area where
the cause number "2" is stored to "0".

**Figure 6.86 Cause numbers stored in SD207 to SD209**

Because the cause number "2" is not set, the ERR.LED remains off even if a fuse blown is detected.
In this case, even if another error with the cause number "2" (I/O module verification error or intelligent function module
verification error) is detected, the ERR.LED remains off.

- If "0" is set to the cause number setting area (setting that does not turn on the LED), SM0 (Diagnostic errors) and SM1
(Self-diagnostic error) turn on, and the error code is stored to SD0 (Diagnostic errors).

#### 6 - 124

<!-- page: 307 -->
CHAPTER6 FUNCTIONS

#### 6.22 High Speed Interrupt Function

Note6.26

When an interrupt program is created using the high speed interrupt pointer (I49), the entire program can be executed

at a high speed, being interrupted at intervals of 0.2ms to 1.0ms.Note26

Also, this function improves the I/O response because I/O signal data within the parameter-set range and intelligent

function module buffer memory data are refreshed before and after execution of the high speed interrupt program.

This allows high-accuracy control such as precise position detection.

Interrupt interval: 0.2ms (parameter setting)

#### **1** **2** **3** **4** **5** **6** **7** **8**

Main routine program
(scan time 1ms)

I49 interrupt program

Main routine program

Waiting time

High speed interrupt start

Input (X)

Buffer memory reading

I49 overhead

High speed interrupt
program execution

Buffer memory writing

Output (Y)

High speed interrupt end

Step 0

**Figure 6.87 High speed interrupt timing chart**

The high speed interrupt function includes the following:

END

Note26

Note6.26

**Basic** **performanceHigh** **Process** **Redundant**

The Basic model QCPU, Q02CPU, Process CPU, and Redundant CPU do not support the high speed interrupt

function.

When using the high speed interrupt function for the High Performance model QCPU, check the versions of the CPU

#### 6 - 125

<!-- page: 308 -->
##### 6.22.1High speed interrupt program execution function

This function executes an interrupt program according to the high speed interrupt pointer (I49).

**(1)** **Setting method**

In the PLC system tab of the PLC parameter dialog box, click the High speed interrupt setting button in the

System interrupt settings area.

Enter a value in the range of 0.2 to 1.0 (ms) for "High speed interrupt I49 fixed scan interval".

Set a value within
the range of 0.2 to
1.0ms.

**Figure 6.88 High speed interrupt setting**

**(2)** **Precautions**

**(a)** **High speed interrupt while interrupt is disabled**

The high speed interrupt program is not executed while interrupt is disabled.

It becomes executable when interrupt is enabled.

For the items that cannot start the high speed interrupt due to disabled interrupt, refer to Section 6.22.4(3).

**(b)** **When a high speed interrupt is ignored**

If the interrupt-disabled period continues longer than the set interrupt interval, a high speed interrupt may be

ignored.

High speed interrupt is ignored once when it occurs twice during interrupt-disabled period.

**(c)** **High speed interrupt program execution**

This function is executed when all of the following conditions are satisfied.

            - The EI instruction is being executed.

            - The CPU module is in the RUN status.

            - The high speed interrupt pointer (I49) is not masked by the IMASK instruction.

(By default, it is not masked.)

For the IMASK and EI instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 6 - 126

<!-- page: 309 -->
CHAPTER6 FUNCTIONS

##### 6.22.2High speed I/O refresh and high speed buffer transfer functions

High speed I/O refresh is a function that updates I/O signal data between I/O modules and intelligent function modules

and the CPU module at the specified interrupt intervals.

High speed buffer transfer is a function that updates data between intelligent function module buffer memories and

CPU module devices at the specified interrupt intervals.

**(1)** **Setting method**

Set the following in the High speed interrupt setting dialog box.

          - "High speed interrupt I49 fixed scan interval"

          - "High speed I/O refresh setting"

          - "High speed buffer transfer setting"

Set refresh ranges for X/Y.

**Figure 6.89 High speed interrupt setting dialog box**

#### 6 - 127

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 310 -->
**Table6.35 High speed I/O refresh setting and high speed buffer transfer setting**

|Item|Setting item|Description|Restriction|Number of<br>settings|
|---|---|---|---|---|
|High speed I/O<br>refresh setting|Points (DEC.)|Number of transferred bits<br>(16 to I4096)|• I/O modules and intelligent function<br>modules only<br>• Specify multiples of 16 only *1|Up to six settings<br>for X input and Y<br>output,<br>respectively|
|High speed I/O<br>refresh setting|Start (HEX.)|Start device number<br>(X0 to X0FF0/Y0 to Y0FF0)|||
|High speed I/O<br>refresh setting|End (HEX.)|End device number<br>(X00E to X0FFF/Y00E to<br>Y0FFF)|||
|High speed buffer<br>transfer setting|Starting I/O No. (HEX.)|Starting I/ONo.<br>10H<br>(0 to FFH)|Intelligent function modules only *2|Up to six settings<br>for read and write,<br>respectively|
|High speed buffer<br>transfer setting|Points (DEC.)|Number of transferred<br>words|• Intelligent function modules only<br>• Specify even addresses and even<br>words only*3||
|High speed buffer<br>transfer setting|Buffer memory start|Start address<br>(0 to FFFFH)|||
|High speed buffer<br>transfer setting|Buffer memory end|End address<br>(FFFD to FFFFH)|||
|High speed buffer<br>transfer setting|PLC side device start|Start device number|D, W, R, and ZR only||
|High speed buffer<br>transfer setting|PLC side device end|End device number|||

*1: Only multiples of 16 can be set for both the start device number and the number of transferred bits.

*2: The AnS/A series special function modules are not included because the AnS/A series extension base unit (QA1S5 B, QA1S6 B,

QA1S6ADP+A1S5 B/A1S6 B, QA6 B, and QA6ADP+A5 B/A6 B) cannot be connected.
If connected, "PARAMETER ERROR" (error code: 3006) occurs.
This "PARAMETER ERROR" (error code: 3006) also occurs when an error is detected during the intelligent function module mounting
status check or buffer memory size check.
*3: An odd address is allowed only when the specified number of transferred words is 1.

Use of a main base unit is recommended for these functions.
(Access time to modules mounted on a main base unit is shorter than access time to modules on an extension base unit.)

**(2)** **Execution of the high speed I/O refresh and high speed buffer transfer**

**functions**

These functions are executed when all of the following conditions are satisfied.

           - The EI instruction is being executed.

           - The CPU module is in the RUN status.

           - The high speed interrupt pointer (I49) is not masked by the IMASK instruction.

(By default, it is not masked.)

For the IMASK and EI instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 6 - 128

<!-- page: 311 -->
CHAPTER6 FUNCTIONS

##### 6.22.3Processing time

The following shows each processing time during the period from the start to the end of the high speed interrupt

function.

Main routine program

Waiting time

High speed interrupt start

Input (X)

Buffer memory reading

I49 overhead

High speed interrupt
program execution

Buffer memory writing

Output (Y)

High speed interrupt end

**Figure 6.90 The start-to-end high speed interrupt function processing**

**Table6.36 Processing times related to the high speed I/O refresh and high speed buffer transfer**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Processing time|
|---|---|
|Waiting time|Up to 37.5<br>s (More than 37.5<br>s may be required to process some of instructions.)<br>Up to 40<br>s when any of CC-Link IE Controller Network modules, MELSECNET/H modules, CC-<br>Link modules, and intelligent function modules are mounted on an extension base unit.|
|High speed interrupt start+High<br>speed interrupt end|22<br>s|
|X input|Main base unit: Time=0.14<br>(total of<br> points)+0.65<br>(number of settings)+0.85<br>Extension base unit: Time=0.21<br>(total of points)+0.65<br>(number of settings)+0.85<br>(Calculation example) When a main base unit is used, the number of settings is 1, and 16 points<br>are set for X, the time is 3.74<br>s.|
|Buffer memory reading|Main base unit:<br>• 16 words or less ••• Time=0.47<br>(total number of transferred words)+2.85<br>(number of<br>settings)+0.95<br>• More than 16 words••• Time=0.5<br>(total number of transferred words)+0.95<br>Extension base unit:<br>• 16 words or less••• Time=1.07<br>(total number of transferred words)+2.85<br>(number of<br>settings)+0.95<br>• More than 16 words ••• Time=1.1<br>(total number of transferred words)+0.95<br>(Calculation example) When a main base unit is used, the number of settings is 1, and two words<br>are to be transferred, the time is 4.74<br>s.|
|I49 overhead|41<br>s|
|High speed interrupt program<br>execution|Depends on the user-created interrupt program.|

(To the next page)

#### 6 - 129

<!-- page: 312 -->
6 - 130
Table6.36 Processing times related to the high speed I/O refresh and high speed buffer transfer (continued)
Item
Processing time
Buffer memory writing
Main base unit:
• 16 words or less ••• Time=0.47
(total number of transferred words)+2.65
(number of
settings)+0.95
• More than 16 words••• Time=0.55
(total number of transferred words)+0.95
Extension base unit:
• 16 words or less••• Time=1.07
(total number of transferred words)+2.65
(number of
settings)+0.95
• More than 16 words ••• Time=1.15
(total number of transferred words)+0.95
(Calculation example) When a main base unit is used, the number of settings is 1, and two words
are to be transferred, the time is 4.54
s.
Y output
Main base unit: Time=0.13
(total of Y points)+1.55
Extension base unit: Time=0.2
(total of Y points)+1.55
(Calculation example) When a main base unit is used, the number of settings is 1, and 16 points
are set for Y, the time is 3.63
s.

<!-- page: 313 -->
CHAPTER6 FUNCTIONS

##### 6.22.4Restrictions

This section describes restrictions on execution of the high speed interrupt function.

If the function is executed incorrectly, "WDT ERROR" may occur or the high speed interrupt may not be executed at

the specified intervals.

There are the following four kinds of restriction items

(1) Restrictions that apply to all the high speed interrupt setting

(2) Restrictions that apply to the high speed interrupt only

(3) Items that delay the high speed interrupt start due to disabled interrupt

(4) Items other than the above ((1) to (3))

The time required for running interrupt program once must not exceed the specified interrupt interval.

(If exceeded, the operation of the high speed interrupt cannot be guaranteed.)

**(1)** **Restrictions that apply to all the high speed interrupt setting**

**Table6.37 Restrictions that apply to all the high speed interrupt setting**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Restriction|When used|
|---|---|---|
|Base unit|QA1S5<br>B, QA1S6<br>B,<br>QA1S6ADP+A1S5<br>B/A1S6<br>B, QA6<br>B and<br>QA6ADP+A5<br>B/A6<br>B cannot be used.|"PARAMETER ERROR" is detected.|
|Multiple CPU system|Not available for multiple CPU systems.|Availability is checked when parameters are set in GX<br>Developer.|
|Instruction|The PR/PRC, UDCNT1/2, PLSY, PWM, SPD,<br>and PLOADP/PUNLOADP/PSWAPP<br>instructions are not executable.|An error is detected without executing the instruction.|
|Instruction|Any instruction of which processing time is<br>longer than the high speed interrupt interval<br>cannot be used.|Since interrupt is disabled during instruction execution, high<br>speed interrupt is not executed at the specified intervals.|
|Programming unit|No programming unit can be connected.|Response to instruction search slows down.<br>Or, a communication error may be detected on the<br>programming unit.|
|SFC|The following two SFC functions are not<br>executable.<br>• SFC transition monitoring check using<br>SM90 to SM99 and SD90 to SD99<br>• Periodic execution block function|These functions are ignored without being executed.|
|Sampling trace|Periodic sampling trace cannot be used.<br>(Available when each scan or detailed<br>conditions are set.)|Sampling trace is ignored without being executed.<br>(Trace results may not be read out when reading trace data.)|
|Interrupt program<br>(I0 to I48, I50 to I255),<br>fixed scan execution<br>type program|Interrupt programs (I0 to I48 and I50 to I255)<br>and the fixed scan execution type program<br>are not executable.|The high speed interrupt cannot be executed at the specified<br>intervals during execution of an interrupt program or the fixed<br>scan execution type program because multiple interrupts are<br>disabled.|
|Online change<br>(ladder mode and files)|Online change is not executable.|Since interrupts are disabled while writing a file in the RUN<br>status, the high speed interrupt cannot be executed at the<br>specified intervals due to delay of the start, and requires the<br>following time.<br>• Up to 102<br>s for online change (ladder mode)<br>• Up to 300ms for online change (files)|

(To the next page)

#### 6 - 131

<!-- page: 314 -->
**Table6.37 Restrictions that apply to all the high speed interrupt setting (continued)**

|Item|Restriction|When used|
|---|---|---|
|File register that is the<br>same name as a<br>program name|File register that is the same name as a<br>program name cannot be used.|The high interrupt cannot be executed at the specified intervals<br>since interrupts are disabled when switching to the file register<br>that is the same name as a program name. Because of this,<br>the following time is required.<br>• 410<br>s for the standard RAM<br>• 400<br>s+100<br>s<br>Number of program files for an SRAM card|
|Local device|Local devices cannot be used.|The high interrupt cannot be executed at the specified intervals<br>since interrupts are disabled when switching to a local device.<br>Because of this, the following time is required.<br>• 390<br>s+170<br>s<br>n for the standard RAM<br>• 390<br>s+950<br>s<br>n for an SRAM card<br>(n: number of program files)|
|Command of the<br>intelligent function<br>module that accesses<br>the CPU module|CPU access commands cannot be issued<br>from the intelligent function module that<br>accesses the CPU module such as the<br>QJ71C24 or QJ71E71.|Since interrupts are disabled when issuing a CPU access<br>command, the high speed interrupt cannot be executed at the<br>specified intervals due to delay of the start.<br>• Reading or writing of N points: (0.07<br>N+34)<br>s<br>• Random reading or writing of N points: (0.07<br>N+101)<br>s|
|Monitoring via other<br>stations|Monitoring via any of CC-Link IE Controller<br>Network modules, MELSECNET/H modules,<br>or intelligent function modules such as the<br>QJ71C24 cannot be executed during<br>monitoring its own station<br>.|If a self-monitoring request and a request for monitoring via<br>any intelligent function module are overlapped, interrupt-<br>disabled time is increased. The high speed interrupt cannot be<br>executed at the specified intervals due delay of the start<br>(102<br>s).|
|Interrupt counter|The interrupt counter corresponding to<br>interrupt pointer I49 cannot be used.|Even if the interrupt counter is set, the setting for I49 is<br>ignored, and the high speed interrupt I49 is executed normally.<br>(Interrupt programs of other interrupt pointers are not<br>executed, and the interrupt counter is executed.)|

**(2)** **Restrictions that apply to the high speed interrupt only**

**Table6.38 Restrictions that apply to the high speed interrupt only**

|Item|Restriction|When used|
|---|---|---|
|Device comment|In high speed interrupt programs, any device<br>comment that has the same name as the<br>program name is not saved and restored.|The written device comment of the high speed interrupt<br>program is changed.|
|Index register|In high speed interrupt sequences, the index<br>register is not saved and restored.|The index register of the high speed interrupt program is<br>changed.|
|Access execution flag<br>(SM390)|In high speed interrupt programs, the access<br>execution flag SM390 is not saved and<br>restored.|The SM390 value of the high speed interrupt program is<br>changed.|
|Forced on/off|The high speed X/Y refresh area cannot be<br>forced to turn on or off.|The forced on/off is not executed in the high speed interrupt,<br>being ignored.<br>(No timeout error will occur.)|
|Monitoring condition<br>setting|No setting is allowed for the high speed<br>interrupt program.|The setting is not executed normally.<br>(No timeout error will occur.)|
|Execution time<br>measurement|No setting is allowed for the high speed<br>interrupt program.|The setting is not executed, being ignored.<br>(No timeout error will occur.)|

#### 6 - 132

<!-- page: 315 -->
6 - 133
CHAPTER6 FUNCTIONS
1
2
3
4
5
6
7
8
6.22  High Speed Interrupt Function
6.22.4  Restrictions
(3) Items that delay the high speed interrupt start due to disabled interrupt
(4) Items other than the above ((1) to (3))
(a) Interrupt program/Fixed scan program setting in the PLC parameter dialog box
The "High speed execution" setting is disabled for the high speed interrupt function.
(b) High speed buffer transfer
If the file register area outside the setting range (the range exceeding the maximum points) is used, no error
will occur and data will not be transferred to the out-of-range area. (Data in other devices will not be destroyed.)
(c) Programming precautions
There are the same kinds of programming precautions as other interrupt programs. (
 Section 2.2.3)
Table6.39 Items that delay the high speed interrupt start due to disabled interrupt
Item
Precaution
Instruction
During instruction execution, any interrupt is disabled.
Link refresh
During a refresh (bus access), any interrupt is disabled.
For a refresh of CC-Link IE Controller Network modules, MELSECNET/H modules, CC-Link modules, and
intelligent function modules, waiting time is up to 37.5
s when mounting these modules on a main base unit,
and up to 40
s when using an extension base unit.
Execution of multiple
programs
During execution of multiple programs or during program switching, any interrupt is disabled. The waiting time is
30
s.
For the high speed interrupt function setting, use of a single program is recommended.
Monitoring
The following waiting time is required for the ladder monitor, the device batch monitor, and the entry data
monitor.
(0.096
number of device points+20)
s
AC DOWN
The high speed interrupt start delays up to 20ms.

<!-- page: 316 -->
Note6.27
#### 6.23 Interrupt from Intelligent Function Module Note27

The CPU module can execute an interrupt program (I ) by the interrupt request from the intelligent function module.

For example, the serial communication module can receive data by an interrupt program when the following data

communication functions are executed.

           - Data reception during the communication by nonprocedural protocol

           - Data reception during the communication by bidirectional protocol

Using an interrupt program enables a CPU module to receive data quickly.

External device to be communicated

CPU module

**I**

**Figure 6.91 Interrupt from a serial communication module**

**(1)** **Setting an interrupt from the intelligent function module**

To execute an interrupt program by an interrupt from the intelligent function module, select "Intelligent function

module interrupt pointer setting" in "Interrupt pointer setting" at "Intelligent function module setting" of the PLC

system tab in the PLC parameter dialog box.

To configure intelligent function module parameters at intelligent function module is also required.

For execution of an interrupt program by an interrupt from the intelligent function module, refer to the following.

Manual of the intelligent function module used

Note27

Note6.27

#### 6 - 134

For the numbers of interrupt pointers available for an interrupt from the intelligent function module, refer to Section 9.10.

**Basic**

When using an interrupt from the intelligent function module for the Basic model QCPU, check the versions of the CPU

<!-- page: 317 -->
CHAPTER6 FUNCTIONS

Note6.28
#### 6.24 Serial Communication Function Note28

**(1)** **Definition**

This function communicates in the MC protocol [*1] by connecting the RS-232 interface of the CPU module,

personal computer, and HMI by RS-232 cable.

This section describes the specifications, functions, and various settings of the function.

*1: The MC protocol is an abbreviation for the MELSEC communication protocol.
The MELSEC communication protocol is a communication method to access from an external device to the CPU module
according to the communication procedure for the Q series programmable controller (such as a serial communication
module, Ethernet module).
For the MC protocol, refer to the following.

MELSEC Communication Protocol Reference Manual

Communication in the MC protocol

**Figure 6.92 Communication with personal computer or HMI**

    - A personal computer or HMI can communicate with a CPU module by the serial communication function only when the
CPU module is connected to it.
The CC-Link IE Controller Network, MELSECNET/H, Ethernet, or CC-Link cannot be communicated with another
station.

    - The serial communication function is not used for connection of GX Developer or GX Configurator with the CPU
module.

Note28

#### **1** **2** **3** **4** **5** **6** **7** **8**

Note6.28

**Basic** **performanceHigh** **Process** **Redundant**

When using the Q00JCPU, High Performance model QCPU, Process CPU, or Redundant CPU, the serial

communication function cannot be used.

#### 6 - 135

<!-- page: 318 -->
**(2)** **Specifications**

**(a)** **Transmission specifications**

Table6.40 shows the transmission specifications of RS-232 for the serial communication function of the CPU

module.

Check that the specifications of the personal computer and HMI match those of Table6.40 before using the

function.

**Table6.40 Transmission specifications of the serial communication function**

|Item|Default|Setting Range|
|---|---|---|
|Communication method|Full-duplex communication|-|
|Synchronization method|Asynchronous method|-|
|Transmission speed*1|19.2kbps|9.6kbps, 19.2kbps, 38.4kbps, 57.6kbps, 115.2kbps|
|Data format|• Start bit: 1<br>• Data bit: 8<br>• Parity bit: Odd<br>• Stop bit: 1|-|
|MC protocol format*2<br>(Automatic detection)|• Format 4 (ASCII)<br>• Format 5 (binary)|-|
|Frame*2|• QnA-compatible 3C frame<br>• QnA-compatible 4C frame|-|
|Transmission control|DTR/DSR control|-|
|Sum check*1|Checked|Checked/not checked|
|Transmission wait time*1|No waiting time|No waiting time, 10ms to 150ms (in increments of 10ms)|
|RUN write setting*1|Prohibited (deselected)|Permit (checked), prohibited (deselected)|
|Overall cable distance|15m|-|

*1: Can be set in the PLC parameter dialog box.
*2: Table6.41 shows the relationship between the MC protocol formats and frames.

**Table6.41 Relationship between the MC protocol formats and frames**

|Function||Format 4|Format 5|
|---|---|---|---|
|Communication in ASCII code|QnA-compatible 3C frame|||
|Communication in ASCII code|QnA-compatible 4C frame|||
|Communication in binary code|QnA-compatible 4C frame|||

: Available, : Unavailable

#### 6 - 136

<!-- page: 319 -->
CHAPTER6 FUNCTIONS

**(b)** **RS-232 connector specifications**

Table6.42 shows the specifications of the RS-232 connector for the CPU module.

**Table6.42 RS-232 connector specifications**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Appearance|Pin number|Signal|Signal Name|
|---|---|---|---|
|Mini-Din<br>6 pins<br>(female)<br>3<br>2<br>6<br>4<br>5<br>1|1|RD(RXD)|Receive data|
|Mini-Din<br>6 pins<br>(female)<br>3<br>2<br>6<br>4<br>5<br>1|2|SD(TXD)|Send data|
|Mini-Din<br>6 pins<br>(female)<br>3<br>2<br>6<br>4<br>5<br>1|3|SG|Signal ground|
|Mini-Din<br>6 pins<br>(female)<br>3<br>2<br>6<br>4<br>5<br>1|4|-||
|Mini-Din<br>6 pins<br>(female)<br>3<br>2<br>6<br>4<br>5<br>1|5|DR(DSR)|Data set ready|
|Mini-Din<br>6 pins<br>(female)<br>3<br>2<br>6<br>4<br>5<br>1|6|ER(DTR)|Data terminal ready|

**(c)** **RS-232 cable**

The following RS-232 cable can be used for connection of the CPU module to the personal computer or HMI.

  - QC30R2 (cable length: 3m)

  - CH-M096234-*** (manufactured by CHUGAI Co., Ltd.)

Cable with a Mini-DIN connector on one side and without connector on the other side

*** indicates a cable length, which can be lengthened up to 15m in units of 0.1m.

(CPU module side)

on CPU module side

|Pin number|1|2|3|4|5|6|Metal shell|
|---|---|---|---|---|---|---|---|
|**Signal**|**RD**|**SD**|**SG**|**-**|**DR**|**ER**||
|Wire core|Red|Black|Green/<br>White|-|Yellow|Brown|Shield|

**Figure 6.93 Effective length and signal layout of RS-232 cable**

To fix the RS-232 cable to the CPU module, the use of the RS-232 connector disconnection prevention holder (Q6HLD-R2)
is recommended. For the Q6HLD-R2, refer to the following.

Q6HLD-R2 Type RS-232 Connector Disconnection Prevention Holder User's Manual

#### 6 - 137

<!-- page: 320 -->
**(3)** **Functions**

Table6.43 shows the MC protocol commands that can be executed by the serial communication function.

**Table6.43 MC protocol commands supported by the serial communication function**

|Function|||Command|Processing|Number of processing<br>points|
|---|---|---|---|---|---|
|Device<br>memory|Batch read|In units of<br>bits|0401(00<br>1)|Reads bit devices in units of 1 point.|ASCII: 3584 points<br>BIN : 7168 points|
|Device<br>memory|Batch read|In units of<br>words|0401(00<br>0)|Reads bit devices in units of 16 points.|480 words (7680 points)|
|Device<br>memory|Batch read|In units of<br>words|0401(00<br>0)|Reads word devices in units of 1 point.|480 points|
|Device<br>memory|Batch write*1|In units of<br>bits|1401(00<br>1)|Writes bit devices in units of 1 point.|ASCII: 3584 points<br>BIN : 7168 points|
|Device<br>memory|Batch write*1|In units of<br>words|1401(00<br>0)|Writes bit devices in units of 16 points.|4480 words (7680 points)|
|Device<br>memory|Batch write*1|In units of<br>words|1401(00<br>0)|Writes word devices in units of 1 point.|480 points|
|Device<br>memory|Random<br>read*2*3|In units of<br>words|0403(00<br>0)|Reads bit devices in units of 16 points or 32 points by specifying<br>the device or device number at random.|96 points|
|Device<br>memory|Random<br>read*2*3|In units of<br>words|0403(00<br>0)|Reads word devices in units of 1 point or 2 points by specifying the<br>device or device number at random.||
|Device<br>memory|Test*1<br>(Random write)|In units of<br>bits|1402(00<br>1)|Sets/resets bit devices in units of 1 point by specifying the device<br>or device number at random.|94 points|
|Device<br>memory|Test*1<br>(Random write)|In units of<br>words*2|1402(00<br>0)|Sets/resets bit devices in units of 16 points or 32 points by<br>specifying the device or device number at random.|*5|
|Device<br>memory|Test*1<br>(Random write)|In units of<br>words*2|1402(00<br>0)|Writes word devices in units of 1 point or 2 points by specifying the<br>device or device number at random.||
|Device<br>memory|Monitor<br>registration<br>*2*3*4|In units of<br>words|0801(00<br>0)|Registers bit devices to be monitored in units of 16 points or 32<br>points.|96 points|
|Device<br>memory|Monitor<br>registration<br>*2*3*4|In units of<br>words|0801(00<br>0)|Registers word devices to be monitored in units of 1 point or 2<br>points.|96 points|
|Device<br>memory|Monitor|In units of<br>words|0802(00<br>0)|Monitors devices registered for monitoring.|Number of monitor registration<br>points|

*1: To perform online change, check the "Permit" checkbox under "RUN write setting".
*2: Devices such as TS, TC, SS, SC, CS, and CC cannot be specified in units of words. For the monitor registration, an error (4032H) occurs

during the monitor operation.
*3: The specified monitor condition cannot be used.
*4: Do not execute monitor registration from multiple external devices. If executed, the last monitor registration becomes valid.
*5: Set the number of processing points within the range of the following calculation formula.

(Number of word access points) 12 + (number of double word access points) 14 960

    - One point of a bit device corresponds to 16 bits for word access or to 32 bits for double word access.

    - One point of a word device corresponds to one word for word access or to two words for double word access.

#### 6 - 138

<!-- page: 321 -->
CHAPTER6 FUNCTIONS

**(4)** **Accessible devices**

Table6.44 shows accessible devices by the serial communication function.

**Table6.44 Accessible devices by the serial communication function**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Category|Device||Device code*1||Device number range||
|---|---|---|---|---|---|---|
|**Category**|**Device**||**ASCII**|**Binary**|||
|Internal system<br>device|Function input||---||(Cannot be accessed)|Hexadecimal|
|Internal system<br>device|Function output||---|||Hexadecimal|
|Internal system<br>device|Function register||---|||Decimal|
|Internal system<br>device|Special relay||SM|91H|Within the device number range<br>of the CPU module accessed.<br>Note, however, that local devices<br>cannot be<br>accessed.|Decimal|
|Internal system<br>device|Special register||SD|A9H||Decimal|
|Internal user<br>device|Input||X*|9CH||Hexadecimal|
|Internal user<br>device|Output||Y*|9DH||Hexadecimal|
|Internal user<br>device|Internal relay||M*|90H||Decimal|
|Internal user<br>device|Latch relay||L*|92H||Decimal|
|Internal user<br>device|Annunciator||F*|93H||Decimal|
|Internal user<br>device|Edge relay||V*|94H||Decimal|
|Internal user<br>device|Link relay||B*|A0H||Hexadecimal|
|Internal user<br>device|Data register||D*|A8H||Decimal|
|Internal user<br>device|Link register||W*|B4H||Hexadecimal|
|Internal user<br>device|Timer|Contact|TS|C1H||Decimal|
|Internal user<br>device|Timer|Coil|TC|C0H|||
|Internal user<br>device|Timer|Current value|TN|C2H|||
|Internal user<br>device|Retentive timer|Contact|SS|C7H||Decimal|
|Internal user<br>device|Retentive timer|Coil|SC|C6H|||
|Internal user<br>device|Retentive timer|Current value|SN|C8H|||
|Internal user<br>device|Counter|Contact|CS|C4H||Decimal|
|Internal user<br>device|Counter|Coil|CC|C3H|||
|Internal user<br>device|Counter|Current value|CN|C5H|||
|Internal user<br>device|Link special relay||SB|A1H||Hexadecimal|
|Internal user<br>device|Link special register||SW|B5H||Hexadecimal|
|Internal user<br>device|Step relay||S*|98H||Decimal|
|Internal user<br>device|Direct input*2||DX|A2H||Hexadecimal|
|Internal user<br>device|Direct output*2||DY|A3H||Hexadecimal|
|Index register|||Z*|CCH|Within the device number range<br>of the CPU module<br>accessed|Decimal|
|File register*3|File register||R*|AFH||Decimal|
|File register*3|File register||ZR|B0H||Hexadecimal|

*1: This is a code specified in MC protocol messages. When communicating data in ASCII code, specify the code in two characters. If the
code consists of only one character, add "*" (ASCII code: 2AH) or a space (ASCII code: 20H) after the character.

*2: Devices of DX/DY1000 or later are not available. Use X/Y devices to access devices of X/Y1000 or later.
*3: The Q00UJCPU does not support these devices.

#### 6 - 139

<!-- page: 322 -->
**(5)** **Setting of transmission specifications**

Set Transmission speed, Sum check, Transmission wait time, and Run write setting of the serial communication

function in the Serial tab of the PLC parameter dialog box.

           - Select "Use serial communication" in communication with the personal computer or HMI.

           - Set Transmission speed, Sum check, Transmission wait time, and Run write setting in the tab.

Click here to use the serial
communication function.

Set Transmission speed,
Sum check, Transmission
wait time, and Run write
setting.

**Figure 6.94 Serial tab**

**(6)** **Precautions**

**(a)** **Switching connection to GX Developer during communication with such as HMI**

The CPU module can switch connection to GX Developer during communication with the personal computer or

HMI with the serial communication function.

However, the personal computer or HMI in communication by the serial communication function results in a

communication error.

For startup methods of the personal computer and HMI when they are reconnected to the CPU module, refer to

the manual for used device.

**(b)** **Transmission speed set in the Transfer Setup screen**

When "Use serial communication" is selected, the transmission speed set in the Transfer setup screen of GX

Developer is ignored.

**(c)** **Communication error**

If any of the following conditions is met, no response is returned (a communication error occurs). Take a

corrective action.

            - The serial communication function is set not to be used.

            - Communication is made at different transmission speed and data format.

            - A frame to be sent has no correct starting end or terminal.

                     - 3C frame format 4: ENQ/CR + LF

                     - 4C frame format 4: ENQ/CR + LF

                     - 4C frame format 5 [*1] : DLE+STX/DLE + ETX

*1: When "Sumcheck enable" is set, the sumcheck code is included.
          - The frame identification number of a frame to be sent is incorrect.
         - The number of transmission bytes is under the header part size.

#### 6 - 140

<!-- page: 323 -->
CHAPTER6 FUNCTIONS

**(7)** **Error codes during communication with the serial communication function**

Table6.45 shows the error codes, error description, and corrective actions sent from the CPU module to the

external device when an error occurs during communication with the serial communication function.

**Table6.45 Error codes sent from the CPU module to external device**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Error code<br>(Hexadeci-<br>mal)|Error item|Description|Corrective action|
|---|---|---|---|
|4000H<br>to<br>4FFFH|-|Error detected by the CPU module (error occurred by other<br>than the serial communication function)|Refer to the QCPU User's Manual (Hardware Design,<br>Maintenance and Inspection), and take corrective action.|
|7153H|Frame length<br>error|The length of received message is outside the permissible<br>range.|Review the sent message.<br>Modify the message so that the number of access points<br>may be within the permissible range.|
|7155H|Unregistered<br>monitor error|A monitor request was given before monitor registration.|Give a monitor request after registering a device to be<br>monitored..|
|7164H|Request data<br>error|The requested data or device specification method is wrong.|Check the sent message/requested data of the external<br>device, correct it, and restart communication.|
|7167H|Disabled during<br>RUN|A write command was specified while online change is<br>disabled.|• Enable the online change and restart communication.<br>• Set the CPU module to STOP and restart<br>communication.|
|7168H||The selected command cannot be executed in the RUN<br>status.|Set the CPU module to STOP and restart<br>communication.|
|716DH|Monitor<br>registration error|The QnA-compatible 3C/4C frame was not used for monitor<br>registration.|Perform the monitor registration again.|
|7E40H|Command error|A subcommand or a command that does not exist is<br>specified.|Check and correct the sent message of the external<br>device and restart communication.|
|7E41H|Data length error|The number of points specified for random write/ read<br>exceeds the number of points enabled for communication.|Check and correct the sent message of the external<br>device and restart communication.|
|7E42H|Data count error|The requested number of points exceeds the range of the<br>command.|Check and correct the sent message of the external<br>device and restart communication.|
|7E43H|Device error|The device specified does not exist.<br>The device specified cannot be specified by the<br>corresponding command.|Check and correct the sent message of the external<br>device and restart communication.|
|7E47H|Continuous<br>request error|The next request was received before the response message<br>was returned.|Do not give continuous requests from the external<br>device.<br>Match the monitoring time of timer 1 with the time-out<br>time of the external device.|
|7E4FH|Number of<br>device points<br>error|The number of access points is incorrect.|Check and correct the sent message of the external<br>device and restart communication.|
|7E5FH|Request<br>destination<br>module I/O<br>number error|The I/O number of the request destination module is error.|Correct the I/O number of the module to which data are<br>sent.|
|7E64H|Number of<br>registration<br>points range<br>error|The number of registration points (word/bit) is outside the<br>range.|Correct the setting value of the number of registration<br>points (word/bit).|
|7F01H|Buffer full error|The next data was received before processing received data.|Increase the transmission intervals by such as<br>handshake with the external device.|
|7F21H|Receive header<br>section error|The command (frame) section specified is in error.|Check and correct the sent message of the external<br>device and restart communication.|
|7F21H|Receive header<br>section error|The ASCII code received cannot be converted into binary.||
|7F22H|Command error|The command or device specified does not exist.|Check and correct the sent message of the external<br>device and restart communication.|
|7F23H|MC protocol<br>message error|The data (such as ETX, CR+LF) specified after the character<br>part does not exist or in error.|Check and correct the sent message of the external<br>device and restart communication.|

(To the next page)

#### 6 - 141

<!-- page: 324 -->
**Error code**
**(Hexadeci-**

**mal)**

**Table6.45 Error codes sent from the CPU module to external device (continued)**

Reduce the communication speed and restart
communication.
Check the CPU module for momentary power failure.
(For the CPU module, use the special register SD53 to
check.)
When an momentary power failure occurs, remove its
cause.

 - Match the setting of the CPU module with that of the
external device.

 - Take noise reduction measures.

Perform DTR control and make communication to
prevent a buffer full error.

Check and correct the sent message of the external
device and restart communication.
(The station number may not be set. Communication
with other stations via MELSECNET/H and Ethernet is
not made.)

#### 6 - 142

|Error item|Description|
|---|---|
|Sumcheck error|The calculated sumcheck does not match the received<br>sumcheck.|
|Overrun error|The next data was received before the CPU module<br>completed receive processing.|
|Parity error|• The parity bit setting does not match.<br>• Communication line became unstable by powering on/off<br>the target device.<br>• Noise is generated on the communication line.|
|Buffer full error|The receive buffer of the OS overflew and the received data<br>was skipped.|
|-|Error detected by the MELSECNET/H network system|

<!-- page: 325 -->
CHAPTER6 FUNCTIONS

#### 6.25 Service Processing

Service processing is the communication processing with GX Developer and external devices.

The service processing refers to the following:

          - Communications via intelligent function modules (A link refresh from network modules is not included.)

          - Communications via USB cables and RS-232 cables (Communications with GX Developer or GOT.)

##### 6.25.1Module service interval time read

The module service interval designates the intervals of transient requests such as monitoring, test, and program

writing and reading.

The CPU module can monitor the service interval time (time from service acceptance to next service acceptance) of

the intelligent function module, network module, or GX Developer.

This indicates the frequency of access from external devices to the CPU module.

**(1)** **Reading method**

Operate the special relay and special registers shown inTable6.46.

**Table6.46 Special relay and special registers that read the module service interval time**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Number|Name|Description|
|---|---|---|
|SM551|Module service interval time<br>read|Turning off and then on this relay reads the module service interval time of the intelligent function module<br>specified at the special register SD550 to SD551 and SD552 (on: Reading, off: Non-processing).|
|SD550|Service interval measurement<br>module|Set the I/O number of the module whose module service interval time is to be measured.<br>Set the I/O number of the peripheral connected to RS-232 or USB interface of the CPU module to FFFFH.|
|SD551,<br>SD552|Service interval read|Stores the service interval time read from the module specified at SD550 when SM551 is turned on.<br>• SD551: In increments of 1ms (within the range of 0 to 65535)<br>• SD552: In increments of 100<br>s (within the range of 0 to 900, stored in increments of 100<br>s)<br>(Example) When the module service interval time is 123.4ms, SD551 is 123 and SD552 is 400.|

**(2)** **Program example**

The program example of Figure 6.95 reads the module service interval time of the intelligent function module at X/

Y160.

I/O number "160" (hexadecimal) is set to SD550.

Module service interval time read is started.

Module service interval time is stored to D551 and D552.

**Figure 6.95 Program example of module service interval time read**

  - The access interval in cyclic communication from a network module is not stored.

  - To read the service interval time when access is made from GX Developer in another station on the network, set the I/
O number of the network module.

#### 6 - 143

<!-- page: 326 -->
#### 6.26 Initial Device Value

**(1)** **Definition**

Note6.29

This function registers data used in a program to the device or the buffer memory of the intelligent function

module without a program.Note29

**(2)** **Application**

Using an initial device value can omit device data setting program by initial processing program.

MOV H100 D0

MOV H2020 D1

Power-on/STOP/RESET

Note29

Note6.29

#### 6 - 144

**Figure 6.96 Data setting by initial program**

**Basic**

When using the initial device value for the Basic model QCPU, check the versions of the CPU module and GX

<!-- page: 327 -->
CHAPTER6 FUNCTIONS

**(3)** **Timing when initial device values are written to the specified device**

The CPU module writes data in the specified initial device value file to the specified device or the buffer memory

of the intelligent function module when the CPU module is powered off and then on, is reset, or is set to the STOP

status and then the RUN status.

#### **1** **2** **3** **4** **5** **6** **7** **8**

Writing of initial device value
(at power off   on, reset, or
STOP   RUN)

**Figure 6.97 Flow of writing initial device value**

**(4)** **Devices that can be used** **[*1]**

The following shows devices that can be used for initial device value.

       - Current timer value (T)       - Link special register (SW)

       - Current retentive timer value (ST)       - File register (R)

       - Current counter value (C)       - File register (ZR)

       - Data register (D)       - Intelligent function module device (U \ G )

       - Special register (SD)       - Link direct device (J \ W, J \ SW )

       - Link register (W)

*1: For available ranges, refer to Section 9.1.

#### 6 - 145

<!-- page: 328 -->
**(5)** **Procedures and settings for using initial device values**

To use initial device values, create initial device value data with GX Developer beforehand, and store the data as

a initial device value file in the program memory, standard ROM, or memory card of the CPU module.

           - Add an initial device value data to the project data list of GX Developer.

The Device initialization range setting screen appears. Set the initial device value range.

The number of settable points is up to 8000 points per range setting.

           - Add device memory data in the project data list of GX Developer.

The device memory screen appears. Set the initial device value data within the initial device value range set

above.

**Figure 6.98 Device initialization range setting screen and device memory screen**

When changing the setting on the Device initialization range setting screen, always execute "Device memory registration/
diversion".
For details of the "Device memory registration/diversion", refer to the following.

GX Developer Version 8 Operating Manual

#### 6 - 146

<!-- page: 329 -->
CHAPTER6 FUNCTIONS

- Set “Initial Device value” in the PLC file tab of the PLC parameter dialog box.

1) For the Basic model QCPU

Select "Use." for "Initial Device value".

2) For the High Performance model QCPU, Process CPU, and Redundant CPU

Select the target memory that stores initial device value file and enter the file name.

**Figure 6.99 PLC file tab (High Performance model QCPU)**

- Write the set initial device value and parameters to the CPU module.

#### 6 - 147

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 330 -->
**(6)** **Precautions**

**(a)** **When initial device value and latch range are overlapped**

In that case, initial device value takes priority. Therefore, the latch range data will be overwritten to the initial

device value data after the CPU module is powered off and then on.

**(b)** **Area disabling the initial device value setting when the CPU module is set from**

**STOP to RUN**

The initial device value are also reflected when the CPU module is set from STOP to RUN.

For an area where an initial device value is not to be set when the CPU module is set from STOP to RUN (data

that are set when the CPU module is powered off and then on and changed by a program), the initial device

value cannot be used.

Use an instruction such as the MOV instruction in the main routine program so that the initial device values will

be set to the specified devices.

Use the TO instruction to write data to the buffer memory of the intelligent function module.

**(c)** **Devices that require module synchronization setting**

When setting the following devices in the Device initialization range setting screen, set "Module

synchronization" in the PLC system tab of the PLC parameter dialog box.

If the setting is not configured, the initial device values may not be set to the target module properly.

       - Intelligent function module device (U \G )

       - Link direct device ( J \W, J \ S W )

For details of the initial device value range setting, setting of the initial device value data, and writing of the initial device
values to the CPU module, refer to the following.

GX Developer Version 8 Operating Manual

#### 6 - 148

<!-- page: 331 -->
CHAPTER6 FUNCTIONS

#### 6.27 Memory Check Function

Note6.30

This function checks whether data in the memories of the CPU module are changed or not due to such as

excessive electric noise.Note30

Program memory check

Processing time required
for program memory check

Execution of program memory check 2)

Execution of program memory check 3)

Execution of program memory check n

|ND|END|0|
|---|---|---|
||Scan time||

**Figure 6.100 Overview of memory check function**

**(1)** **Data to be checked**

When the CPU module is set from STOP to RUN or END processing is performed, the data in execution in the

program memory are compared with data, such as programs and parameters, when they were written to the

program memory of the CPU module.

If they do not match, the CPU module judges that the data in the program memory have been changed and

detects a stop error, "RAM ERROR" (error code: 1106).

#### **1** **2** **3** **4** **5** **6** **7** **8**

Note30

Note6.30

**Basic** **performanceHigh** **Process**

The Basic model QCPU and High Performance model QCPU do not support the memory check function.

When using the function for the Process CPU, check the versions of the CPU module and GX Developer. (

Appendix 2.3)

#### 6 - 149

<!-- page: 332 -->
**(2)** **Setting for memory check**

      - Select the "Check Program memory" checkbox in the PLC RAS(2) tab of the PLC parameter dialog box.

      - Enter a value for "Capacity to be checked at one time".

Setting for program
memory check

Setting range
Q12PHCPU, Q12PRHCPU:
1 to 496(256 steps to 124K steps)
Q25PHCPU, Q25PRHCPU:
1 to 1008(256 steps to 252K steps)

**Figure 6.101 PLC RAS(2) tab**

Data in the program memories of the CPU modules in the control system and standby system are checked.

If the standby system CPU module is in the backup mode, the data amount to be checked at a time is "1” (256

steps) regardless of setting for “Capacity to be checked at one time”.

**(3)** **Execution timing**

Data in a memory is checked at the following timing.

      - When the CPU module is set from STOP to RUN: All areas in the program memory are checked.

      - When END processing is performed: Data are checked at a time by the amount of Capacity to be checked at

one time 256 steps.

**(4)** **Processing time**

**(a)** **When the CPU module is set from STOP to RUN**

The scan time increases by the processing time shown below.

       - Q12PHCPU and Q12PRHCPU: 434ms

       - Q25PHCPU and Q25PRHCPU: 882ms

**(b)** **When END processing is performed while the CPU module is in the RUN status**

The scan time increases by the processing time shown below.

Consider the increase in the scan time when entering a value for "Capacity to be checked at one time" in the

PLC RAS(2) tab of the PLC parameter dialog box.

If the “Capacity to be checked at one time” is set to "4", the processing time is shown below.

3.5 4 256/1024 = 3.5 (ms)

#### 6 - 150

<!-- page: 333 -->
CHAPTER6 FUNCTIONS

**(5)** **Precautions**

**(a)** **Maximum delay time of error detection**

The following shows the maximum delay time from rewrite of program memory data till detection of the

rewritten data.

*1: The maximum program memory capacity for each CPU module is shown below.

    - 12PHCPU, Q12PRHCPU: 124K steps (124 1024 steps)

    - Q25PHCPU, Q25PRHCPU: 252K steps (252 1024 steps)

The sequence program is executed until "RAM ERROR" is detected. Therefore, other errors may be detected

before "RAM ERROR" is detected or an unexpected operation may be performed due to corrupt data in the

program memory.

If “Capacity to be checked at one time” is set to "4" for the Q12PHCPU and the scan time is 10ms, the

maximum delay time is as shown below.

(124 1024)/(4 256) 10 = 1240 (ms)

If an user setting system area is set while the program memory is formatted, the program memory capacity will

reduce by the capacity set for the user setting system area.

For check methods of the user setting system area and program memory capacity, refer to Section 5.2.2.

**(b)** **Instructions that cannot be used during memory check**

If any of the following instructions is executed, "OPERATION ERROR" (error code: 4105) occurs.

     - PLOADP instruction

     - PUNLOADP instruction

     - PSWAPP instruction

**(c)** **Conditions to validate PLC parameters**

After parameters set in the PLC parameter dialog box are written to the CPU module and either of the following

operations is performed, whether the memory check is performed or not can be selected.

     - Powering off and then on the CPU module

     - Resetting the CPU module

**(d)** **Memory check during execution of the COM instruction**

If the COM instruction is executed, the memory check will not be performed.

#### 6 - 151

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 334 -->
### CHAPTER7 COMMUNICATIONS WITH INTELLIGENT FUNCTION MODULE

**(1)** **Intelligent function module**

The intelligent function module allows the CPU module to process analog quantity and high speed pulses that

cannot be processed by the I/O modules.

For example, the analog-digital conversion module, one of the intelligent function modules, uses analog quantity

by converting it into a digital value.

**(2)** **Communication with intelligent function module**

The intelligent function module is equipped with a memory (buffer memory) to store the data taken in from or

output to external devices.

The CPU module writes or reads data to or from the buffer memory of the intelligent function module.

#### 7.1 Communications between CPU Module and Intelligent Function Module

The following table shows the communication methods between the CPU module and intelligent function modules and

the communication timing.

**Table7.1 Communication methods with intelligent function module and the communication timing**

|Communication methods with intelligent<br>function module||Communication timing|||||Reference|
|---|---|---|---|---|---|---|---|
|**Communication methods with intelligent**<br>**function module**||**Power off**<br> **on**|**CPU**<br>**module is**<br>**reset**|**STOP**<br> <br>**RUN*2**|**Instruction**<br>**execution**|**END**<br>**processing**||
|GX Configurator|Initial setting||||-||Section<br>7.1.1|
|GX Configurator|Auto refresh setting|-||||||
|Initial device value|||||-||Section<br>7.1.2|
|FROM or TO instruction*1||-||||-|Section<br>7.1.3|
|Intelligent function module device*1||-||||-|Section<br>7.1.4|
|Intelligent function module dedicated instruction*1||-||||-|Section<br>7.1.5|

: Executed, -: Not executed

*1: Indicates the program that uses the intelligent function module device, FROM or TO instruction, or the intelligent function module
dedicated instruction.
*2: The RUN/STOP switch (RUN/STOP/RESET switch for the Basic model QCPU) is set from STOP RUN (RUN LED flashes.) STOP
RUN.

    - Data, such as initial settings used for communications with intelligent function module, are stored in the CPU module.
For the storage location, refer to Section 5.1.1 and Section 5.1.2.

    - Power off and then on or reset the CPU module to make the initial setting configured in GX Configurator taken effect.

#### 7 - 1

<!-- page: 335 -->
CHAPTER7 COMMUNICATIONS WITH INTELLIGENT FUNCTION MODULE

##### 7.1.1 Initial setting and auto refresh setting by GX Configurator

The initial setting and auto refresh setting can be made by adding in GX Configurator that is supported by the

intelligent function module to GX Developer.

After the initial and auto refresh settings, data can be read or written without creating a program for communications

with intelligent function modules.

**(1)** **Starting GX Configurator**

Select [Tools] [Intelligent function module utility] [Start] in GX Developer.

**(2)** **Setting in GX Configurator**

An example of initial setting and auto refresh setting for the A/D conversion module Q64AD is used in this section.

**(a)** **Initial setting**

The initial setting for the Q64AD offers the following four types.

            - A/D conversion enable/disable setting

            - Sampling process/averaging process setting

            - Time/number of times specifying

            - Average time/average number of times setting

Make the initial settings of the Q64AD in the Initial setting screen in GX Configurator as shown in Figure 7.1.

**Figure 7.1 Initial setting screen**

The initial setting data set in this screen are stored into the intelligent function module parameters of the CPU

module.

#### 7 - 2

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 336 -->
**(b)** **Auto refresh setting**

The CPU module devices for storing the following data can be set in the Auto refresh setting screen.

     - Digital output of the Q64AD

     - Maximum and minimum values of the Q64AD

     - Error codes

Make auto refresh settings of the Q64AD in the Auto refresh setting screen in GX Configurator as shown in

Figure 7.2.

**Figure 7.2 Auto refresh setting screen**

The auto refresh setting data set in this screen are stored into the intelligent function module parameters of the

CPU module.

#### 7 - 3

<!-- page: 337 -->
CHAPTER7 COMMUNICATIONS WITH INTELLIGENT FUNCTION MODULE

**(3)** **Limitation on the number of parameter settings**

Limitations are placed on the number of parameters (initial setting and auto refresh setting) set in GX

Configurator.

When multiple intelligent function modules are mounted, make setting in GX Configurator so that the number of

parameter settings for all intelligent function modules may not exceed the limitation shown in Table7.2.

**Table7.2 Number of parameters set in GX Configurator**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|CPU module|Number of parameter settings||
|---|---|---|
|**CPU module**|**Initial setting**|**Auto refresh setting**|
|Basic model CPU,<br>High Performance model QCPU,<br>Process CPU,<br>Redundant CPU,<br>MELSECNET/H remote I/O station|512|256|

One line in the Auto refresh screen is counted as one parameter setting.

This one line is counted as one
parameter setting.
Blanks are not counted.
Add the number of lines on
this screen to those of other
intelligent function modules.

**Figure 7.3 Counting the number of parameter settings**

**(4)** **Precautions**

For the AnS/A series special function modules, parameters cannot be set with GX Configurator.

For details of GX Configurator, refer to the manual for the intelligent function module used.

#### 7 - 4

<!-- page: 338 -->
##### 7.1.2 Initial setting by initial device value

**(1)** **Initial device value**

a program.

The set initial device values are written from the CPU module to the intelligent function module when the CPU

module is powered off and then on, reset, or set from STOP to RUN.

**(2)** **Setting initial device values**

Use GX Developer to set the following.

the device memory.

           - In the initial device value setting, specify the device range of the intelligent function module used as the initial

device value.

##### 7.1.3 Communications with the FROM and TO instructions

The FROM instruction stores data read from the buffer memory of the intelligent function module to the specified

device.

The TO instruction writes data stored in the specified device to the buffer memory of the intelligent function module.

- For details of the FROM and TO instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

- For details of the buffer memory of the intelligent function module, refer to the following.

Manual for the intelligent function module used

#### 7 - 5

<!-- page: 339 -->
CHAPTER7 COMMUNICATIONS WITH INTELLIGENT FUNCTION MODULE

##### 7.1.4 Communications using the intelligent function module device

**(1)** **Intelligent function module device**

function module as one of the CPU module devices.

The data stored in the buffer memory of the intelligent function module can be treated by the sequence instruction

as well as the device memory.

A programming example is given below for the case where "100" is written to the buffer memory of an address 0

of the intelligent function module whose I/O number is X/Y20 to X/Y2F.

Buffer memory address

I/O number X/Y20

**Figure 7.4 Use of the intelligent function module device**

**(2)** **Difference from the FROM and TO instructions**

The intelligent function module device processes data read from the intelligent function module with

one instruction as the device can be treated as one of the CPU module devices.

A program example is given below for the case where data read from the intelligent function module

are added and then the result is stored in D2.

+  U2\G0  D0  D2

**Figure 7.5 Application example of the intelligent function module device**

This reduces the number of steps in whole program.

The instruction processing time indicates the time required for instruction execution and accessing the intelligent

function module.

#### 7 - 6

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 340 -->
The intelligent function module device accesses the intelligent function module every time when an instruction is executed.
When writing or reading buffer memory data using multiple intelligent function module devices in a sequence program, write
or read the data with the FROM or TO instruction in one location of the program.

**Figure 7.6 Writing using multiple intelligent function module devices**

Writes data to a device
such as data register (D)

Writes data once in the program

**Figure 7.7 Writing using the TO instruction**

#### 7 - 7

<!-- page: 341 -->
CHAPTER7 COMMUNICATIONS WITH INTELLIGENT FUNCTION MODULE

##### 7.1.5 Communications using the intelligent function module dedicated instruction

**(1)** **Intelligent function module dedicated instruction**

This instruction enables easy programming for the use of functions of the intelligent function module.

**(a)** **Example with the serial communication module dedicated instruction (OUTPUT**

**instruction)**

The OUTPUT instruction allows communications with external device by nonprocedural protocol regardless of

the buffer memory address of the serial communication module.

**[Transmission by the OUTPUT instruction]**

#### **1** **2** **3** **4** **5** **6** **7** **8**

CPU module Serial communication module

Set the used
channel in
control data.

**Figure 7.8 Communications with external devices using the OUTPUT instruction**

**(2)** **Processing of the intelligent function module dedicated instruction**

Some of intelligent function module dedicated instructions can specify the completion device.

This completion device turns on for one scan when an instruction execution is completed.

When using multiple intelligent function module dedicated instructions to one intelligent function module, execute

the dedicated instructions one by one after the completion device turns on.

#### 7 - 8

<!-- page: 342 -->
**(3)** **Precautions**

**(a)** **When the CPU module is set from RUN to STOP before the completion device turns**

**on**

When a intelligent function module dedicated instruction is executed and the CPU module is set from RUN to

STOP before the completion device turns on, the completion device will not turn on until the CPU module is set

to RUN and then finishes one scan.

**(b)** **Available range**

The intelligent function module dedicated instructions are not applicable to the intelligent function modules

mounted on remote I/O stations of MELSECNET/H.

The instructions are applicable to the intelligent function modules mounted on the base unit or extension base

units.

For intelligent function module dedicated instructions and completion devices, refer to the following.

Manual for the intelligent function module used

#### 7 - 9

<!-- page: 343 -->
CHAPTER7 COMMUNICATIONS WITH INTELLIGENT FUNCTION MODULE

#### 7.2 Access to the AnS/A Series Special Function Modules

**(1)** **Effect of high-speed access to the special function module**

Note7.1

Processing time in the Q series CPU module has been speeded up so that the scan time is shortened.

If the FROM or TO instruction is frequently executed to a special function module in short scan, processing in the

special function module may not be completed correctly.Note31

**(2)** **Measures for high-speed access to the special function module**

1) Adjust execution intervals of the FROM and TO instructions to the processing time and conversion time

using the timer and constant scan of the CPU module.

2) Adjust execution intervals of the FROM and TO instructions using SM415 (2n (ms) clock) or SD415 (2nms

clock setting).

If SM415 is used as an interlock for the FROM or TO instruction, the instruction is executed every 120ms

since the initial value of SD415 has been set to "30".

**Figure 7.9 Program example**

When changing the SM415 clock, store the changed value in SD415.
For details of SM415 and SD415, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

#### **1** **2** **3** **4** **5** **6** **7** **8**

Note31

Note7.1

**Basic** **Process** **Redundant**

The Basic model QCPU, Process CPU, and Redundant CPU do not support the AnS/A series special function

modules.

#### 7 - 10

<!-- page: 344 -->
### CHAPTER8 PARAMETERS

This chapter describes the parameters required to be set for configuring a programmable controller system.

**(1)** **Parameter types**

The following parameters are provided for CPU module setting.

These parameters are set when a programmable controller is used.

These parameters are set when a redundant system is configured using the Redundant CPU.

These parameters are set when a programmable controller module is used in combination with any of CC
Link IE Controller Network modules, MELSECNET/H modules, Ethernet modules, and CC-Link modules.

Parameters are set when the remote password function is used for an Ethernet module, serial

communication module, and modem interface module.

**(2)** **Parameter setting method**

Use GX Developer.

For the setting details, refer to the following.

GX Developer Version 8 Operating Manual

Grayed-out (unselectable) parameter settings in GX Developer are not available since the corresponding function is not
supported.

Each parameter number shown in the tables in this chapter is stored in the special register (SD16 to SD26) when an error
occurs in parameter setting.
Identify the parameter error location from the parameter number.

For the list of the special register (SD16 to SD26), refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

For the parameter updating procedure, refer to CHAPTER 11.

#### 8 - 1

<!-- page: 345 -->
CHAPTER8 PARAMETERS

#### 8.1 PLC Parameters

This section provides the list of PLC parameters and describes parameter details.

##### 8.1.1 Basic model QCPU

**(1)** **PLC name**

A label and a comment for the CPU module are set.

**Figure 8.1 PLC name**

**Table8.1 PLC name setting list**

#### 8 - 2

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Parameter<br>No.|Description|Setting range|Default|
|---|---|---|---|
|0000H|Set a label (name, application) for<br>the CPU module.|Up to 10 characters|Blank|
|0001H|Set a comment for the CPU<br>module label.|Up to 64 characters|Blank|

<!-- page: 346 -->
**(2)** **PLC system**

Parameters required for use of the CPU module are set.

The system can be controlled with default values.

**Figure 8.2 PLC system**

**Table8.2 PLC system setting list**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|Timer limit<br>setting|Low speed|1000H|Set the time limit for the low<br>speed timer or high speed timer.|1ms to 1000ms (in increments of 1ms)|100ms|Section 9.2.10|
|Timer limit<br>setting|High<br>speed|||0.1ms to 100.0ms (in increments of<br>0.1ms)|10.0ms|Section 9.2.10|
|RUN-<br>PAUSE<br>contact|RUN|1001H|Set the contacts that control<br>RUN/PAUSE of the CPU module.<br>Setting of only the PAUSE<br>contact is not allowed. (Setting of<br>only the RUN contact or the RUN<br>+ PAUSE contacts is available.)|X0 to X7FF|Blank|Section 6.6.1|
|RUN-<br>PAUSE<br>contact|PAUSE|||||Section 6.6.2|
|Remote reset||1002H|Select whether to allow the<br>remote reset from GX Developer.|Selected/deselected|Deselected|Section 6.6.3|
|Output mode at STOP to<br>RUN||1003H|Set the status of the outputs (Y)<br>when the operating status is<br>switched from STOP to RUN.|Previous state, Recalculate (output is 1<br>scan later)|Previous state|Section 6.4|
|Intelligent function<br>module setting (Interrupt<br>pointer setting)||100AH|Assign the interrupt pointers (I50<br>to I127) and set the start I/O<br>number and start SI number of<br>each intelligent function module.|• Start I/O No.<br>• Start SI No.<br>• I50 to I127|Blank|Section 6.23|
|Module synchronization||100CH|Select whether to synchronize<br>CPU module startup with<br>intelligent function module<br>startup.|Selected/deselected|Deselected|-|

(To the next page)

#### 8 - 3

<!-- page: 347 -->
CHAPTER8 PARAMETERS

**Table8.2 PLC system setting list (continued)**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|Points occupied by empty slot||1007H|Set the number of points for<br>empty slots on the main/extension<br>base units.|[Q00JCPU]<br>0, 16, 32, 64, 128, or 256 points<br>[Q00CPU and Q01CPU]<br>0, 16, 32, 64, 128, 256, 512, or<br>1024 points|16 points|Section 4.2.2|
|System<br>interrupt<br>settings|Interrupt counter<br>start No.|1008H|Set the start number of interrupt<br>counters.|C0 to C13184 (Up to "The<br>number of counter setting points -<br>128")|Blank|Section<br>9.2.11(4)|
|System<br>interrupt<br>settings|Fixed scan<br>interval<br>(n: 28 to 31)||Set each execution interval for the<br>interrupt pointers (I28 to I31).|2ms to 1000ms (in increments of<br>1ms)|• I28: 100ms<br>• I29: 40ms<br>• I30: 20ms<br>• I31: 10ms|Section 9.10|
|Interrupt program/Fixed scan<br>program setting*1||1008H|Enable or disable high speed<br>execution of interrupt programs.|Selected/deselected|Deselected|Section 2.2.3|

*1: The Basic model QCPU does not support the use of fixed scan execution type programs.

**(3)** **PLC file**

Parameters required for the files used in the CPU module are set.

**Figure 8.3 PLC file**

**Table8.3 PLC file setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Initial Device value|1102H|Set a file for initial values of the<br>devices used for the CPU module.|Not used/Use|Not used|Section 6.26|

#### 8 - 4

<!-- page: 348 -->
**(4)** **PLC RAS**

Parameters required for performing the RAS functions are set.

**Figure 8.4 PLC RAS**

**Table8.4 PLC RAS setting list**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|WDT (Watchdog<br>timer) setting|WDT setting|3000H|Set a watchdog timer value for<br>the CPU module.|10ms to 2000ms<br>(in increments of<br>10ms)|200ms|Section 6.16|
|Operating mode<br>when there is an<br>error|Computation error|3002H|Set the operation mode of the<br>CPU module when an error is<br>detected.|Stop/Continue|Stop|Section 6.17|
|Operating mode<br>when there is an<br>error|Expanded command<br>error*1||||||
|Operating mode<br>when there is an<br>error|Fuse blown||||||
|Operating mode<br>when there is an<br>error|Module verify error||||||
|Operating mode<br>when there is an<br>error|Intelligent module program<br>execution error||||||
|Error check|Carry out battery check|3001H|Enable or disable detection of<br>the specified error.|Selected/deselected|Deselected|Section 6.17|
|Error check|Carry out fuse blown check||||||
|Error check|Verify module||||||
|Constant scanning||3003H|Set a constant scan time value.|1ms to 2000ms<br>(in increments of<br>1ms)|Blank|Section 6.2|

*1: The item is provided for future extension.

#### 8 - 5

<!-- page: 349 -->
CHAPTER8 PARAMETERS

**(5)** **Device**

Number of points and latch range are set for each device.

**Figure 8.5 Device**

**Table8.5 Device setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Device points*1|2000H|Set the number of device points that<br>is appropriate to the system.|X(2K), Y(2K), S(2K), SB(1K), and<br>SW(1K) are fixed.<br>Setting is available within the range<br>of 16.4K words in total, including the<br>above fixed points (1.5K words).<br>One device: Up to 32K points<br>(No restrictions on the total points<br>for bit devices.)|• X: 2K<br>• Y: 2K<br>• M: 8K<br>• L: 2K<br>• B: 2K<br>• F: 1K<br>• SB: 1K<br>• V: 1K<br>• S: 2K<br>• T: 512<br>• ST: 0K<br>• C: 512<br>• D: 11136<br>• W: 2K<br>• SW: 1K|Section 9.1,<br>Section 9.2|
|Latch (1) start/end (Latch<br>clear valid)|2001H|Set a latch range (start and end<br>device numbers), which can be<br>cleared by remote latch clear<br>operation.|Setting is available for only one<br>range for each of B, F, V, T, ST, C,<br>D, and W devices.|Blank|Section 3.7,<br>Section 6.3|
|Latch (2) start/end (Latch<br>clear invalid)|2002H|Set a latch range (start and end<br>device numbers), which cannot be<br>cleared by remote latch clear<br>operation.|Setting is available for only one<br>range for each of L, B, F, V, T, ST, C,<br>D, and W devices.|Blank|Section 3.7,<br>Section 6.3|

*1: When changing the device points, new setting must not exceed the refresh ranges of network modules or the auto refresh ranges of
intelligent function modules.
If a new device point setting exceeds the corresponding device range, the data may be written to another device or an error may occur.

#### 8 - 6

<!-- page: 350 -->
**(6)** **Boot file**

Whether to perform a boot from the standard ROM is set.

**Figure 8.6 Boot file**

**Table8.6 Boot file setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Do boot from standard<br>ROM.|-|Select whether to perform a boot<br>from the standard ROM.|Selected/deselected|Deselected|Section 5.1.5|

#### 8 - 7

<!-- page: 351 -->
CHAPTER8 PARAMETERS

**(7)** **SFC**

The mode and conditions for starting an SFC program, and the output mode in the case of a block stop are set.

**Figure 8.7 SFC**

**Table8.7 SFC setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|SFC program start mode|8002H|Set the mode and conditions for<br>starring an SFC program, and also<br>set the output mode in case a<br>program block is stopped.|Refer to the MELSEC-Q/L/QnA<br>Programming Manual (SFC).|Initial start|-|
|Start conditions|8003H|||Autostart block 0||
|Output mode when the block<br>is stopped|8006H|||Turn OFF||

#### 8 - 8

<!-- page: 352 -->
**(8)** **I/O assignment**

The mounting status of each module in the system is set.

**Figure 8.8 I/O assignment**

**Table8.8 I/O assignment setting list**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|I/O assign-<br>ment|Type|0400H|Set the type of the mounted<br>module.|• CPU No.2 and No.3: No.n/Empty (Set<br>"CPU (Empty)" for the slot where no<br>CPU module is mounted.)<br>• Empty, Input, Hi input, Output, Intelli.,<br>I/O mix, or Interrupt|Blank|Section 4.2|
|I/O assign-<br>ment|Model name||Set the model name of the<br>mounted module. (Entered at<br>user's discretion. Do not use the<br>one for the CPU module.)|Up to 16 characters|||
|I/O assign-<br>ment|Points||Set the number of points<br>assigned to each slot.|[Q00JCPU]<br>0, 16, 32, 48, 64, 128, or 256 points<br>[Q00CPU and Q01CPU]<br>0, 16, 32, 48, 64, 128, 256, 512, or 1024<br>points|||
|I/O assign-<br>ment|Start XY||Set the start I/O number of each<br>slot.|[Q00JCPU]<br>0H to F0H<br>[Q00CPU and Q01CPU]<br>0H to 3F0H|||

(To the next page)

#### 8 - 9

<!-- page: 353 -->
CHAPTER8 PARAMETERS

**Table8.8 I/O assignment setting list (continued)**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|Base<br>setting|Base model<br>name|0401H|Set the model name of the main<br>base unit or extension base<br>unit. (Entered at user's<br>discretion. Do not use the one<br>for the CPU module.)|Up to 16 characters|Blank|Section 4.1.2|
|Base<br>setting|Power model<br>name||Set the model name of the<br>power supply module on the<br>main base unit or extension<br>base unit. (Entered at user's<br>discretion. Do not use the one<br>for the CPU module.)|Up to 16 characters|||
|Base<br>setting|Extension<br>cable||Set the extension cable name.<br>(Entered at user's discretion.<br>Do not use the one for the CPU<br>module.)|Up to 16 characters|||
|Base<br>setting|Slots||Set the number of slots of the<br>main base unit or extension<br>base unit.<br>This setting must be done for all<br>base units.|2, 3, 5, 8, 10, or 12|||
|Switch setting||0407H|Set various switches of an<br>intelligent function module.|Refer to the manual for the<br>intelligent function module used.|Blank|Section 6.10|
|Detailed<br>setting|Error time<br>output mode|0403H|Set whether to clear or hold the<br>output in case of a stop error in<br>the control CPU.|Clear/Hold|Clear|Section 6.8|
|Detailed<br>setting|H/W error<br>time PLC<br>operation<br>mode|4004H|Set whether to stop or continue<br>the operation of the control<br>CPU in case of a hardware<br>failure of the intelligent function<br>module.|Stop/Continue|Stop|Section 6.9|
|Detailed<br>setting|I/O response<br>time|0405H|Set a response time for the<br>input module, high-speed input<br>module, I/O combined module,<br>or interrupt module.|• Input or I/O mix: 1ms, 5ms,<br>10ms, 20ms, or 70ms<br>• Hi input or Interrupt: 0.1ms,<br>0.2ms, 0.4ms, 0.6ms, or 1ms|• Input or I/O mix:<br>10ms<br>• Hi input or Interrupt:<br>0.2ms|Section 6.7|
|Detailed<br>setting|Control PLC|0406H|Set the control CPU for the input/<br>output modules and intelligent<br>function module.|No.1, No.2, No.3, or No.4|No.1|QCPU User's<br>Manual (Multiple<br>CPU System)|

#### 8 - 10

<!-- page: 354 -->
**(9)** **Serial** Note8.1 **Note1**

The transmission speed, sum check, transmission wait time, and RUN write setting for using the serial

communication function of the CPU module are set.

**Figure 8.9 Serial**

**Table8.9 Serial setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Use serial<br>communication|100EH|Select the item when using the<br>serial communication function.|Selected/deselected|Deselected|Section 6.24|
|Transmission speed||Set a transmission speed for data<br>communication with the external<br>device.|9.6kbps, 19.2kbps, 38.4kbps,<br>57.6kbps, 115.2kbps|19.2kbps||
|Sum check||Set whether to add a sum check<br>code to a message sent or<br>received when using the serial<br>communication function,<br>according to the specifications of<br>the external device.|Selected/deselected|Selected||
|Transmission wait time||Set a period of waiting time on the<br>Basic model QCPU side in case<br>the CPU module cannot receive<br>data immediately after the<br>external device sends data.|No waiting time/10ms to<br>150ms (in increments of<br>10ms)|No waiting time||
|RUN write setting||Enable or disable writing of data<br>from the external device to the<br>running CPU module.|Selected/deselected|Deselected||

Note1

Note8.1

**Basic**

The Q00JCPU does not support the serial communication function.

#### 8 - 11

<!-- page: 355 -->
CHAPTER8 PARAMETERS

**(10)Acknowledge XY assignment**

The parameters set in the I/O assignment, Ethernet/CC IE/MELSECNET setting, and CC-Link setting can be

confirmed.

**Figure 8.10 Acknowledge XY assignment**

**Table8.10 Acknowledge X/Y assignment list**

#### 8 - 12

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Parameter<br>No.|Description|Setting range|Default|
|---|---|---|---|
|-|The data set in the I/O assignment, Ethernet/CC IE/<br>MELSECNET setting, and CC-Link setting can be<br>checked.|-||

<!-- page: 356 -->
**(11)Multiple CPU settings**

Parameters required for configuring a multiple CPU system are set.

**Figure 8.11 Multiple CPU settings**

**Table8.11 Multiple CPU setting list**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|No. of PLC||0E00H|Set the number of CPU modules<br>used in a multiple CPU system.|1 to 3|1|QCPU Use's<br>Manual<br>(Multiple CPU<br>system)|
|Operating mode||0E01H|Select the multiple CPU system<br>operation to be performed in case a<br>stop error occurs in a CPU No.2 or<br>No.3.<br>When CPU No.1 results in a stop<br>error, the multiple CPU system<br>stops. (Fixed)|Selected/deselected|All items selected||
|I/O sharing<br>when using<br>Multiple<br>CPUs|All CPUs<br>can read all<br>inputs|0E04H|Select whether to read the input<br>data of the input modules or<br>intelligent function modules<br>controlled by another CPU.|Selected/deselected|Deselected||
|I/O sharing<br>when using<br>Multiple<br>CPUs|All CPUs<br>can read all<br>outputs||Select whether to read the output<br>data of the output modules<br>controlled by another CPU.|Selected/deselected|Deselected||
|Communication area setting<br>(refresh setting)||E002H<br>E003H|In the multiple CPU system, data<br>are transferred by auto refresh<br>among respective CPU modules.<br>Set the devices to be written or read<br>and their points.|[CPU specific send range]<br>CPU No.1: 0 to 320 points (in<br>increments of 2 points), CPU<br>No.2 and 3: 0 to 2048 points (in<br>increments of 2 points) per CPU<br>Up to 4416 points per system|Blank||
|Communication area setting<br>(refresh setting)||E002H<br>E003H|In the multiple CPU system, data<br>are transferred by auto refresh<br>among respective CPU modules.<br>Set the devices to be written or read<br>and their points.|[PLC side device]<br>B, M, Y, D, R, or ZR<br>Occupies the device of the<br>points set for the send range<br>and starting from the specified<br>device number.<br>One point in the send range<br>equals 16 points in B, M, or Y.<br>One point in the send range<br>equals one point in D, W, R, or<br>ZR.|||

#### 8 - 13

<!-- page: 357 -->
CHAPTER8 PARAMETERS

##### 8.1.2 High Performance model QCPU, Process CPU, and Redundant CPU

**(1)** **PLC name**

A label and a comment for the CPU module are set.

**Figure 8.12 PLC name**

**Table8.12 PLC name setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Label|0000H|Set a label (name, application) for<br>the CPU module.|Up to 10 characters|Blank|-|
|Comment|0001H|Set a comment for the CPU<br>module label.|Up to 64 characters|Blank|-|

#### 8 - 14

#### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 358 -->
**(2)** **PLC system**

Parameters required for use of the CPU module are set.

**Figure 8.13 PLC system**

**Table8.13 PLC system setting list**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|Timer<br>limit<br>setting|Low<br>speed|1000H|Set the time limit for the low speed timer<br>or high speed timer.|1ms to 1000ms (in increments of 1ms)|100ms|Section<br>9.2.10|
|Timer<br>limit<br>setting|High<br>speed|||0.01ms to 100.0ms (in increments of<br>0.01ms)|10.0ms|Section<br>9.2.10|
|RUN-<br>PAUSE<br>contcts|RUN|1001H|Set the contacts that control RUN/<br>PAUSE of the CPU module. Setting of<br>only the PAUSE contact is not allowed.|X0 to X1FFF|Blank|Section<br>6.6.1|
|RUN-<br>PAUSE<br>contcts|PAUSE|||||Section<br>6.6.2|
|Remote reset||1002H|Select whether to allow the remote reset<br>from GX Developer.|Selected/deselected|Deselected|Section<br>6.6.3|
|Output mode at STOP<br>to RUN||1003H|Set the status of the outputs (Y) when<br>the operating status is switched from<br>STOP to RUN.|Previous state, Recalculate (output is 1<br>scan later)|Previous state|Section 6.4|
|Intelligent function<br>module setting<br>(Interrupt pointer<br>setting)||100AH|Assign the interrupt pointers (I50 to<br>I255) and set the start I/O number and<br>start SI number of each intelligent<br>function module.|• Start I/O No.<br>• Start SI No.<br>• I50 to I255|Blank|Section 6.23|
|Module<br>synchronization||100CH|Select whether to synchronize CPU<br>module startup with intelligent function<br>module startup.|Selected/deselected|Deselected|-|
|Common pointer No.||1005H|Set the start number of common<br>pointers.|P0 to P4095|Blank|Section<br>9.9.2|
|Points occupied by<br>empty slot||1007H|Set the number of points for empty slots<br>on the main/extension base units.|0, 16, 32, 64, 128, 256, 512, or 1024<br>points|16 points|Section<br>4.2.2|
|System<br>interrupt<br>settings|Fixed<br>scan<br>interval<br>(n: 28 to<br>31)|1008H|Set each execution interval for the<br>interrupt pointers (I28 to I31).|0.5ms to 1000ms<br>(in increments of 0.5ms)|• I28: 100.0ms<br>• I29: 40.0ms<br>• I30: 20.0ms<br>• I31: 10.0ms|Section 9.10|
|Interrupt program/<br>Fixed scan program<br>setting||1008H|Enable or disable high speed execution<br>of interrupt programs or fixed scan<br>execution type programs.|Selected/deselected|Deselected|Section<br>2.2.3,<br>Section<br>2.3.5|

#### 8 - 15

<!-- page: 359 -->
CHAPTER8 PARAMETERS

**(3)** **PLC file**

Parameters required for the files used in the CPU module are set.

**Figure 8.14 PLC file**

**Table8.14 PLC file setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|File register|1100H|Set a file for the file register used in<br>the program.|• Not used<br>• Use the same file name as<br>the program.<br>• Use the following file.|Not used|Section 9.7|
|Comment file used in a command|1101H|Set a file for device comments used<br>in the program.|• Not used<br>• Use the same file name as<br>the program.<br>• Use the following file.|Not used|-|
|Initial Device value|1102H|Set a file for initial values of the<br>devices used for the CPU module.|• Not used<br>• Use the same file name as<br>the program.<br>• Use the following file.|Not used|Section 6.26|
|File for local device|1103H|Set a file for local devices used in the<br>program.|• Not used<br>• Use the following file.|Not used|Section 9.13.2|

#### 8 - 16

<!-- page: 360 -->
**(4)** **PLC RAS (PLC RAS(1)** **[*1]** **)**

Parameters required for performing the RAS functions are set.

**Figure 8.15 PLC RAS**

**Table8.15 PLC RAS setting list**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|WDT<br>(Watchdog<br>timer) setting|WDT Setting|3000H|Set a watchdog timer value for<br>the CPU module.|10ms to 2000ms<br>(in increments of<br>10ms)|200ms|Section 6.16|
|WDT<br>(Watchdog<br>timer) setting|Initial execution monitoring<br>time||Set a watchdog timer value in<br>the case of using an initial<br>execution type program.|10ms to 2000ms<br>(in increments of<br>10ms)|Blank|Section 2.3.1|
|Operating mode<br>when there is an<br>error|Computation error|3002H|Set the operation mode of the<br>CPU module when an error is<br>detected.|Stop/Continue|Stop|Section 6.17|
|Operating mode<br>when there is an<br>error|Expanded command error*2||||||
|Operating mode<br>when there is an<br>error|Fuse blown||||||
|Operating mode<br>when there is an<br>error|Module verify error||||||
|Operating mode<br>when there is an<br>error|Intelligent module program<br>execution error||||||
|Operating mode<br>when there is an<br>error|File access error||||||
|Operating mode<br>when there is an<br>error|Memory card operation error||||||
|Operating mode<br>when there is an<br>error|External power supply<br>OFF*2||||||
|Error check|Carry out battery check|3001H|Enable or disable detection of<br>the specified error.|Selected/deselected|Deselected|Section 6.17|
|Error check|Carry out fuse blown check||||||
|Error check|Verify module||||||
|Constant scanning||3003H|Set a constant scan time value.|0.5ms to 2000ms<br>(in increments of<br>0.5ms)|Blank|Section 6.2|
|Low speed program execution time*3||3006H|Set execution time of the low-<br>speed execution type program<br>in each scan.|1ms to 2000ms|Blank|Section 2.3.3|
|Error history||3005H|Set the storage location of the<br>error history data in the CPU<br>module.|Record in PLC RAM/<br>Record in the<br>following history file|Record in PLC<br>RAM|Section 6.18|

*1: For the Process CPU and Redundant CPU, the tab name is "PLC RAS(1)".
*2: These items are provided for future expansion.
*3: Not available for the Redundant CPU.

#### 8 - 17

<!-- page: 361 -->
CHAPTER8 PARAMETERS

**(5)** **PLC RAS(2)** Note8.2 **Note2**

Parameters required for performing the RAS functions in the Process CPU and Redundant CPU are set.

**Figure 8.16 PLC RAS(2)**

**Table8.16 PLC RAS(2) setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Parameter<br>No.|Description|Setting range|Default|Refer-<br>ence|
|---|---|---|---|---|---|---|
|Memory<br>check|Check<br>Program<br>memory|3008H|Set whether to check the user area<br>in the program memory (excluding<br>system areas) for data corruption.|Selected/deselected|Deselected|Section<br>6.27|
|Memory<br>check|Check<br>Program<br>memory|3008H|Enter the number of steps to be<br>checked when "Check Program<br>memory" is selected.|Q12PHCPU and Q12PRHCPU:<br>1 to 496 points (256 to 124K steps)<br>Q25PHCPU and Q25PRHCPU:<br>1 to 1008 points (256 to 252K steps)|1 <br> 256 step||

Note2

When checking all areas in the program memory, the number of steps to be checked can be calculated by the following
procedure.

      - On the Read from PLC screen, check the size of total free area in the program memory.

Before checking the size, confirm that the program memory is formatted and no file is written in the memory.

      - Calculate the number of steps with the following expression.

Total free area size

(bytes)
Number of steps to be
checked 4

Note8.2

**performanceHigh** **Process**

The High Performance model QCPU does not support the memory check function.

When using the memory check function in the Process CPU, check the versions of the CPU module and GX

#### 8 - 18

<!-- page: 362 -->
**(6)** **Device**

Number of points, latch range, and local device range are set for each device.

**Figure 8.17 Device**

**Table8.17 Device setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Device points*1|2000H|Set the number of device points that<br>is appropriate to the system.|X(8K), Y(8K), S(8K), SB(2K), and<br>SW(2K) are fixed.<br>Setting is available within the range of<br>29K words in total, including the above<br>fixed points (3.7K words).<br>• One device: Up to 32K points<br>• Total bit device points: Up to 64K<br>points|• X: 8K<br>• Y: 8K<br>• M: 8K<br>• L: 8K<br>• B: 8K<br>• F: 2K<br>• SB: 2K<br>• V: 2K<br>• S: 8K<br>• T: 2K<br>• ST: 0K<br>• C: 1K<br>• D: 12K<br>• W: 8K<br>• SW: 2K|Section 9.1|
|Latch (1) start/end<br>(Latch clear valid)|2001H|Set a latch range (start and end<br>device numbers), which can be<br>cleared by the RESET/L.CLR switch<br>or remote latch clear operation.|Setting is available for only one range<br>for each of B, F, V, T, ST, C, D, and W<br>devices.|Blank|Section 3.4,<br>Section 6.3|
|Latch (2) start/end<br>(Latch clear invalid)|2002H|Set a latch range (start and end<br>device numbers), which cannot be<br>cleared by the RESET/L.CLR switch<br>or remote latch clear operation.|Setting is available for only one range<br>for each of L, B, F, V, T, ST, C, D, and W<br>devices.|Blank|Section 3.4,<br>Section 6.3|
|Local device start/end|2003H|Set a range (start and end device<br>numbers), which is used for a local<br>device.|Setting is available for only one range<br>for each of M, V, T, ST, C and D<br>devices.|Blank|Section 9.13.2|

*1: When changing the device points, new setting must not exceed the refresh ranges of network modules or the auto refresh ranges of
intelligent function modules.
If a new device point setting exceeds the corresponding device range, the data may be written to another device or an error may occur.

#### 8 - 19

<!-- page: 363 -->
CHAPTER8 PARAMETERS

**(7)** **Program**

File names and execution types (execution conditions) are set for each program when two or more programs are

written to the CPU module.

**Figure 8.18 Program**

**Table8.18 Program setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Program setting|7000H|When writing two or more programs to<br>the CPU module, set a file name and<br>execution type (execution condition) of<br>each program.<br>Also, set a fixed scan interval<br>(execution interval of the fixed scan<br>execution type program).|Program name<br>Execute type (fixed scan interval<br>when the fixed scan execution is<br>selected)<br>File usability setting<br>I/O refresh setting|Blank|Section 2.3|

#### 8 - 20

<!-- page: 364 -->
**(8)** **Boot file**

Parameters required for boot operation and writing data automatically to the standard ROM are set.

**Figure 8.19 Boot file**

**Table8.19 Boot file setting list**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|Boot option|Clear program<br>memory|7000H|Select whether to clear the<br>program memory at the time of<br>boot.|Selected/deselected|Deselected|Section 5.2.7,<br>Section 5.2.8|
|Boot option|Auto Download all<br>Data from<br>Memory card to<br>Standard ROM||Select whether to write data of<br>the memory card automatically<br>to the standard ROM when<br>booting.|Selected/deselected|Deselected||
|Boot file setting|||Set the type and data name of<br>the boot file, and transfer source<br>drive for boot operation.|Type, Data name, and Transfer<br>from (the transfer target drive<br>(Transfer to) is automatically set<br>in the program memory.)|Blank||

#### 8 - 21

<!-- page: 365 -->
CHAPTER8 PARAMETERS

**(9)** **SFC**

The mode and conditions for starting an SFC program, and the output mode in the case of a block stop are set.

**Figure 8.20 SFC**

**Table8.20 SFC setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|SFC program start mode<br>|8002H<br>|Set the mode and conditions for<br>starring an SFC program, and also<br>set the output mode in case a<br>program block is stopped.|Refer to the MELSEC-Q/L/QnA<br>Programming Manual (SFC).|Initial start<br>|-|
|Start conditions|8003H|||Autostart block 0||
|Output mode when the block<br>is stopped|8006H|||Turn OFF||

#### 8 - 22

<!-- page: 366 -->
**(10)I/O assignment**

The mounting status of each module in the system is set.

**Figure 8.21 I/O assignment**

**Table8.21 I/O assignment setting list**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|I/O<br>Assignme<br>nt|Type|0400H|Set the type of the mounted module.|• CPU No.2 to No.4: No.n/Empty (Set<br>"CPU (Empty)" for the slot where no<br>CPU module is mounted.)<br>• Empty, Input, Hi input, Output,<br>Intelli., I/O mix, or Interrupt|Blank|Section 4.2.2|
|I/O<br>Assignme<br>nt|Model name||Set the model name of the mounted<br>module. (Entered at user's discretion.<br>Do not use the one for the CPU<br>module.)|Up to 16 characters|||
|I/O<br>Assignme<br>nt|Points||Set the number of points assigned to<br>each slot.|0, 16, 32, 48, 64, 128, 256, 512, or<br>1024 points|||
|I/O<br>Assignme<br>nt|Start XY||Set the start I/O number of each slot.|0H to FF0H|||
|Base<br>setting|Base model<br>name|0401H|Set the model name of the main base<br>unit or extension base unit. (Entered<br>at user's discretion. Do not use the<br>one for the CPU module.)|Up to 16 characters|Blank|Section 4.1.2|
|Base<br>setting|Power model<br>name||Set the model name of the power<br>supply module on the main base unit<br>or extension base unit. (Entered at<br>user's discretion. Do not use the one<br>for the CPU module.)|Up to 16 characters|||
|Base<br>setting|Extension<br>cable||Set the extension cable name.<br>(Entered at user's discretion. Do not<br>use the one for the CPU module.)|Up to 16 characters|||
|Base<br>setting|Slots||Set the number of slots of the main<br>base unit or extension base unit.<br>This setting must be done for all base<br>units.|2, 3, 5, 8, 10, or 12|||

#### 8 - 23

(To the next page)

<!-- page: 367 -->
CHAPTER8 PARAMETERS

**Table8.9 I/O assignment setting list (continued)**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|Switch setting||0407H|Set various switches of an<br>intelligent function module.|Refer to the manual for the<br>intelligent function module used.|Blank|Section 6.10|
|Detailed<br>setting|Error time<br>output mode|0403H|Set whether to clear or hold the<br>output in case of a stop error in<br>the control CPU.|Clear/Hold|Clear|Section 6.8|
|Detailed<br>setting|H/W error<br>time PLC<br>operation<br>mode|4004H|Set whether to stop or continue<br>the operation of the control<br>CPU in case of a hardware<br>failure of the intelligent function<br>module.|Stop/Continue|Stop|Section 6.9|
|Detailed<br>setting|I/O response<br>time|0405H|Set a response time for the<br>input module, high-speed input<br>module, I/O combined module,<br>or interrupt module.|• Input or I/O mix: 1ms, 5ms,<br>10ms, 20ms, or 70ms<br>• Hi input or Interrupt: 0.1ms,<br>0.2ms, 0.4ms, 0.6ms, or 1ms|• Input or I/O mix:<br>10ms<br>• Hi input or Interrupt:<br>0.2ms|Section 6.7|
|Detailed<br>setting|Control PLC*1|0406H|Set the control CPU for the input/<br>output modules and intelligent<br>function module.|No.1, No.2, No.3, or No.4|No.1|QCPU User's<br>Manual (Multiple<br>CPU System)|

*1: Not available for the Redundant CPU.

**(11)Acknowledge XY assignment**

The parameters set in the I/O assignment, Ethernet/CC IE/MELSECNET setting, and CC-Link setting can be

confirmed.

**Figure 8.22 Acknowledge XY assignment**

**Table8.22 Acknowledge X/Y assignment list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|X/Y assignment|-|The data set in the I/O assignment, Ethernet/CC IE/<br>MELSECNET setting, and CC-Link setting can be<br>checked.|-|||

#### 8 - 24

<!-- page: 368 -->
**(12)Multiple CPU settings** Note8.3 **Note3**

Parameters required for configuring a multiple CPU system are set.

**Figure 8.23 Multiple CPU settings**

**Table8.23 Multiple CPU setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|No. of PLC|0E00H|Set the number of CPU modules used in a multiple<br>CPU system.|1 to 4|1|QCPU User's<br>Manual (Multiple<br>CPU System)|
|Host CPU<br>number|E00CH|Set a CPU number for which the multiple CPU<br>setting parameters are set. (Set the number of the<br>connected CPU module.)|PLC No.1 to No.4|Blank||
|Operating<br>mode|0E01H|Select the multiple CPU system operation to be<br>performed in case a stop error occurs in any of<br>CPU No.2 to No.4.<br>When CPU No.1 results in a stop error, the multiple<br>CPU system stops. (Fixed)|Selected/deselected|All items selected||
|Multiple CPU<br>synchronous<br>startup setting|E00BH|Enable or disable synchronous startup of the CPU<br>modules on the multiple CPU system.|Mp.1 to No.4|All items selected||
|Online module<br>change|E006H|Enable or disable the online module change in the<br>multiple CPU system. (When enabled, the CPU<br>module cannot read the I/O data outside the<br>specified group.)|Selected/deselected|• High Performance<br>model QCPU:<br> Deselected<br>• Process CPU:<br> Selected||

(To the next page)

Note3

Note8.3

#### 8 - 25

**Redundant**

The Redundant CPU cannot be used in multiple CPU systems.

<!-- page: 369 -->
**Item**

CHAPTER8 PARAMETERS

**Table8.23 Multiple CPU setting list (continued)**

I/O sharing
when using
Multiple CPUs

QCPU User's Manual
(Multiple CPU
System)

#### 8 - 26

#### **1** **2** **3** **4** **5** **6** **7** **8**

(refresh setting)

|Parameter<br>No.|Descrip-<br>tion|Setting range|Default|Reference|
|---|---|---|---|---|
|All CPUs can<br>read all<br>inputs|0E04H|Select whether to read the input<br>data of the input modules or<br>intelligent function modules<br>controlled by another CPU.|Selected/deselected|Deselected|
|All CPUs can<br>read all<br>outputs||Select whether to read the output<br>data of the output modules<br>controlled by another CPU.|Selected/deselected|Deselected|
|All CPUs can<br>read all<br>outputs|E002H<br>E003H|In the multiple CPU system, data<br>are transferred by auto refresh<br>among respective CPU modules.<br>Set the devices to be written or<br>read and their points.|[Set starting devices for each<br>CPU]<br>Selected/deselected|Deselected|
|All CPUs can<br>read all<br>outputs|E002H<br>E003H|In the multiple CPU system, data<br>are transferred by auto refresh<br>among respective CPU modules.<br>Set the devices to be written or<br>read and their points.|[CPU specific send range]<br>0 to 2048 points (in<br>increments of 2 points) per<br>CPU<br>Up to 8K points (8192 points)<br>per system|Blank|
|All CPUs can<br>read all<br>outputs|E002H<br>E003H|In the multiple CPU system, data<br>are transferred by auto refresh<br>among respective CPU modules.<br>Set the devices to be written or<br>read and their points.|[PLC side device]<br>B, M, Y, D, W, R, or ZR<br>Occupies the device of the<br>points set for the send range<br>and starting from the<br>specified device number.<br>• One point in the send<br>range equals 16 points in<br>B, M, or Y.<br>• One point in the send<br>range equals one point in<br>D, W, R, or ZR.||

<!-- page: 370 -->
#### 8.2 Redundant Parameters

Note8.4

This section provides the list of redundant parameters and describes parameter details.Note4

**Table8.24 Redundant parameter**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Redundant parameter|0D00H|Set the operation mode and tracking<br>transfer settings of the Redundant CPU.|-||QnPRHCPU User's Manual<br>(Redundant System)|

QnPRHCPU User's Manual (Redundant System)

**(1)** **Operation settings**

The operation mode of the Redundant CPU at power-on is set.

**Figure 8.24 Operation settings**

**Table8.25 Operation setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Start mode setting|D001H|Select the start mode when the<br>Redundant CPU is powered off<br>and then on.|Initial start mode/<br>Hot-start mode|Initial start mode|QnPRHCPU User's<br>Manual (Redundant<br>System)|
|Standby system watch<br>setting||Set whether to monitor errors in<br>the standby system.|Selected/deselected|Selected||
|Debug mode setting||Select whether to start the<br>Redundant CPU in debug<br>mode.|Do not start with Debug mode/<br>Start with Debug mode|Do not start with<br>Debug mode||
|Backup mode setting||Select whether to check the<br>operating status consistency<br>between the control and<br>standby systems while the<br>Redundant CPU is operating in<br>backup mode.|Selected/deselected|Selected||

Note4

Note8.4

**Basic** **performanceHigh** **Process**

Redundant parameters are not available for the Basic model QCPU, High Performance model QCPU, and Process

CPU.

#### 8 - 27

<!-- page: 371 -->
CHAPTER8 PARAMETERS

**(2)** **Tracking settings**

Parameters required for the tracking function in a redundant system are set.

**Figure 8.25 Tracking settings**

**Table8.26 Tracking setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|Tracking device settings||D003H|Select whether to set the range for<br>tracking device data to be<br>transferred.|Internal device block setting/<br>Device detail settings|Internal device block<br>setting|QnPRHCPU<br>User's<br>Manual<br>(Redundant<br>System)|
|Signal flow memory tracking<br>setting|||Select whether to track the signal<br>flow memory.|No tracking/Do tracking|No tracking||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking<br>block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|||Set details when the tracking<br>device to be transferred is set by<br>user.|-|||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking<br>block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|Tracking block No.||Select the block number of the<br>tracking device to be transferred.<br>Then, set details in the Device<br>range settings.|1 to 64|1||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking<br>block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|Do auto forward Tracking<br>block No.1<br>(Auto ON SM1520)||Select whether to automatically<br>transfer the device data set to the<br>tracking block No. 1.|Selected/deselected|Deselected||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking<br>block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|Device range settings||Set the device to be tracked and<br>its range.|Refer to the QnPRHCPU User's<br>Manual|-||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking<br>block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|File register file settings||When the file register is set in the<br>Device range settings, select the<br>memory where the target file<br>register is stored and enter the file<br>name.||-||
|Tracking characteristics setting||D002H|Select the operation mode of<br>tracking.|Synchronized tracking mode/<br>Program priority mode|Synchronized<br>tracking mode||

#### 8 - 28

<!-- page: 372 -->
#### 8.3 Network Parameters

This section provides the list of network parameters and describes parameter details.

**Symbols, mn, **, M, and N used in the "Parameter No."**

mn, **, M, and N in "Parameter No." in this section denote the following:

           - mn: Indicates the value that is calculated by "start I/O No. divided by 16".

           - **: Indicates any given value.

           - N: Indicates the module number.

           - M: Indicates the network type.

|M|Network type|
|---|---|
|1H|CC IE Control (Control station)*1, MELSECNET/H mode (Control station), MELSECNET/H Extended<br>mode (Control station), MELSECNET/10 mode (Control station)|
|2H|CC IE Control (Normal station), MELSECNET/H mode (Normal station), MELSECNET/H Extended mode<br>(Normal station), MELSECNET/10 mode (Normal station)|
|5H|MELSECNET/H (Remote master)|
|AH|MELSECNET/H (Standby station)|
|BH|MELSECNET/H mode multiplexed remote I/O network master station|
|DH|MELSECNET/H mode multiplexed remote I/O network sub-master station<br>(when no parameter is set)|
|EH|MELSECNET/H mode multiplexed remote I/O network sub-master station<br>(when parameters are set)|

*1: For the Basic model QCPU, the "CC IE Control (Control station)" cannot be set.

#### 8 - 29

|M|Network type|
|---|---|
|0H|Master station|
|1H|Local station|
|2H|Standby master station|

<!-- page: 373 -->
CHAPTER8 PARAMETERS

**(1)** **CC-Link IE Controller Network setting**

Network parameters for the CC-Link IE Controller Network are set.

**Figure 8.26 Setting the number of Ethernet/CC IE/MELSECNET cards (CC-Link IE Controller Network setting)**

**Table8.29 CC-Link IE Controller Network setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Number of modules on CC-<br>Link IE Controller Network|A000H|Set network parameters for the<br>CC-Link IE Controller Network.|Refer to the manual for the CC-Link<br>IE Controller Network.|-||
|Starting I/O No.|ANM0H|||||
|Network No.||||||
|Total stations||||||
|Station No.||||||
|Group No.|0AmnH|||||
|Mode|ANM0H|||||
|Refresh parameters|ANM1H|||||
|Common parameters|ANM2H|||||
|Station inherent parameters|ANM3H|||||
|Group settings*1|D004H|||||
|Redundant settings*1|DA**H|||||
|Interlink transmission<br>parameters|A002H|||||
|Routing parameters|5003H|||||

#### 8 - 30

*1: Available only for the Redundant CPU.

<!-- page: 374 -->
**(2)** **MELSECNET/H setting**

Network parameters for MELSECNET/H are set.

**Figure 8.27 Setting the number of Ethernet/CC IE/MELSECNET cards (MELSECNET/H setting)**

**Table8.30 MELSECNET/H setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|Number of modules on<br>MELSECNET/H|5000H|Set MELSECNET/H network<br>parameters.|Refer to the manual for the Q series-<br>compatible MELSECNET/H.|-||
|Starting I/O No.|5NM0H|||||
|Network No.||||||
|Total stations||||||
|Group No.|05mnH|||||
|Mode|5NM0H|||||
|Refresh parameters|5NM1H|||||
|Common parameters|5NM2H|||||
|Station inherent parameters|5NM3H|||||
|Sub-master parameters*2|5NM5H|||||
|Common parameters 2|5NMAH|||||
|Station inherent parameters<br>2|5NMBH|||||
|Interrupt settings||||||
|Group settings*1|D004H|||||
|Redundant settings*1|D5**H|||||
|Valid module during other<br>station access|5001H|||||
|Interlink transmission<br>parameters|5002H|||||
|Routing parameters|5003H|||||

*1: Available only for the Redundant CPU.
*2: Available only for the Process CPU or Redundant CPU.

#### 8 - 31

<!-- page: 375 -->
CHAPTER8 PARAMETERS

**(3)** **Ethernet setting**

Network parameters for Ethernet are set.

**Figure 8.28 Setting the number of Ethernet/CC IE/MELSECNET cards (Ethernet setting)**

**Table8.31 Ethernet setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|
|Number of modules on<br>Ethernet||9000H|Set Ethernet network parameters.|Refer to the manual for the Q series-<br>compatible  Ethernet.|-||
|Starting I/O No.||9N00H|||||
|Network No.|||||||
|Group No.|||||||
|Station No.|||||||
|Operational settings|||||||
|Initial settings||9N01H|||||
|Open settings||9N02H|||||
|Router relay parameter||9N03H|||||
|Station No.<->IP<br>information||9N05H|||||
|FTP Parameters||9N06H|||||
|E-mail settings<br>News setting||9N07H|||||
|E-mail settings<br>News setting|News setting|9N08H|||||
|Interrupt settings||9N09H|||||
|Redundant settings*1||D9**H|||||
|Valid module during other<br>station access||5001H|||||
|Routing parameter||9N04H|||||
|Group settings*1||D004H|||||

*1: Available only for the Redundant CPU.

#### 8 - 32

<!-- page: 376 -->
**(4)** **CC-Link setting**

Parameters for CC-Link are set.

**Figure 8.29 Setting the CC-Link list**

**Table8.32 CC-Link setting list**

|Item|Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|
|No. of boards in module|C000H|Set CC-Link<br>parameters.|Refer to the manual for<br>CC-Link.|-||
|Type||||||
|Start I/O No.|CNM2H|||||
|Operational setting||||||
|All connect count||||||
|Remote input (RX)|CNM1H|||||
|Remote output (RY)||||||
|Remote register (RWr)||||||
|Remote register (RWw)||||||
|Ver.2 Remote input (RX)*1||||||
|Ver.2 Remote output (RY)*1||||||
|Ver.2 Remote register (RWr)*1||||||
|Ver.2 Remote register (RWw)*1||||||
|Special relay (SB)|CNM2H|||||
|Special register (SW)||||||
|Retry count||||||
|Automatic reconnection station count||||||
|Standby master station No.||||||
|PLC down select||||||
|Scan mode setting||||||
|Delay information setting||||||
|Station information setting||||||
|Remote device station initial setting||||||
|Interrupt setting||||||

*1: Available only for the High Performance model QCPU or Process CPU.

#### 8 - 33

<!-- page: 377 -->
CHAPTER8 PARAMETERS

#### 8.4 Remote Password

This section provides the list of parameters for use of remote password and describes parameter details.

**Figure 8.30 Remote password settings dialog box**

A remote password is set for an Ethernet module, serial communication module, or modem interface module.

**Table8.33 Remote password setting list**

#### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|||Parameter<br>No.|Description|Setting range|Default|Reference|
|---|---|---|---|---|---|---|---|
|Password settings|||-|Enter a remote password.|Four characters or less<br>(alphanumeric characters, special<br>symbols)|-|• QJ71E71:<br>Ethernet module<br>manual<br>• QJ71C24: Serial<br>communication<br>module manual<br>• QJ71CMO:<br>Modem interface<br>module manual|
|Password<br>active<br>module<br>settings||Model<br>name|-|Select a model name of the module<br>for which the remote password set to<br>the CPU module is checked.|QJ71E71<br>QJ71C24/CMO|-||
|Password<br>active<br>module<br>settings||Start XY|-|Set the start address of the module<br>for which the remote password is<br>checked.|• Basic model QCPU:<br>0000H to 03E0H<br>• High Performance model QCPU,<br>Process CPU, and Redundant<br>CPU: 0000H to 0FE0H|-||
|Detail<br>User connection No.<br>System connection|||-|Set details of the remote password for<br>the QJ71E71.|-|||
|Detail<br>User connection No.<br>System connection|User connection No.||-|Select user connection No.|Connection 1 to Connection 16|-||
|Detail<br>User connection No.<br>System connection|System connection||-|Select a valid port of the remote<br>password for system connection.|Specify a valid port of the remote<br>password.<br>Auto open UDP port<br>FTP transmission port (TCP/IP)<br>GX Developer transmission port<br>(TCP/IP)<br>GX Developer transmission port<br>(UDP/IP), Dedicated instruction,<br>CC IE Control, MNET/10(H) relay<br>transmission port.<br>HTTP port|-||

#### 8 - 34

<!-- page: 378 -->
### CHAPTER9 DEVICES

This chapter describes the devices that can be used in the CPU module.

#### 9.1 Device List

Table9.1 and Table9.2 list the names and data ranges of the devices that can be used in the CPU module.

**(1)** **Basic model QCPU**

**Table9.1 Device list**

|Classification|Type|Device name|Default|||Parameter-<br>set range|Reference|
|---|---|---|---|---|---|---|---|
|**Classification**|**Type**|**Device name**|**Points**|**Range**||||
|Internal user device|Bit device|Input|2048|X0 to 7FF|Hexadecimal|Can be changed<br>within 16.4K<br>words *3|Section 9.2.1|
|Internal user device|Bit device|Output|2048|Y0 to 7FF|Hexadecimal||Section 9.2.2|
|Internal user device|Bit device|Internal relay|8192|M0 to 8191|Decimal||Section 9.2.3|
|Internal user device|Bit device|Latch relay|2048|L0 to 2047|Decimal||Section 9.2.4|
|Internal user device|Bit device|Annunciator|1024|F0 to 1023|Decimal||Section 9.2.5|
|Internal user device|Bit device|Edge relay|1024|V0 to 1023|Decimal||Section 9.2.6|
|Internal user device|Bit device|Step relay|2048|S0 to 127/block|Decimal||Section 9.2.9|
|Internal user device|Bit device|Link relay|2048|B0 to 7FF|Hexadecimal||Section 9.2.7|
|Internal user device|Bit device|Link special relay|1024|SB0 to 3FF|Hexadecimal||Section 9.2.8|
|Internal user device|Word device|Timer*1|512|T0 to 511|Decimal||Section 9.2.10|
|Internal user device|Word device|Retentive timer*1|0|(ST0 to 511)|Decimal|||
|Internal user device|Word device|Counter*1|512|C0 to 511|Decimal||Section 9.2.11|
|Internal user device|Word device|Data register|11136|D0 to 11135|Decimal||Section 9.2.12|
|Internal user device|Word device|Link register|2048|W0 to 7FF|Hexadecimal||Section 9.2.13|
|Internal user device|Word device|Link special register|1024|SW0 to 3FF|Hexadecimal||Section 9.2.14|
|Internal system<br>device|Bit device|Function input|16|FX0 to F|Hexadecimal|Cannot be<br>changed|Section 9.3.1|
|Internal system<br>device|Bit device|Function output|16|FY0 to F|Decimal||Section 9.3.1|
|Internal system<br>device|Bit device|Special relay|1024|SM0 to 1023|Decimal||Section 9.3.2|
|Internal system<br>device|Word device|Function register|5|FD0 to 4|Decimal||Section 9.3.1|
|Internal system<br>device|Word device|Special register|1024|SD0 to 1023|Decimal||Section 9.3.3|
|Link direct device|Bit device|Link input|8192|Jn\X0 to 1FFF|Hexadecimal||Section 9.4|
|Link direct device|Bit device|Link output|8192|Jn\Y0 to 1FFF|Hexadecimal|||
|Link direct device|Bit device|Link relay|16384|Jn\B0 to 3FFF|Hexadecimal|||
|Link direct device|Bit device|Link special relay|512|Jn\SB0 to 1FF|Hexadecimal|||
|Link direct device|Word device|Link register|16384|Jn\W0 to 3FFF|Hexadecimal|||
|Link direct device|Word device|Link special register|512|Jn\SW0 to 1FF|Decimal|||
|Module access<br>device|Word device|Intelligent function<br>module device|65536|Un\G0 to 65535*2|Decimal||Section 9.5|
|Index register|Word device|Index register|10|Z0 to 9|Decimal||Section 9.6|
|File register*5|Word device|File register|64k|• R0 to 32767<br>• ZR0 to 65535|Decimal||Section 9.7|
|Nesting|-|Nesting|15|N0 to 14|Decimal||Section 9.8|

(To the next page)

#### 9 - 1

<!-- page: 379 -->
#### **9**

CHAPTER9 DEVICES

**Table9.1 Device list (continued)**

**Reference**

Section 9.9

Other

|Type|Device name||Default|||Parameter-set<br>range|
|---|---|---|---|---|---|---|
|**Type**|**Device name**||**Points**|**Range**|||
|-|Pointer||300|P0 to 299|Decimal|Cannot be<br>changed|
|-|Interrupt pointer||128|I0 to 127|Decimal||
|Bit device|SFC block device||128|BL0 to 127|Decimal||
|-|Network No. specification<br>device||239|J1 to 239|Decimal||
|-|I/O No.<br>specification<br>device|Q00JCPU|-|U0 to F|Hexadecimal||
|-|I/O No.<br>specification<br>device|Q00CPU,<br>Q01CPU|-|U0 to 3F|Hexadecimal||
|-|Macro instruction<br>argument device||-|VD0 to|Hexadecimal||
|-|Decimal constant||K-2147483648 to 2147483647||||
|-|Hexadecimal constant||H0 to FFFFFFFF||||
|-|Real number constant||E<br>1.17550<br>38 to E<br>3.40282+38||||
|-|Character string constant||"ABC", "123"*4||||

*1: For the timer, retentive timer, and counter, a bit device is used for contacts and coils, and a word device is used for a present value.
*2: The number of points that can be actually used varies depending on the intelligent function module.
For the number of buffer memory points, refer to the manual for the intelligent function module used.
*3: Can be changed in the PLC parameter dialog box of GX Developer.

*4: Character strings can be used for $MOV, STR, DSTR, VAL, DVAL, ESTR, and EVAL instructions only.
Character strings cannot be used for other instructions.
*5: Since the Q00JCPU does not have the standard RAM, the file register cannot be used.

#### 9 - 2

<!-- page: 380 -->
**(2)** **High Performance model QCPU, Process CPU, and Redundant CPU**

**Table9.2 Device list**

|Classification|Type|Device name|Default|||Parameter-set<br>range|Reference|
|---|---|---|---|---|---|---|---|
|**Classification**|**Type**|**Device name**|**Points**|**Range**||||
|Internal user device|Bit device|Input|8192|X0 to 1FFF|Hexadecimal|Can be changed<br>within 29K words <br>*3|Section 9.2.1|
|Internal user device|Bit device|Output|8192|Y0 to 1FFF|Hexadecimal||Section 9.2.2|
|Internal user device|Bit device|Internal relay|8192|M0 to 8191|Decimal||Section 9.2.3|
|Internal user device|Bit device|Latch relay|8192|L0 to 8191|Decimal||Section 9.2.4|
|Internal user device|Bit device|Annunciator|2048|F0 to 2047|Decimal||Section 9.2.5|
|Internal user device|Bit device|Edge relay|2048|V0 to 2047|Decimal||Section 9.2.6|
|Internal user device|Bit device|Step relay|8192|S0 to 511/block|Decimal||Section 9.2.9|
|Internal user device|Bit device|Link relay|8192|B0 to 1FFF|Hexadecimal||Section 9.2.7|
|Internal user device|Bit device|Link special relay|2048|SB0 to 7FF|Hexadecimal||Section 9.2.8|
|Internal user device|Word device|Timer*1|2048|T0 to 2047|Decimal||Section 9.2.10|
|Internal user device|Word device|Retentive timer*1|0|(ST0 to 2047)|Decimal|||
|Internal user device|Word device|Counter*1|1024|C0 to 1023|Decimal||Section 9.2.11|
|Internal user device|Word device|Data register|12288|D0 to 12287|Decimal||Section 9.2.12|
|Internal user device|Word device|Link register|8192|W0 to 1FFF|Hexadecimal||Section 9.2.13|
|Internal user device|Word device|Link special register|2048|SW0 to 7FF|Hexadecimal||Section 9.2.14|
|Internal system<br>device|Bit device|Function input|16|FX0 to F|Hexadecimal|Cannot be<br>changed|Section 9.3.1|
|Internal system<br>device|Bit device|Function output|16|FY0 to F|Hexadecimal||Section 9.3.1|
|Internal system<br>device|Bit device|Special relay|2048|SM0 to 2047|Decimal||Section 9.3.2|
|Internal system<br>device|Word device|Function register|5|FD0 to 4|Decimal||Section 9.3.1|
|Internal system<br>device|Word device|Special register|2048|SD0 to 2047|Decimal||Section 9.3.3|
|Link direct device|Bit device|Timer*1|8192|Jn\X0 to 1FFF|Hexadecimal|Cannot be<br>changed|Section 9.4|
|Link direct device|Bit device|Retentive timer*1|8192|Jn\Y0 to 1FFF|Hexadecimal|||
|Link direct device|Bit device|Counter*1|16384|Jn\B0 to 3FFF|Hexadecimal|||
|Link direct device|Bit device|Data register|512|Jn\SB0 to 1FF|Hexadecimal|||
|Link direct device|Word device|Link register|16384|Jn\W0 to 3FFF|Hexadecimal|||
|Link direct device|Word device|Link special register|512|Jn\SW0 to 1FF|Hexadecimal|||
|Module access<br>device|Word device|Intelligent function<br>module device|65536|Un\G0 to 65535*2|Decimal|Cannot be<br>changed|Section 9.5|
|Module access<br>device|Word device|Cyclic transmission area<br>device *4|4096|U3En\G0 to 4095|Decimal|Can be changed||
|Index register|Word device|Index register|16|Z0 to 15|Decimal|Cannot be<br>changed|Section 9.6|
|File register|Word device|File register|0|-||0 to 1018k|Section 9.7|
|Nesting|-|Nesting|15|N0 to 14|Decimal|Cannot be<br>changed|Section 9.8|
|Pointer|-|Pointer|4096|P0 to 4095|Decimal|Cannot be<br>changed|Section 9.9|
|Pointer|-|Interrupt pointer|256|I0 to 255|Decimal||Section 9.10|

#### 9 - 3

(To the next page)

<!-- page: 381 -->
CHAPTER9 DEVICES

**Table9.2 Device list (continued)**

#### **9**

|Classification|Type|Device name|Default|||Parameter-set<br>range|Reference|
|---|---|---|---|---|---|---|---|
|**Classification**|**Type**|**Device name**|**Points**|**Range**||||
|Other|Bit device|SFC block device|320|BL0 to 319|Decimal|Cannot be changed|Section<br>9.11.1|
|Other|Bit device|SFC transition device|512|TR0 to 511|Decimal||Section<br>9.11.2|
|Other|-|Network No. specification<br>device|255|J1 to 255|Hexadecimal||Section<br>9.11.3|
|Other|-|I/O No. specification device|-|U0 to FF|Hexadecimal||Section<br>9.11.4|
|Other|-|Macro instruction<br>argument device|-|VD0 to|Hexadecimal||Section<br>9.11.5|
|Constant|-|Decimal constant|K-2147483648 to 2147483647||||Section<br>9.12.1|
|Constant|-|Hexadecimal constant|H0 to FFFFFFFF||||Section<br>9.12.2|
|Constant|-|Real number constant|Single-precision floating-point data:<br>E<br>1.17549435<br>38 to E<br>3.40282347+38||||Section<br>9.12.3|
|Constant|-|Real number constant|Double-precision floating-point data:<br>E<br>2.2250738585072014<br>308 to<br>E<br>1.7976931348623157+308||||Section<br>9.12.3|
|Constant|-|Character string constant|"ABC", "123"||||Section<br>9.12.4|

*1: For the timer, retentive timer, and counter, a bit device is used for contacts and coils, and a word device is used for a present value.
*2: The number of points that can be actually used varies depending on the intelligent function module.
For the number of buffer memory points, refer to the manual for the intelligent function module used.
*3: Can be changed in the PLC parameter dialog box of GX Developer.

*4: Can be only used in multiple CPU systems.

#### 9 - 4

<!-- page: 382 -->
#### 9.2 Internal User Devices

**(1)** **Definition**

Internal user devices can be used for various user applications.

**(2)** **Points for internal user devices**

The default values can be changed in the Device tab of the PLC parameter dialog box.

However, the points for the input (X), output (Y), step relay (S), link special relay (SB), and link special register

(SW) cannot be changed.

Default
Most of the default device
points can be changed.

**Figure 9.1 Device tab of the PLC parameter dialog box**

When changing device points, note the following.

           - Set each device in increments of 16 points.

           - The maximum number of points for a bit device is 32K.

           - The maximum number of total points for all internal user devices varies depending on the CPU module.

            - Basic model QCPU: 16.4K words

            - High Performance model QCPU, Process CPU, and Redundant CPU: 29K words

           - One point set for a timer, a retentive timer, or a counter is regarded as one point for a word device plus two

points for a bit device.

    - When changing device points, the following refresh ranges must not exceed the corresponding device ranges.

                  - Refresh range of network module
                  - Auto refresh range of intelligent function module
If device points are set exceeding the corresponding device range, data may be written to any other device or an error
may occur.

    - The total number of points for the internal relay, latch relay, annunciator, edge relay, link relay, link special relay, step
relay, timer, retentive timer, and counter is up to 64K points.

    - If the device points of the internal user devices are changed and the parameters are written from the "Write to PLC"
screen, the device address may be shifted and does not correspond to the original stored value. Because the shifted
value might be used for the operation, the following files, which are created by using the parameters before the device
point change, cannot be used under existing condition.

                  - Sequence program files
                  - SFC program files
                  - ST program files

    - When change the device points of the internal user devices, perform the following operations from GX Developer.
[Before changing the device points of the internal user devices]
Read devices to be used and each program from the CPU module.
[After the device points of the internal user devices are changed]
Write the devices and each program, which were read before the device point change, to the CPU module.
For the read/write of devices and programs, refer to the following.

GX Developer Version 8 Operating Manual

#### 9 - 5

<!-- page: 383 -->
CHAPTER9 DEVICES

**(3)** **Memory size**

Set the internal user devices so that the following condition is satisfied.

(Bit device size) + (Timer, retentive timer, and counter sizes) + (Word device size) 29K words

**(a)** **Bit device**

For bit devices, 16 points are calculated as one word.

**(b)** **Timer (T), retentive timer (ST), and counter (C)**

For the timer (T), retentive timer (ST), and counter (C), 16 points are calculated as 18 words

**(c)** **Word device**

For the data register (D), link register (W), and link special register (SW), 16 points are calculated as 16 words.

#### 9 - 6

#### **9**

<!-- page: 384 -->
**(4)** **Device point assignment example**

Table9.3 shows a device point assignment example.

Table9.3 uses the same format as the device point assignment sheet shown in Appendix 3.

**Table9.3 Device point assignment example**

|Device name|Sym-<br>bol|Numeric<br>notation|Number of device point *2||Restriction check||
|---|---|---|---|---|---|---|
|**Device name**|**Sym-**<br>**bol**|**Numeric**<br>**notation**|**Points**|**Range**|**Size (words)*3**|**Points (bits)*2**|
|Input relay*1|X|Hexadecimal|8k( 8192)|X0000 to 1FFF|/16<br>512|1<br>8192|
|Output relay*1|Y|Hexadecimal|8k( 8192)|Y0000 to 1FFF|/16<br>512|1<br>8192|
|Internal relay|M|Decimal|16k( 16384)|M0 to 16383|/16<br>1024|1<br>16384|
|Latch relay|L|Decimal|4k( 4096)|L0 to 4095|/16<br>256|1<br>4096|
|Link relay|B|Hexadecimal|4k( 4096)|B0000 to 0FFF|/16<br>256|1<br>4096|
|Annunciator|F|Decimal|1k( 1024)|F0 to 1023|/16<br>64|1<br>1024|
|Link special relay*1|SB|Hexadecimal|2k( 2048)|SB0000 to 07FF|/16<br>128|1<br>2048|
|Edge relay|V|Decimal|1k( 1024)|V0 to 1023|/16<br>64|1<br>1024|
|Step relay*1|S|Decimal|8k( 8192)|S0 to 8191|/16<br>512|1<br>8192|
|Timer|T|Decimal|2k( 2048)|T0 to 2047|2304<br>18<br>16|2<br>4096|
|Retentive timer|ST|Decimal|2k( 2048)|ST0 to 2047|2304<br>18<br>16|2<br>4096|
|Counter|C|Decimal|1k( 1024)|C0 to 1023|1152<br>18<br>16|2<br>2048|
|Data register|D|Decimal|14k( 14336)|D0 to 14335|1<br>14336|-|
|Link register|W|Hexadecimal|4k( 4096)|W0000 to 4095|1<br>4096|-|
|Link special register*1|SW|Hexadecimal|2k( 2048)|SW0000 to 07FF|1<br>2048|-|
|Total|||||29568<br>(29696 or less)|63488<br>(65536 or less)|

*1: The points are fixed for the system. (Cannot be changed)
*2: Up to 32K points can be set for each device.
*3: Enter the values multiplied (or divided) by the number shown in the Size (words) column.

#### 9 - 7

<!-- page: 385 -->
CHAPTER9 DEVICES

##### 9.2.1 Input (X)

**(1)** **Definition**

The input (X) is used to send commands or data to the CPU module from external devices such as push-button

switches, selector switches, limit switches, and digital switches.

Push-button switch

#### **9**

Selector switch

Digital switch

Input (X)

Sequence
operation

**Figure 9.2 Commands from external devices to a CPU module**

**(2)** **Concept of input (X)**

One input point is assumed to be a virtual relay Xn in the CPU module.

Programs use the normally open or closed contact of Xn.

Virtual relay

Programmable
controller

|PB1||
|---|---|
|PB1<br>|X0|
|LS2<br>~~X0~~<br>~~X1~~<br>~~XF~~<br>PB16|X1|
|LS2<br>~~X0~~<br>~~X1~~<br>~~XF~~<br>PB16|XF|
|LS2<br>~~X0~~<br>~~X1~~<br>~~XF~~<br>PB16||

Input ladder (external device) Program

**Figure 9.3 Concept of input (X)**

**(3)** **Allowable number of normally open or closed contacts**

There are no restrictions on the number of normally open or closed contacts of Xn used in a program, as long as

the program capacity is not exceeded.

No restrictions on
the quantity used.

X0 X2 X0 Y20  X1 X2 Y21 ~~Y23~~

**Figure 9.4 Input (X) used in a program**

#### 9 - 8

<!-- page: 386 -->
- When debugging a program, the input (X) can be set to on or off by the following:

      - Device test in GX Developer
      - OUT Xn instruction

OUTX1

**Figure 9.5 Input (X) on/off with the OUT Xn instruction**

- The input (X) can also be used for the following.

      - Refresh target device (CPU module side) of RX in CC-Link
      - Refresh target device (CPU module side) of CC-Link IE Controller Network or MELSECNET/H

#### 9 - 9

<!-- page: 387 -->
CHAPTER9 DEVICES

##### 9.2.2 Output (Y)

**(1)** **Definition**

The output (Y) is used to output control results on programs to external devices such as signal lamps, digital

displays, electromagnetic switches (contactors), or solenoids.

Data can be output to the outside like using a normally open contact.

Signal lamp

#### **9**

Output (Y)

Digital display

Contactor

Sequence
operation

**Figure 9.6 Output from a CPU module to external devices**

**(2)** **Allowable number of normally open or closed contacts**

There are no restrictions on the number of normally open or closed contacts of Yn used in a program, as long as

the program capacity is not exceeded.

Programmable No restrictions on the quantity used.

|X0<br>Y20<br>Y20<br>X1 Y20 X2<br>Y21<br>Y20 X3<br>Y22|Load|
|---|---|
|~~Y22~~<br>~~Y21~~<br>~~Y20~~<br>Y20<br>X0<br>X1<br>Y20<br>Y20<br>X3<br>X2<br>|~~M51~~|

Program Out ladder (external device)

**Figure 9.7 Output (Y) used in a program**

**(3)** **Using the output (Y) as the internal relay (M)**

The output (Y) corresponding to the slots for input modules or empty slots can be utilized as the internal relay (M).

Equivalent to
internal relay

**Figure 9.8 Using as the internal relay**

#### 9 - 10

<!-- page: 388 -->
##### 9.2.3 Internal relay (M)

**(1)** **Definition**

The internal relay (M) is a device for auxiliary relays used in the CPU module.

All of the internal relay are set to off in the following cases:

           - When the CPU module is powered off and then on

           - When the CPU module is reset

**(2)** **Latch (data retention during power failure)**

The internal relay cannot be latched.

**(3)** **Allowable number of normally open or closed contacts**

There are no restrictions on the number of normally open or closed contacts used in a program, as long as the

program capacity is not exceeded.

No restrictions on the quantity used.

M0 is set to on when X0 turns on from off.

Internal relay (M0) can be set to on only for
use inside the CPU module, and not for
output to the outside.

The on/off information of M0 is output from the
output module to the external device.

**Figure 9.9 Internal relay (M) used in a program**

**(4)** **Method for external output**

The output (Y) is used to output sequence program operation results to external devices.

#### 9 - 11

<!-- page: 389 -->
CHAPTER9 DEVICES

##### 9.2.4 Latch relay (L)

**(1)** **Definition**

The latch relay (L) is a device for auxiliary relays that can be latched inside the CPU module.

Latch relay data are retained by batteries in the CPU module during power failure.

Operation results (on/off information) immediately before the following will be also retained.

          - Powering off and then on the CPU module

          - Resetting the CPU module

**(2)** **Latch relay clear**

However, the latch relay set in "Latch (2) start/end" in the Device tab of the PLC parameter dialog box cannot be

turned off even if the RESET/L.CLR switch Note9.1 or the remote latch clear function is used.Note1

**(3)** **Allowable number of normally open or closed contacts**

There are no restrictions on the number of normally open or closed contacts used in a program, as long as the

program capacity is not exceeded.

No restrictions on the quantity used.

M0 is set to on when L0 turns on from off.

#### **9**

Latch relay (L0) can be set to on only for
use inside the CPU module, and not for
output to the outside.

The on/off information of L0 is output from the
output module to the external device.

**Figure 9.10 Latch relay**

Note1

Note9.1

**Basic**

For the Basic model QCPU, switch operation is not allowed to clear the latch.

#### 9 - 12

<!-- page: 390 -->
9 - 13
(4) Method for external output
The output (Y) is used to output sequence program operation results to external devices.
●
If latch is not required, use the internal relay (M). (
 Section 9.2.3)
●
The latch clear invalid area is set in the Device setting of PCL parameter. (
 Section 6.3)

<!-- page: 391 -->
CHAPTER9 DEVICES

##### 9.2.5 Annunciator (F)

**(1)** **Definition**

The annunciator (F) is an internal relay which can be effectively used in fault detection programs for user-created

system.

**(2)** **Special relay and special register after annunciator ON**

When the annunciator is turned on, the special relay (SM62) is set to on, and the numbers and quantity of the

annunciator numbers are stored in the special register (SD62 to SD79).

               - Special relay : SM62 Turns on even if only one of the annunciator number areas is

turned on.

               - Special register : SD62
Stores the number of the annunciator that was turned on first.

SD63
Stores the quantity of the annunciator number areas that are on.

SD64 to SD79 Stores annunciator numbers in the order of turning on.

(The same annunciator number is stored in SD62 and SD64.)

The annunciator number stored in SD62 is also registered in the error history area.

For the Basic model QCPU, one annunciator number only is stored in the error history area while the programmable
controller is powered on.

**(3)** **Applications of the annunciator**

Using the annunciator in a fault detection program allows check for a system fault and identification of the fault

(annunciator number) by monitoring the special register (SD62 to SD79) when the special relay (SM62) turns on.

#### **9**

Example

In this program, when annunciator (F5) is turned on, the corresponding annunciator number is output

to the outside.

SM62

t detection program] X0 X10 SM62 ~~SET~~ ~~F5~~

Annunciator ON detection

SD62
SD63
SD64
SD65

SD79

**Figure 9.11 Detecting and saving the annunciator ON**

**(4)** **Allowable number of normally open or closed contacts**

There are no restrictions on the number of normally open or closed contacts used in a program, as long as the

program capacity is not exceeded.

#### 9 - 14

<!-- page: 392 -->
**(5)** **Turning on the annunciator and processing**

**(a)** **Turning on the annunciator**

The following instructions can be used.

**1)** **SET F instruction**

The SET F instruction can be used to turn on the annunciator only on the leading edge (off to on) of an

input condition.

Even if the input condition turns off, the annunciator is held on.

Using many annunciator numbers can shorten scan time more than using the OUT F instruction.

**2)** **OUT F instruction**

The OUT F instruction can be also used to turn on or off the annunciator. However, since the processing is

performed for every scan, the scan time is longer than the case of using the SET F instruction.

In addition, execution of the RST F, LEDR Note9.2, or BKRST instruction is required after the annunciator

is turned off with the OUT F instruction.

Therefore, use of the SET F instruction is recommended.Note2

  - If the annunciator is turned on with any instruction other than SET F and OUT F (for example, the MOV
instruction), the same operation as the internal relay (M) is performed.
The ON information is not stored in SM62, and annunciator numbers are not stored in SD62 and SD64 to SD79.

  - If annunciator data are sent from the control system to the standby system by tracking of the redundant system, the
annunciator in the standby system does not turn on.
For processing of annunciator data tracking, refer to the following.

QnPRHCPU User's Manual (Redundant System)

Note2

Note9.2

#### 9 - 15

**Basic**

For the Basic model QCPU, the LEDR instruction cannot be used.

<!-- page: 393 -->
CHAPTER9 DEVICES

**(b)** **Processing after annunciator on**

**1)** **Data stored in the special register (SD62 to SD79)**

      - Turned-on annunciator numbers are stored in SD64 to SD79 in order.

      - The annunciator number in SD64 is stored in SD62.

      - SD63 value is incremented by "1".

SET F50 SET F25 SET F1023

#### **9**

SD62

SD63

SD64

SD65

SD66

SD67

SD79

Up to 16 annunciator
numbers can be stored.

**Figure 9.12 Processing after annunciator ON**

**2)** **Processing on the CPU**

     - When using the Basic model QCPU:

The ERR LED on the front side turns on.

     - When using the High Performance model QCPU, Process CPU, or Redundant CPU:

The USER LED on the front side turns on (red).

**3)** **On/off setting for the LED**

By setting indication priority for an error in SD207 to SD209, whether to turn on the USER. LED (the ERR.

LED for the Basic model QCPU) or not when the annunciator is turned on can be set.

#### 9 - 16

<!-- page: 394 -->
**(6) Turning off the annunciator and processing**

**(a)** **Turning off the annunciator**

The following instructions can be used.

**1)** **RST F instruction**

This is used to turn off the annunciator number that was turned on with the SET F instruction.

**2)** **LEDR instruction** Note9.3 **Note3**

This is used to turn off the annunciator number stored in SD62 and SD64.

**3)** **BKRST instruction**

This is used to turn off all of the annunciator numbers within the specified range.

**4)** **OOUT F instruction**

One annunciator number can be turned on or off with the same instruction.

However, even if an annunciator number is turned off with the OUT F instruction, the off processing

described in (6)(b) in this section is not performed.

If the annunciator is turned off with the OUT F instruction, execution of the RST F, LEDR, or BKRST

instruction is required.

         - Turning off annunciator 5 (F5)

Program that turns OFF

- Turning off all of the turned-on annunciator numbers

Program that turns
off F0 to F9.

**Figure 9.13 Example of turning off the annunciator**

Note3

Note9.3

#### 9 - 17

For details of each instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

**Basic**

For the Basic model QCPU, the LEDR instruction cannot be used.

<!-- page: 395 -->
CHAPTER9 DEVICES

**(b)** **Processing after annunciator off**

**1)** **Data stored in the special register (SD62 to SD79) after execution of the LEDR**

**instruction**

      - The annunciator number in SD64 is deleted, and the other annunciator numbers in the register

addressed SD65 and after are shifted accordingly.

      - The annunciator number in SD64 is stored into SD62.

      - SD63 value is decremented by "1".

      - If the SD63 value is changed to "0", SM62 is turned off.

#### **9**

|SET F5||50 SET F2|25 SET F10|023 LEDR||
|---|---|---|---|---|---|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9||50<br>   1<br>  50<br>   0<br>   0<br>   0<br>   0|50<br>   2<br>  50<br>  25<br>   0<br>   0<br>   0<br>|50<br>   3<br>  50<br>  25<br>1023<br>   0<br>   0<br>  25<br>   2<br>  25<br>1023<br>   0<br>   0<br>   0||
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|50|||25|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|1|2|3|2|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|50|||25|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0||25||1023|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|||1023|0|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|||||
|9||||||
|9|0|||||

**Figure 9.14 Processing after annunciator OFF (when the LEDR instruction executed)**

**2)** **Data stored in the special register (SD62 to SD79) when the annunciator is turned**

**off with the RST F** **or BKRST instruction**

     - The annunciator number specified with the RST or BKRST instruction is deleted, and the other

annunciator numbers in the register addressed SD65 and after are shifted accordingly.

     - If the existing annunciator number in SD64 is turned off, a new annunciator number stored in SD64 will

be stored in SD62.

     - SD63 value is decremented by "1".

     - If the SD63 value is changed to "0", SM62 is turned off.

SET F50 SET F25 SET F1023

RST F25

|2 0<br>3 0<br>4 0<br>5 0<br>6 0<br>7 0<br>9 0||50<br>1<br>50<br>0<br>0<br>0<br>0|50<br>2<br>50<br>25<br>0<br>0<br>0|50 50<br>3 2<br>50 50<br>25 1023<br>1023 0<br>0 0<br>0 0||
|---|---|---|---|---|---|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|50||||
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|1|2|3|2|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|50||||
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0||25||1023|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|||1023|0|
|0<br>   0<br>   0<br>   0<br>   0<br>   0<br>   0<br>2<br>3<br>4<br>5<br>6<br>7<br>9|0|||||
|9|0|||||

**Figure 9.15 Processing after annunciator OFF (when the REST F** **instruction is executed)**

#### 9 - 18

<!-- page: 396 -->
**3)** **LED indication**

When all of the annunciator numbers in SD64 to SD79 turn off, the LED that was turned on by turn-on of the

If the LEDR instruction is executed while the annunciator is on and at the same time the operation continuation error that has

error. Because of this, the annunciator is not turned off by execution of the LEDR instruction.
To turn off the annunciator with the LEDR instruction, remove the error whose priority is higher than that of the annunciator.

#### 9 - 19

<!-- page: 397 -->
CHAPTER9 DEVICES

##### 9.2.6 Edge relay (V)

**(1)** **Definition**

The edge relay (V) is a device in which the on/off information from the beginning of the ladder block.

ed. (Coils cannot be used). X0 X1 X10 V1

X0, X1, and X10.

**Figure 9.16 Edge relay**

**(2)** **Applications of the edge relay**

The edge relay can be utilized to detect the leading edge (off to on) in programs configured using index

modification.

[Ladder example]

#### **9**

Clears index register (Z1).

Specifies the number of repeats (10 times).

Turns on M0Z1 1 scan,
followed by rise of X0Z1.

Increments index
register (Z1). (+1)

Returns to FOR instruction.

*1: The on/off information for X0Z1 is stored in the V0Z1 edge relay.
For example, the on/off information of X0 is stored in V0, and that of X1 is stored in V1.

[Timing chart]

ON

OFF

OFF

OFF

OFF

ON

ON

ON

When Z1=0

When Z1=1

X0

V0

M0

X1

V1

M1

ON

ON

Turns on for 1 scan by rise of X1.

**Figure 9.17 Application example and timing chart of the edge relay**

**(3)** **Precautions**

The edge relay of the same number cannot be set only once in a program.

#### 9 - 20

<!-- page: 398 -->
##### 9.2.7 Link relay (B)

**(1)** **Definition**

The link relay (B) is a relay on the CPU module side, and it is used for refreshing the link relay (LB) data of

another module such as a MELECNET/H network module to the CPU module or refreshing the CPU module data

to the link relay (LB) of the MELECNET/H network module.

CPU module MELSECNET/H network module

Link refresh
setting range

**Figure 9.18 Link refresh**

**(2)** **Allowable number of normally open or closed contacts**

There are no restrictions on the number of normally open or closed contacts used in a program, as long as the

program capacity is not exceeded.

No restrictions on the quantity used.

B0 is set to on when X0 turns on from off.

Link relay (B0) can be set to on only for use inside
the CPU module, and not for output to the
outside.

The on/off information of B0 is output from the
output module to the external device.

**Figure 9.19 Link relay**

#### 9 - 21

<!-- page: 399 -->
CHAPTER9 DEVICES

**(3)** **Using the link relay in the network system**

Network parameters must be set.

The link relay range areas that is not set by network parameters (not used for a network system such as a

MELSECNET/H network) can be used as the internal relay or latch relay.

     - Link relay range where no latch is performed Internal relay

     - Link relay range where latch is performed Latch relay

            - Although the points for the link relay in a CC-Link IE Controller Network module is 32768, the default for the link

relay in the CPU module is 8192 points.
            - Although the points for the link relay in a MELSECNET/H network module is 16384, the default for the link relay in

the CPU module is 8192 points.

To use the link relay exceeding the above points, change the link relay points in the Device tab of the PLC parameter dialog
box.

#### **9**

For network parameters, refer to the following.

Manual for each network module

#### 9 - 22

<!-- page: 400 -->
##### 9.2.8 Link special relay (SB)

**(1)** **Definition**

The Link special relay (SB) is a relay that indicates various communication status and detected errors of

intelligent function modules such as CC-Link IE Controller Network or MELSECNET/H network modules.

Each of this device area is turned on or off according to a factor occurred during data link.

The communication status and errors on the network can be confirmed by monitoring the link special relay (SB).

**(2)** **Number of link special relay points**

The points for the link special relay depends on the CPU module.

**Table9.4 Link special relay points for each CPU module type**

|CPU module|Link special relay points|
|---|---|
|Basic model QCPU|The points for the link special relay in the CPU module is 1024 (SB0 to SB3FF).<br>To an intelligent function module that has a link special relay, such as a CC-Link<br>IE Controller Network module or MELSECNET/H network module, 512 points<br>are assigned.|
|High Performance model QCPU,<br>Process CPU, and<br>Redundant CPU|The points for the link special relay in the CPU module is 2048 (SB0 to SB7FF).<br>To an intelligent function module that has a link special relay, such as a CC-Link<br>IE Controller Network module or MELSECNET/H network module, 512 points<br>are assigned.<br>The link special relay can be allocated as shown below.<br>SB200<br>SB3FF<br>SB400<br>SB5FF<br>SB600<br>SB7FF<br>SB0<br>to<br>to<br>to<br>to<br>SB1FF<br>512<br>points<br>512<br>points<br>512<br>points<br>512<br>points<br>2048 points<br>For 1st network module<br>For 2nd network module<br>For 3rd network module<br>For 4th network module<br>Link special relay|

For details of the link special relay, refer to the manual for an intelligent function module that has the link special relay.

#### 9 - 23

<!-- page: 401 -->
CHAPTER9 DEVICES

##### 9.2.9 Step relay (S)

This device is provided for SFC programs.

Because the step relay is a device exclusively used for SFC programs, it cannot be used as an internal relay in the sequence
program.
If used, an SFC error will occur, and the system may go down.

#### **9**

For use of the step relay, refer to the following.

MELSEC-Q/L/QnA Programming Manual (SFC)

#### 9 - 24

<!-- page: 402 -->
##### 9.2.10Timer (T)

**(1)** **Definition**

Time counting starts when a coil is turned on, and it times out and the contact turns on when the current value

reaches the set value.

The timer is of an incremental type.

**(2)** **Timer types**

Timers are mainly classified into the following two types.

1) Timer of which value is set to 0 when the coil is turned off.

2) Retentive timer that holds the current value even if the coil is turned off.

Also, low-speed and high-speed timers are included in timer 1), and low-speed and high-speed retentive timers

are included in timer 2).

Retentive
timer

Low-speed timer

High-speed timer

Low-speed retentive timer

High-speed retentive timer

**Figure 9.20 Timer types**

**(3)** **Specification of the timer**

The same device is used for the low- and high-speed timers, and the type is determined according to the

instruction used.

Example

For the OUT T0 instruction, the low-speed timer is specified, and for the OUTH T0 instruction, the

high-speed timer is specified.

The same device is used for the low- and high-speed retentive timers, and the type is determined according to the

instruction used.

Example

For the OUT ST0 instruction, the low-speed retentive timer is specified, and for the OUTH ST0

instruction, the high-speed retentive timer is specified.

#### 9 - 25

<!-- page: 403 -->
CHAPTER9 DEVICES

**(4)** **Low-speed timer**

**(a)** **Definition**

This type of timer measures time in increments of 1 to 1000ms.

The timer starts time measurement when its coil is turned on, and when it times out, the contact is turned on. If

the timer's coil is turned off, the current value is changed to "0" and the contact is turned off.

#### **9**

[Timing chart]

X0

T0 coil

T0 contact

ON

When X0 is turned on, coil of T0 is turned on, and the
contact turns on after 1s. (when unit of the timer is set
to 100ms)

**Figure 9.21 Ladder example and timing chart of a low-speed timer**

**(b)** **Time increment setting**

The time increment is set in the PLC system tab of the PLC parameter dialog box.

The default is 100ms, and it can be changed in increments of 1ms.

**(5)** **High-speed timer**

**(a)** **Definition**

This type of timer measures time in increments of 0.01 to 100ms.

The timer starts time measurement when its coil is turned on, and when it times out, the contact is turned on. If

the timer's coil is turned off, the current value is changed to "0" and the contact is turned off.

[Timing chart]

ON

X0

T200 coil

T200 contact

High-speed timer indication

**Figure 9.22 Ladder example and timing chart of a high-speed timer**

**(b)** **Time increment setting**

The time increment is set in the PLC system tab of the PLC parameter dialog box.

The default is 10.0ms, and it can be changed in increments of 0.01ms.

#### 9 - 26

<!-- page: 404 -->
**(6)** **Retentive timer**

**(a)** **Definition**

This timer measures the period of time during which the coil is on.

The timer starts time measurement when its coil is turned on, and when it times out, the contact is turned on.

Even if the timer's coil is turned off, the current value and the on/off status of the contact are retained.

When the coil is turned on again, the measurement restarts from the retained current value.

**(b)** **Retentive timer clear**

The current value and the contact off status can be cleared with the RST ST instruction.

Retentive timer

|der example]||
|---|---|
|X0<br><br>K200|X0<br>the|
|X1<br> <br>~~ST0~~||
|X1<br> <br>~~ST0~~|W<br>an|
|~~RST ST0~~||

[Timing chart]

X0

ST0 coil

Current value
of ST0

Contact of
ST0

RST ST0
instruction

X1

ON

**Figure 9.23 Ladder example and timing chart of a retentive timer**

**(c)** **Time increment setting**

The time increment is set in the same manner as the corresponding low- or high-speed timer.

     - Low-speed retentive timer: Low-speed timer

     - High-speed retentive timer: High-speed timer

To use a retentive timer, set the points for it in the Device tab of the PLC parameter dialog box.

#### 9 - 27

<!-- page: 405 -->
CHAPTER9 DEVICES

**(7)** **Timer processing and accuracy**

**(a)** **Processing**

When the OUT T or OUT ST instruction is executed, the on/off switching of the timer coil, current value

update, and on/off switching of the contact are performed.

In the END processing, the current timer value is not updated and the contact is not turned on/off.

[Ladder example]

#### **9**

[Processing at execution of OUT T0 instruction]

Sequence
program

END OUT TO END

Coil ON/OFF
Current value update
Contact ON/OFF

**Figure 9.24 Processing at execution of the OUT T0 instruction**

#### 9 - 28

<!-- page: 406 -->
**(b)** **Accuracy**

The value obtained by the END instruction is added to the current value when the OUT T or OUT ST

instruction is executed.

The current value is not updated while the timer coil is off even if the OUT T or OUT ST instruction is

executed.

Timer limit setting=10ms, Setting value of T0=8 (10ms  8=80ms), Scan time=25ms

END
processing

END
processing

END
processing

END
processing

END
processing

END
processing

Program

10ms counting

Count at
execution of the
END instruction

Current value
of T0

External input
to X0

X0 of CPU
module

Coil of T0

Contact of T0

Scan time

|1 2||1 2||3 1|2|1 2||3 1|2|1 2|3|
|---|---|---|---|---|---|---|---|---|---|---|---|
|2<br>1||1<br>2||1<br>|2|1<br>2|2|||||
|||2|0|3<br>+2=2|2|2<br>+3=5||3<br>5+2=7|7|2<br>+3=|3|
|ON<br>OFF<br>OFF<br>OFF<br>OFF<br>||||||||||||
|ON<br>OFF<br>OFF<br>OFF<br>OFF<br>||ON||||||||||
|ON<br>OFF<br>OFF<br>OFF<br>OFF<br>|||ON|||||||||
|ON<br>OFF<br>OFF<br>OFF<br>OFF<br>|||||||||ON|||
|ON<br>OFF<br>OFF<br>OFF<br>OFF<br>||||||||||||
|ON<br>OFF<br>OFF<br>OFF<br>OFF<br>|~~s~~|||||||||||

when the contact of the timer turns on

            - (1 scan time + timer limit setting) to (1 scan time)

Timing when the coil of the timer turns on

Input reading timing

**Figure 9.25 Timer accuracy (in the case of 10ms)**

Accuracy of the timer response that is from reading input (X) to output the data is up to "2-scan time + timer

limit setting".

#### 9 - 29

<!-- page: 407 -->
CHAPTER9 DEVICES

**(8)** **Precautions for using timers**

**(a)** **Use of the same timer**

Do not use the OUT T instruction that describes the same timer more than once within one scan.

If this occurs, the current timer value will be updated by each OUT T instruction execution, resulting in

incorrect time measurement.

#### **9**

OUT OUT OUT
END T T T END

OUT
T

OUT
T

OUT
T

OUT
T

Current value is updated.

Sequence
program

**Figure 9.26 When the same timer is used**

**(b)** **When the timer is not executed in every scan**

While a coil of a timer (for example. T1) is on, do not make the OUT T1 instruction jumped to any other part

with another instruction such as CJ.

If jump of the OUT T instruction has occurred, the current timer value is not updated.

Also, if a timer exists in a subroutine program, execute a subroutine call including the OUT T1 instruction once

in each scan while the coil of the timer (for example, T1) is on.

Failure to do so will not update the current timer value.

**(c)** **Programs that cannot use timers**

Timers cannot be used in interrupt programs and fixed scan execution programs.

**(d)** **When the set value is 0**

The contact turns on when the OUT T instruction is executed.

#### 9 - 30

<!-- page: 408 -->
**(e)** **Timer setting value and timer limit setting**

Set the timer to meet the following condition:

Timer setting value Scan time Timer limit setting

(SD526,SD527)

**Figure 9.27 Relationship between timer setting value and timer limit setting**

If the values are set to become "Timer setting value < Scan time + Timer Limit Setting", the coil and the contact

might be simultaneously turned on depending on the timing on which the coil is turned on.

If the setting does not meet the above condition, make the value of the timer limit setting smaller to meet the

condition.

Example

Make the value of the timer limit setting smaller by changing from low speed timer to high speed

timer. (Assume that the scan time is 20ms.)

Before change (low-speed timer) After change (high-speed timer)

K1

Timer limit setting

(100ms)

Timer setting value
(10.00ms  10=100ms)

Scan time

(20ms)

Timer limit setting

(10ms)

Timer setting value
(100ms  1=100ms)

#### 9 - 31

Scan time

(20ms)

**Figure 9.28 Making the value of the timer limit setting smaller**

<!-- page: 409 -->
CHAPTER9 DEVICES

The following show the examples of the coil and the contact being simultaneously turned on if the values are

set to become "Timer setting value < Scan time + Timer Limit Setting":

#### **9**

Example

100ms

When the timer setting value is 1 (1 × 100ms), the scan time is 20ms, and the timer limit setting is

If the coil of the timer (T0) is turned on at the next scan after the values satisfy "Count at execution of the END

instruction  Timer setting value", the coil and the contact are simultaneously turned on because the values

satisfy "Timer current value = Timer setting value" at the start of the timer.

Program

100ms
counting

Count at
execution
of the END

instruction

Current
value of T0

X0

Coil of T0

Contact

of T0

|X0 K1 Timer setting value Scan time (20ms) Timer Limit Setting (100ms) Timer setting value (1 100ms)|||||
|---|---|---|---|---|
|20ms<br>20ms<br>20ms<br>END<br>0<br>0<br>0<br>1<br>0<br>0<br>1<br>0<br>OFF<br>ON<br>ON<br>ON<br>OFF<br>OFF<br>END<br>END<br>END<br><br><br>~~T0~~<br>1<br>If the coil is turned on for<br>this period, the contact<br>is simultaneously turned<br>on because the count at<br>execution of the END<br>instruction becomes<br>equal to or larger than<br>the timer setting value.|||||
|0||1|||
|0|0<br><br>|0<br>0<br>|0<br>1<br>ON|1|
|OFF|||||
|OFF||||ON|
|OFF|||||
|OFF||||ON|
|OFF|||||
|||20ms|||
||20ms||||

**Figure 9.29 The coil and the contact are simultaneously turned on with the timer setting value being 1**

Example

100ms

When the timer setting value is 2 (2 × 100ms), the scan time is 110ms, and the timer limit setting is

If the coil of the timer (T0) is turned on at the next scan after the values satisfy "Count at execution of the END

instruction  Timer setting value", the coil and the contact are simultaneously turned on because the values

satisfy "Timer current value = Timer setting value" at the start of the timer.

Program

100ms
counting

Count at
execution
of the END

instruction

Current
value of T0

X0

Coil of T0

Contact

of T0

|Timer setting value Scan time (110ms) Timer Limit Setting (100ms) Timer setting value (2 100ms) X0 K2||||||
|---|---|---|---|---|---|
|If the coil is turned on for<br>this period, the contact<br>is simultaneously turned<br>on because the count at<br>execution of the END<br>instruction becomes<br>equal to or larger than<br>the timer setting value.<br>110ms<br>110ms<br>110ms<br>END<br>0<br>0<br>0<br>2<br>1<br>1<br>2<br>1<br>OFF<br>ON<br>ON<br>ON<br>OFF<br>OFF<br>END<br>END<br>END<br><br><br>~~T0~~<br>1<br>1<br>2<br>1||||||
||1|1|2||1|
|1|0<br>1|0<br><br>2||0<br><br>ON|2|
|OFF||||||
|OFF|||||ON|
|OFF||||||
|OFF|||||ON|
|OFF||||||
||110ms|||||
||110ms|||||

**Figure 9.30 The coil and the contact are simultaneously turned on with the timer setting value being 2**

#### 9 - 32

<!-- page: 410 -->
**(f)** **When the set value is changed after time-out**

Even if the set value is changed to a larger value after time-out of the timer, the timer remains timed-out and

does not start the operation.

**(g)** **When using multiple timers**

When using multiple timers to update the respective current values at execution of each OUT T instruction,

pay attention to the ladder sequence.

For example, to create an on/off ladder using two timers, refer to examples shown in Figure 9.31.

[Correct ladder example]

Coil of T1 is turned on one scan after T0 is turned on.

Measures for one second after T0 is turned on.

Measures for one second when T1 is off.

Alternates on and off every second.

T1

T0

M0

OUT T1

OUT T1

OUT T1

OUT T1

OUT T1

OUT T1

OUT T1

Coil of T0

Contact
of T0

Current
value of T0

Coil of T1

Contact
of T1
Current
value of T1

||OUT T0<br>END processing|||OUT T0<br>END processing|OUT T0<br>END<br>processing||OUT T0<br>END processing||OUT T0<br>END processing||OUT T0<br>END<br>processing||OUT<br>EN|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|OFF||ON||||||||||OFF||
|OFF||ON||||ON||||||||
|OFF||||||||||||||
|OFF||||||||||||||
||0||0<br>1|||||||||||
|0||||||||||10||||
|0||||||||||||||
|OFF|||One secon||||ON||||||OFF|
|OFF|||One secon||||ON||||ON|||
|OFF|||||||||||||OFF|
|||||||0<br>0||0<br>1||9||||
|||||||One second||||||||

[Incorrect ladder example]

Coil of T1 is turned on within the same scan in which T0 was turned on.

T0

Measures for one second when T1 is off.

Measures for one second after T0 is turned on.

Alternates on and off every second.

T1

M0

Coil of T0

Contact
of T0

Current
value of T0

Coil of T1

Contact
of T1
Current
value of T1

||OUT T1<br>END processing||OUT T1<br>END processing||OUT T1<br>END processing|||OUT T1<br>END processing|OUT T1<br>END<br>processing||OUT<br>EN|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|OFF|ON|||||||||||OFF||
|OFF||||||ON||||||||
|OFF||||||||||||OFF||
|OFF||||||||||||||
|0||0<br>1||||||||||||
|0||||||||||||||
|0||||||||||||||
|OFF||ne second||||ON||||||OF|F|
|OFF||ne second||||||||ON||||
|OFF||||||||||||OF|F|
|||||0<br>1|||1<br>2|||||||
|||||||900ms||||||||

Because the current value is updated in the scan where
T0 is timed out, the count starts from 1 or larger value.

**Figure 9.31 On/off ladder using two timers**

#### 9 - 33

<!-- page: 411 -->
CHAPTER9 DEVICES

##### 9.2.11Counter (C)

**(1)** **Definition**

The counter (C) is a device that counts the number of rises for input conditions in sequence programs.

When the count value matches the set value, the counting stops and its contact is turned on.

The counter is of an incremental type.

**(2)** **Counter types**

Counters are mainly classified into the following two types.

          - Counter that counts the number of rises for input conditions in sequence programs

          - Interrupt counter that counts the number of interrupts occurred

**(3)** **Counting**

**(a)** **When the OUT C instruction is executed**

The coil of the counter is turned on/off, the current value is updated (the count value + 1), and the contact is

turned on.

In the END processing, the current counter value is not updated and the contact is not turned on.

#### **9**

[Processing at OUT C0 Instruction (X0: OFF to ON)]

Sequence
program

END OUT C0 END

Coil ON/OFF

Current value update

Contact ON

**Figure 9.32 Execution and processing of the OUT C** **instruction**

#### 9 - 34

<!-- page: 412 -->
**(b)** **Current value update (count value + 1)**

The current value is updated (count value + 1) at the leading edge (OFF ON) of the OUT C instruction.

The current value is not updated while the coil is off, or when it remains on or turns off from on by the OUT C

instruction.

[Current value update timing]

Sequence
program

END OUT C0 END OUT C0 END OUT C0

Coil C0

OFF OFF ON ON

Current value
update

**Figure 9.33 Current value update timing**

Current value
update

**(c)** **Resetting the counter**

The current counter value is not cleared even if the OUT C instruction is turned off.

To clear the current value and to turn off the contact of the counter, use the RST C instruction.

At the time of execution of the RST C instruction, the counter value is cleared, and the contact is also turned

off.

[Counter reset timing]

Sequence
program

END RST C0 END RST C0 END RST C0

RST C0
instruction

OFF OFF ON Execution

Count value cleared,
the contact turned off

**Figure 9.34 Resetting the counter**

Count value cleared,
the contact turned off

#### 9 - 35

<!-- page: 413 -->
CHAPTER9 DEVICES

**1)** **Precautions for resetting the counter**

Execution of the RST C instruction also turns off the coil of C .

If the execution condition for the OUT C instruction is still ON after execution of the RST C instruction, turn

on the coil of C at execution of the OUT C instruction and update the current value (count value + 1).

**Figure 9.35 Counter resetting ladder example**

In the above ladder example, when M0 turns on from off, the coil of C0 turns on, updating the current value.

When C0 reaches the preset value finally, the contact of C0 turns on, and execution of the RST C0 instruction

clears the current value of C0. At this time, the coil of C0 also turns off.

If M0 is still on in the next scan, the current value is updated since the coil of C0 turns on from off at execution

of the OUT C0 instruction. (The current value is changed to 1.)

#### **9**

Sequence
program

M0 OFF

END OUT C0 RST C0 END

ON

Coil of C0

OUT C0 RST C0 END

Count value cleared, the contact turned off

**Figure 9.36 Current value update timing**

To prevent the above, it is recommended to add a normally closed contact of the OUT C0 instruction

execution to the condition for the RST C0 instruction execution so that the coil of C0 does not turn off while

the execution condition (M0) of the OUT C0 instruction is on.

[Modified ladder example]

**Figure 9.37 Counter resetting ladder example (recommended)**

#### 9 - 36

<!-- page: 414 -->
**(d)** **Maximum counting speed**

The counter can count only when the on/off time of the input condition is longer than the execution interval of

the corresponding OUT C instruction.

The maximum counting speed is calculated by the following expression:

n: Duty (%) [ *1]

T: Execution interval of the OUT C instruction (sec)

*1: Duty (n) is the ON-OFF time ratio of count input signal, and is expressed as a
percentage value.

T2

When T1 T2, n = 100%

T1+T2

T1

When T1 < T2, n = 100%

T1+T2

**Figure 9.38 Duty ratio**

Count input signal

The maximum counting speed can be increased by placing multiple counters within one scan.

OUT OUT OUT OUT OUT
END C C C END C C

Sequence
program

OUT OUT OUT
END C C C END

OUT
C

OUT
C

OUT
C

Execution interval of the
OUT C instruction

**Figure 9.39 Ladder example for increasing the maximum counting speed**

#### 9 - 37

<!-- page: 415 -->
CHAPTER9 DEVICES

**(4)** **Interrupt counter**

**(a)** **Definition**

The interrupt counter counts how many times an interrupt factor has occurred.

**(b)** **Count processing**

**1)** **When an interrupt occurs**

The interrupt counter updates its current value when an interrupt occurs.

To utilize the interrupt counter, any program that includes the interrupt counter is not required.

**2)** **Counting of the interrupt counter**

The interrupt counter does not stop its counting even if a set value is specified.

To use the interrupt counter for control purposes, use comparison instructions (=, <=, etc.) for comparison

with the set value to turn on or off a device such as the internal relay (M).

For example, to turn on M0 when interrupt input to I0 turned on ten times, create the program as shown in

Figure 9.40. (In this case, "C300" is the interrupt counter corresponding to I0.)

**Figure 9.40 Ladder example of using the interrupt counter for control**

**(c)** **Setting the interrupt counter**

Set the "Interrupt counter start No." in the PLC system tab of the PLC parameter dialog box.

The number of points indicated in Table9.5 starting from the set counter number is used as the interrupt

counter.

**Table9.5 Interrupt counter points for each CPU module**

#### **9**

|I0|Interr|
|---|---|
|I1||
|I2||
|I127||

|I0|Interr|
|---|---|
|I1||
|I2||
|I255||

|Basic model QCPU|High Performance model QCPU, Process CPU, Redundant CPU|
|---|---|
|128 points, starting from the set counter number, are used as the<br>interrupt counter.<br>When the Interrupt counter start No. is set to C300, the range of<br>C300 to C427 is used as the interrupt counter.<br>I0<br>I1<br>I2<br>I127<br>C300<br>C301<br>C302<br>C427<br>Corresponding interrupt pointer<br>Interrupt counter (128 points)|256 points, starting from the set counter number, are used as the<br>interrupt counter.<br>When the Interrupt counter start No. is set to C300, the range of<br>C300 to C555 is used as the interrupt counter.<br>I0<br>I1<br>I2<br>I255<br>C300<br>C301<br>C302<br>C555<br>Interrupt counter (256 points)<br>Corresponding interrupt pointer|

To use the interrupt counter, enable the interrupt by the EI instruction in the main routine program.

#### 9 - 38

<!-- page: 416 -->
**(5)** **Precautions**

**(a)** **Interrupt counter and interrupt program execution**

One interrupt pointer cannot be used for both interrupt counting and interrupt program execution.

Once the interrupt counter is set in the PLC system tab of the PLC parameter dialog box, interrupt programs

are not executable.

**(b)** **When counting processing is suspended**

If an interrupt occurs during execution of the processing shown below, counting is suspended until the

execution of each processing is completed.

            - Each instruction on the sequence program

            - Interrupt program

            - Fixed scan execution type program

Upon completion of the processing, the counting restarts.

However, if the same interrupt occurs again during each processing, these interrupts are counted as once.

**(c)** **Maximum counting speed of the interrupt counter**

The maximum counting speed is determined by one of the longest processing time among the following:

            - Processing time for the instruction that needs the longest time in the program

            - Processing time for an interrupt program

            - Processing time for a fixed scan execution type program

**(d)** **When too many points are used for the interrupt counter**

The processing time of the sequence program will increase, and "WDT ERROR" may occur.

If this occurs, reduce the number of interrupt counter points or slow down the input pulse signal counting

speed.

**(e)** **Resetting the interrupt counter**

Use the RST C instruction in the main routine program.

**(f)** **Reading the count value**

The interrupt counter's count value can be read out with the MOV instruction in the sequence program.

#### 9 - 39

<!-- page: 417 -->
CHAPTER9 DEVICES

##### 9.2.12Data register (D)

**(1)** **Definition**

The data register (D) is a memory in which numeric data (-32768 to 32767, or 0000H to FFFFH) can be stored.

**(2)** **Bit structure of the data register**

**(a)** **Bit structure and read/write unit**

One point of the data register consists of 16 bits, and data can be read or written in units of 16 bits.

b15 to b0

Dn

**Figure 9.41 Bit structure of the data register**

Data register data are handled as signed data.
In the case of the hexadecimal notation, 0000H to FFFFH can be stored. However, because the most significant bit
represents a sign bit, decimal values that can be specified are -32768 to 32767.

**(b)** **When using a 32-bit instruction for the data register**

For a 32-bit instruction, two consecutive points of the data register (Dn and Dn+1) are the target of the

processing.

The lower 16 bits correspond to the data register number (Dn) specified in the sequence program, and the

higher 16 bits correspond to the specified data register number + 1.

#### **9**

Example

When D12 is specified in the DMOV instruction, D12 represents the lower 16 bits and D13

represents the higher 16 bits.

Processing target: D12, D13

**Figure 9.42 Data transfer with a 32-bit instruction and storage location**

Data of -2147483648 to 2147483647 or 0H to FFFFFFFFH can be stored in a two-point area of the data

register. (The most significant bit in a 32-bit structure is a sign bit.)

**(3)** **Retention of stored data**

The data stored in the data register are held until other different data are stored.

Note that the stored data are initialized when the CPU module is powered off or reset.

#### 9 - 40

<!-- page: 418 -->
##### 9.2.13Link register (W)

**(1)** **Definition**

The link register (W) is a memory in the CPU module, which is refreshed with link register (LW) data of an

intelligent function module such as a MELSECNET/H network module.

CPU module MELSECNET/H network module

Link refresh

**Figure 9.43 Link refresh**

In the link register, numeric data (-32768 to 32767, or 0000H to FFFFH) are stored.

**(2)** **Bit structure of the link register**

**(a)** **Bit structure and read/write unit**

One point of the link register consists of 16 bits, and data can be read or written in units of 16 bits.

b15 to b0

Wn

**Figure 9.44 Bit structure of the link register**

Link register data are handled as signed data. In the case of the hexadecimal notation, 0000H to FFFFH can be stored.
However, because the most significant bit represents a sign bit, decimal values that can be specified are -32768 to 32767.

#### 9 - 41

<!-- page: 419 -->
CHAPTER9 DEVICES

**(b)** **When using a 32-bit instruction for the link register**

For a 32-bit instruction, two consecutive points of the data register (Wn and Wn+1) are the target of the

processing.

The lower 16 bits correspond to the link register number (Wn) specified in the sequence program, and the

higher 16 bits correspond to the specified link register number + 1.

#### **9**

Example

When W12 is specified in the DMOV instruction, W12 represents the lower 16 bits and D13

represents the higher 16 bits.

Processing target: W12, W13

**Figure 9.45 Data transfer with a 32-bit instruction and storage location**

Data of -2147483648 to 2147483647 or 0H to FFFFFFFFH can be stored in a two-point area of the link register.

(The most significant bit in a 32-bit structure is a sign bit.)

**(3)** **Retention of stored data**

The data stored in the link register are held until other different data are stored.

Note that the stored data are initialized when the CPU module is powered off or reset.

            - Although the number of points for the link register in a CC-Link IE Controller Network module is 131072 points, the

default value for the link register in the CPU module is 8192 points.
            - Although the number of points for the link register of a MELSECNET/H network module is 16384 points, the

default value for the link register in the CPU module is 8192 points.

To use the link register exceeding the above points, change the link register points in the Device tab of the PLC parameter
dialog box in GX Developer or use a file register.

**(4)** **Using the link register in a network system**

Network parameters must be set.

The area range that is not set by network parameters can be used as a data register.

For the network parameters, refer to the following.

Manual for each network module

#### 9 - 42

<!-- page: 420 -->
##### 9.2.14Link special register (SW)

**(1)** **Definition**

The link special register (SW) is used to store communication status data and error data of intelligent function

modules, such as CC-Link IE Controller Network modules and MELSECNET/H network modules.

Because the data link information is stored as numeric data, error locations and causes can be checked by

monitoring the link special register.

**(2)** **Number of link special register points**

The points for the link special register depends on the CPU module.

**Table9.6 Link special register points for each CPU module**

|CPU module|Link special register points|
|---|---|
|Basic model QCPU|The points for the link special register in the CPU module is 1024 (SW0 to SW3FF).<br>To an intelligent function module that has a link special register, such as a CC-Link<br>IE Controller Network module or MELSECNET/H network module, 512 points are<br>assigned.|
|High Performance model QCPU,<br>Process CPU, and Redundant CPU|The points for the link special register in the CPU module is 2048 (SW0 to SW7FF).<br>To an intelligent function module that has a link special register, such as a CC-Link<br>IE Controller Network module or MELSECNET/H network module, 512 points are<br>assigned.<br>The link special register can be allocated as shown below.<br>SW200<br>SW3FF<br>SW400<br>SW5FF<br>SW600<br>SW7FF<br>SW0<br>SW1FF<br>Link special register<br>For 1st network module<br>For 2nd network module<br>For 3rd network module<br>For 4th network module<br>2048<br>points<br>512<br>points<br>512<br>points<br>512<br>points<br>512<br>points|

For details of the link special register, refer to the manual for each intelligent function module that has the link special
register.

#### 9 - 43

<!-- page: 421 -->
CHAPTER9 DEVICES

#### 9.3 Internal System Devices

Internal system devices are provided for system operations.

The allocations and sizes of internal system devices are fixed, and cannot be changed by the user.

##### 9.3.1 Function devices (FX, FY, FD)

**(1)** **Definition**

Function devices are used in subroutine programs with argument passing.

Data are read or written between such subroutine programs and calling programs, using function devices.

#### **9**

Example

When FX0, FY1, and FD2 are used in a subroutine program, and if X0, M0, and D0 are specified

with a subroutine program call instruction, on/off data of X0 and FY1 are passed to FX0 and M0

respectively, and D0 data are passed to FD2.

[Calling program] [Subroutine program]

|X0||FX0||
|---|---|---|---|
|X0<br><br><br>|P0|||
|~~X0~~<br>~~CALLP0~~<br>~~M0 D0~~|||~~MOV FD2~~<br><br>~~R0~~<br>|
|~~X0~~<br>~~CALLP0~~<br>~~M0 D0~~||||
|~~X0~~<br>~~CALLP0~~<br>~~M0 D0~~||||
|~~X0~~<br>~~CALLP0~~<br>~~M0 D0~~||~~RET~~||

**Figure 9.46 Application example of function devices**

**(2)** **Applications of function devices**

Because a device in each calling program can be determined by using a function device for subroutine programs,

the same subroutine program can be used without considering other calling programs.

**(3)** **Types of function devices**

The following three types of function devices are available.

     - Function input (FX)

     - Function output (FY)

     - Function register (FD)

**(a)** **Function input (FX)**

       - The function input is used to pass on/off data to a subroutine program.

       - Bit data specified by a subroutine call instruction with argument passing are fetched into a subroutine

program and they are used for operations.

       - All bit devices for the CPU module can be used.

#### 9 - 44

<!-- page: 422 -->
**(b)** **Function output (FY)**

     - The function output is used for passing an operation result (on/off data) in a subroutine program to a

calling program.

     - An operation result is stored in the device specified in the subroutine program with argument passing.

     - All bit devices except for input devices of the CPU module (X and DX) can be used.

**(c)** **Function register (FD)**

     - The function register is used for data writing or reading between a subroutine program and a calling

program.

     - The CPU module auto-detects the input or output conditions of the function register.

Source data are input data of the subroutine program.

Destination data are output data from the subroutine program.

     - The function register of one point can occupy up to four words.

Note that, however, the number of words used differs depending on the instruction in the subroutine

program.

1) A one-word instruction uses one word only.

||P0||
|---|---|---|
|~~CALLP P0 D0~~||~~MOV R0 FD0~~|

Data is stored in D0 (1 point).

**Figure 9.47 When the function register of one point occupies one word**

2) A two-word instruction uses two words.

||P0||
|---|---|---|
|~~CALLP P0 D0~~||~~DMOV R0 FD0~~|

Data are stored in D0 and D1 (2 points).

**Figure 9.48 When the function register of one point occupies two words**

3) At a destination using 32-bit multiplication or division, four words are used.

||P0||
|---|---|---|
|~~CALLP P0 D0~~||~~D* R0 R10 FD0~~|

Data are stored in D0 to D3 (4 points).

**Figure 9.49 When the function register of one point occupies four words**

     - Word devices of the CPU module can be used.

#### 9 - 45

<!-- page: 423 -->
CHAPTER9 DEVICES

In subroutine programs with argument passing, do not use any devices that are used by the function register.
If this occurs, function register values will not be normally passed to the calling program.

Since D0 to D3 are used for FD0,
D3 cannot be used in the
subroutine program.

**Figure 9.50 Ladder example in which use of devices is not allowed in a subroutine program with argument passing**

#### **9**

For use of function devices, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 9 - 46

<!-- page: 424 -->
##### 9.3.2 Special relay (SM)

**(1)** **Definition**

The special relay (SM) is an internal relay of which details are specified inside the programmable controller, and

the CPU module status data are stored in this special relay.

**(2)** **Special relay classifications**

Table9.7 shows special relay classifications.

**Table9.7 Special relay classification list**

|Classification|Special relay|CPU module||||
|---|---|---|---|---|---|
|**Classification**|**Special relay**|**Basic model**<br>**QCPU**|**High Performance**<br>**model QCPU**|**Process CPU**|**Redundant**<br>**CPU**|
|Diagnostics information|SM0 to SM99|||||
|Diagnostics information|SM100 to SM199|||||
|Serial communication function|SM100 to SM129|||||
|System information|SM200 to SM399|||||
|System clocks and counters|SM400 to SM499|||||
|Scan information, I/O refresh|SM500 to SM599|||||
|Drive information|SM600 to SM699|||||
|Instruction related|SM700 to SM799|||||
|Debugging|SM800 to SM899|||||
|Latch area|SM900 to SM999|||||
|A <br> QnA conversion compatibility|SM1000 to SM1255*1|||||
|Process control instruction|SM1500 to SM1509|||||
|Redundant system (host system<br>CPU information)|SM1510 to SM1599|||||
|Redundant system (other system<br>CPU information)|SM1600 to SM1699|||||
|Redundant system (tracking<br>information)|SM1700 to SM1779|||||
|Redundant power supply module<br>information|SM1780 to SM1799|||||

:Usable special relay exists, :Usable special relay does not exist

*1: Valid only when "Use special relay/special register from SM/SD1000" is selected in the PLC system tab of the PLC parameter dialog box.

For details of the special relay, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

#### 9 - 47

<!-- page: 425 -->
CHAPTER9 DEVICES

##### 9.3.3 Special register (SD)

**(1)** **Definition**

The special register (SD) is an internal relay of which details are specified inside the programmable controller,

and the CPU module status data (such as error diagnostics or system information) are stored in this special

register.

**(2)** **Special register classifications**

Table9.8 shows special register classifications.

**Table9.8 Special register classification list**

#### **9**

|Classification|Special register|CPU module||||
|---|---|---|---|---|---|
|**Classification**|**Special register**|**Basic model**<br>**QCPU**|**High Performance**<br>**model QCPU**|**Process CPU**|**Redundant**<br>**CPU**|
|Diagnostics information|SD0 to SD99|||||
|Diagnostics information|SD100 to SD199|||||
|Serial communication function|SD100 to SD129|||||
|Fuse blown module|SD130 to SD149|||||
|Fuse blown module|SD1300 to SD1399|||||
|Check of I/O modules|SD150 to SD199|||||
|Check of I/O modules|SD1400 to SD1499|||||
|System information|SD200 to SD399|||||
|System clocks and counters|SD400 to SD499|||||
|Scan information|SD500 to SD599|||||
|Drive information|SD600 to SD699|||||
|Instruction related|SD700 to SD799|||||
|Debugging|SD800 to SD899|||||
|Latch area|SD900 to SD929|||||
|Redundant CPU information<br>(power backup information)|SD952|||||
|A <br> QnA conversion compatibility|SD1000 to SD1255*1|||||
|Process control instruction|SD1500 to SD1509|||||
|Redundant system (host system<br>CPU information)|SD1510 to SD1599|||||
|Redundant system (other system<br>CPU information)|SD1600 to SD1699|||||
|Redundant system (tracking<br>information)|SD1700 to SD1779|||||
|Redundant power supply module<br>information|SD1780 to SD1799|||||

:Usable special register exists, :Usable special register does not exist

*1: Valid only when "Use special relay/special register from SM/SD1000" is selected in the PLC system tab of the PLC parameter dialog box.

For details of the special register, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

#### 9 - 48

<!-- page: 426 -->
#### 9.4 Link Direct Device

**(1)** **Definition**

The link direct device is a device for direct access to the link device in a CC-Link IE Controller Network module or

MELSECNET/H network module.

The CPU module can directly write data to or read data from the link device in a CC-Link IE Controller Network

module or MELSECNET/H network module using sequence programs regardless of link refresh.

**(2)** **Specification method and application example**

**(a)** **Specification method**

Specify a network number and a device number.

Device No.

Input

Output

Link relay

Link register

Link special relay

Link special register
Network number [*1]

**Figure 9.51 Specification method**

X0 to

Y0 to

B0 to

W0 to

SB0 to

SW0 to

*1: Basic model QCPU ••• No.1 to No.239
High Performance model QCPU, Process CPU, Redundant CPU ••• No.1 to No.255

**(b)** **Application example**

For link register 10 (W10) of network number 2, "J2\W10" must be used.

**Figure 9.52 Application example**

For a bit device (X, Y, B, or SB), the digit must be specified.

Example

J1\K1X0,J10\K4B0

#### 9 - 49

<!-- page: 427 -->
CHAPTER9 DEVICES

**(3)** **Specification range**

A link device that is not set in the Network parameter dialog box can be specified.

**(a)** **Writing**

       - The write range must be within the link device send range that is set by common parameters on Network

parameter setting dialog box, and it must be outside the refresh range set by network refresh parameters.

CPU module Network module

#### **9**

|LB 0<br>Refresh range|Link r<br>Send range||||
|---|---|---|---|---|
|LB 0<br>Refresh range|Send range<br>Link r||Link r|ange|
|LB 0<br>Refresh range|Send r||||
|LB 0<br>Refresh range|Send r|end r|ange||
|LB 0<br>Refresh range|||||
|LB 0<br>Refresh range|||||

Write range

**Figure 9.53 Write range of a link direct device**

 - Although writing can be done to a refresh range portion (specified by refresh parameters) within the link

device range, the link module's link device data will be overwritten when a refresh occurs.

When writing data by using a link direct device, write the same data to the relevant devices on the CPU

module side, which are set by refresh parameters.

[Refresh parameter settings]

1) Network number: 1

2) CPU module (W0 to W3F) Network module (LW0 to LW3F)

"100" is written to network module
LW1 when a refresh occurs.

"100" is written to network module
LW1 when the MOV instruction is
executed.

[Writing timing]

CPU module Network module

Writing by a refresh

**Figure 9.54 Writing to the link device set within the refresh range**

 - If data are written to another station's write range using a link direct device, the data will be overwritten

with other data that are received from the corresponding station.

#### 9 - 50

<!-- page: 428 -->
**(b)** **Reading**

The link device ranges of network modules can be read.

Writing or reading data by using a link direct device is allowed for only one network module that is on the same network.
If two or more network modules are mounted on the same network, a network module with the lowest slot number is the

target of writing or reading by the link direct device. Note9.4Note4
For example, if network modules set as station numbers 1 and 2 are mounted on network number 1 as shown in Figure 9.55,
station number 2 is the target of the link direct device.

Network No.1

Writing/reading using link direct devices not allowed

Writing/reading using link direct devices allowed

**Figure 9.55 When two or more network module are mounted on the same network**

Note4

Note9.4

#### 9 - 51

**Basic**

A Basic model QCPU and more than one network module cannot be mounted with the same network number.

<!-- page: 429 -->
CHAPTER9 DEVICES

**(4)** **Differences between link direct devices and link refresh**

**Table9.9 Differences between link direct devices and link refresh**

#### **9**

Description on

programs

||Link direct device|
|---|---|
|Link relay|J<br>\K4B0 or higher|
|Link register|J<br>\W0 or higher|
|Link special relay|J<br>\K4SB0 or higher|
|Link special register|J<br>\SW0 or higher|
|Link special register|2 steps|
|Link special register|J<br>\<br>0 to J<br>\<br>3FFF|

Guaranteed access data integrity Word (16-bit) units

For network parameters, common parameters, and network refresh parameters, refer to the following.

      - Details:

Network manual for each network module
      - Setting method:

GX Developer Version 8 Operating Manual

#### 9 - 52

<!-- page: 430 -->
#### 9.5 Module Access Devices

##### 9.5.1 Intelligent function module device

**(1)** **Definition**

The intelligent function module device allows direct access from the CPU module to the buffer memories of the

intelligent function modules which are mounted on the main and extension base units.

**(2)** **Specification method and application example**

**(a)** **Specification method**

Specify the I/O number and buffer memory address of the intelligent function module.

Specification method:

Buffer memory address (setting range: 0 to 65535 in decimal)

Starting I/O number of intelligent function module

Setting : First 2 digits of starting I/O number expressed in 3 digits

Specification: 1F

                      - Setting range: 00H to FFH

**Figure 9.56 Specification method**

**(b)** **Application example**

When the Q64AD analog-digital converter module is mounted in the position of I/O number 020 (X/Y020 to X/

Y02F), to store digital output values of CH.1 to CH.4 into D0 to D3 accordingly, specify the device as shown in

Figure 9.57.

**Figure 9.57 Application example**

If the intelligent function module device is used, device comments can be attached to the buffer memory.

GX Developer Version 8 Operating Manual

#### 9 - 53

<!-- page: 431 -->
CHAPTER9 DEVICES

**(3)** **Processing speed**

The processing speed of the intelligent function module device is as follows:

      - The processing speed of writing or reading using the intelligent function module device is slightly higher

compared with the case of using the FROM or TO instruction.

#### **9**

Example

"MOV U2/G11 D0"

- When reading from the buffer memory of an intelligent function module and another processing with one

instruction, totalize the processing speed of the FROM or TO instruction and the other instruction.

Note9.5

Note5

Example

"+ U2/G11 D0 D10"

Note5

Note9.5

**Basic** **Process** **Redundant**

For the Basic model QCPU, Process CPU, and Redundant CPU, AnS and A series special function modules cannot be

used.

#### 9 - 54

<!-- page: 432 -->
Instead of using the intelligent function module device in the sequence program twice or more to write or read buffer memory
data, using the FROM or TO instruction once in one place can increase the processing speed.

**Figure 9.58 Writing data using the intelligent function module device multiple times**

Writes data to a device
such as data register (D)

Writes data once in the program

**Figure 9.59 Writing data using the TO instruction once in the program**

1) For buffer memory addresses and applications, refer to the manual for each intelligent function module/special
function module.

2) For the FROM and TO instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 9 - 55

<!-- page: 433 -->
CHAPTER9 DEVICES

#### 9.5.2 Cyclic transmission area device

**(1)** **Definition**

Note9.6

#### **9**

The cyclic transmission area device is used to access the CPU shared memory of each CPU module in a multiple

CPU system.Note6

**(2)** **Features**

      - The transfer speed is higher than the case of using the write (S.TO or TO) or read (FROM) instruction to the

CPU shared memory, resulting in reduced programing steps. [*1]

      - Using the cyclic transmission area device allows bit manipulation.

      - By setting device comments for the cyclic transmission area device, program readability is increased.

      - Because information on the CPU shared memory can be directly specified as an argument of the instruction,

no interlock device is required.

*1:In the High Performance model QCPU and Process CPU, buffer memory data cannot be written to the CPU shared memory

in host CPU using the cyclic transmission area device (U3En\G ).

**(3)** **Specification method**

Specify the I/O number of the CPU module and the CPU shared memory address.

CPU shared memory (setting range: 0 to 4096, 10000 to 24335 in decimal)

Setting: First 3 digits of starting I/O number

CPU module mounting location:

                      - Slot 2 (CPU No.4): 3E30H 3E3

**Figure 9.60 Specification method**

Note6

Note9.6

For details of the cyclic transmission area device, refer to the following.

QCPU User's Manual (Multiple CPU System)

**Redundant**

For Redundant CPUs, the cyclic transmission area device cannot be used.

#### 9 - 56

<!-- page: 434 -->
#### 9.6 Index Register (Z)

##### 9.6.1 Index register (Z)

**(1)** **Definition**

The index register is used for indirect specification (index modification) in sequence programs.

Index modification uses one point of the index register.

by one point (16 bits).

**Figure 9.61 Index register**

The points available for the index register are as follows:

           - Basic model QCPU: Z0 to Z9 (10 points)

           - High Performance model QCPU, Process CPU, Redundant CPU: Z0 to Z15 (16 points)

**(2)** **Bit structure of the index register**

**(a)** **Bit structure and read/write unit**

One point of the index register consists of 16 bits, and data can be read or written in units of 16 bits.

b15 to b0

Zn

**Figure 9.62 Bit structure of the index register**

Index register data are handled as signed data.
In the case of the hexadecimal notation, 0000H to FFFFH can be stored. However, because the most significant bit
represents a sign bit, decimal values that can be specified are -32768 to 32767.

#### 9 - 57

<!-- page: 435 -->
CHAPTER9 DEVICES

**(b)** **When using the index register for a 32-bit instruction**

The processing target is Zn and Zn+1.

The lower 16 bits correspond to the specified index register number (Zn), and the higher 16 bits correspond to

the specified index register number + 1.

#### **9**

Example

When Z2 is specified in the DMOV instruction, Z2 represents the lower 16 bits and Z3

represents the higher 16 bits. (The most significant bit in a 32-bit structure is a sign bit.)

Processing target:

**Figure 9.63 Data transfer with a 32-bit instruction and storage location**

For details and precautions of index modification using the index register, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 9 - 58

<!-- page: 436 -->
##### 9.6.2 Switching between the scan execution type and low-speed execution type programs Note9.7

The CPU module saves and restores the index register data when switching between the scan execution type program

and the low-speed execution type program.Note7

**(1)** **When switching from the scan execution type program to the low-speed**

**execution type program**

The CPU module saves index register values in the scan execution type program, and restores index register

values in the low-speed execution type program.

**(2)** **When switching from the low-speed execution type program to the scan**

**execution type program**

The CPU module saves index register values in the low-speed execution type program, and restores index

register values in the scan execution type program.

|Execution program||Scan execution<br>type program|Switching|Low-speed<br>execution type<br>program|Switching|Scan execution<br>type program|Switching|Low-speed<br>execution typ<br>program|
|---|---|---|---|---|---|---|---|---|
|Index register value||Saved<br>Z0=1|Restored|Saved<br>Z0=0<br>Z0=3*1|Restored|Saved<br>Z0=1<br>Z0=6*2|Restored|Z0=3|
|Save area of<br>ndex register|For scan execution<br>type program|Z0=0|Z0=1||||Z0=6||
|Save area of<br>ndex register|For low-speed<br>execution type<br>program|Z0=0|||Z0=3||||

**Figure 9.64 Saving and restoring index register data when switching the scan/low-speed execution type program**

*1: The Z0 value is changed to 3 in the low-speed execution type program.
*2: The Z0 value is changed to 6 in the scan execution type program.

**(3)** **Passing of index register data**

To pass index register data between the scan execution type program and the low-speed execution type program,

use word devices.

Note7

Note9.7

#### 9 - 59

**Basic** **Redundant**

Since the Basic model QCPU and Redundant CPU cannot use the low-speed execution type program, switching to the

low-speed execution type program is impossible.

<!-- page: 437 -->
CHAPTER9 DEVICES

##### 9.6.3 Switching from the scan execution type/low-speed execution type program to the interrupt/fixed scan execution type program Note9.8

The CPU module performs the following when switching from the scan execution type program or low-speed

execution type program to the interrupt or fixed scan execution type program.Note8

          - Saving and restoring the index register data

          - Saving and restoring block numbers of the file register

**(1)** **Setting for saving and restoration**

Saving and restoration setting can be enabled in the PLC system tab of the PLC parameter dialog box.

To disable writing to the index register in the interrupt/fixed scan execution type program, select "High speed

execution" in the Interrupt program/Fixed scan program setting area.

If this setting is enabled, the program will switch faster than before.

**Figure 9.65 Interrupt/fixed scan program setting**

Note8

#### **9**

Note9.8

**Basic** **Redundant**

For the Basic model QCPU, the low-speed execution type and fixed scan execution type programs cannot be used.

Therefore, interpret "scan execution type/low-speed execution type program" as "main/subroutine program", and

"interrupt/fixed scan execution type program" as "interrupt program".

For the Redundant CPU, the low-speed execution type program cannot be used.

Interpret "scan execution type/low-speed execution type program" as "scan execution type program".

#### 9 - 60

<!-- page: 438 -->
**(2)** **Processing of the index register**

**(a)** **When "High-speed execution" is not selected**

**1)** **When switching from the scan execution type program to the interrupt/fixed scan**

**execution type program**

The CPU module saves index register values in the scan execution type program, and passes them to the

interrupt/fixed scan execution type program.

**2)** **When switching from the interrupt/fixed scan execution type program to the scan**

**execution type program**

The CPU module restores the saved index register values.

|Execution program|Scan/low-speed<br>execution type<br>program|Switching|Interrupt/fixed scan<br>execution type<br>program|Restored|Scan/low-speed<br>execution type<br>program|
|---|---|---|---|---|---|
|Index register value|Saved<br>Z0=1|Passed|Z0=3*<br>Z0=1||Restored<br>Z0=1|
|Index register value|Saved<br>Z0=1|||||
|Save area of index<br>register<br>for scan/low-speed<br>execution type program|Z0=0|Z0=1||||

**Figure 9.66 Saving and restoring index register data (when "High speed execution" is not selected)**

*1: The Z0 value is changed to 3 in the interrupt program.

To pass index register values from the interrupt/fixed scan execution type program to the scan execution type program, use
word devices.

#### 9 - 61

<!-- page: 439 -->
CHAPTER9 DEVICES

**(b)** **When "High-speed execution" is selected**

**1)** **When switching from the scan execution type/low-speed execution type program**

**to the interrupt/fixed scan execution type program**

The CPU module does not save/restore any index register values.

**2)** **When switching from the interrupt/fixed scan execution type program to the scan**

**execution type/low-speed execution type program**

If data are written to the index register by the interrupt/fixed scan execution type program, the values of the

index register used in the scan execution type/low-speed execution type program will be corrupted.

#### **9**

|Execution program|Scan/low-speed<br>execution type<br>program|Switching|Interrupt/fixed scan<br>execution type<br>program|Restored|Scan/low-speed<br>execution type<br>program|
|---|---|---|---|---|---|
|Index register value|Z0=1|Passed|Z0=1<br>Z0=3*|Passed|Z0=3|
|Index register value|Z0=1|||||
|Save area of index<br>register<br>for scan/low-speed<br>execution type program|Z0=0|||||

**Figure 9.67 Saving and restoring index register data (when "High speed execution" is selected)**

*1: The Z0 value is changed to 3 in the interrupt program.

When writing data to the index register by the interrupt/fixed scan execution type program, use the ZPUSH or

ZPOP instruction to save and restore the data.

Data in Z0 to Z15 are
stored in the area
addressed from D0.

Data in the area
addressed from D0 are
stored in Z0 to Z15.

**Figure 9.68 Writing data to the index register in the interrupt/fixed scan execution type program**

#### 9 - 62

<!-- page: 440 -->
**(3)** **Processing of file register's block numbers**

**(a)** **When switching from the scan execution type/low-speed execution type program to**

**the interrupt/fixed scan execution type program**

The CPU module saves the file register block numbers in the scan execution type/low-speed execution type

program, and passes them to the interrupt/fixed scan execution type program.

**(b)** **When switching from the interrupt/fixed scan execution type program to the scan**

**execution type/low-speed execution type program**

The CPU module restores the saved block numbers of the file register.

**Figure 9.69 Saving and restoring file register's block numbers**

#### 9 - 63

<!-- page: 441 -->
CHAPTER9 DEVICES

#### 9.7 File Register (R)

**(1)** **Definition**

Note9.9

#### **9**

The file register (R) is a device provided for extending the data register.

The file register can be used at the same processing speed as the data register.Note9

**Figure 9.70 Writing to the file register**

**(2)** **Bit structure od the file register**

**(a)** **Bit structure and read/write unit**

One point of the file register consists of 16 bits, and data can be read or written in units of 16 bits.

b15 to b0

Rn

**Figure 9.71 Bit structure of the file register**

**(b)** **When using a 32-bit instruction for the file register**

The processing target is Rn and Rn+1.

The lower 16 bits correspond to the file register number (Rn) specified in the sequence program, and the

higher 16 bits correspond to the specified file register number + 1.

For example, when R2 is specified in the DMOV instruction, R2 represents the lower 16 bits and R3 represents

the higher 16 bits.

Processing target: R2, R3

**Figure 9.72 Data transfer with a 32-bit instruction and storage location**

Data of -2147483648 to 2147483647 or 0H to FFFFFFFFH can be stored in a two-point area of the file register.

(The most significant bit in a 32-bit structure is a sign bit.)

Note9

Note9.9

**Basic**

The Q00JCPU does not have the file register.

#### 9 - 64

<!-- page: 442 -->
**(3)** **Clearing the file register**

The data in the file register is held even if the CPU module is powered off or is reset.

(File register data cannot be cleared by latch clear.)

To clear file register data, perform data clear by sequence program or GX Developer.

**(a)** **When clearing by the sequence program**

**Figure 9.73 Example of clearing the file register R0 to R999**

**(b)** **When clearing by GX Developer**

Select [Online] [Clear PLC memory] in GX Developer and clear the data by selecting "Clear all file registers".

##### 9.7.1 File register data storage location

The file register data are stored in the following memories.

           - Basic model QCPU:

Standard RAM

           - High Performance model QCPU, Process CPU, and Redundant CPU:

Standard RAM, SRAM card, or Flash card

##### 9.7.2 File register size

**(1)** **When using the standard RAM**

The table below shows the maximum points of file register data that can be stored in the standard RAM.

Note that, however, if the standard RAM is used for an application other than file registers, available points are

**Table9.10 File register size**

|CPU module||Points|
|---|---|---|
|Basic model QCPU|Q00CPU, Q01CPU|64K|
|High Performance model QCPU***1**|Q02CPU|32K|
|High Performance model QCPU***1**|Q02HCPU, Q06HCPU|64K|
|High Performance model QCPU***1**|Q12HCPU, Q25HCPU|128K|
|Process CPU|Q02PHCPU, Q06PHCPU|64K|
|Process CPU|Q12PHCPU, Q25PHCPU|128K|
|Redundant CPU|Q12PRHCPU, Q25PRHCPU|128K|

2.2)

#### 9 - 65

<!-- page: 443 -->
CHAPTER9 DEVICES

**(2)** **When using an SRAM card**

Up to 1018K points can be stored in one file.

Since one block consists of 32K words, up to 32 blocks can be stored.

Note that the number of points or blocks that can be added depends on the size of the programs and device

comments stored in the memory card.

**(3)** **When using a Flash card**

Up to 1018K points can be stored in one file.

Since one block consists of 32K words, up to 32 blocks can be stored.

Note that the number of points or blocks that can be added depends on the memory card capacity and the size of

the programs and device comments stored in the memory card.

#### **9**

For the memory cards available for the CPU module, refer to Section 5.2.1

##### 9.7.3 Differences in available accesses by storage memory

Accesses available for the file register vary for each memory.

**Table9.11 Differences in accesses available for the file register**

|Access||Standard<br>RAM|SRAM card|Flash card|
|---|---|---|---|---|
|Program writing|||||
|Program reading|||||
|Writing device memory to programmable controller|||||
|Reading device memory from programmable controller|||||
|Data mod-<br>ification|Online test operation from GX Developer||||
|Data mod-<br>ification|Writing to programmable controller by GX Developer||||
|Data mod-<br>ification|Writing to programmable controller by GX Developer (flash ROM)||||
|Data mod-<br>ification|Batch write by a serial communication module||||
|Data mod-<br>ification|Device data writing from GOT1000 series||||
|Data mod-<br>ification|Random write command from GOT1000 series||||

#### 9 - 66

<!-- page: 444 -->
##### 9.7.4 Registration procedure for the file register

Note9.10

To use a file register, register the file of the file register to the CPU module in the following steps.Note10

PLC file tab of the
PLC parameter dialog box

Note10

Note9.10

#### 9 - 67

**Figure 9.74 Registration procedure for the file register**

**Basic**

For the Basic model QCPU, this procedure is not required because the file register is automatically registered to the

standard RAM.

<!-- page: 445 -->
CHAPTER9 DEVICES

**(1)** **Setting the file register**

In the PLC file tab of the PLC parameter dialog box, specify the standard RAM or a memory card to use the file

register in the sequence program.

(a)

(b)

(c)

**Figure 9.75 File register setting**

**(a)** **Not used**

Select this in the following cases.

       - When not using any file register

       - When specifying a file register used in the sequence program (the QDRSET instruction is used for

specification.)

#### 9 - 68

#### **9**

<!-- page: 446 -->
**(b)** **Use the same file name as the program.**

Select this when executing the file register with the same file name as the sequence program.

**1)** **When the program is changed**

The file name of the file register is automatically changed to the same name as the program.

This feature is useful if the file register is exclusively used for one program as a local device.

Example

When each of file registers A to C has the same name with the corresponding one of the

program A to C, the operation is as described below.

- During execution of program A: Accessing file register A

- During execution of program B: Accessing file register B

- During execution of program C: Accessing file register C

|Program A<br>Program B<br>Program C|||
|---|---|---|
|Program A<br>Program B<br>Program C|Program A|execution|
|Program A<br>Program B<br>Program C|Program A||
|Program A<br>Program B<br>Program C|Program B|execution|
|Program A<br>Program B<br>Program C|Program B||
|Program A<br>Program B<br>Program C|Program C|execution|
|Program A<br>Program B<br>Program C|Program C||

|Synchronized|RO File re<br>RO File re<br>RO File re|||
|---|---|---|---|
|Synchronized|RO<br>RO<br>RO<br>File re<br>File re<br>File re|File re|gister A|
|Synchronized||||
|Synchronized||||
|Synchronized||File re|gister B|
|Synchronized||||
|Synchronized||||
|Synchronized||File re|gister C|

**Figure 9.76 When the program is changed**

**2)** **Point setting for file registers**

Select [Online] [Write to PLC] in GX Developer and set the number of file register points.

  - Only one file register can be created in the standard RAM.
To create more than one, use a SRAM or Flash card.

  - With some instructions, file registers set for respective programs cannot be specified.
For details, refer to the pages describing devices available for each instruction in the following manual.

MELSEC-Q/L Programming Manual (Common Instruction)

**(c)** **Use the following file.**

Select this when one file register is to be shared by all execution programs.

Specify "Corresponding memory", "File name", and "Capacity" and write these parameters to the CPU module

to create a file for the file register.

If the capacity is not specified, note the following.

     - When the specified file register file is stored in the specified drive, the file is used. (The capacity is the

same as that of the stored file register file.)

     - If the file register file with the specified file name is not found on the specified drive, "PARAMETER

ERROR" (error code: 3002) will occur.

     - For use of an ATA card, "Memory card (ROM) cannot be selected for "Corresponding memory".

(File register data cannot be stored in ATA cards.)

Selecting "Memory card (ROM)" for "Corresponding memory" and writing the settings to the CPU module

will result in "PARAMETER ERROR" (error code: 3002).

#### 9 - 69

<!-- page: 447 -->
CHAPTER9 DEVICES

**(2)** **File register setting**

In a new device memory screen, set data for the specified file register.

**Figure 9.77 Device memory screen**

**(a)** **Devices**

Setting Rn (R0 in the case shown above) and clicking the Display button will display the file register list.

**(b)** **Data setting**

Enter data that are set for the file register.

This step is not needed when you specify only the capacity of file register.

**(3)** **Registering the file register file to the CPU module**

When either of the following is selected in the PLC file tab of the PLC parameter dialog box, the file register must

be set (a device memory must be create) before the file register file is registered to the CPU module.

A file register file can be registered to the CPU module using GX Developer.

#### 9 - 70

#### **9**

<!-- page: 448 -->
**(a)** **When stored in the standard RAM or SRAM card**

Select [Online] [Write to PLC] from the menu of GX Developer and register a file register file on the Write to

PLC screen.

**Figure 9.78 Write to PLC screen**

     - Select "Standard RAM" or "Memory card (RAM)" in the "Target memory".

     - When the "Target memory" is selected, the name of a file register file is displayed.

     - Select the file register file.

     - When the Execute button is clicked, the file register file is registered to the specified memory in the

CPU module for the specified number of points.

The file register size can be set in increments of one point. Note that the file always uses 256 points. Even if the range is not
specified from ZR0, the created file will have an assignment from ZR0 to the last number.
For example, when the write range of a file register file is specified to be ZR1000 to ZR1791, the created file will have an
assignment from ZR0 to ZR1791. In this case, the data in ZR0 to ZR999 will be undefined. Specify the file register range
from ZR0. The file register size is checked in increments of 1K points. Specify the file register size in increments of 1K points
starting from R0.

#### 9 - 71

<!-- page: 449 -->
CHAPTER9 DEVICES

**(b)** **When stored in the Flash card**

Select [Online] [Write to PLC (Flash ROM)] [Write to PLC (Flash ROM)] from the menu of GX Developer

and register a file register file on the Write to PLC (Flash ROM) screen.

**Figure 9.79 Write to PLC (Flash ROM) screen**

     - Select "IC card (ROM)" in the "Target memory".

     - When the "Target memory" is selected, the name of a file register file is displayed.

     - Select a memory card in the "IC card type".

     - Select the file register file.

     - When the Execute button is clicked, the file register file is registered to the specified memory in the

CPU module for the specified number of points.

#### 9 - 72

#### **9**

<!-- page: 450 -->
##### 9.7.5 Specification methods of the file register

**(1)** **Block switching method**

The file register points used are divided and specified in units of 32K points (R0 to R32767).

If multiple blocks are used, the desired block is specified with the block number in the RSET instruction.

Each block has a specification range of R0 to R32767.

R0

R0

|||R0 specification<br>for block 1<br>R32<br>R0 specification<br>for block 2<br>R32|
|---|---|---|
|~~D0~~<br>~~R0~~<br>~~MOV~~<br>~~RSET K1~~<br>|~~RSET K1~~||
|~~D0~~<br>~~R0~~<br>~~MOV~~<br>~~RSET K2~~|~~RSET K2~~||

**Figure 9.80 Block switching method**

**(2)** **Serial number access method**

A file register whose size is exceeding 32K points can be specified using consecutive device numbers.

Multiple blocks of a file register can be used as a continuous file register.

This kind of device is expressed as "ZR".

ZRO

(Block 0)

(Block 1)

(Block 2)

ZR32767
ZR32768

ZR65535
ZR65536

**Figure 9.81 Serial number access method**

The block numbers and ZR device points that can be specified vary depending on the following.

#### 9 - 73

<!-- page: 451 -->
CHAPTER9 DEVICES

##### 9.7.6 Precautions for using the file register

**(1)** **When using the Basic model QCPU**

Even if data are written to or read from the file register area whose number is equal to 64K points or more, no

error will occur.

Note that, however, unreliable data may be stored in this kind of reading from the file register.

File register files (MAIN and QDR) cannot be deleted.

**(2)** **When using the High Performance model QCPU, Process CPU, or Redundant**

**CPU**

**(a)** **No registration or use of an invalid file register number**

**1)** **When the file of the file register has not been registered**

No error will occur even if data are written to or read from the file register.

However, reading data from the file register will result in the following:

             - For the standard RAM, unreliable data are stored.

             - For a memory card, "0H" is stored.

**2)** **When writing to or reading from the file register exceeding the registered size**

**(points)**

No error will occur even if data are written to or read from the file register.

However, reading data from the file register will result in the following:

             - For the standard RAM, unreliable data are stored.

             - For a memory card, "0H" is stored.

**(b) File register size check**

When writing to or reading from the file register, check the file register size so that data can be written or read

within the size (points) set for the CPU module.

**1)** **Checking the file register size**

The file register size can be checked in the File register capacity area (SD647). [ *1]

The file register size data in units of 1K points is stored in this SD647.

*1: If a file register file is switched to another, the size of the currently selected file register file is stored in SD647.

The remainder after dividing the file register size by 1K points is discarded.
To ensure an accurate "range of use" check, specify the file register setting in units of 1K points (1024 points).

#### 9 - 74

#### **9**

<!-- page: 452 -->
**2)** **Checking timing**

     - In a program using any file register, check the file register size at step 0.

     - After execution of the file register file switching instruction (QDRSET), check the file register size.

     - Before executing the file register block switching instruction (RSET), confirm that space of 1K points or

more can be ensured after the switching.

**3)** **File register size checking procedure**

     - Check the file register size used for each sequence program.

     - Check the total file register size set in SD647 on the sequence program to see if there are sufficient

number of points to be used or not.

**[Program example 1]**

The file register range of use is checked at the beginning of each program.

Final file register
range check

Alarm processing

Writing to file
register

**[Program example 2]**

The file register range of use is checked after execution of the QDRSET instruction.

Changing file register to
ABCD of Drive 1

Final file register
range check

Alarm processing

Writing to file
register

#### 9 - 75

<!-- page: 453 -->
CHAPTER9 DEVICES

**[Program example 3]**

When a block is switched to another:

range check

#### **9**

Alarm processing

Switching to block 1

**Figure 9.82 Program examples of file register checking**

**(c)** **When using the SRAM card which stores file register for 1018K points or more**

For the High Performance model QCPU whose serial number (first five digits) is "16021" or later, Process CPU,

and Redundant CPU, the file register up to the area of 2M bytes can be used. Even if the file register for 1018K

points or more is specified using parameter or instruction, a stop error will not occur.

**(3)** **Deleting a file register file**

To delete an unnecessary file register file, select [Online] [Delete PLC data] in GX Developer.

**(4)** **Differences in the file register processing time among CPU module versions** Note9.11 **Note11**

When the serial number (first five digits) of the High Performance model QCPU is "02092" or later, if the file

register is specified by the serial number access method (ZR ) using an access instruction to the standard

RAM, more processing time will be required per instruction than that of the High Performance model QCPU

whose serial number (first five digits) is "02091" or earlier.

       - Q02CPU: 1.1 s (average)

       - QnHCPU: 0.65 s (average)

Table9.12 below shows processing times when the MOV instruction is used.

**Table9.12 Differences in processing time between file register specification methods**

|Instruction|Q12HCPU||Q02CPU||
|---|---|---|---|---|
|**Instruction**|**"02092" or later**|**"02091" or earlier**|**"02092" or later**|**"02091" or earlier**|
|MOV K0 R0|0.11||0.26||
|MOV K0 ZR0|3.55|2.88|7.71|6.64|

Note11

Note9.11

(Unit: s)

**Basic** **Process** **Redundant**

For the Basic model QCPU, Process CPU, and Redundant CPU, there are no differences in the file register processing

time among CPU module versions.

#### 9 - 76

<!-- page: 454 -->
#### 9.8 Nesting (N)

**(1)** **Definition**

Nesting (N) is a device used in the master control instructions (MC and MCR instructions) to program operation

conditions in a nesting structure.

**(2)** **Specification method using master control instructions**

The master control instruction opens or closes a common ladder gate to switch the ladder of a sequence program

efficiently.

Specify the nesting (N) in ascending order (in order of N0 to N14), starting from the outside of the nesting

structure.

Designated in
ascending No. order

Executed when condition
A is met.

Executed when conditions
A and B are met.

Designated in

Executed when conditions

Executed when conditions
A, B, and C are met.

||A||
|---|---|---|
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|A<br><br><br>||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|M15<br>~~M15~~<br>~~N0~~<br>~~MC~~||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|B||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|~~M16~~<br>~~N1~~<br>~~MC~~<br>M16||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|C||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|~~M17~~<br>~~N2~~<br>~~MC~~<br>M17||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|~~M17~~<br>~~N2~~<br>~~MC~~<br>M17|<br>|
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|~~N2~~<br>~~MCR~~||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|~~N1~~<br>~~MCR~~||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|~~N0~~<br>~~MCR~~||
|N0<br>N1<br>N2<br>ntrol<br>ge of<br>sting N0<br>Control<br>range of<br>nesting N1<br>Control<br>range of<br>nesting N2|||

**Figure 9.83 Programming example using the nesting**

Executed when conditions
A and B are met.

Executed when condition
A is met.

For use of the nesting, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 9 - 77

<!-- page: 455 -->
CHAPTER9 DEVICES

#### 9.9 Pointer (P)

**(1)** **Definition**

The pointer (P) is a device used in jump instructions (CJ, SCJ, or JMP) or subroutine call instructions (such as

CALL).

**(2)** **Applications**

Pointers can be used in the following applications.

          - Specification of the jump destination in a jump instruction (CJ, SCJ, or JMP) and a label (start address of the

jump destination)

          - Specification of the call destination of a subroutine call instruction (CALL or CALLP) and a label (start

address of the subroutine program)

#### **9**

**Figure 9.84 Program using a pointer**

**(3)** **Pointer types**

**(a)** **Basic model QCPU**

Since the Basic model QCPU cannot execute multiple programs, it has no distinction between the local and

common pointers.

**(b)** **High Performance model QCPU, Process CPU, and Redundant CPU**

There are the following two different pointer types.

The pointer used independently in each program

The pointer that can be called in all running programs by the subroutine call instruction.

**(4)** **Number of available pointer points**

     - Basic model QCPU: 300 points

     - High Performance model QCPU, Process CPU, and Redundant CPU: 4096 points

For the jump instructions and subroutine call instructions, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

#### 9 - 78

<!-- page: 456 -->
##### 9.9.1 Local pointer Note9.12 Note12

**(1)** **Definition**

The local pointer is a pointer that can be used independently in jump instructions and subroutine call instructions

in each program.

The same pointer number can be used in respective programs.

Program A Program B

The same pointer
No. can be used.

**Figure 9.85 Using the same pointer in respective programs (local pointer)**

**(2)** **Number of local pointer points**

The local pointer can be divided for use of all the programs stored in the program memory.

The local pointer number ranges from P0 to the highest number of the local pointer in use. (The CPU module's

system computes the number of points used.)

Even if only P99 is used in a program, for example, the number of points used will be 100, which is from P0 to

P99.

For using the local pointer for several programs, use the pointers in ascending order starting from P0 in each

program.

Example

The total is 600 points when the pointer is used as shown below.

Program A

Program B

Program C

100 points of
P0 to P99 occupied

P0 to P199 occupied P0 to P299 occupied

Total of 600 points are used.

Note12

Note9.12

#### 9 - 79

**Figure 9.86 Concept of the local pointer points**

**Basic**

The Basic model QCPU is irrelevant to the difference between local pointers and common pointers.

<!-- page: 457 -->
CHAPTER9 DEVICES

**(3)** **Precautions for using the local pointer**

**(a)** **Program where the local pointer is described**

A jump from another program is not allowed.

jump instructions and sub-routine CALL instructions.

Use the ECALL instruction from another program when calling a subroutine program in a program file that

contains any local pointer.

**(b)** **Total number of local pointer points**

If the total number of pointers (in all programs) exceeds 4096 points, a "Pointer configuration error" (error code:

4020) occurs.

#### 9 - 80

#### **9**

<!-- page: 458 -->
##### 9.9.2 Common pointer

**(1)** **Definition**

Note9.13

The common pointer is used to call subroutine programs from all programs that are being

executed.Note13

Program A

Program C

Note13

Note9.13

#### 9 - 81

**Figure 9.87 Calling pointers in another program (common pointer)**

**Basic**

The Basic model QCPU has no distinction between the local and common pointers.

<!-- page: 459 -->
CHAPTER9 DEVICES

**(2)** **Common pointer range**

In the PLC system tab of the PLC parameter dialog box, set the start number for the common pointer.

The common pointer range is from the specified pointer number to P4095.

However, the pointer number that can be entered here is a number higher than the total points used for the local

pointer.

Set the start
number of the
common
pointer.

**Figure 9.88 Dialog box for setting the common pointer**

If a total of 400 points are used in three programs (100 points in each of Program A and Program B, and 200

points in Program C), for example, P400 and higher numbers can be set for the common pointer.

#### 9 - 82

#### **9**

<!-- page: 460 -->
**(3)** **Precautions**

1) The same pointer number cannot be used as a label.

Doing so will result in a "Pointer configuration error" (error code: 4021).

2) If the total number of the local pointer points used in several programs exceeds the start number of the

common pointer, a "Pointer configuration error (error code: 4020) will occur.

Program A Program B Program C

100 points of
P0 to P99 occupied

100 points of
P0 to P99 occupied

Total of 400 points
are used.

200 points of
P0 to P199 occupied

P400 and higher numbers
can be used for the common pointer.

**Figure 9.89 Concept of the common pointer range**

The jump instructions are not capable of executing a jump to the common pointer in other programs.
Use the common pointer with subroutine call instructions only.

#### 9 - 83

<!-- page: 461 -->
CHAPTER9 DEVICES

#### 9.10 Interrupt Pointer (I)

**(1)** **Definition**

The interrupt pointer (I) is used as a label at the start of an interrupt program, and can be used in any programs.

Interrupt pointer (interrupt program label)

I

Interrupt program

**Figure 9.90 Interrupt pointer**

**(2)** **Number of available points**

          - Basic model QCPU: 128 points (I0 to I127)

          - High Performance model QCPU, Process CPU, and Redundant CPU: 256 points (I0 to I255)

#### 9 - 84

#### **9**

<!-- page: 462 -->
**(3)** **Interrupt factors**

Interrupt factors are listed in Table9.13.

**Table9.13 Classification of interrupt factors**

|Interrupt factor|Interrupt<br>pointer No.|Description|CPU module type||||
|---|---|---|---|---|---|---|
|**Interrupt factor**|**Interrupt**<br>**pointer No.**|**Description**|**Basic**<br>**model**<br>**QCPU**|**High**<br>** Performance**<br>**model QCPU**|**Process**<br>**CPU**|**Redun-**<br>**dant CPU**|
|Interrupt by an interrupt module *1|I0 to 15|Interrupt input from an interrupt module|||||
|Interrupt by a sequence-started<br>module|I16 to I27|Interrupt from an AnS/A series special<br>function module*6 that is capable of starting an<br>interrupt in the CPU module.|||||
|Interrupt by the internal timer|I28 to 31|Fixed scan interrupt to execute synchronized<br>control with the operation cycle of a motion<br>controller|||||
|Interrupt by the internal timer|I49|||*2|||
|Interrupt by an error *3|I32 to I39|Interrupt caused by an error which enables<br>continuation of sequence program operation.|||||
|Interrupt by an error *3|I40, I41||||||
|Intelligent function module<br>interrupt|I50 to 255*4|Interrupt from an intelligent function module*5|||||

*1: For available interrupt modules, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)
*2: For the Q02CPU, interrupt pointer I49 (the pointer dedicated to the high speed interrupt function) cannot be used.
*3: An interrupt is executed only when the operation mode after the error can be set to "Continue" in the PLC RAS tab of the PLC parameter
dialog box.
*4: For the Basic model QCPU, the interrupt pointer numbers are I50 to I127.
*5: This module can be a serial communication module, MELSECNET/H module, Ethernet module, or high-speed counter module.
For details, refer to the manual for each module.
*6: This module can be an intelligent communication module.
For details, refer to the manual for each module.
*7: When using an interrupt module together with the High Performance model QCPU, check the versions of the CPU module and GX

#### 9 - 85

<!-- page: 463 -->
CHAPTER9 DEVICES

##### 9.10.1List of interrupt pointer numbers and interrupt factors

The list of interrupt pointer numbers and interrupt factors are shown below.

**(1)** **Basic model QCPU**

**Table9.14 List of interrupt pointer numbers and interrupt factors (Basic model QCPU)**

#### **9**

|I No.|Interrupt factor||Priority|
|---|---|---|---|
|I0|Interrupt by interrupt module (QI60)|1st point|5|
|I1||2nd point|6|
|I2||3rd point|7|
|I3||4th point|8|
|I4||5th point|9|
|I5||6th point|10|
|I6||7th point|11|
|I7||8th point|12|
|I8||9th point|13|
|I9||10th point|14|
|I10||11th point|15|
|I11||12th point|16|
|I12||13th point|17|
|I13||14th point|18|
|I14||15th point|19|
|I15||16th point|20|
|I16 to I27|N/A|||
|I28|Interrupt by internal timer *1|100ms|4|
|I29||40ms|3|
|I30||20ms|2|
|I31||10ms|1|
|I32 to I49|N/A|||
|I50 to I127*2 *3|Intelligent function module interrupt/Interrupt<br>by interrupt module (QI60)|Specify the intelligent function module<br>or interrupt module (QI60) with a<br>parameter.|21 to 98|

*1: The time-limit value of the internal timer is set by default.
In the PLC system tab of the PLC parameter dialog box, the value can be changed within the range of 2ms to 1000ms in increments of
1ms.
*2: To use the intelligent function module interrupt, the intelligent function module setting (interrupt pointer setting) is required in the PLC
system tab of the PLC parameter dialog box. (For interrupt from an intelligent function module, refer to Section 6.23.)
*3: I50 has the highest priority (priority 21), and I127 has the lowest priority (priority 98).

#### 9 - 86

<!-- page: 464 -->
**(2)** **High Performance model QCPU**

**(a)** **When a Q series interrupt module is mounted**

**Table9.15 List of interrupt pointer numbers and interrupt factors (High Performance model QCPU)**

|I No.|Interrupt factor||Priority|I No.|Interrupt factor||Priority|
|---|---|---|---|---|---|---|---|
|I0|Interrupt by interrupt<br>module (QI60)|1st point|2 to 223|I32*5|Interrupt by an<br>error *5 *6|All of stop errors|1|
|I1||2nd point||I33||SINGLE PS. DOWN<br>*3 *4||
|I2||3rd point||I34||UNIT VERIFY ERR.,<br>FUSE BREAK OFF,<br>SP. UNIT ERROR,<br>MULTI CPU ERROR||
|I3||4th point||||||
|I4||5th point||||||
|I5||6th point||I35||OPERATION ERROR,<br>SFCP OPE. ERROR,<br>SFCP EXE. ERROR,<br>EX.POWER OFF||
|I6||7th point||||||
|I7||8th point||||||
|I8||9th point||||||
|I9||10th point||I36||ICM. OPE ERROR,<br>FILE OPE. ERROR||
|I10||11th point||||||
|I11||12th point||I37||Empty||
|I12||13th point||I38||PRG. TIME OVER||
|I13||14th point||I39||CHK instruction<br>execution,<br>annunciator detection||
|I14||15th point||||||
|I15||16th point||I40 to<br>48||Empty||
|I16|Interrupt by a<br>sequence-started<br>module *1|1st module|224|||||
|I17||2nd module|225|I49|Interrupt by<br>internal timer|0.2ms to 1ms *7|*10|
|I18||3rd module|226|||||
|I19||4th module|227|I50 to<br>255|Intelligent<br>function module<br>interrupt<br>*8 *9|Specify the intelligent<br>function module or<br>interrupt module (QI60)<br>with a parameter.|2 to 223|
|I20||5th module|228|||||
|I21||6th module|229|||||
|I22||7th module|230|||||
|I23||8th module|231|||||
|I24||9th module|232|||||
|I25||10th module|233|||||
|I26||11th module|234|||||
|I27||12th module|235|||||
|I28|Interrupt by<br>internal timer *2|100ms|239|||||
|I29||40ms|238|||||
|I30||20ms|237|||||
|I31||10ms|236|||||

#### 9 - 87

<!-- page: 465 -->
CHAPTER9 DEVICES

*1: Among the sequence-started modules on the base unit(s), the module closest to the High Performance model QCPU is assigned to the
1st module and the others are assigned in ascending order.
*2: The time-limit value of the internal timer is set by default.
In the PLC system tab of the PLC parameter dialog box, the value can be changed within the range of 0.5ms to 1000ms in increments of
0.5ms.
*3: This is applicable to the module whose serial number (first five digits) is "07032" or later.
*4: In the case of a multiple CPU system, this is applicable only to CPU No.1 when serial numbers (first five digits) of all CPU modules are
"07032" or later.
*5: After processing for "I32 (all of stop errors)" is completed, the High Performance model QCPU stops.
*6: Execution of I32 to I48 will be disabled (DI) if the system is powered on or when the High Performance model QCPU is reset.
To use any of I32 to I48, enable the interrupt with the IMASK instruction.
For the IMASK instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)
*7: Set an interval value of the internal timer in the High speed interrupt setting dialog box, which can be opened from the System interrupt
settings area in the PLC system tab of the PLC parameter dialog box.
Set a value within the range of 0.2ms to 1.0ms in increments of 0.1ms.
*8: To use the intelligent function module interrupt, the intelligent function module setting (interrupt pointer setting) is required in the PLC
system tab of the PLC parameter dialog box. (For interrupt from an intelligent function module, refer to Section 6.23.)
*9: I50 has the highest priority (priority 2), and I255 has the lowest priority (priority 223).
*10: When I49 is set in the PLC parameter dialog box, do not execute other interrupt programs (I0 to I48 and I50 to I255) and fixed scan
execution type program.
Once a program such as the fixed scan execution type program is executed, the interrupt program of I49 cannot be executed at the
specified interrupt intervals.

#### 9 - 88

#### **9**

<!-- page: 466 -->
**(b)** **When a A series interrupt module is mounted**

**Table9.16 List of interrupt pointer numbers and interrupt factors (High Performance model QCPU)**

|I No.|Interrupt factor||Priority|I No.|Interrupt factor||Priority|
|---|---|---|---|---|---|---|---|
|I0|Interrupt by interrupt<br>module (A1SI61)|1st point|220|I32 *5|Interrupt by an<br>error *5 *6|All of stop errors|1|
|I1||2nd point|221|I33||SINGLE PS. DOWN<br>*3 *4||
|I2||3rd point|222|I34||UNIT VERIFY ERR.,<br>FUSE BREAK OFF,<br>SP. UNIT ERROR,<br>MULTI CPU ERROR||
|I3||4th point|223|||||
|I4||5th point|224|||||
|I5||6th point|225|I35||OPERATION ERROR,<br>SFCP OPE. ERROR,<br>SFCP EXE. ERROR,<br>EX.POWER OFF||
|I6||7th point|226|||||
|I7||8th point|227|||||
|I8||9th point|228|||||
|I9||10th point|229|I36||ICM. OPE ERROR,<br>FILE OPE. ERROR||
|I10||11th point|230|||||
|I11||12th point|231|I37||Empty||
|I12||13th point|232|I38||PRG. TIME OVER||
|I13||14th point|233|I39||CHK instruction<br>execution,<br>annunciator detection||
|I14||15th point|234|||||
|I15||16th point|235|I40 to<br>48||Empty||
|I16|Interrupt by a<br>sequence-started<br>module *1|1st module|208|||||
|I17||2nd module|209|I49|Interrupt by<br>internal timer|0.2ms to 1ms *7|*10|
|I18||3rd module|210|||||
|I19||4th module|211|I50 to<br>255|Intelligent<br>function module<br>interrupt<br>*8 *9|Specify the intelligent<br>function module or<br>interrupt module (QI60)<br>with a parameter.|2 to 207|
|I20||5th module|212|||||
|I21||6th module|213|||||
|I22||7th module|214|||||
|I23||8th module|215|||||
|I24||9th module|216|||||
|I25||10th module|217|||||
|I26||11th module|218|||||
|I27||12th module|219|||||
|I28|Interrupt by<br>internal timer *2|100ms|239|||||
|I29||40ms|238|||||
|I30||20ms|237|||||
|I31||10ms|236|||||

#### 9 - 89

<!-- page: 467 -->
CHAPTER9 DEVICES

*1: Among the sequence-started modules on the base unit(s), the module closest to the High Performance model QCPU is assigned to the
1st module and the others are assigned in ascending order.
*2: The time-limit value of the internal timer is set by default.
In the PLC system tab of the PLC parameter dialog box, the value can be changed within the range of 0.5ms to 1000ms in increments of
0.5ms.
*3: This is applicable to the module whose serial number (first five digits) is "07032" or later.
*4: In the case of a multiple CPU system, this is applicable only to CPU No.1 when serial numbers (first five digits) of all CPU modules are
"07032" or later.
*5: After processing for "I32 (all of stop errors)" is completed, the High Performance model QCPU stops.
*6: Execution of I32 to I48 will be disabled (DI) if the system is powered on or when the High Performance model QCPU is reset.
To use any of I32 to I48, enable the interrupt with the IMASK instruction.
For the IMASK instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)
*7: Set an interval value of the internal timer in the High speed interrupt setting dialog box, which can be opened from the System interrupt
settings area in the PLC system tab of the PLC parameter dialog box.
Set a value within the range of 0.2ms to 1.0ms in increments of 0.1ms.
*8: To use the intelligent function module interrupt, the intelligent function module setting (interrupt pointer setting) is required in the PLC
system tab of the PLC parameter dialog box. (For interrupt from an intelligent function module, refer to Section 6.23.)
*9: I50 has the highest priority (priority 2), and I255 has the lowest priority (priority 207).
*10: When I49 is set in the PLC parameter dialog box, do not execute other interrupt programs (I0 to I48 and I50 to I255) and fixed scan
execution type program.
Once a program such as the fixed scan execution type program is executed, the interrupt program of I49 cannot be executed at the
specified interrupt intervals.

#### 9 - 90

#### **9**

<!-- page: 468 -->
**(3)** **Process CPU**

**Table9.17 List of interrupt pointer numbers and interrupt factors (Process CPU)**

|I No.|Interrupt factor||Priority|I No.|Interrupt factor||Priority|
|---|---|---|---|---|---|---|---|
|I0|Interrupt by interrupt<br>module (QI60)|1st point|208|I32 *4|Interrupt by an<br>error *4 *5|All of stop errors|1|
|I1||2nd point|209|I33||SINGLE PS. DOWN<br>*2 *3||
|I2||3rd point|210|I34||UNIT VERIFY ERR.,<br>FUSE BREAK OFF,<br>SP. UNIT ERROR,<br>MULTI CPU ERROR||
|I3||4th point|211|||||
|I4||5th point|212|||||
|I5||6th point|213|I35||OPERATION ERROR,<br>SFCP OPE. ERROR,<br>SFCP EXE. ERROR,<br>EX.POWER OFF||
|I6||7th point|214|||||
|I7||8th point|215|||||
|I8||9th point|216|||||
|I9||10th point|217|I36||ICM. OPE ERROR,<br>FILE OPE. ERROR||
|I10||11th point|218|||||
|I11||12th point|219|I37||Empty||
|I12||13th point|220|I38||PRG. TIME OVER||
|I13||14th point|221|I39||CHK instruction<br>execution, annunciator<br>detection||
|I14||15th point|222|||||
|I15||16th point|223|I40 to<br>49||Empty||
|I16 to<br>I27||Empty||||||
|I16 to<br>I27||Empty||I50 to<br>255|Intelligent<br>function module<br>interrupt<br>*6 *7|Specify the intelligent<br>function module or<br>interrupt module (QI60)<br>with a parameter.|2 to 207|
|I28|Interrupt by<br>internal timer *1|100ms|227|||||
|I29||40ms|226|||||
|I30||20ms|225|||||
|I31||10ms|224|||||

*1: The time-limit value of the internal timer is set by default.
In the PLC system tab of the PLC parameter dialog box, the value can be changed within the range of 0.5ms to 1000ms in increments of
0.5ms.
*2: This is applicable to the module whose serial number (first five digits) is "07032" or later.
*3: In the case of a multiple CPU system, this is applicable only to CPU No.1 when serial numbers (first five digits) of all CPU modules are
"07032" or later.
*4: After processing for "I32 (all of stop errors)" is completed, the Process CPU stops.
*5: Execution of I32 to I48 will be disabled (DI) if the system is powered on or when the Process CPU is reset.
To use any of I32 to I48, enable the interrupt with the IMASK instruction.
For the IMASK instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)
*6: To use the intelligent function module interrupt, the intelligent function module setting (interrupt pointer setting) is required in the PLC
system tab of the PLC parameter dialog box. (For interrupt from an intelligent function module, refer to Section 6.23.)
*7: I50 has the highest priority (priority 2), and I255 has the lowest priority (priority 207).

#### 9 - 91

<!-- page: 469 -->
CHAPTER9 DEVICES

**(4)** **Redundant CPU**

**Table9.18 List of interrupt pointer numbers and interrupt factors (Redundant CPU)**

#### **9**

|I No.|Interrupt factor||Priority|I No.|Interrupt factor||Priority|
|---|---|---|---|---|---|---|---|
|I0|Interrupt by<br>interrupt module<br>(QI60)|1st point|208|I32 *2|Interrupt by an<br>error*2 *3|All of stop errors|1|
|I1||2nd point|209|I33||SINGLE PS. DOWN||
|I2||3rd point|210|I34||UNIT VERIFY ERR.,<br>FUSE BREAK OFF,<br>SP. UNIT ERROR||
|I3||4th point|211|||||
|I4||5th point|212|||||
|I5||6th point|213|I35||OPERATION ERROR,<br>SFCP OPE. ERROR,<br>SFCP EXE. ERROR,<br>EX.POWER OFF||
|I6||7th point|214|||||
|I7||8th point|215|||||
|I8||9th point|216|||||
|I9||10th point|217|I36||ICM. OPE ERROR,<br>FILE OPE. ERROR||
|I10||11th point|218|||||
|I11||12th point|219|I37||Empty||
|I12||13th point|220|I38||PRG. TIME OVER||
|I13||14th point|221|I39||CHK instruction<br>execution, annunciator detection||
|I14||15th point|222|||||
|I15||16th point|223|I40||CAN'T SWITCH||
|I16 to<br>I27||Empty||I41||STANDBY||
|I16 to<br>I27||Empty||I42 to<br>49||Empty||
|I28|Interrupt by<br>internal timer *1|100ms|227|I50 to<br>255|Intelligent<br>function module<br>interrupt<br>*4 *5|Specify the intelligent function<br>module or interrupt module (QI60)<br>with a parameter.|2 to 207|
|I29||40ms|226|||||
|I30||20ms|225|||||
|I31||10ms|224|||||

*1: The time-limit value of the internal timer is set by default.
In the PLC system tab of the PLC parameter dialog box, the value can be changed within the range of 0.5ms to 1000ms in increments of
0.5ms.
*2: After processing for "I32 (all of stop errors)" is completed, the Redundant CPU stops.
*3: Execution of I32 to I48 will be disabled (DI) if the system is powered on or when the Redundant CPU is reset.
To use any of I32 to I48, enable the interrupt with the IMASK instruction.
For the IMASK instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)
*4: To use the intelligent function module interrupt, the intelligent function module setting (interrupt pointer setting) is required in the PLC
system tab of the PLC parameter dialog box. (For interrupt from an intelligent function module, refer to Section 6.23.)
*5: I50 has the highest priority (priority 2), and I255 has the lowest priority (priority 207).

#### 9 - 92

<!-- page: 470 -->
#### 9.11 Other Devices

##### 9.11.1SFC block device (BL)

The SFC block is used to check that the specified block in the SFC program is activated.Note14

MELSEC-Q/L/QnA Programming Manual (SFC)

##### 9.11.2SFC transition device (TR)

Note9.14

This device is used for checking whether or not the transition condition for the specified SFC program block is set to

forced transition.

MELSEC-Q/L/QnA Programming Manual (SFC)

##### 9.11.3Network No. specification device (J)

**(1)** **Definition**

The network No. specification device is used to specify the network number in the link dedicated instructions.

**(2)** **Specification method**

In the link dedicated instruction, this device is specified as shown in Figure 9.91.

Network No. specification device

(n: network No.)

Instruction name
Network No. specification instruction

**Figure 9.91 How to use the network No. specification device**

Note14

Note9.14

#### 9 - 93

For details of the link dedicated instructions, refer to the following.

Manual for each network module

**Basic**

For the Basic model QCPU, the SFC transition device (TR) cannot be used.

<!-- page: 471 -->
CHAPTER9 DEVICES

##### 9.11.4I/O No. specification device (U)

**(1)** **Definition**

The I/O No. specification device is used to specify I/O numbers in the intelligent function module dedicated

instructions.

**(2)** **Specification method**

In the intelligent function module dedicated instruction, this device is specified as shown in Figure 9.92.

I/O No. specification device

(n: I/O No.)

Instruction name
I/O No. specification instruction

**Figure 9.92 How to use the I/O No. specification device**

#### **9**

For details of the intelligent function module dedicated instructions, refer to the following.

Manual for the intelligent function module used

#### 9 - 94

<!-- page: 472 -->
##### 9.11.5Macro instruction argument device (VD)

**(1)** **Definition**

The macro instruction argument device (VD) is used with ladders registered as macros.

When a VD setting is specified, the value is converted to the specified device when the macro instruction is

executed.

**(2)** **Specification method**

Among the devices used in the ladders registered as macros in GX Developer, specify a device used for VD.

When using macro instructions in the sequence program, specify devices that correspond to the macro instruction

argument devices used in the macro registration ladders in ascending order.

Sequence program Ladder registered as a macro (registration name: MAX)

|Passing to VD2||
|---|---|
|Passing to VD2|~~VD0~~<br>~~MOV~~<br>~~VD2~~<br>~~VD0~~<br>~~>~~<br>~~VD1~~<br><br><br><br><br><br>|
|Passing to VD1||
|Passing to VD0||
|Passing to VD0|~~VD1~~<br>~~MOV~~<br>~~VD2~~<br>~~VD0~~<br>~~<=~~<br>~~VD1~~|

Sequence program that actually runs in the CPU module

**Figure 9.93 Macro instruction argument device specification**

    - With the macro instruction argument device, VD0 to VD9 can be used in one macro registration ladder.

    - The GX Developer read mode provides an option to view a program in macro instruction format.
To change the display, select [View] [Display macro instruction format].

Macro instruction display switching

**Figure 9.94 Setting for macro instruction display**

#### 9 - 95

<!-- page: 473 -->
CHAPTER9 DEVICES

#### 9.12 Constants

##### 9.12.1Decimal constant (K)

**(1)** **Definition**

The decimal constant (K) is used to specify decimal data in sequence programs.

Specify it as K (example: K1234) in sequence programs.

**(2)** **Specification range**

The specification ranges for decimal constants are as follows:

          - When using word data (16-bit data) ••••••••••••••••••••••••••••••••K-32768 to K32767
          - When using 2-word data (32-bit data) •••••••••••••••••••••••••••••K-2147483648 to K2147483647

The most significant bit represents a sign bit.

##### 9.12.2Hexadecimal constant (H)

**(1)** **Definition**

The hexadecimal constant (H) is a device for specifying hexadecimal or BCD data in sequence programs.

(For BCD data, each digit of a hexadecimal number is specified with 0 to 9.)

**(2)** **Specification range**

The specification ranges for hexadecimal constants are as follows:

          - When using word data (16-bit data) ••• H0 to HFFFF (For BCD data, H0 to H9999)

          - When using 2-word data (32-bit data) ••• H0 to HFFFFFFFF (For BCD data, H0 to H99999999)

#### 9 - 96

#### **9**

<!-- page: 474 -->
##### 9.12.3Real number (E)

**(1)** **Definition**

Note9.15

The real number (E) is a device used to specify real numbers in sequence programs.Note15

**Figure 9.95 Real number specification**

**(2)** **Specification range**

**(a)** **Real number setting range**

-2 [128] < Device -2 [-126],0,2 [-126] Device < 2 [128]

**(b)** **When an overflow or underflow has occurred**

Table9.19 shows the operation of the CPU module when an overflow or underflow has occurred during

arithmetic operation.

**Table9.19 When an overflow or underflow has occurred**

|CPU module|Overflow|Underflow|
|---|---|---|
|Basic model QCPU|"OPERATION ERROR"<br>(error code: 4100)||
|High Performance model QCPU|||
|Process CPU||Turned to 0 without any error*1|
|Redundant CPU|||

*1: For the Process CPU, if the serial number (first five digits) is "07031" or earlier, "OPERATION ERROR" (error code: 4140)
occurs.

**(c)** **When a special value** **[*1]** **is input**

If operation is performed with input data that contains a special value, "OPERATION ERROR" (error code:

4140) occurs. (For the High Performance model QCPU, an error occurs only when the internal operation is set

to single precision.)

*1: The special values are -0, normalized numbers, nonnumeric characters,, and .

**(3)** **Specification method**

Real numbers can be specified in sequence programs by the following expressions.

      - Normal expression ••• A numeric value can be specified as it is.

Example

10.2345 can be specified as E10.2345.

- Exponential expression ••• A numeric value is specified by (Value) 10 [n] .

Example

234 is specified as E1.234 + 3. [*1]

*1: + 3 represents 10 [3] in E1.234 + 3.

Note15

Note9.15

#### 9 - 97

**Basic**

When using the real number operation function for the Basic model QCPU, check the versions of the CPU module and

<!-- page: 475 -->
CHAPTER9 DEVICES

##### 9.12.4Character string (" ") Note9.16 Note16

**(1)** **Definition**

The character string is a device used to specify a character string in sequence program.

Characters enclosed in quotation marks (example: "ABCD1234") are specified.

**(2)** **Available characters**

The shift JIS code can be used for character strings.

The CPU module distinguishes between upper and lower case characters.

**(3)** **Number of specified characters**

A string from the specified character to the NUL code (00H) is one unit.

Note that, however, up to 32 characters can be specified for an instruction using a character string, such as

$MOV.

Note16

#### **9**

Note9.16

**Basic**

The Basic model QCPU can use character strings for only the $MOV, STR, DSTR, VAL, DVAL, ESTR and EVAL

instructions.

#### 9 - 98

<!-- page: 476 -->
Note9.17
#### 9.13 Convenient Usage of Devices Note17

When multiple programs are executed in the CPU module, each program can be executed independently by specifying

an internal user device as a local device.

Devices of the CPU module are classified into the following two types:

           - Global device that can be shared by multiple programs that are being executed.

           - Local device that is used independently for each program.

##### 9.13.1Global device

Programs being executed in the CPU module can share the global device.

Global device data are stored in the device memory of the CPU module, and can be shared by all programs.

CPU module

Note17

Note9.17

#### 9 - 99

**Figure 9.96 Using a global device**

**Basic**

The Basic model QCPU is not support the function that makes each program independent by local device designation.

<!-- page: 477 -->
CHAPTER9 DEVICES

- For execution of multiple programs, the range to be shared by all programs and the range to be used independently by

Example: Internal relay

#### **9**

The range must be specified
for each program.

**Figure 9.97 Range specification for a device**

##### 9.13.2Local device

The local device is a device that can be used independently for each program.

Using local devices allows programming of multiple independently-executed programs without considering other

programs.

Note that local device data can be stored in the standard RAM and a memory card (SRAM) only.

CPU module

If M7000 and higher portion is set as a local device, it can be separately used for each
program that is executing M7000 and higher portion.

Program A

Standard RAM/memory card

**Figure 9.98 Using local devices**

#### 9 - 100

<!-- page: 478 -->
**(1)** **Devices that can be used as local devices**

The following devices can be used as local devices.

      - Internal relay (M)

      - Edge relay (V)

      - Timer (T, ST)

      - Counter (C)

      - Data register (D)

**(2)** **Saving and restoring a local device file**

When some programs use a local device, respective local device file data in the standard RAM or a memory card

(SRAM) are exchanged with the device memory data of the CPU module after execution of each program.

For this reason, the scan time increases by the time spent for data exchange.

**Figure 9.99 Saving and restoring local device files**

1. There are some instructions for which a local device cannot be specified.
For details, refer to the pages describing devices available for each instruction in the following manual.

MELSEC-Q/L Programming Manual (Common Instruction)

2. For the concept of the number of words used for the local devices, refer to Section 9.2.

#### 9 - 101

<!-- page: 479 -->
CHAPTER9 DEVICES

**(3)** **Local device setting**

**(a)** **Setting the local device range**

In the Device tab of the PLC parameter dialog box, set the range that is used as a local device.

**Figure 9.100 Device**

Note that the local device range is common to all programs, and cannot be changed for each program.

For example, if a local device range is specified as M0 to M100, this range setting applies to all programs that

use the local device.

Program A Program B Program C
M0

#### **9**

Local device range is
common to all programs.

M100

**Figure 9.101 Local device range**

#### 9 - 102

<!-- page: 480 -->
**(b)** **Setting the drive and file name**

After setting the local device range, set a memory for storing the local device file and a file name in the PLC file

tab of the PLC parameter dialog box.

**Figure 9.102 PLC file**

**(c)** **Writing the setting data**

Write the data set in (a) and (b) to the CPU module.

Select [Online] [Write to PLC] in GX Developer.

**Figure 9.103 Device memory writing**

#### 9 - 103

<!-- page: 481 -->
CHAPTER9 DEVICES

  - If the size setting of the local device in the standard RAM is changed with a sampling trace file stored in the standard
RAM, the sampling trace file is cleared.
To save the trace results in your personal computer, perform the following operations.

1) Click the Trace result PLC read button on the Sampling trace dialog box to read the trace result into the

2) Click the Trace result button to display the trace result.

3) Click the Create CSV file button to store the trace results in CSV format.

  - All of the devices that have not been set as local devices are global devices.

**(4)** **Setting of whether to use a local device (for each program)**

Use of the local device can be set for each program, and this function can reduce the scan time.

Also, since the area for saving and restoring data is not required for the programs not using a local device, the

local device file size can be reduced.

Program execution Local device file (.QDL)

#### **9**

**Figure 9.104 Save area configuration of a local device file**

#### 9 - 104

<!-- page: 482 -->
**(a)** **Setting method**

In addition to the setting in (3) in this section, set the following.

Select the File usability setting button in the Program tab of the PLC parameter dialog box, and specify the

programs that use the local device.

Click the
File usability setting button.

**Figure 9.105 File usability setting dialog box**

**(b)** **Precautions**

**1)** **Change of the local device**

Do not change or refer to the local device in a program for which the local device is set to "Not used".

Even if the local device is changed in such a program, the changed data will not be held.

**2)** **Conditions for creating a local device file**

Creation of a local device file depends on the PLC parameter settings.

Table9.20 shows the conditions for creating a local device file.

**Table9.20 Conditions for creating a local device file**

|PLC parameter setting|||File creation|Error detection|
|---|---|---|---|---|
|**PLC file setting**|**Device setting *1**|**File usability setting**|||
|Set||Use PLC file setting||-|
|Set||Not used||-|
|Set|Not set|Use PLC file setting||-|
|Set|Not set|Not used||-|
|Not set|Set|Use PLC file setting||PARAMETER ERROR (error code: 3000)|
|Not set|Set|Not used||-|
|Not set||Use PLC file setting||-|
|Not set||Not used||-|

: Creates a file, : Not create a file

*1: Indicates the local device range setting in the Device tab.

#### 9 - 105

<!-- page: 483 -->
CHAPTER9 DEVICES

**(5)** **Using the local device corresponding to the file where a subroutine program is**

**stored**

When executing a subroutine program, you can utilize the local device corresponding to the file where the

subroutine program is stored.

Use of the relevant local device is set by ON/OFF of SM776.

**Table9.21 Local device switching by ON/OFF of the special relay (SM776)**

|SM776|Operation|
|---|---|
|OFF|Perform operations with the local device that corresponds to the source file of the subroutine program.|
|ON|Perform operations with the local device that corresponds to the file where the subroutine program is stored.|

**(a)** **When SM776 is off**

File name: DEF
File name: ABC
(Stand-by type program)

#### **9**

|Subroutine<br>program||
|---|---|
|Subroutine<br>program||
|Subroutine<br>program|RET|

Local device area for

file name, DEF

INCP D0

Local device
writing/reading

**Figure 9.106 When SM776 is off**

**(b)** **When SM776 is on**

File name: DEF
File name: ABC
(Stand-by type program)

INCP D0

|Subroutine<br>program||
|---|---|
|Subroutine<br>program||
|Subroutine<br>program|RET|

Local device area for

file name, ABC

**Figure 9.107 When SM776 is on**

#### 9 - 106

<!-- page: 484 -->
**(c)** **Precautions**

     - When SM776 is on, local device data are read out when a subroutine program is called, and the data are

saved after execution of the RET instruction.

Because of this, the scan time is increased if one subroutine program is executed with SM776 set to on.

     - The on/off status of SM776 is set for each CPU module.

It cannot be set for each file.

     - If the on/off status of SM776 is changed during sequence program execution, control is implemented

according to the information after the change.

For details of SM776, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

#### 9 - 107

<!-- page: 485 -->
CHAPTER9 DEVICES

**(6)** **When executing an interrupt/fixed scan execution type program**

Set SM777(Enable/disable local device in interrupt program) to ON when a local device is used on an interrupt/

fixed scan execution type program. If SM777 set to OFF, SM777 does not operate normally. [*1]

*1: For the index register that is set as the local device, the local device of the program executed before execution the
interrupt/fixed scan execution type program is used regardless of the SM777 setting

#### **9**

Example

Operation when SM777 is on with the following setting

**Table9.22 Execution type of each program and local device enabled/disabled**

|For C||For C|
|---|---|---|
|For C|For X||

|Execution program|A B C<br>X|END<br>X|A B C<br>X||END|
|---|---|---|---|---|---|
|Execution program|A<br>C<br>B<br>X|END<br>X|A<br>B<br>C<br>X|X||
|Execution program||||||
|Local device|For X<br>For B<br>For B<br>For C|For X|For B<br>For C<br>For X<br>For C|||

(1) (1)(2) (1)

(1) Use the local device of program X.

(2) When the interrupt/fixed scan execution type program is executed during the end processing, the end processing time is increased

because the local device data of program C are saved and read out before execution of the end processing.

**Figure 9.108 Operation when SM777 is on**

#### 9 - 108

<!-- page: 486 -->
**(a)** **Precautions**

     - When SM777 is on, local device data are read out before execution of an interrupt/fixed scan execution

type program, and the data are saved after execution of the IRET instruction.

Because of this, the scan time is increased if one interrupt/fixed scan execution type program is executed

with SM777 set to on.

     - The on/off status of SM777 is set for each CPU module.

It cannot be set for each file.

     - When the local device monitor is executed, the monitor switches to the applicable local device.

Consequently, if SM777 is off, when an interrupt occurs immediately after switching, and a local device is

accessed, the local device being monitored by the local device monitor is used. (The local device for the

program being run prior to the interrupt (program immediately before END) is not accessed.)

For details of SM777, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

**(7)** **Clearing local device data**

Local device data is cleared by either of the following:

           - When the CPU module is powered off and then on or is reset

           - When the CPU module status is changed from STOP to RUN

Local device data cannot be cleared from GX Developer.

#### 9 - 109

<!-- page: 487 -->
CHAPTER10 CPU MODULE PROCESSING TIME

### CHAPTER10 CPU MODULE PROCESSING TIME

This chapter describes the CPU module processing time.

#### 10.1 Scan Time

This section describes the scan time structures and CPU module processing time.

##### 10.1.1Scan time structure

A CPU module sequentially performs the following processing in the RUN status.

Scan time is the time required for all processing and executions to be performed.

#### 10 - 1

#### **1** **10** **3** **4** **5** **6** **7** **8**

<!-- page: 488 -->
10 - 2
(1) Scan time structure of the Basic model QCPU
*1:
End of a program indicates the timing when the END, GOEND, FEND, or STOP instruction is executed.
Figure 10.1 Scan time structure of the Basic model QCPU
STOP/PAUSE status
STOP/PAUSE processing
Calendar update, error clear
NO
YES
Operating status check
RUN status
Common processing time
Instruction execution time
(                                            )
(                                            )
(                                            )
(                                             )
(                                             )
(                                              )
(                                             )
End the program?*1
Refresh via MELSECNET/H
Processing in the
RUN status
Program check
I/O refresh
Execution of the DUTY instruction in END
processing (no execution when the DUTY
instruction is not used)
Program execution
Refresh via CC-Link IE
Controller Network
Refresh via CC-Link
Refresh by the intelligent function
module parameters set in GX Configurator
Service processing
Processing during the constant scan
waiting time (no processing when the
constant scan time is not set)
WDT reset, scan time calculation
Hardware and system
information check
I/O refresh time
Instruction execution time in END processing
Module refresh time
Function execution time in END processing
Service processing time
Scan
time
Section 10.1.2(1)
Section 10.1.2(3)
Section 10.1.2(4)
Section 10.1.2(5)
Section 10.1.2(7)
Section 10.1.2(6)
Section 10.1.2(9)

<!-- page: 489 -->
10 - 3
CHAPTER10 CPU MODULE PROCESSING TIME
1
10
3
4
5
6
7
8
10.1  Scan Time
10.1.1  Scan time structure
(2) Scan time structure of the High Performance model QCPU and Process CPU
*1:
End of a program indicates the timing when the END, GOEND, FEND, or STOP instruction is executed.
Figure 10.2 Scan time structure of the High Performance model QCPU and Process CPU
STOP/PAUSE status
STOP/PAUSE processing
Calendar update, error clear
NO
YES
Operating status check
RUN status
Common processing time
Common
END
processing
time
Scan
time
Instruction execution time
(                                           )
(                                           )
(                                           )
(                                           )
(                                           )
(                                           )
(                                           )
(                                           )
Processing in the
RUN status
Program check
I/O refresh
Execution of the DUTY instruction in END
processing (no execution when the DUTY
instruction is not used)
Program execution
End the program?*1
Refresh via MELSECNET/H
Refresh via CC-Link IE
Controller Network
Refresh via CC-Link
Refresh by the intelligent function module
parameters set in GX Configurator
Service processing
Low-speed execution type
program exaction
Processing during the constant scan
waiting time (no processing when the
constant scan time is not set)
WDT reset, scan time calculation
I/O refresh time
Instruction execution time in END processing
Module refresh time
Function execution time in END processing
Service processing time
Low-speed execution type program operating
time
Section 10.1.2(1)
Section 10.1.2(3)
Section 10.1.2(4)
Section 10.1.2(5)
Section 10.1.2(8)
Section 10.1.2(6)
Section 10.1.2(7)
Section 10.1.2(9)

<!-- page: 490 -->
10 - 4
(3) Scan time structure of the Redundant CPU
*1:
When the CPU modules are switched from backup mode to separate mode, the CPU module in the standby system (the
RUN LED turns on) cannot execute any program.
*2:
End of a program indicates the timing when the END, GOEND, FEND, or STOP instruction is executed.
Figure 10.3 Scan time structure of the Redundant CPU
STOP/PAUSE status
STOP/PAUSE processing
Calendar update, program memory
check processing, error clear
NO
YES
Operating status check
RUN status
Common processing time
Instruction execution time
(                                           )
(                                           )
(                                           )
(                                           )
(                                           )
(                                           )
(                                           )
(                                           )
Processing in the
RUN status
Program check
I/O refresh
Backup mode/
standby system
Operation mode and
system identification
Backup mode/controlsystem
Separate mode/controlsystem
Separate mode/standby system*1
Execution of the DUTY instruction in END
processing (no execution when the DUTY
instruction is not used)
Program execution
End the program? *2
Refresh via MELSECNET/H
Refresh via CC-Link IE Controller Network
Refresh via CC-Link
Refresh by the intelligent function module
parameters set in GX Configurator
Service processing
Processing during the constant scan
waiting time (no processing when the
constant scan time is not set)
WDT reset, scan time calculation
I/O refresh time
Tracking time
Instruction execution time in END processing
Module refresh time
Function execution time in END processing
Service processing time
Common
END
processing
time
Scan
time
Section 10.1.2(1)
Section 10.1.2(2)
Section 10.1.2(3)
Section 10.1.2(3)
Section 10.1.2(4)
Section 10.1.2(5)
Section 10.1.2(6)
Section 10.1.2(7)
Section 10.1.2(9)

<!-- page: 491 -->
CHAPTER10 CPU MODULE PROCESSING TIME

**(4)** **How to check scan time**

The CPU module measures current, minimum, and maximum values of the scan time.

The scan time can be checked by monitoring the special register (SD520, SD521, and SD524 to SD527).

Accuracy of each stored scan time is 0.1ms.

Current value

Minimum value

Maximum value

#### **1** **10** **3** **4** **5** **6** **7** **8**

|SD520|SD521|
|---|---|
|SD524|SD525|
|SD526|SD527|

Example

Stores the scan time of 1ms or less (unit:  s).

Stores the scan time. (unit: ms).

**Figure 10.4 Scan time storage location**

If the stored values in SD520 and SD521 are 3 and 400 respectively, the scan time is 3.4ms.

#### 10 - 5

<!-- page: 492 -->
##### 10.1.2Time required for each processing included in scan time

This section describes how to calculate the processing and execution time described in Section 10.1.1.

**(1)** **I/O refresh time**

The I/O refresh time is time required for refreshing I/O data to/from the following modules mounted on the main

base unit and extension base units.

           - Input module

           - Output module

           - Intelligent function module

Calculation method

Use the following expression to calculate the I/O refresh time.

(I/O refresh time) = (number of input points/16) N1 + (number of output points/16) N2

For N1 and N2, refer to Table10.1.

**Table10.1 I/O refresh time**

|CPU module|Q3 B, Q3 SB,<br>Q3 RB, Q3 DB||Q5 B, Q6 B, Q6<br>RB||Q6 WRB||QA1S5 B,<br>QA1S6 B||QA6 B,<br>QA6ADP + A5 B,<br>QA6ADP + A6 B||
|---|---|---|---|---|---|---|---|---|---|---|
|**CPU module**|**N1**|**N2**|**N1**|**N2**|**N1**|**N2**|**N1**|**N2**|**N1**|**N2**|
|Q00JCPU|2.05<br>s|1.25<br>s|2.95<br>s|2.20<br>s|-||||||
|Q00CPU|2.00<br>s|1.20<br>s|2.75<br>s|2.05<br>s|||||||
|Q01CPU|1.95<br>s|1.15<br>s|2.70<br>s|2.00<br>s|||||||
|Q02CPU|2.2<br>s|1.3<br>s|2.9<br>s|2.1<br>s|-||4.9<br>s|3.9<br>s|5.6<br>s|4.8<br>s|
|Q02HCPU, Q06HCPU,<br>Q12HCPU, Q25HCPU|1.7<br>s|1.3<br>s|2.4<br>s|2.1<br>s|-||4.3<br>s|3.9<br>s|5.0<br>s|4.8<br>s|
|Q02PHCPU, Q06PHCPU,<br>Q12PHCPU, Q25PHCPU|||||||-||||
|Q12PRHCPU, Q25PRHCPU|||||2.4<br>s|2.1<br>s|||||

The number of available base units differs depending on the CPU module.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

#### 10 - 6

<!-- page: 493 -->
CHAPTER10 CPU MODULE PROCESSING TIME

**(2)** **Tracking time**

This is the processing time required when the tracking function is used in a redundant system.

For tracking time, refer to the following.

QnPRHCPU User's Manual (Redundant System)

**(3)** **Instruction execution time in END processing**

This is the processing time of the DUTY instruction in END processing.

The user timing clock (SM420 to 424 and SM430 to SM434) specified with the DUTY instruction is turned on/off

during the END processing. Note10.1Note1

**Table10.2 Instruction execution time in END processing**

#### **1** **10** **3** **4** **5** **6** **7** **8**

|CPU module|Processing time in END processing||
|---|---|---|
|**CPU module**|**When set to 1**|**When set to 5**|
|Q00JCPU|0.15ms|0.21ms|
|Q00CPU|0.14ms|0.19ms|
|Q01CPU|0.12ms|0.16ms|
|Q02CPU|0.02ms||
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|0.01ms||
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

**(4)** **Instruction execution time**

The instruction execution time is the time required for all instructions used in the program to be executed.

Note1

Note10.1

For the processing time required for each instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

**Basic**

The Basic model QCPU does not support the use of SM430 to SM434.

#### 10 - 7

<!-- page: 494 -->
**(a)** **Overhead time at execution of interrupt and fixed scan execution type programs**

When calculating instruction execution time, add the overhead time given in the following table to the

instruction execution time, which is described in (4).

Two kinds of overhead time (pre-start and program-end) need to be added to interrupt programs.

**Table10.3 Pre-start overhead time for interrupt programs**

|CPU module|Fixed scan interrupt<br>(I28 to I31)||Interrupt*1 (I0 to I15) from QI60 or<br>interrupt (I50 to I127) from the<br>intelligent function module||
|---|---|---|---|---|
|**CPU module**|**Without**<br>**high-speed**<br>**start**|**With high-**<br>**speed start**|**Without high-**<br>**speed start**|**With high-speed**<br>**start**|
|Q00JCPU|175 s|150 s|350 s|325 s|
|Q00CPU|145 s|125 s|285 s|265 s|
|Q01CPU|135 s|120 s|270 s|255 s|
|Q02CPU|190 s|85 s|205 s|100 s|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|85 s|40 s|90 s|45 s|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|85 s|40 s|90 s|45 s|
|Q12PRHCPU, Q25PRHCPU (when no extension base unit is<br>connected)|85 s|40 s|90 s|45 s|
|Q12PRHCPU, Q25PRHCPU (when extension base unit is<br>connected)|85 s|40 s|1090 s*2|1045 s*2|

*1: Indicates the value when the QI60 is mounted on the slot 0 of the main base unit.
*2: When any extension base unit is connected, the Q160 cannot be used. The values in the above list indicate overhead time for interrupt
processing from an intelligent function module.

**Table10.4 Program-end overhead time for interrupt programs**

|CPU module|Without high-speed start|With high-speed start|
|---|---|---|
|Q00JCPU|175 s|150 s|
|Q00CPU|145 s|125 s|
|Q01CPU|135 s|120 s|
|Q02CPU|180 s|75 s|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|80 s|35 s|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

**Table10.5 Overhead time for fixed scan execution type programs**

|CPU module|Without high-speed start|With high-speed start|
|---|---|---|
|Q02CPU|380 s|230 s|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|165 s|100 s|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

#### 10 - 8

<!-- page: 495 -->
CHAPTER10 CPU MODULE PROCESSING TIME

**1)** **Overhead time when local devices in the interrupt program are enabled**

When SM777 (Enable/disable local device in interrupt program) is turned on, the time given in Table10.6 and

Table10.7 will be added to the overhead time given in Table10.3 and Table10.4.

Each n, N1, N2, and N3 in the table indicates the following:

     - n: Number of local device points (unit: K words)

     - N1: Number of devices that specified a local device

     - N2: Number of word device points that specified a local device

     - N3: Number of bit device points that specified a local device

**Table10.6 When a local device file in the standard RAM is used**

#### **1** **10** **3** **4** **5** **6** **7** **8**

**Table10.7 When a local device file in a SRAM card is used**

|CPU module|Additional time to the pre-start<br>overhead time for interrupt<br>programs (Table10.3)|Additional time to the program-end<br>overhead time for interrupt<br>programs (Table10.4)|
|---|---|---|
|Q02CPU|(1.15<br> n + 0.30 ) 103 s||
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|(0.85<br> n + 0.15 ) <br> 103 s|(0.85<br> n + 0.15 ) 103 s|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

#### 10 - 9

<!-- page: 496 -->
**(5)** **Module refresh time**

Module refresh time is the total time required for the CPU module to refresh data with CC-Link IE Controller

Network, MELSECNET/H, and CC-Link modules.

**(a)** **Refresh via CC-Link IE Controller Network**

This is the time required for refreshing data between link devices in a CC-Link IE Controller Network module

and devices in the CPU module.

**(b)** **Refresh via MELSECNET/H**

This is the time required for refreshing data between link devices in a MELSECNET/H network module and

devices in the CPU module.

**(c)** **Auto refresh via CC-Link**

This is the time required for refreshing data between a CC-Link system master/local module and CPU module.

For each refresh time, refer to the following.

Manual for each network module

#### 10 - 10

<!-- page: 497 -->
CHAPTER10 CPU MODULE PROCESSING TIME

**(d)** **Auto refresh with an intelligent function module**

This is the time required for refreshing data between the buffer memory of an intelligent function module and

devices in the CPU module.

Use intelligent function module utility package (GX Configurator) for auto refresh settings.

Calculation method

Use the following expression to calculate the auto refresh time with an intelligent function module.

(Refresh time) = KN1 + KN2 (number of refresh points)

For KN1 and KN2, use the values given in Table10.8 and Table10.9.

**Table10.8 When an intelligent function module is mounted on the main base unit**

|CPU module|KN1|KN2|
|---|---|---|
|Q00JCPU|115<br>s|55<br>s|
|Q00CPU|91<br>s|46<br>s|
|Q01CPU|85<br>s|41<br>s|
|Q02CPU|53<br>s|13<br>s|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|27<br>s|6<br>s|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

**Table10.9 When an intelligent function module is mounted on the extension base unit**

#### **1** **10** **3** **4** **5** **6** **7** **8**

|CPU module|KN1|KN2|
|---|---|---|
|Q00JCPU|120<br>s|56<br>s|
|Q00CPU|92<br>s|48<br>s|
|Q01CPU|86<br>s|43<br>s|
|Q02CPU|61<br>s|15<br>s|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|29<br>s|8<br>s|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

Example

When the number of auto refresh points for the analog-digital converter module (Q64AD) is 4

points (when the module is mounted on the Q01CPU main base unit)

0.249(ms) = 0.085 + 0.041 4

#### 10 - 11

<!-- page: 498 -->
**(6)** **Function execution time in END processing**

This is the time required for updating calender, clearing error in END processing, or checking the memory.

**(a)** **Calendar update processing time**

When the clock data set request (SM210 changes from off to on) or the clock data read request (SM213 turns

on) is issued, the processing time for changing or reading the clock data is required in END processing.

**Table10.10 Calendar update processing time**

|CPU module|Processing time in END processing||
|---|---|---|
|**CPU module**|**When the clock data set**<br>**request is issued**|**When the clock data read**<br>**request is issued**|
|Q00JCPU|1.25ms|0.04ms|
|Q00CPU|0.99ms|0.03ms|
|Q01CPU|0.98ms|0.02ms|
|Q02CPU|0.26ms|0.01ms|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|0.11ms|0.005ms|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

**(b)** **Error clear processing time**

Upon the rising edge (changes from off to on) of SM50 (Error reset), the processing time for clearing the

continuation error stored in SD50 is required.

**Table10.11 Error clear processing time**

|CPU module|Processing time in END processing||
|---|---|---|
|**CPU module**|**When the error is cleared (the**<br>**one detected by the**<br>**annunciator)**|**When the error is cleared**|
|Q00JCPU|2.1ms|2.0ms|
|Q00CPU|1.75ms|1.7ms|
|Q01CPU|1.45ms|1.35ms|
|Q02CPU|1.15ms|0.41ms|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|0.84ms|0.21ms|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

**(c)** **Memory check processing time**

When the "Check Program memory" parameter is selected in the PLC RAS(2) tab of the PLC parameter dialog

box, the following processing time is required.

**[Processing time required]**

Size to be checked (steps) [*1] per scan
3.5 ms

1024

#### 10 - 12

<!-- page: 499 -->
CHAPTER10 CPU MODULE PROCESSING TIME

**(7)** **Service processing time**

Service processing is the communication processing with GX Developer and external devices.

**(a)** **Basic model QCPU**

When monitoring device data by GX Developer, the processing time shown in Table10.12 is required.

**Table10.12 Processing time to monitor device data**

#### **1** **10** **3** **4** **5** **6** **7** **8**

|Function|GX Developer is connected to an RS-232<br>interface of the host station CPU module|||GX Developer is connected to an RS-232<br>interface of another station CPU module*4|||
|---|---|---|---|---|---|---|
|**Function**|**Q00JCPU**|**Q00CPU**|**Q01CPU**|**Q00JCPU**|**Q00CPU**|**Q01CPU**|
|Read a program from the programmable<br>controller*1|1.6ms|1.3ms|1.2ms|2.3ms|1.9ms|1.8ms|
|Device monitor*2|1.2ms|1.0ms|0.9ms|2.4ms|2.0ms|1.9ms|
|Online change*3|1.0ms|||1.9ms|1.6ms|1.5ms|

*1: Time required for reading an 8K-step program from the program memory.
*2: Time required when 32 points is set in registration monitor.
*3: Time required when a 100-step ladder is added.
*4: Time required when accessed via the MELSECNET/H, Ethernet, CC-Link, or serial communication module.

For the time required for communicating with the serial communication module and Ethernet module, refer to

the following.

MELSEC Communication Protocol Reference Manual

**(b)** **High Performance model QCPU, Process CPU, and Redundant CPU**

When monitoring device data, reading programs, and setting monitor conditions in GX Developer, the

processing time shown in Table10.13 or Table10.14 is required.

**Table10.13 Processing time to monitor device data and read programs**

|CPU module|Processing time|
|---|---|
|Q02CPU|0.017ms|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|0.011ms|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU||
|Q12PRHCPU, Q25PRHCPU||

**Table10.14 Processing time to set monitor conditions**

|CPU module|Processing time||
|---|---|---|
|**CPU module**|**Specified step match**|**Specified device match**|
|Q02CPU|0.05ms|0.01ms|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|0.03ms|0.01ms|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

#### 10 - 13

<!-- page: 500 -->
**(8)** **Low speed program operation time**

The low speed program operation time is the sum of processing times of the instructions used in the low speed

execution type program to be executed by the CPU module.

For the processing time required for each instruction, refer to the following.

MELSEC-Q/L Programming Manual (Common Instruction)

**(9)** **Common processing time**

The CPU module performs common processing by the system. The common processing time shown in

Table10.15 is required.

**Table10.15 Common processing time**

#### 10 - 14

<!-- page: 501 -->
CHAPTER10 CPU MODULE PROCESSING TIME

##### 10.1.3Factors that increase the scan time

When executing any of the functions or operations described in this section, add the given processing time to the time

value calculated in Section 10.1.2.

**(1)** **Sampling trace**

required.

**Table10.16 Processing time (when 50 points of the internal relay (for bit device) and 50 points of the data register (for word**

**device) are set as sampling trace data)**

#### **1** **10** **3** **4** **5** **6** **7** **8**

**(2)** **Use of local devices**

When local devices are used, the processing time shown in Table10.17 is required.

"n" in the table indicates the number of programs to be executed.

**Table10.17 Processing time (when local devices are used)**

|CPU module|Processing time||
|---|---|---|
|**CPU module**|**Standard RAM**|**Memory card**|
|Q02CPU|3.52 n 103<br>s*1|10.73 n <br> 103<br>s*1|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|1.54 <br> n<br> 103<br>s*1|8.16 n <br> 103<br>s*1|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU,|||
|Q12PRHCPU, Q25PRHCPU|||

*1: Indicates the processing time when 10K points of local devices are used.

#### 10 - 15

<!-- page: 502 -->
10 - 16
(a) When local devices in a subroutine program are enabled
When SM776 (Enable/disable local device at CALL) is turned on, the processing time shown in Table10.18 or
Table10.19 is required for each subroutine call.
"n" in the table indicates the number of local device points (unit: K words).
Table10.18 Processing time (when a local device file in the standard RAM is used)
CPU module
Processing time when a subroutine
program in the same file is called
Processing time when a subroutine
program in a different file is called
Q02CPU
(0.35
 n + 0.05 )
103 s
(0.70
 n + 0.10 )
 103 s
Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU
(0.15
 n + 0.03 )
103 s
(0.30
 n + 0.05 )
 103 s
Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU
Q12PRHCPU, Q25PRHCPU
Table10.19 Processing time (when a local device file in a SRAM card is used)
CPU module
Processing time when a subroutine
program in the same file is called
Processing time when a subroutine
program in a different file is called
Q02CPU
(1.15
 n + 0.30 )
 103 s
(2.30
 n + 0.60 )  103 s
Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU
(0.85
 n + 0.15 )
 103 s
(1.65
 n + 0.30 )  103 s
Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU
Q12PRHCPU, Q25PRHCPU

<!-- page: 503 -->
CHAPTER10 CPU MODULE PROCESSING TIME

**(3)** **Execution of multiple programs**

When multiple programs are executed, the processing time shown in Table10.20 is required for each program.

**Table10.20 Processing time for each program (when multiple programs are executed)**

*1: "n" indicates the number of program files.

**(4)** **Removal and insertion of a memory card**

When a memory card is removed or inserted, the processing time shown in Table10.21 is required only for one

scan where a memory card is removed or inserted.

**Table10.21 Processing time (when a memory card is removed or inserted)**

|CPU module|Processing time||
|---|---|---|
|**CPU module**|**When a memory card is**<br>**inserted**|**When a memory card is**<br>**removed**|
|Q02CPU|0.16ms|0.10ms|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|0.08ms|0.04ms|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

**(5)** **Use of the file register**

When "Use the same file name as the program." is selected in the PLC file tab of the PLC parameter dialog box,

the processing time shown in Table10.22 is required.

When "Use the following file." is selected, the scan time will not be increased.

**Table10.22 Processing time (when the file register is used)**

#### **1** **10** **3** **4** **5** **6** **7** **8**

|CPU module|Processing time||
|---|---|---|
|**CPU module**|**Standard RAM**|**Memory card**|
|Q02CPU|1.03ms|1.14 n ms*1|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|0.41ms|0.50 n ms*1|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

*1: "n" indicates the number of program files.

#### 10 - 17

<!-- page: 504 -->
**(6)** **Online change**

When data is written to the running CPU module, the processing time described below is required.

**(a)** **Online change (ladder mode)**

When a program in the running CPU module is changed in ladder mode, the processing time shown in

Table10.23 is required.

**Table10.23 Processing time (online change (ladder mode))**

|CPU module|Processing time||
|---|---|---|
|**CPU module**|**The reserved area for online**<br>**change is not changed.**|**The reserved area for online**<br>**change is re-set.**|
|Q00JCPU|Up to 2.1ms|Up to 30ms|
|Q00CPU|Up to 1.7ms|Up to 26ms|
|Q01CPU|Up to 1.7ms|Up to 36ms|
|Q02CPU|Up to 4ms (Up to 10ms*1)|Up to 30ms|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|Up to 2ms (Up to 4ms*1)|Up to 90ms|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

*1: A value when a local pointer is used in the program targeted for online change

**(b)** **Online change (files)**

When a file is written to the running CPU module, the processing time shown in Table10.24 is required.

When an ATA card is used, 1.25 seconds is required for each 30K steps.

**Table10.24 Processing time (online change (files))**

|CPU module|Free area is available in the<br>program memory.|Free area is available in a<br>memory card (except an ATA<br>card).|
|---|---|---|
|Q02CPU|Up to 90ms (Up to 200ms*2)|Up to 150ms|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|Up to 350ms (Up to 650ms*2)|Up to 650ms|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|||
|Q12PRHCPU, Q25PRHCPU|||

*2: A value for the SFC program

**(7)** **Non-group output status read**

In multiple CPU systems, the scan time increases when "All CPUs can read all outputs" is selected in the Multiple

CPU settings screen of the PLC parameter dialog box.

The scan time increases
when this parameter is set.

**Figure 10.5 Multiple CPU settings screen**

#### 10 - 18

<!-- page: 505 -->
CHAPTER10 CPU MODULE PROCESSING TIME

**(8)** **Functions that increase the scan time only when the Basic model QCPU is**

**used**

When any of the following functions is executed, the scan time increases by the time required for its processing.

       - System monitor

       - Battery check

       - Fuse blown check

        - Module verification

       - General data processing

When 12 intelligent function modules are mounted on one extension base unit and system monitor operation is

performed, the processing time in the following table is required.

**Table10.25 Processing time for system monitor (when 12 intelligent function modules are mounted)**

|CPU module|Processing time|
|---|---|
|Q00JCPU|0.036ms|
|Q00CPU|0.015ms|
|Q01CPU|0.011ms|

**(9)** **Memory check**

When the memory check function is executed in the CPU module, the scan time increases by the time required

for its processing. For the memory check processing time, refer to Section 6.27(4).

**(10)Scan time measurement**

When the scan time is measured by GX Developer, the processing time shown in Table10.26 is required. (

Section 6.13.3)

**Table10.26 Processing time (when the scan time is measured)**

|CPU module|Processing time|
|---|---|
|Q02CPU|120.0 + 16.5 number of branch instructions s*1|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|52.0 + 7.0<br> number of branch instructions s*1|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU||
|Q12PRHCPU, Q25PRHCPU||

*1: The number of the branch instructions is a total of the following instructions, which are executed during the scan time measurement.
   - Pointer branch instruction    : CJ, SCJ, JMP
   - Subroutine program call instruction: CALL(P), FCALL(P), ECALL(P), EFCALL(P), XCALL(P), RET

#### 10 - 19

#### **1** **10** **3** **4** **5** **6** **7** **8**

<!-- page: 506 -->
##### 10.1.4Factors that shorten the scan time

Scan time can be shortened by changing parameter settings as described in this section.

Note10.2 **Note2**

Scan time can be shortened by the time shown in Table10.27. To shorten the scan time, deselect the "Use special

relay / special register from SM/SD1000" item in the PLC system tab of the PLC parameter dialog box.

**Table10.27 Processing time that can be shortened (with "A-PLC" parameter setting)**

|CPU module|Processing time|
|---|---|
|Q02CPU|0.07ms|
|Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU|0.03ms|
|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU||

Deselect this item.

**Figure 10.6 A series CPU compatibility setting**

When deselect the "Use special relay / special register from SM/SD1000" item, the special relay and special register must be
replaced as described below.

                  - A series-compatible special relay (SM1000 to SM1299)

Q series dedicated special relay (SM0 to SM999)
                  - A series-compatible special register (SD1000 to SD1299)

Q series dedicated special register (SD0 to SD999)

Note2

Note10.2

#### 10 - 20

**Basic** **Process** **Redundant**

The A series CPU compatibility setting is not available for the Basic model QCPU, Process CPU, and Redundant CPU.

<!-- page: 507 -->
CHAPTER10 CPU MODULE PROCESSING TIME

**(2)** **Floating-point operation processing ("Floating point arithmetic processing")**

The time required for processing instructions that uses floating-point data can be shortened. To shorten the

processing time, deselect the "Perform internal arithmetic operations in double precision" item in the PLC system

tab of the PLC parameter dialog box.

Deselect this item.

**Figure 10.7 Floating-point operation processing**

#### **1** **10** **3** **4** **5** **6** **7** **8**

Note3

Note10.3

For the operation processing time of the instruction that uses floating point data, refer to the following.

QCPU Programming Manual (Common Instructions)

**Basic** **Process** **Redundant**

The floating-point operation setting is not available for the Basic model QCPU, Process CPU, and Redundant CPU.

#### 10 - 21

<!-- page: 508 -->
Overhead time of a program can be shortened if the program uses no file register file, initial device value file, or

device comment file. To shorten the overhead time, select "Not use" in the File usability setting dialog box.

Click this button.

Select "Not used" for the file of the file
register, device initial value, or device
comment that is not used in the program.

**Figure 10.8 File usability setting**

File usability setting is enabled only when the "Use the same file name as the program" item is selected in the PLC file tab of
the PLC parameter dialog box.

File usability setting is enabled only
when this item is selected.

**Figure 10.9 PLC file tab**

Note4

Note10.4

#### 10 - 22

**Basic**

The file usability setting is not available for the Basic model QCPU.

<!-- page: 509 -->
CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE

### CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE

This chapter describes procedures for writing a program created by GX Developer to the CPU module.

For procedures for starting the CPU module, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

When perform communication between a programming tool and a CPU module through GOT or a network module, check
the PLC type because the modules could be connected with wrong model names. If the modules are connected with wrong
model names, data may not be written or read properly.

#### 11.1 Basic Model QCPU

##### 11.1.1Items to be Considered for Creating Programs

To create a program, the number of device points, size, and file name of the program must be predetermined.

**(1)** **Program size**

Check whether the total size of programs and parameters are within the program size executable in the CPU

Table11.1 provides the program size executable in each CPU module.

**Table11.1 Program size of the Basic model QCPU**

|CPU module|Program size|
|---|---|
|Q00JCPU|8k steps (32k bytes)|
|Q00CPU|8k steps (32k bytes)|
|Q01CPU|14k steps (56k bytes)|

**(2)** **Setting the applications of devices and the number of device points**

When creating multiple programs, determine a unit (process/function) for structuring the programs. (

CHAPTER 9)

**(3)** **Setting the initial device value**

Set data necessary as initial values to the device memory of the Basic model QCPU and the buffer memory of the

**(4)** **Setting boot operation**

When storing a program to the standard ROM, perform boot operation before executing the program.

Before boot operation, configure the settings in the Boot file tab of the PLC parameter dialog box.

#### 11 - 1

#### **1** **2** **11** **4** **5** **6** **7** **8**

<!-- page: 510 -->
11 - 2
11.1.2Hardware Check
This section describes a procedure for checking hardware before writing a created program.
In the following procedure,
 indicates an operation on the CPU module side.
Figure 11.1 Hardware check flowchart
Start
Start GX Developer and create a project.
Connect the personal computer to which
GX Developer is installed to the CPU module.
Set the RUN/STOP/RESET switch to STOP
and power on the programmable controller
(the ERR. LED turns on).
Select [Online]    [Format PLC memory]
in GX Developer and format the program
memory.
Select [Online]    [Write to PLC]
"Program memory/Device memory" for
"Target memory" in GX Developer and write
the parameters and program
(Write the PLC parameters and program with
the same settings immediately after the project
was created by GX Developer).
Power off the programmable controller
and then on or reset the CPU module.
Set the RUN/STOP/RESET switch to RUN
to change the CPU module in the RUN status.
Is the RUN LED on?
Is the ERR. LED off?
Check the error cause in the System Monitor
screen displayed by selecting [Diagnostics]
[System Monitor] in GX Developer or in the
"PLC diagnostics" screen and remove the error.
YES
YES
NO
NO
QCPU User's Manual (Hardware Design, Maintenance and Inspection)
GX Developer Version 8 Operating Manual
GX Developer Version 8 Operating Manual
GX Developer Version 8 Operating Manual
To Section 11.1.3
Please consult your local
Mitsubishi representative.

<!-- page: 511 -->
CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE

For installation and mounting procedures of the CPU module, refer to the following.

QCPU User's Manual (Hardware Design, Maintenance and Inspection)

#### **1** **2** **11** **4** **5** **6** **7** **8**

#### 11 - 3

<!-- page: 512 -->
11 - 4
11.1.3Procedure for writing a program
This section describes a procedure for writing a program to the program memory. (
 Section 5.1.2)
Follow the procedure below and then the procedure provided in Section 11.1.4 before storing the program in the
standard ROM for boot operation.
In the following procedure,
 indicates an operation on the CPU module side.
YES
NO
1)
Use the initial
device value?
Set the device memory.
Set the initial device value range.
Set a file name for initial device value
in the PLC file tab of the PLC parameter
dialog box.
Set the RUN/STOP/RESET switch to STOP
and power on the CPU module
(the ERR. LED turns on).
NO
YES
Start
Start GX Developer.
Set the project.
Change the number
of device points?
Change the number of device points in the
Device tab of the PLC parameter dialog box.
GX Developer Version 8 Operating Manual
GX Developer Version 8 Operating Manual
Ladder (writing) screen
Create a program to be executed
in the CPU module.
Connect the personal computer to which GX
Developer is installed to the CPU module.
Section 6.26
Section 6.26
Section 6.26

<!-- page: 513 -->
11 - 5
CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE
1
2
11
4
5
6
7
8
11.1  Basic Model QCPU
11.1.3  Procedure for writing a program
Figure 11.2  Flowchart for writing a program
To write the parameters, created program,
and initial device value, make settings
in the Write to PLC screen displayed by selecting
[Online]     [Write to PLC] in GX Developer.
1)
YES
NO
YES
NO
Write to PLC screen
Select [Online]     [Format PLC memory]
in GX Developer and format the
program memory or standard ROM.
Power off the programmable controller
and then on or reset the CPU module.
Set the RUN/STOP/RESET switch to RUN
to change the CPU module in the RUN status.
Is the ERR. LED
on the CPU module on
(flashing)?
Check the error cause in the System Monitor
screen displayed by selecting [Diagnostics]
   [System Monitor] in GX Developer or in the
"PLC diagnostics" screen and remove the error.
Start boot operation?
QCPU User's Manual
(Hardware Design, Maintenance and Inspection)
QCPU User's Manual
(Hardware Design, Maintenance and Inspection)
End
To Section 11.1.3

<!-- page: 514 -->
11 - 6
11.1.4Procedure for Boot Operation
This section describes a procedure for boot operation.
In the following procedure,
 indicates an operation on the CPU module side.
Figure 11.3 Flowchart for boot operation
Select "Do boot from standard ROM." in the
Boot file tab of the PLC parameter dialog box.
YES
NO
Start
If the RUN/STOP/RESET
switch is in RUN, set the switch to STOP.
Power off the programmable controller
and then on or reset the CPU module.
Is the special relay
(SM660) on?
End
GX Developer Version 8 Operating Manual
Select [Online]    [Write to PLC]
and write the parameters and program
to the program memory.
Select [Online]    [Write to PLC (Flash ROM)]
  [Write the program memory to ROM)]
and write the program memory data
to the standard ROM.
Section 5.1.5
(continued from Section 11.1.3)

<!-- page: 515 -->
CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE

#### 11.2 High Performance Model QCPU, Process CPU, and Redundant CPU

##### 11.2.1Items to be Considered for Creating Programs

To create a program, the number of device points, size, and file name of the program must be predetermined.

**(1)** **Program size**

Check whether the total size of programs and parameters are within the program size executable in the CPU

Table11.2 provides the program size executable in each CPU module.

**Table11.2 Program size**

|CPU module|Program size|
|---|---|
|Q02CPU,Q02HCPU,Q02PHCPU|28k steps (112k bytes)|
|Q06HCPU,Q06PHCPU|60k steps (240k bytes)|
|Q12HCPU,Q12PHCPU,Q12PRHCPU|124k steps (496k bytes)|
|Q25HCPU,Q25PHCPU,Q25PRHCPU|252k steps (1008k bytes)|

Whether parameters are stored to the program memory, standard ROM, or memory card can be set.

If the program size above is required for only programs, store the parameters in the standard ROM or memory

card.

**(2)** **Determining a unit for structuring the programs**

When creating multiple programs, determine a unit (process/function) for structuring the programs

**(3)** **Setting the execution conditions for programs to be created**

Without the setting, the programs cannot be executed.

**(4)** **Setting the applications of devices and the number of device points**

Consider the applications of devices and the number of device points used in the program.

**(5)** **Setting the initial device value**

Set data necessary as an initial value to the device memory and the buffer memory of the intelligent function

**(6)** **Setting boot operation**

When storing a program to the standard ROM or memory card, execute the program after boot operation.

For boot operation, make the setting in the Boot file tab of the PLC parameter dialog box.

#### 11 - 7

#### **1** **2** **11** **4** **5** **6** **7** **8**

<!-- page: 516 -->
##### 11.2.2Hardware Check

This section describes a procedure for checking hardware before writing a created program.

GX Developer Version 8 Operating Manual

Connect the personal computer to which
GX Developer is installed to the CPU module.

Set the RUN/STOP switch to STOP and power on the programmable controller (the ERR. LED turns on). YES NO Is the BAT. LED on?

Turn off the DIP switch (SW1) and release the system protection. Set the parameter-valid drive to the program memory (drive 0) with the DIP switches (SW2: off, SW3: off).

GX Developer Version 8 Operating Manual

QCPU User's Manual
(Hardware Design, Maintenance and Inspection)

QCPU User's Manual
(Hardware Design, Maintenance and Inspection)

GX Developer Version 8 Operating Manual

1)

#### 11 - 8

<!-- page: 517 -->
11 - 9
CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE
1
2
11
4
5
6
7
8
11.2  High Performance Model QCPU, Process CPU, and Redundant CPU
11.2.2  Hardware Check
Remark
For installation and mounting procedures of the CPU module, refer to the following.
 QCPU User's Manual (Hardware Design, Maintenance and Inspection)
Figure 11.4 Hardware check flowchart
YES
YES
NO
NO
1)
Power off the programmable controller and
then on or reset the CPU module.
Set the RUN/STOP switch to RUN to change
the CPU module in the RUN status.
Is the RUN LED on?
Is the ERR. LED off?
To Section 11.2.3
Check the error cause in the System Monitor
screen displayed by selecting [Diagnostics]
[System Monitor] in GX Developer or in the
"PLC diagnostics" screen and remove the error.
QCPU User's Manual
(Hardware Design, Maintenance and Inspection)
Please consult your local
Mitsubishi representative.

<!-- page: 518 -->
11 - 10
11.2.3Procedure for Writing One Program
This section describes a procedure for writing a program to the program memory. (
 Section 5.2.2)
Follow the procedure below and then the procedure provided in Section 11.2.5 before storing the program in the
standard ROM or memory card for boot operation.
In the following procedure,
 indicates an operation on the CPU module side.
YES
NO
1)
Use the initial
device value?
Set the device memory.
Set the initial device value range.
Set a file name for initial device value in the
PLC file tab of the PLC parameter dialog box.
Set the parameter-valid drive with the DIP
switches (SW2, SW3).
*2
*1
NO
YES
Start
Start GX Developer.
Set the project.
Change the number of
device points?
Change the number of device points in the
Device tab of the PLC parameter dialog box.
Create a program to be executed
in the CPU module.
Ladder (writing) screen
GX Developer Version 8 Operating Manual
GX Developer Version 8 Operating Manual
Connect the personal computer to which GX
Developer is installed to the CPU module.
 Section 6.26
 Section 6.26
 Section 6.26

<!-- page: 519 -->
CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE

1)

#### **1** **2** **11** **4** **5** **6** **7** **8**

Set the RUN/STOP switch to STOP, turn the RESET/L.CLR switch to reset clear position, and power on the CPU module. (the ERR. LED turns on).

Write to PLC screen

QCPU User's Manual
(Hardware Design, Maintenance and Inspection)

QCPU User's Manual
(Hardware Design, Maintenance and Inspection)

**Figure 11.5 Flowchart for writing one program**

*1: The parameter-valid drive is set to the program memory (drive 0) with the DIP switches by default (SW2: Off, SW3: On).
To store parameters in the standard ROM or memory card, change the settings of the DIP switches.
*2: For procedures when the Redundant CPU is used, refer to the following.

QnPRHCPU User's Manual (Redundant System)
*3: When storing the file register and initial device value to the standard RAM or memory card (except the Flash card), format
the memory used.
*4: Write each data in the memory as shown below:
  - Program: Program memory
   - Parameter: Memory set in the parameter-valid drive
   - Initial device value: Memory set in the PLC file tab of the PLC parameter dialog box

#### 11 - 11

<!-- page: 520 -->
11 - 12
11.2.4Procedure for Writing Multiple Programs
This section describes a procedure for writing multiple programs to the program memory. (
 Section 5.2.2)
Follow the procedure below and then the procedure provided in Section 11.2.5 before storing the programs in the
memory card for boot operation.
In the following procedure,
 indicates an operation on the CPU module side.
YES
NO
NO
YES
1)
Ladder (writing) screen
GX Developer Version 8 Operating Manual
GX Developer Version 8 Operating Manual
Use the initial device value?
Set the device memory.
Set the initial device value range.
Set a file name for initial device value in the
PLC file tab of the PLC parameter dialog box.
Start
Start GX Developer.
Set the project.
Change the number of
device points?
Change the number of device points in the
Device tab of the PLC parameter dialog box.
Create a program to be executed
in the CPU module.
Section 6.25
Section 6.25
Section 6.25

<!-- page: 521 -->
11 - 13
CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE
1
2
11
4
5
6
7
8
11.2  High Performance Model QCPU, Process CPU, and Redundant CPU
11.2.4  Procedure for Writing Multiple Programs
1)
YES
NO
YES
NO
2)
Write to PLC screen
*4
*3
*2
*1
Set local devices?
Set the local device range in the Device
tab of the PLC parameter dialog box.
Set a file name for the local devices in the
PLC file tab of the PLC parameter dialog box.
Use the common pointers?
Set the start pointer number in the PLC
system tab of the PLC parameter dialog box.
Set the names and execution conditions
of programs to be executed in the
Program tab of the PLC parameter dialog box.
Set the parameter-valid drive
with the DIP switches (SW2, SW3).
Connect the personal computer to which GX
Developer is installed to the CPU module.
Set the RUN/STOP switch to STOP,
turn the RESET/L.CLR switch to reset clear
position, and power on the CPU module
(the ERR. LED turns on).
Select [Online]    [Format PLC memory]
in GX Developer and format
the program memory.
Select [Online]   [Write to PLC]
"Program memory/Device memory" for
"Target memory" in GX Developer and
write the parameters and created programs.
 Section 9.13.2
 Section 9.13.2
 Section 9.9
 Section 2.3

<!-- page: 522 -->
2)

QCPU User's Manual
(Hardware Design, Maintenance and Inspection)

**Figure 11.6 Flowchart for writing multiple programs**

*1: The parameter-valid drive is set to the program memory (drive 0) with the DIP switches by default (SW2: Off, SW3: On).
To store parameters in the standard ROM or memory card, change the settings of the DIP switches.
*2: For procedures when the Redundant CPU is used, refer to the following.
QnPRHCPU User's Manual (Redundant System)
*3: When storing the file register and initial device value to the standard RAM or memory card (except the Flash card), format
the memory used.
*4: Write each data in the memory as shown below:
  - Program: Program memory
   - Parameter: Memory set in the parameter-valid drive
   - Initial device value: Memory set in the PLC file tab of the PLC parameter dialog box

#### 11 - 14

<!-- page: 523 -->
11 - 15
CHAPTER11 PROCEDURES FOR WRITING PROGRAM TO CPU MODULE
1
2
11
4
5
6
7
8
11.2  High Performance Model QCPU, Process CPU, and Redundant CPU
11.2.5  Procedure for Boot Operation
11.2.5Procedure for Boot Operation
This section describes a procedure for boot operation.
In the following procedure,
 indicates an operation on the CPU module side.
Figure 11.7 Flowchart for boot operation
YES
NO
YES
NO
Start (continued from
If the RUN/STOP switch is in RUN,
set the switch to STOP.
Set the file names of parameters,
programs, initial device values, and device
comments read from the standard ROM
or memory card in the Boot file tab
of the PLC parameter dialog box.
Set the names and execution conditions of
programs to be executed in the Program tab
of the PLC parameter dialog box (This setting
is necessary when one program is written).
Set the parameter-valid drive
with the DIP switches (SW2, SW3).
Use the standard
ROM or memory card
 (except the Flash card)?
Select [Online]    [Format PLC memory]
in GX Developer and format the memory.
Select [Online]    [Write to PLC (Flash ROM)]
  [Write to PLC (Flash ROM)] in GX
Developer and write the data to the
memory set in "Transfer from" in the Boot
file tab of the PLC parameter dialog box.
Power off the programmable controller
and then on or reset the CPU module.
Is the BOOT LED on?
End
GX Developer Version 8 Operating Manual
Section 2.3
Section 5.2.8
Section 5.2.6
Section 11.2.3 or Section 11.2.4)

<!-- page: 524 -->
### APPENDICES

#### Appendix 1 List of Parameter Numbers

Each parameter number will be stored in the special register (SD16 to SD26) when an error occurs in the parameter

settings.

TableAPPX.1 lists the parameter items and corresponding parameter numbers.

For explanation of mn, **, M, and N shown in the "Parameter No." column, refer to Section 8.3.

**TableAPPX.1 List of parameter numbers**

|Item||Parameter No.|Reference|
|---|---|---|---|
|Label||0000H|Section 8.1|
|Comment||0001H||
|I/O assignment|Type|0400H|Section 4.2.2, Section 8.1|
|I/O assignment|Model name|||
|I/O assignment|Points|||
|I/O assignment|Start XY (Start I/O number)|||
|Basic setting|Base model name|0401H|Section 4.1.2, Section 8.1|
|Basic setting|Power model name|||
|Basic setting|Extension cable|||
|Basic setting|Slots|||
|Detailed setting|Error time output mode|0403H|Section 6.8, Section 8.1|
|Detailed setting|I/O response time|0405H|Section 6.7, Section 8.1|
|Detailed setting|Control PLC|0406H|Section 8.1, QCPU User's Manual<br>(Multiple CPU System)|
|Switch setting||0407H|Section 6.10, Section 8.1,|
|Group No.||05mnH|Section 8.3|
|Group No.||0AmnH|Section 8.3|
|Redundant parameters||0D00H|Section 8.1, QCPU User's Manual<br>(Multiple CPU System)|
|No. of PLC||0E00H|Section 8.1, QCPU User's Manual<br>(Multiple CPU System)|
|Operating mode||0E01H||
|I/O sharing when using<br>Multiple CPUs|All CPUs can read all inputs|0E04H||
|I/O sharing when using<br>Multiple CPUs|All CPUs can read all outputs|||
|Timer limit setting|Low speed|1000H|Section 8.1|
|Timer limit setting|High speed|||
|RUN-PAUSE contacts|RUN|1001H|Section 6.6.1, Section 8.1|
|RUN-PAUSE contacts|PAUSE||Section 6.6.2, Section 8.1|
|Remote reset||1002H|Section 6.6.3, Section 8.1|
|Output mode at STOP to RUN||1003H|Section 6.4, Section 8.1|
|Floating point arithmetic processing||1004H|Section 2.4.4, Section 8.1.2|
|Common pointer No.||1005H|Section 9.9.2, Section 8.1|
|Points occupied by empty slot||1007H|Section 4.1.1, Section 8.1|
|Interrupt program/Fixed scan program setting||1008H|Section 2.2.3, Section 2.3.5,<br>Section 8.1|
|System interrupt settings|Interrupt counter start No.||Section 8.1|
|System interrupt settings|Fixed scan interval (n: 28 to 31)|||
|Intelligent function module setting (Interrupt pointer setting)||100AH|Section 9.10, Section 8.1|
|Module synchronization||100CH|Section 8.1|
|A-PLC||100DH|Section 8.1, Section 10.1.4|

(To the next page)

#### APPX - 1

<!-- page: 525 -->
#### **1** **2** **3** **A** **6** **7** **8**

APPENDICES

**TableAPPX.1 List of parameter numbers (continued)**

|Item||Parameter No.|Reference|
|---|---|---|---|
|Use serial communication||100EH|Section 6.24, Section 8.1|
|Transmission speed||||
|Sum check||||
|Transmission wait time||||
|RUN write setting||||
|System interrupt settings<br>(High speed interrupt setting)|X input|100FH|Section 6.22, Section 8.1|
|System interrupt settings<br>(High speed interrupt setting)|Y output|1010H||
|System interrupt settings<br>(High speed interrupt setting)|Buffer read|1011H||
|System interrupt settings<br>(High speed interrupt setting)|Buffer write|1012H||
|File register||1100H|Section 9.7, Section 8.1|
|Comment file used in a command||1101H|Section 8.1|
|Initial Device value||1102H|Section 6.26, Section 8.1|
|File for local device||1103H|Section 9.13.2, Section 8.1|
|Device points||2000H|Section 9.1, Section 8.1|
|Latch (1) start/end||2001H|Section 3.7, Section 6.3,<br>Section 8.1|
|Latch (2) start/end||2002H||
|Local device start/end||2003H|Section 9.13.2, Section 8.1|
|WDT (watchdog timer) setting|WDT setting|3000H|Section 6.16, Section 8.1|
|WDT (watchdog timer) setting|Initial execution monitoring time||Section 2.3.1, Section 8.1|
|Error check|Carry out battery check|3001H|Section 6.17, Section 8.1|
|Error check|Carry out fuse blown check|||
|Error check|Verify module|||
|Operating mode when there is<br>an error|Computation error|3002H||
|Operating mode when there is<br>an error|Expanded command error|||
|Operating mode when there is<br>an error|Fuse blown|||
|Operating mode when there is<br>an error|Module verify error|||
|Operating mode when there is<br>an error|Intelligent module program execution error|||
|Operating mode when there is<br>an error|File access error|||
|Operating mode when there is<br>an error|Memory card operation error|||
|Operating mode when there is<br>an error|External power supply OFF|||
|Constant scanning||3003H|Section 6.2, Section 8.1|
|Error history||3005H|Section 6.18, Section 8.1|
|Low-speed program execution time||3006H|Section 2.3.3, Section 8.1|
|Memory check|Check Program memory|3008H|Section 6.27, Section 8.1|
|Detailed setting|H/W error time PLC operation mode|4004H|Section 6.9, Section 8.1|
|Number of modules on MELSECNET/H||5000H|Section 8.3|
|Valid module during other station access||5001H||
|Interlink transmission parameters||5002H||
|Routing parameters||5003H||
|Starting I/O No.||5NM0H||
|Network No.||||
|Total stations||||
|Mode||5NM0H||

(To the next page)

#### APPX - 2

<!-- page: 526 -->
**TableAPPX.1 List of parameter numbers (continued)**

|Item||Parameter No.|Reference|
|---|---|---|---|
|Refresh parameters||5NM1H|Section 8.3|
|Common parameters||5NM2H||
|Station inherent parameters||5NM3H||
|Sub-master parameters||5NM5H||
|Common parameters 2||5NMAH||
|Station inherent parameters 2||5NMBH||
|Interrupt settings||||
|Program||7000H|Section 2.3, Section 8.1|
|Boot option|Clear program memory|7000H|Section 5.2.8, Section 8.1|
|Boot option|Auto Download all Data from Memory card to Standard<br>ROM|||
|Boot file setting||||
|SFC program start mode||8002H|Section 8.1|
|Start conditions||8003H||
|Output mode when the block is stopped||8006H||
|Number of modules on Ethernet||9000H|Section 8.3|
|Starting I/O No.||9N00H||
|Network No.||||
|Group No.||||
|Station No.||||
|Operational settings||||
|Initial settings||9N01H||
|Open settings||9N02H||
|Router relay parameter||9N03H||
|Station No.<->IP information||9N05H||
|FTP Parameters||9N06H||
|E-mail settings<br>News setting||9N07H||
|E-mail settings<br>News setting|News setting|9N08H||
|Interrupt settings||9N09H||
|Routing parameters||9N04H||
|Number of modules on CC-Link IE Controller Network||A000H|Section 8.3|
|Interlink transmission parameters||A002H||
|Starting I/O No.||ANM0H||
|Network No.||||
|Total stations||||
|Station No.||||
|Mode||ANM0H||
|Refresh parameters||ANM1H||
|Common parameters||ANM2H||
|Station inherent parameters||ANM3H||

#### APPX - 3

(To the next page)

<!-- page: 527 -->
APPENDICES

**TableAPPX.1 List of parameter numbers (continued)**

#### **1** **2** **3** **A** **6** **7** **8**

|Item||Parameter No.|Reference|
|---|---|---|---|
|Number of Modules||C000H|Section 8.3|
|Remote Input (RX)||CNM1H||
|Remote Output (RY)||||
|Remote Register (RWr)||||
|Remote Register (RWw)||||
|Ver.2 Remote input (RX)||||
|Ver.2 Remote output (RY)||||
|Ver.2 Remote register (RWr)||||
|Ver.2 Remote register (RWw)||||
|Special Relay (SB)||||
|Special Register (SW)||||
|Starting I/O No.||CNM2H||
|Operational setting||||
|All connect count||||
|Retry count||CNM2H|Section 8.3|
|Automatic reconnection station count||||
|Standby master station No.||||
|PLC down select||||
|Scan mode setting||||
|Delay information setting||||
|Station information setting||||
|Remote device station initial setting||||
|Initial settings||||
|Interrupt setting||||
|Start mode setting||D001H|Section 8.2, QnPRHCPU User's<br>Manual (Redundant System)|
|Standby system watch setting||||
|Debug mode setting||||
|Backup mode setting||||
|Tracking characteristics setting||D002H||
|Tracking device settings||D003H||
|Signal flow memory tracking setting||||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings||||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|Tracking block No.|||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|Do auto forward Tracking block No.1<br>(Auto ON SM1520)|||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|Device range settings|||
|Device detail settings<br>Tracking block No.<br>Do auto forward Tracking block No.1<br>(Auto ON SM1520)<br>Device range settings<br>File register file settings|File register file settings|||
|Group settings||D004H|Section 8.3|
|Redundant settings||D5**H||
|Redundant settings||D9**H||
|Redundant settings||DA**H||
|Communication area setting (refresh setting)||E002H<br>E003H|Section 8.1, QCPU User's Manual<br>(Multiple CPU System)|
|Online module change||E006H||

#### APPX - 4

<!-- page: 528 -->
#### Appendix 2 Upgrade by Function Addition

The CPU module is upgraded when any function is added or specifications are changed.

Therefore, the functions and specifications can be used differ depending on the function version and serial number of

the CPU module.

##### Appendix 2.1 Upgrade of the Basic model QCPU

**(1)** **Specifications comparisons**

**TableAPPX.2 Specifications comparisons**

Standard RAM capacity

CPU shared memory

#### APPX - 5

||First 5 digits|
|---|---|
||**Function version A**|
||**"04121" or earlier**|
|Q00JCPU||
|Q00CPU|64K bytes|
|Q01CPU|64K bytes|
|Q00JCPU||
|Q00CPU||
|Q01CPU||

: Available/supported, : Not available/not supported

<!-- page: 529 -->
APPENDICES

**(2)** **Availability of new functions depending on the versions of the CPU module**

**and GX Developer**

**TableAPPX.3 Availability of new functions depending on the versions of the CPU module and GX Developer**

#### **1** **2** **3** **A** **6** **7** **8**

|Function|Function<br>version|First 5 digits of<br>serial No.|GX Developer|
|---|---|---|---|
|Function block (<br> GX Developer Version 8 Operating Manual (Function<br>Block))|A|"04121"<br>or earlier|Version 8.00A or<br>later|
|Structured text (ST) language (<br> MELSEC-Q/L Programming Manual<br>(Structured Text))||||
|MELSAP3 (<br> MELSEC-Q/L/QnA Programming Manual (SFC))|B|"04122"<br>or later||
|PID operation*1 (<br> MELSEC-Q/L/QnA Programming Manual (PID Control<br>Instructions))||||
|Real number operation*1 (<br> Section 9.12.3)||||
|Interrupt from intelligent function module (<br> Section 6.23)||||
|Initial device value automatic setting (<br> Section 6.26)||||
|Remote password setting (<br> Section 6.19.2)||||
|E-mail parameter (<br> Manual for the module that has the E-mail function)||||
|Online change with a pointer (<br> Section 6.15.2)||||
|Extension of file register R*2 (<br> Section 9.7)|||-|
|Use in multiple CPU systems (<br> QCPU User's Manual (Multiple CPU<br>System))*2|||Version 8.00A or<br>later|
|Online change (multiple blocks) (<br> Section 6.15.2)||||
|Use of CC-Link remote net additional mode (<br> MELSEC-Q CC-Link<br>System Master/Local Module User's Manual)||"06112"<br>or later|Version 8.03D or<br>later|
|Communication with CC-Link IE Controller Network (<br> MELSEC-Q CC-<br>Link IE Controller Network Reference Manual)|-||Version 8.68W or<br>later|

-: Not related to function version, serial No., or GX Developer

*1: When the CPU module instructions supported by GX Developer Version 8 are read by GX Developer Version 7 or earlier, they are
processed as "instruction code error" by the GX Developer.
*2: The Q00JCPU does not support this function.

#### APPX - 6

<!-- page: 530 -->
**(3)** **Differences among the Basic model QCPU models**

**TableAPPX.4 Differences among the Basic model QCPU models**

|Item||||Q00JCPU|Q00CPU|Q01CPU|
|---|---|---|---|---|---|---|
|CPU module||||Integrated type of CPU<br>module, power supply<br>module, and main base<br>unit (5 slots)|CPU module only||
|Main base unit/slim type main base unit||||Unnecessary|Necessary||
|Extension base unit||||Connectable<br>(Cannot be connected to a slim type main base unit.)|||
|Number of extension bases||||Up to 2 bases|Up to 4 bases<br>(Cannot be connected to a slim type main base unit.)||
|Number of mountable modules||||16|24||
|Power supply module<br>Main base unit<br>Slim type main base unit<br>Extension<br>base unit<br>Q52B, Q55B<br>Q63B, Q65B, Q68B, Q68RB,<br>Q612B|||||||
|Power supply module<br>Main base unit<br>Slim type main base unit<br>Extension<br>base unit<br>Q52B, Q55B<br>Q63B, Q65B, Q68B, Q68RB,<br>Q612B|Main base unit|||Unnecessary|Necessary||
|Power supply module<br>Main base unit<br>Slim type main base unit<br>Extension<br>base unit<br>Q52B, Q55B<br>Q63B, Q65B, Q68B, Q68RB,<br>Q612B|Slim type main base unit|||Unnecessary|Necessary||
|Power supply module<br>Main base unit<br>Slim type main base unit<br>Extension<br>base unit<br>Q52B, Q55B<br>Q63B, Q65B, Q68B, Q68RB,<br>Q612B|Extension<br>base unit|Q52B, Q55B||Unnecessary|||
|Power supply module<br>Main base unit<br>Slim type main base unit<br>Extension<br>base unit<br>Q52B, Q55B<br>Q63B, Q65B, Q68B, Q68RB,<br>Q612B|Extension<br>base unit|Q63B, Q65B, Q68B, Q68RB,<br>Q612B||Necessary|||
|Extension cable||||QC05B, QC06B, QC12B, QC30B, QC50B, QC100B|||
|Memory card interface||||None|||
|External interface|||RS-232|Available (transmission speed: 9.6Kbps, 19.2Kbps, 38.4Kbps, 57.6Kbps, 115.2Kbps)|||
|External interface|||USB|None|||
|Processing speed<br>(sequence instruction)|||LD X0|0.20<br>s|0.16<br>s|0.10<br>s|
|Processing speed<br>(sequence instruction)|||MOV D0 D1|0.70<br>s|0.56<br>s|0.35<br>s|
|Program size*1||||8K steps<br>(32K bytes)||14K steps<br>(56K bytes)|
|Memory<br>capacity||Program memory||58K bytes|94K bytes||
|Memory<br>capacity||Standard RAM||-|128K bytes*2||
|Memory<br>capacity||Standard ROM||58K bytes|94K bytes||
|Memory<br>capacity||CPU shared memory*3||None|1K byte (user setting area: 320 words)||
|Number of writes to the standard ROM||||Up to 100,000 times|||
|Device memory capacity||||The number of device points can be changed within the range of 16.4K words.|||
|Number of I/O device points (including remote I/O)||||2048 points|||
|Number of I/O points||||256 points|1024 points||
|File register||||None|Available||
|Serial communication function||||None|Available<br>(RS-232 interface of the CPU module is used.)||

*1: 1 step of the program size is 4 bytes.
*2: The memory capacity of the CPU module of function version A is 64K bytes.
*3: This memory is added to the CPU module of function version B.
Data in the CPU shared memory cannot be latched.
Data in the CPU shared memory will be cleared when the CPU module is powered off and then on or reset.

#### APPX - 7

<!-- page: 531 -->
#### **1** **2** **3** **A** **6** **7** **8**

##### Appendix 2.2 Upgrade of the High Performance model QCPU

**(1)** **Specifications comparisons**

**TableAPPX.5 Specifications comparisons**

APPENDICES

|Specifications||First 5 digits of serial No.||||||
|---|---|---|---|---|---|---|---|
|**Specifications**||**Function version A**||**Function version B**||||
|**Specifications**||**"02091"**<br>**or earlier**|**"02092"**<br>**or later**|**"02112"**<br>**or later**|**"03051"**<br>**or later**|**"04012"**<br>**or later**|**"16021"**<br>**or later**|
|Standard RAM capacity|Q02CPU|64K bytes||||||
|Standard RAM capacity|Q02HCPU|64K bytes||||128K bytes||
|Standard RAM capacity|Q06HCPU|64K bytes||||128K bytes||
|Standard RAM capacity|Q12HCPU|64K bytes|256K bytes|||||
|Standard RAM capacity|Q25HCPU|64K bytes|256K bytes|||||
|CPU shared memory||||||||
|Life extension of SRAM card battery||||||||
|Support of 2M-byte SRAM card||||||||
|Support of 4M-byte SRAM card||||||||

: Available/supported, : Not available/not supported

**(2)** **Availability of new functions depending on the versions of the CPU module**

**and GX Developer**

**TableAPPX.6 Availability of new functions depending on the versions of the CPU module and GX Developer**

|Function|Function<br>version|First 5 digits of<br>serial No.|GX Developer|
|---|---|---|---|
|Automatic write to standard ROM (<br> Section 5.2.7)|A|"02092"<br>or later|Version 6<br>or later|
|External input/output forced on/off (<br> Section 6.11.3)||||
|Remote password setting (<br> Section 6.19.2)||||
|Communication with MELSECNET/H remote I/O network (<br> Section<br>4.2.1)||||
|Use of interrupt modules (<br> Section 9.10)||||
|Use of programming modules (<br> QCPU User's Manual (Hardware<br>Design, Maintenance and Inspection))|||-|
|Use in multiple CPU systems (<br> QCPU User's Manual (Multiple CPU<br>System))|B|"02122"<br>or later|Version 7<br>or later|
|Use of the PC CPU module in multiple CPU systems (<br> QCPU User's<br>Manual (Multiple CPU System))||"03051"<br>or later|Version 7.10L<br>or later|
|High-speed interrupt (<br> Section 6.22)||"04012"<br>or later|Version 8<br>or later|
|Index modification with a device specifying an intelligent function module<br>(<br> Manual for the intelligent function module that can use dedicated<br>instructions)|||-|
|Refresh item selection for the COM instruction (<br> MELSEC-Q/L<br>Programming Manual (Common Instruction))|||-|

(To the next page)

#### APPX - 8

<!-- page: 532 -->
**TableAPPX.6 Availability of new functions depending on the versions of the CPU module and GX Developer (continued)**

|Function|Function<br>version|First 5 digits of<br>serial No.|GX Developer|
|---|---|---|---|
|Online change (files) of SFC program (<br> Section 6.12.2)|B|"04122"<br>or later|Version 8<br>or later|
|File size unit (<br> Section 5.4.4)||||
|Use of CC-Link remote net additional mode (<br> MELSEC-Q CC-Link<br>System Master/Local Module User's Manual))||"05032"<br>or later|Version 8.03D<br>or later|
|Incomplete differentiation PID operation (<br> MELSEC-Q/L/QnA<br>Programming Manual (PID Control Instructions))||||
|High-speed processing of floating-point data comparison instructions|||-|
|Reading of the SFC active step comment (<br> MELSEC-Q/L/QnA<br>Programming Manual (SFC))||"07012"<br>or later|-|
|Detection of errors in the redundant power supply system (<br> Section<br>6.20)||"07032"<br>or later|Version 8.23Z<br>or later|
|Clock data in units of 1/1000 seconds<br>(<br> Section 6.5)|||-|
|Storage of sampling trace files in the standard RAM<br>(<br> Section 6.14)|||Version 8.23Z<br>or later|
|Individual settings of refresh devices in multiple CPU systems (<br> QCPU<br>User's Manual (Multiple CPU System))||||
|Selection of execution of the fall instruction during online change (<br> <br>Section 6.12.3)||"07092"<br>or later|Version 8.27D<br>or later|
|"Block data assurance per station" setting for CC-Link (<br> MELSEC-Q<br>CC-Link System Master/Local Module User's Manual)||"08032"<br>or later|Version 8.32J<br>or later|
|CC-Link parameter setting of up to 8 modules (<br> MELSEC-Q CC-Link<br>System Master/Local Module User's Manual)||||
|Communication with CC-Link IE Controller Network (<br> MELSEC-Q CC-<br>Link IE Controller Network Reference Manual)||"09012"<br>or later|Version 8.45X<br>or later|
|Change of ATA card (<br> QCPU User's Manual (Hardware Design,<br>Maintenance and Inspection))||||
|Support of 4M-byte SRAM card (<br> QCPU User's Manual (Hardware<br>Design, Maintenance and Inspection))||"16021"<br>or later|-|

#### APPX - 9

-: Not related to GX Developer

<!-- page: 533 -->
APPENDICES

##### Appendix 2.3 Upgrade of the Process CPU

**(1)** **Availability of new functions depending on the versions of the CPU module**

**and GX Developer**

**TableAPPX.7 Availability of new functions depending on the versions of the CPU module and GX Developer**

#### **1** **2** **3** **A** **6** **7** **8**

|Function|Function<br>version|First 5 digits of<br>serial No.|GX Developer|
|---|---|---|---|
|Index modification with a device specifying an intelligent function module<br>(<br> Manual for the intelligent function module that can use dedicated<br>instructions)|C|"07032"<br>or later|-|
|Refresh item selection for the COM instruction (<br> MELSEC-Q/L<br>Programming Manual (Common Instruction))||||
|Online change (files) of SFC program (<br> Section 6.12.2)|||Version 8<br>(Version 8.22Y or<br>earlier)|
|File size unit (<br> Section 5.4.4)||||
|Use of CC-Link remote net additional mode (<br> MELSEC-Q CC-Link<br>System Master/Local Module User's Manual)||||
|Memory check function (<br> Section 6.26)|||Version 8.23Z<br>or later|
|Reading of the SFC active step comment (<br> MELSEC-Q/L/QnA<br>Programming Manual (SFC))|||-|
|Detection of errors in the redundant power supply system (<br> Section<br>6.20)|||Version 8.23Z<br>or later|
|Clock data in units of 1/1000 seconds<br>(<br> Section 6.5)|||-|
|Storage of sampling trace files in standard RAM<br>(<br> Section 6.14)|||Version 8.23Z<br>or later|
|Individual settings of refresh devices in multiple CPU systems (<br> QCPU<br>User's Manual (Multiple CPU System))||||
|Selection of execution of the fall instruction during online change (<br> <br>Section 6.12.3)||"07092"<br>or later|Version 8.27D<br>or later|
|"Block data assurance per station" setting for CC-Link (<br> MELSEC-Q<br>CC-Link System Master/Local Module User's Manual)||"08032"<br>or later|Version 8.32J<br>or later|
|CC-Link parameter setting of up to 8 modules (<br> MELSEC-Q CC-Link<br>System Master/Local Module User's Manual)||||
|Communication with CC-Link IE Controller Network (<br> MELSEC-Q CC-<br>Link IE Controller Network Reference Manual)||"10042"<br>or later|Version 8.68W<br>or later|
|Support of 4M-byte SRAM card (<br> QCPU User's Manual (Hardware<br>Design, Maintenance and Inspection))||"16021"<br>or later|-|

-: Not related to GX Developer

#### APPX - 10

<!-- page: 534 -->
##### Appendix 2.4 Upgrade of the Redundant CPU

**(1)** **Availability of new functions depending on the versions of the CPU module**

**and GX Developer**

**TableAPPX.8 Availability of new functions depending on the versions of the CPU module and GX Developer**

**Function**

Programming Manual (SFC))

Selection of execution of the fall instruction during online change (

Section 6.12.3)

**GX Developer**

Version 8.23Z

or later

Version 8.27D

or later

Version 8.45X

or later

Version 8.58L

or later

Version 8.68W

or later

System))

System Master/Local Module User's Manual)

Link IE Controller Network Reference Manual)

Design, Maintenance and Inspection))

#### APPX - 11

|Function<br>version|First 5 digits of<br>serial No.|
|---|---|
|D|"07032"<br>or later|
|D|"07092"<br>or later|
|D|"09012"<br>or later|
|D|"09102"<br>or later|
|D|"10042"<br>or later|
|D|"16021"<br>or later|

-: Not related to GX Developer

<!-- page: 535 -->
APPENDICES

#### Appendix 3 Device Point Assignment Sheet

**(1)** **For the Basic model QCPU**

**TableAPPX.9 Device point assignment sheet**

|Device name|Sym-<br>bol|Num<br>eric<br>nota-<br>tion|Number of device points *2||Restriction check||
|---|---|---|---|---|---|---|
|**Device name**|**Sym-**<br>**bol**|**Num**<br>**eric**<br>**nota-**<br>**tion**|**Points**|**Range**|**Size (words) *3**|**Points (bits)*2**|
|Input relay*1|X|16|2K (2048)|X0000 to 07FF|/16<br>128|1<br>2048|
|Output relay*1|Y|16|2K (2048)|Y0000 to 07FF|/16<br>128|1<br>2048|
|Internal relay|M|10|K (   )|M0 to|/16|1|
|Latch relay|L|10|K (   )|L0 to|/16|1|
|Link relay|B|16|K (   )|B0000 to|/16|1|
|Annunciator|F|10|K (   )|F0 to|/16|1|
|Link special relay*1|SB|16|1K (1024)|SB0000 to 03FF|/16<br>64|1<br>1024|
|Edge relay|V|10|K (   )|V0 to|/16|1|
|Step relay*1|S|10|2K (2048)|S0 to 2047|/16<br>128|1<br>2048|
|Timer|T|10|K (   )|T0 to|18<br>16|2|
|Retentive timer|ST|10|K (   )|ST0 to|18<br>16|2|
|Counter|C|10|K (   )|C0 to|18<br>16|2|
|Data register|D|10|K (   )|D0 to|1|-|
|Link register|W|16|K (   )|W0000 to|1|-|
|Link special register*1|SW|16|1K (1024)|SW0000 to 03FF|1<br>1024|-|
|Total|||||(16704 or less)||

*1: The points are fixed for the system. (Cannot be changed)
*2: Up to 32K points can be set for each device.
*3: Enter the values multiplied (or divided) by the number shown in the Size (words) column.

#### APPX - 12

#### **1** **2** **3** **A** **6** **7** **8**

<!-- page: 536 -->
**(2)** **For the High Performance model QCPU, Process CPU, and Redundant CPU**

**TableAPPX.10 Device point assignment sheet**

|Device name|Sym-<br>bol|Num<br>eric<br>nota-<br>tion|Number of device points *2||Restriction check||
|---|---|---|---|---|---|---|
|**Device name**|**Sym-**<br>**bol**|**Num**<br>**eric**<br>**nota-**<br>**tion**|**Points**|**Range**|**Size (words)*3**|**Points (bits)*2**|
|Input relay*1|X|16|8K (8192)|X0000 to 1FFF|/16<br>512|1<br>8192|
|Output relay*1|Y|16|8K (8192)|Y0000 to 1FFF|/16<br>512|1<br>8192|
|Internal relay|M|10|K (   )|M0 to|/16|1|
|Latch relay|L|10|K (   )|L0 to|/16|1|
|Link relay|B|16|K (   )|B0000 to|/16|1|
|Annunciator|F|10|K (   )|F0 to|/16|1|
|Link special relay*1|SB|16|2K (2048)|SB0000 to 07FF|/16<br>128|1<br>2048|
|Edge relay|V|10|K (   )|V0 to|/16|1|
|Step relay*1|S|10|8K (8192)|S0 to 8191|/16<br>512|1<br>8192|
|Timer|T|10|K (   )|T0 to|18<br>16|2|
|Retentive timer|ST|10|K (   )|ST0 to|18<br>16|2|
|Counter|C|10|K (   )|C0 to|18<br>16|2|
|Data register|D|10|K (   )|D0 to|1|-|
|Link register|W|16|K (   )|W0000 to|1|-|
|Link special register*1|SW|16|2K (2048)|SW0000 to 07FF|1<br>2048|-|
|Total|||||(29696 or less)|(65536 or less)|

*1: The points are fixed for the system. (Cannot be changed)
*2: Up to 32K points can be set for each device.
*3: Enter the values multiplied (or divided) by the number shown in the Size (words) column.

#### APPX - 13

<!-- page: 537 -->
I
INDEX - 1
INDEX
[A]
A series power supply module . . . . . . . . . . . . . . A-24
A5B . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
A6B . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Accuracy of scan time . . . . . . . . . . . . . . . . . . . . 2-28
Acknowledge XY assignment . . . . . . . . . . . 8-12,8-24
Annunciator (F)
Processing after annunciator off . . . . . . . . . . . 9-18
Processing after annunciator on . . . . . . . . . . . 9-16
AnS series power supply module . . . . . . . . . . . . A-24
AnS series special function module. . . . . . . . . . . 7-10
Auto mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4-1
[B]
B (Link relay) . . . . . . . . . . . . . . . . . . . . . . . . . . 9-21
Base unit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-23
Basic model QCPU . . . . . . . . . . . . . . . . . . . . . . A-23
BCD (Binary-coded decimal) . . . . . . . . . . . . . . . 2-47
BIN (Binary code) . . . . . . . . . . . . . . . . . . . . . . . 2-45
BL (SFC block device). . . . . . . . . . . . . . . . . . . . 9-93
Boot file setting. . . . . . . . . . . . . . . . . . . . . . . . . . 5-9
Boot operation . . . . . . . . . . . . . . . . . . . . . . . . . . 5-9
[C]
C (Counter) . . . . . . . . . . . . . . . . . . . . . . . . . . . 9-34
CC-Link . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Changing the program execution type . . . . . . . . . 2-40
Character string . . . . . . . . . . . . . . . . . . . . . . . . 9-98
Character string data. . . . . . . . . . . . . . . . . . . . . 2-51
Checking the serial number . . . . . . . . . . . . . . . . 1-19
Clearing
Clearing data in the latch relay . . . . . . . . . . . . 9-12
Clearing local device data. . . . . . . . . . . . . . . 9-109
Clearing the counter value . . . . . . . . . . . . . . . 9-35
Clearing the error history data . . . . . . . . . . . . 6-106
Clearing the file register data. . . . . . . . . . . . . . 9-65
Clearing the retentive timer value. . . . . . . . . . . 9-27
Remote latch clear . . . . . . . . . . . . . . . . . . . . . 6-29
Clock function. . . . . . . . . . . . . . . . . . . . . . . . . . 6-14
Common pointer . . . . . . . . . . . . . . . . . . . . . . . . 9-81
Constant scan . . . . . . . . . . . . . . . . . . . . . . . . . . 6-4
Control system . . . . . . . . . . . . . . . . . . . . . . . . . A-23
Counter (C)
Counting. . . . . . . . . . . . . . . . . . . . . . . . . . . . 9-34
Resetting the counter . . . . . . . . . . . . . . . . . . . 9-35
Cyclic transmission area device . . . . . . . . . . . . . 9-56
[D]
D (Data register) . . . . . . . . . . . . . . . . . . . . . . . . 9-40
Data clear processing . . . . . . . . . . . . . . . . . . . . . 3-7
Data register (D) . . . . . . . . . . . . . . . . . . . . . . . . 9-40
Debug function from multiple GX Developers . . . . 6-87
Decimal constant (K) . . . . . . . . . . . . . . . . . . . . . 9-96
Detail mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4-1
Device list . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9-1
Device point assignment sheet. . . . . . . . . . APPX-12
Device setting. . . . . . . . . . . . . . . . . . . . . . . 8-6,8-19
Direct mode . . . . . . . . . . . . . . . . . . . . . . . . . . . 3-14
Duty. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9-37
[E]
E (Real number) . . . . . . . . . . . . . . . . . . . . . . . . 9-97
Edge relay (V). . . . . . . . . . . . . . . . . . . . . . . . . . 9-20
END processing . . . . . . . . . . . . . . . . . . . . . . . . . 3-3
Error
Error clear . . . . . . . . . . . . . . . . . . . . . . . . . . 6-104
Error time output mode setting. . . . . . . . . . . . . 6-34
LEDs indicating errors . . . . . . . . . . . . . . . . . 6-103
Operating mode when there is
an error. . . . . . . . . . . . . . . . . . . 8-5,8-17,APPX-2
Error history . . . . . . . . . . . . . . . . . . . . . . . . . . 6-105
Ethernet. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Execution time measurement . . . . . . . . . . . . . . . 6-65
Extension base unit. . . . . . . . . . . . . . . . . . . . . . A-23
Extension cable . . . . . . . . . . . . . . . . . . . . . . . . A-24
[F]
F (Annunciator). . . . . . . . . . . . . . . . . . . . . . . . . 9-14
FD (Function register) . . . . . . . . . . . . . . . . . . . . 9-45
File . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5-41
File register
Accesses available for the file register . . . . . . . 9-66
Block switching method . . . . . . . . . . . . . . . . . 9-73
Clearing the file register data. . . . . . . . . . . . . . 9-65
Serial number access method . . . . . . . . . . . . . 9-73
File usability setting. . . . . . . . . . . . . . . . . . . . . . 2-16
Fixed scan execution type program. . . . . . . . . . . 2-36
Function devices (FX, FY, FD) . . . . . . . . . . . . . . 9-44
Function list . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6-1
FX (Function input) . . . . . . . . . . . . . . . . . . . . . . 9-44
FY (Function output) . . . . . . . . . . . . . . . . . . . . . 9-45
[G]
Global device . . . . . . . . . . . . . . . . . . . . . . . . . . 9-99
GOT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
GX Developer. . . . . . . . . . . . . . . . . . . . . . . . . . A-24
[H]
H (Hexadecimal constant) . . . . . . . . . . . . . . . . . 9-96
H/W error time PLC operation mode . . . . . . . . . . 6-35
Hardware check . . . . . . . . . . . . . . . . . . . . 11-2,11-8
HEX (Hexadecimal). . . . . . . . . . . . . . . . . . . . . . 2-46
Hexadecimal constant (H) . . . . . . . . . . . . . . . . . 9-96
High Performance model QCPU . . . . . . . . . . . . . A-23
High speed buffer transfer . . . . . . . . . . . . . . . . 6-127
High speed I/O refresh. . . . . . . . . . . . . . . . . . . 6-127
High speed interrupt function . . . . . . . . . . . . . . 6-125
High-speed timer (T) . . . . . . . . . . . . . . . . . . . . . 9-26

<!-- page: 538 -->
**[I]**

I (Interrupt pointer) . . . . . . . . . . . . . . . . . . . . . . .9-84
I/O assignment . . . . . . . . . . . . . . . . . . . . . . . . . .4-8
I/O assignment on remote stations. . . . . . . . . . . . .4-6
I/O No. specification device (U) . . . . . . . . . . . . . .9-94
I/O number . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4-1
I/O number assignment . . . . . . . . . . . . . . . . . . . .4-1
I/O processing and response delay . . . . . . . . . . . .3-9
I/O refresh setting . . . . . . . . . . . . . . . . . . . . . . .2-17
I/O response time. . . . . . . . . . . . . . . . . . . . . . . .6-32
Index register (Z)

Restoring the index register data . . . . . . . . . . .9-60
Saving the index register data . . . . . . . . . . . . .9-60
Initial device value . . . . . . . . . . . . . . . . . . . . . .6-144
Initial execution monitoring time. . . . . . . . . . . . . .2-21
Initial processing . . . . . . . . . . . . . . . . . . . . . . . . .3-1
Initial setting . . . . . . . . . . . . . . . . . . . . . . . . . . . .7-2
Input (X) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .9-8
Intelligent function module

Intelligent function module dedicated
instructions. . . . . . . . . . . . . . . . . . . . . . . . . . . .7-8
Intelligent function module device . . . . . . . . . . .9-53
Intelligent function module switch setting . . . . . .6-36
Interrupt from intelligent function module . . . . .6-134
Intelligent function module setting . .8-3,8-15,APPX-1
Internal operation processing . . . . . . . . . . . . . . .2-50
Internal relay (M) . . . . . . . . . . . . . . . . . . . . . . . .9-11
Internal system device . . . . . . . . . . . . . . . . . . . .9-44
Internal user device . . . . . . . . . . . . . . . . . . . . . . .9-5
Interrupt

High-speed interrupt . . . . . . . . . . . . . . . . . . .6-125
Interrupt caused by an error . . . . . . . . . . . . . . .9-85
Interrupt counter . . . . . . . . . . . . . . . . . . . . . . .9-38
Interrupt counter start No. . . . . . . . . . . . . . . . .9-38
Interrupt from intelligent function module . . . . .6-134
Interrupt module . . . . . . . . . . . . . . . . . . . . . . .6-32
Interrupt pointer (I) . . . . . . . . . . . . . . . . . . . . .9-84
Interrupt pointer setting . . . . . . . .8-3,8-15,APPX-1
Interrupt program . . . . . . . . . . . . . . . . . . . . . . .2-6
Interrupt program monitor list . . . . . . . . . . . . . .6-69
List of interrupt factors . . . . . . . . . . . . . . . . . . .9-86
Interrupt program/Fixed scan program
setting. . . . . . . . . . . . . . . . . . . . . . . . . . . . .8-4,8-15

**[J]**

J (Network No. specification device). . . . . . . . . . .9-93
J\ (Link direct device) . . . . . . . . . . . . . . . . . .9-49

**[K]**

K (Decimal constant) . . . . . . . . . . . . . . . . . . . . .9-96

**[L]**

L (Latch relay) . . . . . . . . . . . . . . . . . . . . . . . . . .9-12
Ladder mode . . . . . . . . . . . . . . . . . . . . . . . .2-2,6-54
Latch . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .6-8
Latch clear . . . . . . . . . . . . . . . . . . . . . . . . . . . . .3-8
Latch clear operation enable range
(Latch (1) start/end) . . . . . . . . . . . . . . . . . . . . . . .3-8
Latch function . . . . . . . . . . . . . . . . . . . . . . . . . . .6-8
Latch relay (L) . . . . . . . . . . . . . . . . . . . . . . . . . .9-12

#### INDEX - 2

LED

LED indication . . . . . . . . . . . . . . . . . . . . . . .6-120
Link direct device . . . . . . . . . . . . . . . . . . . . . . . .9-49
Link register (W). . . . . . . . . . . . . . . . . . . . . . . . .9-41
Link relay (B) . . . . . . . . . . . . . . . . . . . . . . . . . . .9-21
Link special register (SW) . . . . . . . . . . . . . . . . . .9-43
Link special relay (SB) . . . . . . . . . . . . . . . . . . . .9-23
List mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .2-2
Local device . . . . . . . . . . . . . . . . . . . . . . . . . .9-100

Clearing local device data . . . . . . . . . . . . . . .9-109
Local device monitor . . . . . . . . . . . . . . . . . . . .6-45
Local pointer . . . . . . . . . . . . . . . . . . . . . . . . . . .9-79
Low-speed END processing . . . . . . . . . . . . . . . .2-27
Low-speed execution monitoring time. . . . . . . . . .2-30
Low-speed execution type program . . . . . . . . . . .2-23
Low-speed program execution time . . . . . . . . . . .2-26
Low-speed scan time . . . . . . . . . . . . . . . . . . . . .2-28
Low-speed timer (T) . . . . . . . . . . . . . . . . . . . . . .9-26

**[M]**

M (Internal relay) . . . . . . . . . . . . . . . . . . . . . . . .9-11
Macro instruction argument device (VD) . . . . . . . .9-95
Main base unit . . . . . . . . . . . . . . . . . . . . . . . . . A-23
Main routine program . . . . . . . . . . . . . . . . . . . . . .2-4
MELSECNET/H . . . . . . . . . . . . . . . . . . . . . . . . A-24
Memory capacities of files . . . . . . . . . . . . . . . . . .5-45
Memory check function . . . . . . . . . . . . . . . . . . .6-149
Memory composition . . . . . . . . . . . . . . . . . . . . .5-13
Module service interval read . . . . . . . . . . . . . . .6-143
Module service interval time . . . . . . . . . . . . . . .6-143
Module synchronization . . . . . . . . . . . . .8-3,APPX-1
Momentary power failure. . . . . . . . . . . . . . . . . . . .3-6
Monitor . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .6-38
Monitor condition setting . . . . . . . . . . . . . . . . . . .6-39
Motion CPU. . . . . . . . . . . . . . . . . . . . . . . . . . . A-23
Multiple CPU settings . . . . . . . . . . . . . . . . . . . . .8-25

**[N]**

N (Nesting) . . . . . . . . . . . . . . . . . . . . . . . . . . . .9-77
Nesting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .9-77
Network No. specification device (J). . . . . . . . . . .9-93
Network parameters . . . . . . . . . . . . . . . . . . . . . .8-29

**[O]**

Online change

Online change (files) . . . . . . . . . . . . . . . . . . . .6-58
Online change (ladder mode) . . . . . . . . . . . . . .6-54
Online change from multiple GX Developers . . . . .6-89
Output mode at STOP to RUN. . . . . . . . . . . . . . .6-12

**[P]**

P (Pointer). . . . . . . . . . . . . . . . . . . . . . . . . . . . .9-78
Parameters

Network parameters . . . . . . . . . . . . . . . . . . . .8-29
PLC parameters . . . . . . . . . . . . . . . . . . . . . . . .8-2
Redundant parameters . . . . . . . . . . . . . . . . . .8-27
PC CPU module. . . . . . . . . . . . . . . . . . . . . . . . A-23
PLC file setting. . . . . . . . . . . . . . . . . . . . . . 8-4,8-16
PLC name setting. . . . . . . . . . . . . . . . . . . . 8-2,8-14

<!-- page: 539 -->
PLC parameters . . . . . . . . . . . . . . . . . . . . . . . . . 8-2
PLC RAS setting (1) . . . . . . . . . . . . . . . . . . . . . 8-17
PLC RAS setting (2) . . . . . . . . . . . . . . . . . . . . . 8-18
Pointer

Common pointer . . . . . . . . . . . . . . . . . . . . . . 9-81
Interrupt pointer . . . . . . . . . . . . . . . . . . . . . . . 9-84
Local pointer . . . . . . . . . . . . . . . . . . . . . . . . . 9-79
Points occupied by empty slot . . . . . . . . . . . 8-4,8-15
Procedure

Procedure before boot operation . . . . . . . . . . . 5-35
Procedure for writing a program. . . . . . . . 5-10,5-27
Process CPU . . . . . . . . . . . . . . . . . . . . . . . . . . A-23
Processing time . . . . . . . . . . . . . . . . . . . . . . . 6-129
Program monitor list . . . . . . . . . . . . . . . . . . . . . 6-65
Program setting . . . . . . . . . . . . . . . . . . . . . . . . 8-20
Protection

Remote password . . . . . . . . . . . . . . . . . . . . 6-110

**[Q]**

Q series power supply module . . . . . . . . . . . . . . A-24
Q3B . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Q3DB . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Q3RB . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Q3SB . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Q5B . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Q6B . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Q6RB . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
Q6WRB . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
QA1S5B . . . . . . . . . . . . . . . . . . . . . . . .A-23,A-24
QA1S6ADP . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
QA1S6ADP+A1S5B/A1S6B . . . . . . . . . . . . . A-24
QA1S6B . . . . . . . . . . . . . . . . . . . . . . . .A-23,A-24
QA6ADP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
QA6ADP+A5B/A6B . . . . . . . . . . . . . . . . . . . A-24
QA6B . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-24
QI60 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9-86
Qn(H)CPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-23
QnHCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-23
QnPHCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-23
QnPRHCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . A-23

**[R]**

R (File register). . . . . . . . . . . . . . . . . . . . . . . . . 9-64
Redundant base unit . . . . . . . . . . . . . . . . . . . . . A-23
Redundant CPU . . . . . . . . . . . . . . . . . . . . . . . . A-23
Redundant parameters . . . . . . . . . . . . . . . . . . . 8-27
Redundant power extension base unit. . . . . . . . . A-23
Redundant power main base unit . . . . . . . . . . . . A-23
Redundant power supply base unit . . . . . . . . . . . A-23
Redundant type extension base unit . . . . . . . . . . A-23
Refresh mode. . . . . . . . . . . . . . . . . . . . . . . . . . 3-10
Remote latch clear . . . . . . . . . . . . . . . . . . . . . . 6-29
Remote operation . . . . . . . . . . . . . . . . . . . . . . . 6-19
Remote password . . . . . . . . . . . . . . . . . . . . . . 6-110
Remote PAUSE . . . . . . . . . . . . . . . . . . . . . . . . 6-22
Remote RESET . . . . . . . . . . . . . . . . . . . . . . . . 6-25
Remote RUN/STOP . . . . . . . . . . . . . . . . . . . . . 6-19
RUN status. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3-4

**[S]**

S (Step relay) . . . . . . . . . . . . . . . . . . . . . . . . . . 9-24
Sampling trace . . . . . . . . . . . . . . . . . . . . . . . . . 6-74
SB (Link special relay) . . . . . . . . . . . . . . . . . . . . 9-23
Scan execution type program . . . . . . . . . . . . . . . 2-22
Scan time measurement . . . . . . . . . . . . . . . . . . 6-70
SD (Special register) . . . . . . . . . . . . . . . . . . . . . 9-48
Self-diagnostic function . . . . . . . . . . . . . . . . . . . 6-93
Serial communication function . . . . . . . . . . . . . 6-135
Serial setting. . . . . . . . . . . . . . . . . . . . . . . . . . . 8-11
Service processing time . . . . . . . . . . . . . . . . . . 10-13
Setting in GX Configurator . . . . . . . . . . . . . . . . . . 7-2
SFC block device (BL) . . . . . . . . . . . . . . . . . . . . 9-93
SFC setting . . . . . . . . . . . . . . . . . . . . . . . . 8-8,8-22
SFC transition device (TR) . . . . . . . . . . . . . . . . . 9-93
Simultaneous monitoring function from
multiple GX Developers . . . . . . . . . . . . . . . . . . . 6-87
Size (file capacity) . . . . . . . . . . . . . . . . . . . . . . . 5-45
Slim type main base unit . . . . . . . . . . . . . . . . . . A-23
Slim type power supply module . . . . . . . . . . . . . A-24
SM (Special relay). . . . . . . . . . . . . . . . . . . . . . . 9-47
Special register (SD) . . . . . . . . . . . . . . . . . . . . . 9-48
Special relay (SM). . . . . . . . . . . . . . . . . . . . . . . 9-47
ST (Retentive timer) . . . . . . . . . . . . . . . . . . . . . 9-27
Standard RAM . . . . . . . . . . . . . . . . . . . . . . . . . 5-20
Standard ROM . . . . . . . . . . . . . . . . . . . . . . 5-6,5-19
Standby system . . . . . . . . . . . . . . . . . . . . . . . . A-23
Stand-by type program . . . . . . . . . . . . . . . . . . . 2-31
Step relay (S) . . . . . . . . . . . . . . . . . . . . . . . . . . 9-24
Subroutine program. . . . . . . . . . . . . . . . . . . . . . . 2-5
SW (Link special register) . . . . . . . . . . . . . . . . . 9-43
Switch setting

Intelligent function module switch setting . . . . . 6-36
System A . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-23
System B . . . . . . . . . . . . . . . . . . . . . . . . . . . . . A-23
System interrupt settings . . . . . . . . . . . . . . . . . . . 8-4
System protection . . . . . . . . . . . . . . . . . . . . . . 6-107

**[T]**

T (Timer) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9-25
Timer (T)

Accuracy . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9-29
Processing . . . . . . . . . . . . . . . . . . . . . . . . . . 9-28
Timer limit setting . . . . . . . . . . . . . . . . . . . . 8-3,8-15
TR (SFC transition device) . . . . . . . . . . . . . . . . . 9-93
Tracking cable . . . . . . . . . . . . . . . . . . . . . . . . . A-24

**[U]**

U (I/O No. specification device). . . . . . . . . . . . . . 9-94
U3En\G (Cyclic transmission area device). . . . . 9-56
Units . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5-48
Units of file sizes . . . . . . . . . . . . . . . . . . . . . . . . 5-48
U\G (Intelligent function module device) . . . . . 9-53
Upgrade by function addition

Upgrade of the Basic model QCPU . . . . . . APPX-5
Upgrade of the High Performance model
QCPU. . . . . . . . . . . . . . . . . . . . . . . . . . . APPX-8
Upgrade of the Process CPU . . . . . . . . . APPX-10
Upgrade of the Redundant CPU . . . . . . . APPX-11
User setting system area . . . . . . . . . . . . . . . 5-4,5-17

#### INDEX - 3

#### **I**

<!-- page: 540 -->
**[V]**

V (Edge relay) . . . . . . . . . . . . . . . . . . . . . . . . . .9-20
VD (Macro instruction argument device) . . . . . . . .9-95

**[W]**

W (Link register) . . . . . . . . . . . . . . . . . . . . . . . .9-41
Watchdog timer (WDT) . . . . . . . . . . . . . . . . . . . .6-91
WDT (Watchdog timer) . . . . . . . . . . . . . . . . . . . .6-91
WDT setting . . . . . . . . . . . . . . . . . . . . . . . . . . .6-91
Write to PLC (Flash ROM) . . . . . . . . . . . . . . . . .5-28
Writing

Writing data to the memory card . . . . . . . . . . . .5-24
Writing data to the program memory . . . . . .5-5,5-18
Writing data to the standard RAM . . . . . . . .5-8,5-21
Writing data to the standard ROM . . . . . . . .5-6,5-19

**[X]**

X (Input) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .9-8

**[Y]**

Y (Output) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .9-10

**[Z]**

Z (Index register) . . . . . . . . . . . . . . . . . . . . . . . .9-57
ZR (Serial number access method of file register)

. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .9-73

#### INDEX - 4

<!-- page: 541 -->
#### **WARRANTY**

Please confirm the following product warranty details before using this product.
**1. Gratis Warranty Term and Gratis Warranty Range**
If any faults or defects (hereinafter "Failure") found to be the responsibility of Mitsubishi occurs during use of the product
within the gratis warranty term, the product shall be repaired at no cost via the sales representative or Mitsubishi Service
Company.
However, if repairs are required onsite at domestic or overseas location, expenses to send an engineer will be solely at
the customer's discretion. Mitsubishi shall not be held responsible for any re-commissioning, maintenance, or testing
on-site that involves replacement of the failed module.

[Gratis Warranty Term]
The gratis warranty term of the product shall be for one year after the date of purchase or delivery to a designated place.
Note that after manufacture and shipment from Mitsubishi, the maximum distribution period shall be six (6) months, and
the longest gratis warranty term after manufacturing shall be eighteen (18) months. The gratis warranty term of repair
parts shall not exceed the gratis warranty term before repairs.

[Gratis Warranty Range]

(1) The range shall be limited to normal use within the usage state, usage methods and usage environment, etc., which

follow the conditions and precautions, etc., given in the instruction manual, user's manual and caution labels on the
product.
(2) Even within the gratis warranty term, repairs shall be charged for in the following cases.

1. Failure occurring from inappropriate storage or handling, carelessness or negligence by the user. Failure caused
by the user's hardware or software design.
2. Failure caused by unapproved modifications, etc., to the product by the user.
3. When the Mitsubishi product is assembled into a user's device, Failure that could have been avoided if functions
or structures, judged as necessary in the legal safety measures the user's device is subject to or as necessary by
industry standards, had been provided.
4. Failure that could have been avoided if consumable parts (battery, backlight, fuse, etc.) designated in the
instruction manual had been correctly serviced or replaced.
5. Failure caused by external irresistible forces such as fires or abnormal voltages, and Failure caused by force
majeure such as earthquakes, lightning, wind and water damage.
6. Failure caused by reasons unpredictable by scientific technology standards at time of shipment from Mitsubishi.
7. Any other failure found not to be the responsibility of Mitsubishi or that admitted not to be so by the user.
**2. Onerous repair term after discontinuation of production**
(1) Mitsubishi shall accept onerous product repairs for seven (7) years after production of the product is discontinued.

Discontinuation of production shall be notified with Mitsubishi Technical Bulletins, etc.
(2) Product supply (including repair parts) is not available after production is discontinued.
**3. Overseas service**
Overseas, repairs shall be accepted by Mitsubishi's local overseas FA Center. Note that the repair conditions at each FA
Center may differ.
**4. Exclusion of loss in opportunity and secondary loss from warranty liability**
Regardless of the gratis warranty term, Mitsubishi shall not be liable for compensation to:

(1) Damages caused by any cause found not to be the responsibility of Mitsubishi.
(2) Loss in opportunity, lost profits incurred to the user by Failures of Mitsubishi products.
(3) Special damages and secondary damages whether foreseeable or not, compensation for accidents, and

compensation for damages to products other than Mitsubishi products.
(4) Replacement by the user, maintenance of on-site equipment, start-up test run and other tasks.
**5. Changes in product specifications**
The specifications given in the catalogs, manuals or technical documents are subject to change without prior notice.

<!-- page: 542 -->
Microsoft and Windows are either registered trademarks or trademarks of Microsoft Corporation in the United States and/or

other countries.

The company names, system names and product names mentioned in this manual are either

registered trademarks or trademarks of their respective companies.

In some cases, trademark symbols such as '™' or '®' are not specified in this manual.

SH(NA)-080808ENG-M

<!-- page: 543 -->


<!-- page: 544 -->
SH(NA)-080808ENG-M(1904)MEE
MODEL: QNCPU-U-KP-E
MODEL CODE: 13JZ28

HEAD OFFICE : TOKYO BUILDING, 2-7-3 MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310, JAPAN

NAGOYA WORKS : 1-14, YADA-MINAMI 5-CHOME, HIGASHI-KU, NAGOYA, JAPAN

When exported from Japan, this manual does not require application to the
Ministry of Economy, Trade and Industry for service transaction permission.

Specifications subject to change without notice.
