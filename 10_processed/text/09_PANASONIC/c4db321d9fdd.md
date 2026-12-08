---
doc_id: c4db321d9fdd
source: 00_raw/09_PANASONIC/mn_fp0r_analog_io_unit_user_pid_en_c4b4fe15b72a.pdf
pages: 100
---

<!-- page: 1 -->
PROGRAMMABLE CONTROLLER
###### FP0R Analog I/O Unit
##### User's Manual

[Applicable Models]

・FP0R Analog Input Unit

・FP0R Analog Output Unit

・FP0R Analog I/O Unit

WUME-FP0RAIO-05

2025.7 industry.panasonic.com/

<!-- page: 2 -->
**Safety Precautions**

Observe the following notices to ensure personal safety or to prevent accidents.
To ensure that you use this product correctly, read this User’s Manual thoroughly before use.
Make sure that you fully understand the product and information on safety.
This manual uses two safety flags to indicate different levels of danger.

**WARNING**
**If critical situations that could lead to user’s death or serious injury is assumed by**
**mishandling of the product.**
-Always take precautions to ensure the overall safety of your system, so that the whole
system remains safe in the event of failure of this product or other external factor.
-Do not use this product in areas with inflammable gas. It could lead to an explosion.
-Exposing this product to excessive heat or open flames could cause damage to the lithium
battery or other electronic parts.

**CAUTION**
**If critical situations that could lead to user’s injury or only property damage is**
**assumed by mishandling of the product.**
-To prevent excessive exothermic heat or smoke generation, use this product at the values
less than the maximum of the characteristics and performance that are assured in these
specifications.
-Do not dismantle or remodel the product. It could cause excessive exothermic heat or smoke
generation.
-Do not touch the terminal while turning on electricity. It could lead to an electric shock.
-Use the external devices to function the emergency stop and interlock circuit.
-Connect the wires or connectors securely.
The loose connection could cause excessive exothermic heat or smoke generation.
-Do not allow foreign matters such as liquid, flammable materials, metals to go into the inside
of the product. It could cause excessive exothermic heat or smoke generation.
-Do not undertake construction (such as connection and disconnection) while the power
supply is on. It could lead to an electric shock.
**Copyright / Trademarks**

-This manual and its contents are copyrighted.
-You may not copy this manual, in whole or part, without written consent of Panasonic
Industry Co., Ltd.
-Windows is a registered trademark of Microsoft Corporation in the United States and other
countries.
-All other company names and product names are trademarks or registered trademarks of
their respective owners.

PLC_ORG

<!-- page: 3 -->
**Introduction**

Thank you for buying a Panasonic product. Before you use the product, please carefully read
the installation instructions and the user’s manual, and understand their contents in detail to
use the product properly.

**Types of Manual**

- There are different types of user’s manual related to the FP0R analog input/output unit, as
listed below. Please refer to a relevant manual for the unit and purpose of your use.

- The manuals can be downloaded on our website:
https://industry.panasonic.com/global/en/downloads/?tab=manual.

|Unit name or purpose of use|Manual name|Manual code|
|---|---|---|
|FP0R Control Unit<br>FP0R Expansion I/O Unit|FP0R User's Manual|WUME-FP0R|
|FP0R Control Unit<br>FP0R Expansion I/O Unit|FP0R series Programming Manual|WUME-FP0RPGR|
|FP0H Control Unit|FP0H User's Manual (Basic)|WUME-FP0HBAS|
|FP0H Control Unit|FP0H series Programming Manual|WUME-FP0HPGR|
|FP0R Analog Input Unit|FP0R Analog I/O Unit User's Manual|WUME-FP0RAIO|
|FP0R Analog Output Unit|||
|FP0R Analog I/O Unit|||

**Abbreviated Notation of Products**

The following abbreviations are used in this manual.

|Specifications|Connection type|Product no.|Abbreviation 1|Abbreviation 2|
|---|---|---|---|---|
|4-ch input|Screw terminal block|AFP0RAD4|AFP0RAD4(U)|AD4|
|4-ch input|Push-in terminal block|AFP0RAD4U|||
|8-ch input|Screw terminal block|AFP0RAD8|AFP0RAD8(U)|AD8|
|8-ch input|Push-in terminal block|AFP0RAD8U|||
|4-ch output|Screw terminal block|AFP0RDA4|AFP0RDA4(U)|DA4|
|4-ch output|Push-in terminal block|AFP0RDA4U|||
|2-ch Input, 1-ch<br>output|Screw terminal block|AFP0RA21|AFP0RA21(U)|A21|
|2-ch Input, 1-ch<br>output|Push-in terminal block|AFP0RA21U|||
|4-ch Input, 2-ch<br>output|Screw terminal block|AFP0RA42|AFP0RA42(U)|A42|
|4-ch Input, 2-ch<br>output|Push-in terminal block|AFP0RA42U|||

<!-- page: 4 -->
**Table** of Contents

**Table of Contents**

**1.** **Unit Functions and Restrictions ........................................... 1-1**

1.1 Unit Functions and How They Work ...................................................... 1-2

1.1.1 Functions of Unit ..................................................................................... 1-2

1.1.2 Unit Type ................................................................................................. 1-2

1.1.3 Restrictions on Units Combination .......................................................... 1-2

**2.** **Names and Functions of Parts ........................................... 2-1**

2.1 Analog Input Unit [AFP0RAD4(U)/AD8(U)] ............................................ 2-2

2.1.1 Names and Functions of Parts ................................................................ 2-2

2.1.2 Setting of Mode Switch ............................................................................ 2-3

2.2 Analog Output Unit [AFP0RDA4(U)] ...................................................... 2-4

2.2.1 Names and Functions of Parts ................................................................ 2-4

2.2.2 Setting of Mode Switch ............................................................................ 2-5

2.3 Analog I/O Unit [AFP0RA21(U)/A42(U)] ................................................ 2-6

2.3.1 Names and Functions of Parts ................................................................ 2-6

2.3.2 Setting of Mode Switch ............................................................................ 2-7

**3.** **Wiring ................................................................................. 3-1**

3.1 Analog Input Unit [AFP0RAD4(U)/AD8(U)] ............................................ 3-2

3.1.1 Terminal Layout Diagrams ...................................................................... 3-2

3.1.2 Wiring of Analog Input Unit...................................................................... 3-3

3.2 Analog Output Unit [AFP0RDA4(U)] ...................................................... 3-4

3.2.1 Terminal Layout Diagrams ...................................................................... 3-4

3.2.2 Wiring of Analog Output Unit ................................................................... 3-5

3.3 Analog I/O Unit [AFP0RA21(U)/A42(U)] ................................................ 3-6

3.3.1 Terminal Layout Diagrams ...................................................................... 3-6

3.3.2 Wiring of Analog I/O Unit ......................................................................... 3-7

ii

<!-- page: 5 -->
**Table** of Contents

3.4 Common Precautions ............................................................................ 3-8

3.4.1 Wiring of Analog I/O Unit ......................................................................... 3-8

3.4.2 Wiring of Power Cable [AFP0RDA4(U)/A21(U)/A42(U)] ......................... 3-9

3.5 Wiring of Screw Terminal Block Type .................................................. 3-10

3.6 Wiring of Push-in Terminal Block Type ............................................... 3-12

3.6.1 Wiring method of twisted wires ............................................................. 3-12

3.6.2 Wiring method of pole terminals ............................................................ 3-14

3.6.3 How to remove wires ............................................................................. 3-15

**4.** **Creating Programs ............................................................. 4-1**

4.1 I/O Allocation ........................................................................................ 4-2

4.1.1 I/O Allocation ........................................................................................... 4-2

4.2 Analog input unit [AFP0RAD4(U)/AD8(U)] ............................................ 4-4

4.2.1 Reading of Input Data (Common to 12-bit Mode and 14-bit Mode) ........ 4-4

4.2.2 Setting of Input Range and Averaging Processing (14-bit Mode Only) .. 4-6

4.3 Analog Output Unit [AFP0RDA4(U)] ...................................................... 4-8

4.3.1 Writing of Digital Data for Output (12-bit Mode) ...................................... 4-8

4.3.2 Writing of Digital Data for Output (14-bit Mode) .................................... 4-14

4.3.3 Switching of Output Range (14-bit Mode Only) .................................... 4-20

4.3.4 Status Information (12-bit mode) ........................................................... 4-22

4.3.5 Status information (14-bit mode) ........................................................... 4-23

4.4 Analog I/O Unit [AFP0RA21(U)/A42(U)] .............................................. 4-24

4.4.1 Reading of Analog Input Values for AFP0RA21(U) .............................. 4-24

4.4.2 Reading of Analog Input Values for AFP0RA42(U) .............................. 4-25

4.4.3 Writing of Digital Data for Output (12-bit Mode) .................................... 4-28

4.4.4 Writing of Digital Data for Output (14-bit Mode) .................................... 4-30

4.4.5 Switching of Input Range and Averaging Method (14-bit Mode Only) .. 4-32

4.4.6 Switching of Output Range (14-bit Mode Only) .................................... 4-34

4.5 I/O Conversion Characteristics ............................................................ 4-36

4.5.1 Input Conversion Characteristics (Voltage Range) ............................... 4-36

4.5.2 Input conversion Characteristics (Current Range) ................................ 4-39

iii

<!-- page: 6 -->
**Table** of Contents

4.5.3 Output conversion Characteristics (Voltage Range) ............................. 4-40

4.5.4 Output conversion Characteristics (Current Range) ............................. 4-42

**5.** **Analog Input Averaging Processing ........................................... 5-1**

5.1 Types of Averaging Processing ............................................................. 5-2

5.1.1 Moving Average 10 Times....................................................................... 5-2

5.1.2 Number of Averaging Times (64 times/128 times: 14-bit Mode Only) .... 5-3

5.2 Setting of Averaging Processing ............................................................ 5-4

5.2.1 Enabling Averaging Processing .............................................................. 5-4

**6.** **Specifications .................................................................... 6-1**

6.1 Table of Specifications .......................................................................... 6-2

6.1.1 General Specifications ............................................................................ 6-2

6.1.2 Input Specifications ................................................................................. 6-3

6.1.3 Output Specifications .............................................................................. 6-4

6.2 Dimension ............................................................................................. 6-6

6.2.1 Screw Terminal Block Type..................................................................... 6-6

6.2.2 Push-in Terminal Block Type .................................................................. 6-7

**7.** **Compatibility with Conventional Models ............................... 7-1**

7.1 Analog Input Unit ................................................................................... 7-2

7.1.1 Compatibility with Conventional Models .................................................. 7-2

7.1.2 Points of Replacement ............................................................................ 7-3

7.2 Analog Output Unit ................................................................................ 7-4

7.2.1 Compatibility with Conventional Models .................................................. 7-4

7.2.2 Points of Replacement ............................................................................ 7-5

7.3 Analog I/O Unit ...................................................................................... 7-6

7.3.1 Compatibility with Conventional Models .................................................. 7-6

7.3.2 Points of Replacement ............................................................................ 7-7

iv

<!-- page: 7 -->
# **1**
### **Unit Functions and Restrictions**

<!-- page: 8 -->
**Unit** Functions and Restrictions

**1.1 Unit Functions and How They Work**

**1.1.1 Functions of Unit**

 **Attaching these units to FP0R Control Unit enables analog I/O control.**

- It is selectable from five types of units in accordance with the intended use.

 **Compatibility mode with conventional models is prepared.**

- The compatibility mode which enables smooth transition from conventional Analog I/O Units
(FP0-A80, FP0-A04V, FP0-A04I, FP0-A21) is prepared.

 **14-bit processing mode is added.**

- The high-resolution 14-bit mode (1/16000) is added to both input and output. Also, ranges
for each channel can be specified by user programs.

**1.1.2 Unit Type**

|名称|Specifications|Connection type|Product no.|
|---|---|---|---|
|FP0R Analog Input unit|4-ch input|Screw terminal block|AFP0RAD4|
|FP0R Analog Input unit|4-ch input|Push-in terminal block|AFP0RAD4U|
|FP0R Analog Input unit|8-ch input|Screw terminal block|AFP0RAD8|
|FP0R Analog Input unit|8-ch input|Push-in terminal block|AFP0RAD8U|
|FP0R Analog Output Unit|4-ch output|Screw terminal block|AFP0RDA4|
|FP0R Analog Output Unit|4-ch output|Push-in terminal block|AFP0RDA4U|
|FP0R Analog I/O Unit|2-ch Input, 1-ch output|Screw terminal block|AFP0RA21|
|FP0R Analog I/O Unit|2-ch Input, 1-ch output|Push-in terminal block|AFP0RA21U|
|FP0R Analog I/O Unit|4-ch Input, 2-ch output|Screw terminal block|AFP0RA42|
|FP0R Analog I/O Unit|4-ch Input, 2-ch output|Push-in terminal block|AFP0RA42U|

**1.1.3 Restrictions on Units Combination**

Up to three units can be connected with the control unit including other FP0/FP0R Expansion
I/O Unit and intelligent unit.

1-2

<!-- page: 9 -->
# **2**
## **Names and Functions of Parts**

<!-- page: 10 -->
Names and Functions of Parts

**2.1 Analog Input Unit [AFP0RAD4(U)/AD8(U)]**

**2.1.1 Names and Functions of Parts**

The following figure shows the screw terminal block type.

|No.|Name|Description|
|---|---|---|
|(1)|Mode setting<br>switch|Used for selecting the input range, the number of input channels and whether to<br>use the averaging processing or not.<br>Used for selecting the operation mode (12-bit mode or 14-bit mode compatible<br>with the conventional product FP0-A80).|
|(2)|Input terminal<br>for CH0-CH3|Used for connecting the analog input device.|
|(3)|Input terminal<br>for CH4-CH7|Used for connecting the analog input device.|
|(4)|Expansion<br>connector|Used for connecting the expansion unit with the internal circuit of the Control Unit.|
|(5)|DIN rail installing<br>groove|It can be installed to a 35-mm-wide DIN rail.|
|(6)|DIN hook|The unit can be installed to the DIN rail through one-touch operation.<br>This hook is also used for installing the unit to the Slim Type Mounting Plate<br>(AFP0803).|
|(7)|Expansion hook|Used for securing expansion units.|

2-2

<!-- page: 11 -->
**2.1** Analog Input Unit [AFP0RAD4(U)/AD8(U)]

**2.1.2 Setting of Mode Switch**

|Item|No.|Settings||||
|---|---|---|---|---|---|
|Resolution<br>and FP0-A21-<br>compatible<br>12-bit mode<br>input range<br>1 <br>2 <br>|1|OFF|ON|OFF|ON|
|Resolution<br>and FP0-A21-<br>compatible<br>12-bit mode<br>input range<br>1 <br>2 <br>|2|OFF||ON||
|Resolution<br>and FP0-A21-<br>compatible<br>12-bit mode<br>input range<br>1 <br>2 <br>|2|FP0-A80-<br>compatible<br>12-bit mode<br>0 to 5V/0 to 20mA<br>(Note 1)|FP0-A80-<br>compatible<br>12-bit mode<br>-10 to +10V|FP0-A80-<br>compatible<br>12-bit mode<br>-100 to +100mV<br>(Note 2)|14-bit mode<br>(Note 3)|
|The number<br>of converted<br>CH<br>3 <br>4 <br>|3|OFF|ON|OFF|ON|
|The number<br>of converted<br>CH<br>3 <br>4 <br>|4|OFF||ON||
|The number<br>of converted<br>CH<br>3 <br>4 <br>|4|2ch<br>(CH0-CH1)|4ch<br>(CH0-CH3)|6ch<br>(CH0-CH5)|8ch<br>(CH0-CH7)|
|Input averaging|5|OFF: Averaging Not performed, ON: Averaging Performed||||

(Note 1): When both switch No.1 and No.2 are OFF, the voltage/current is switched by the connection method.
(Note 2): This has been implemented in version 1.2 or later. In version 1.1 or earlier, this is reserved for the system

(not available).
(Note 3): In the 14-bit mode, the input range is set by writing into the operation memory WY with a user program.
(Note 4): All the switches are set to OFF at the factory.
(Note 5): The switch settings will be valid when the power is turned ON from OFF. The settings will not change if the

operation power supply is switched when it is ON.

2-3

<!-- page: 12 -->
Names and Functions of Parts

**2.2 Analog Output Unit [AFP0RDA4(U)]**

**2.2.1 Names and Functions of Parts**

The following figure shows the screw terminal block type.

|No.|Name|Description|
|---|---|---|
|(1)|Mode setting<br>switch|Used for selecting the output range and the output method (voltage/current).<br>Used for selecting the operation mode (12-bit mode or 14-bit mode compatible<br>with the conventional product FP0-A04V/A04I).|
|(2)|Voltage output<br>terminal<br>for CH0-CH3|Used for connecting the analog output device.<br>The voltage and current vary according to the settings of the mode switch. They<br>can be selected for each channel.|
|(3)|Current output<br>terminal<br>for CH0-CH3||
|(4)|Power connector|24 V DC is supplied from an external power supply. For connection, use the<br>power supply cable (AFP0581) that comes with the Unit.|
|(5)|Expansion<br>connector|Used for connecting the expansion unit with the internal circuit of the Control Unit.|
|(6)|DIN rail installing<br>groove|It can be installed to a 35-mm-wide DIN rail.|
|(7)|DIN hook|The unit can be installed to the DIN rail through one-touch operation.<br>This hook is also used for installing the unit to the Slim Type Mounting Plate<br>(AFP0803).|
|(8)|Expansion hook|Used for securing expansion units.|

2-4

<!-- page: 13 -->
**2.2** Analog Output Unit [AFP0RDA4(U)]

**2.2.2 Setting of Mode Switch**

|Item|No.|Settings||
|---|---|---|---|
|Resolution|1|OFF：FP0-A04V/A04I compatible 12-bit mode, ON：14-bit mode (Note 1)||
|Output switch|2|CH0|OFF：Voltage output<br>ON：Current output (Note 2)|
|Output switch|3|CH1||
|Output switch|4|CH2||
|Output switch|5|CH3||

(Note 1): In the 14-bit mode, the output range is set by writing into the operation memory WY with a user program.
(Note 2): For the both FP0-A04V/A04I compatibility 12-bit mode and 14-bit mode, the output can be selected for each

channel.
(Note 3): All the switches are set to OFF at the factory.
(Note 4): The switch settings will be valid when the power is turned ON from OFF. The settings will not change if the

operation power supply is switched when it is ON.

**KEY POINTS**

- **In the FP0-A04V/A04I compatibility 12-bit mode, the voltage output range is**
**-10 to +10 V, and the current output range is 4 to 20 mA.**

2-5

<!-- page: 14 -->
Names and Functions of Parts

**2.3 Analog I/O Unit [AFP0RA21(U)/A42(U)]**

**2.3.1 Names and Functions of Parts**

The following figure shows the screw terminal block type.

|No.|Name|Description|
|---|---|---|
|(1)|Mode setting<br>switch|Used for selecting the input and output ranges, the output method<br>(voltage/current), and whether to perform the input averaging processing or not.<br>Used for selecting the operation mode (12-bit mode or 14-bit mode compatible<br>with the conventional product FP0-A21).|
|(2)|I/O terminal<br>Input for CH0-<br>CH1<br>Output for CH0|Used for connecting the analog input device or analog output device.<br>The voltage and current vary according to the settings of the mode switch. They<br>can be selected for each channel.|
|(3)|I/O terminal<br>Input for CH2-<br>CH3<br>Output for CH1||
|(4)|Power connector|The supply 24 V DC from an external power supply. For connection, use the<br>power supply cable (AFP0581) that comes with the Unit.|
|(5)|Expansion<br>connector|Used for connecting the expansion unit with the internal circuit of the Control Unit.|
|(6)|DIN rail installing<br>groove|It can be installed to a 35-mm-wide DIN rail.|
|(7)|DIN hook|The unit can be installed to the DIN rail through one-touch operation.<br>This hook is also used for installing the unit to the Slim Type Mounting Plate<br>(AFP0803).|
|(8)|Expansion hook|Used for securing expansion units.|

2-6

<!-- page: 15 -->
**2.3** Analog I/O Unit [AFP0RA21(U)/A42(U)]

**2.3.2 Setting of Mode Switch**

|Item|No.|Settings||||
|---|---|---|---|---|---|
|I/O resolution<br>and FP0-A21-<br>compatible<br>12-bit mode<br>input range<br>1 <br>2 <br>|1|OFF|ON|OFF|ON|
|I/O resolution<br>and FP0-A21-<br>compatible<br>12-bit mode<br>input range<br>1 <br>2 <br>|2|OFF||ON||
|I/O resolution<br>and FP0-A21-<br>compatible<br>12-bit mode<br>input range<br>1 <br>2 <br>|2|FP0-A21-<br>compatible<br>12-bit mode<br>0 to 5V/0 to<br>20mA<br>(Note 1)|FP0-A21-<br>compatible<br>12-bit mode<br>-10 to +10V|Reserved<br>for system<br>(Not settable)|14-bit mode<br>(Note 2）|
|FP0-A21-<br>compatible<br>12-bit mode<br>output range<br>(Note 3)<br>3 <br>4 <br>|3|OFF|ON|OFF|ON|
|FP0-A21-<br>compatible<br>12-bit mode<br>output range<br>(Note 3)<br>3 <br>4 <br>|4|OFF||ON||
|FP0-A21-<br>compatible<br>12-bit mode<br>output range<br>(Note 3)<br>3 <br>4 <br>|4|FP0-A21-<br>compatible<br>12-bit mode<br>0 to 20mA|Reserved<br>for system<br>(Not settable)|FP0-A21-<br>compatible<br>12-bit mode<br>-10 to +10V|Reserved<br>for system<br>(Not settable)|
|14-bit mode<br>output switch<br>(Note 4)<br>3 <br>4 <br>|3|OFF|ON|OFF|ON|
|14-bit mode<br>output switch<br>(Note 4)<br>3 <br>4 <br>|4|OFF||ON||
|14-bit mode<br>output switch<br>(Note 4)<br>3 <br>4 <br>|4|CH0 Voltage<br>output<br>CH1 Voltage<br>output|CH0 Current<br>output<br>CH1 Voltage<br>output|CH0 Voltage<br>output<br>CH1 Current<br>output|CH0 Current<br>output<br>CH1 Current<br>output|
|Input averaging|5|OFF: Averaging Not performed, ON: Averaging Performed||||

(Note 1): When both switch No.1 and No.2 are OFF, the input voltage/current is switched by the connection method.
(Note 2): In the 14-bit mode, the input and output ranges are set by writing into the operation memory WY with a user

program.
(Note 3): The setting of "FP0-A21 compatibility 12-bit mode output switch" of the switches No.3 and No.4 is valid

when the switch No.2 is off.
(Note 4): The setting of "14-bit mode output switch" of the switches No.3 and No.4 is valid when both switch No.1 and

No.2 are on. Switching CH1 is available only for AFP0RA42(U) type.
(Note 5): All the switches are set to OFF at the factory.
(Note 6): The switch settings will be valid when the power is turned ON from OFF. The settings will not change if the

operation power supply is switched when it is ON.

2-7

<!-- page: 16 -->
Names and Functions of Parts

2-8

<!-- page: 17 -->
# **3**
## **Wiring**

<!-- page: 18 -->
Wiring

**3.1 Analog Input Unit [AFP0RAD4(U)/AD8(U)]**

**3.1.1 Terminal Layout Diagrams**

The following figure shows the screw terminal block type. The pin assignment for the Push-in
terminal block type is same as the screw terminal block type.

|Appearance|Pin No.|Name|Function|||
|---|---|---|---|---|---|
||1|V0|Analog input|CH0|Voltage signal input|
||2|I0||CH0|Current signal input|
||3|V1||CH1|Voltage signal input|
||4|I1||CH1|Current signal input|
||5|COM|||Input common|
||6|V2||CH2|Voltage signal input|
||7|I2||CH2|Current signal input|
||8|V3||CH3|Voltage signal input|
||9|I3||CH3|Current signal input|
||<br> <br> <br> <br>|||||
||**Pin No.**|**Name**|**Function**|||
||1|V4|Analog input|CH4|Voltage signal input|
||2|I4||CH4|Current signal input|
||3|V5||CH5|Voltage signal input|
||4|I5||CH5|Current signal input|
||5|COM|||Input common|
||6|V6||CH6|Voltage signal input|
||7|I6||CH6|Current signal input|
||8|V7||CH7|Voltage signal input|
||9|I7||CH7|Current signal input|

(Note 1): For inputting a current signal, connect the V terminal and I terminal externally.
(Note 2): Two COM terminals are connected internally.

3-2

<!-- page: 19 -->
**3.1** Analog Input Unit [AFP0RAD4(U)/AD8(U)]

**3.1.2 Wiring of Analog Input Unit**

The following figure shows the screw terminal block type. The pin assignment for the Push-in
terminal block type is same as the screw terminal block type.

|Voltage input|Current input|
|---|---|
|Connect input instrument between V and COM<br>terminal.|First, connect both V terminal and I terminal.<br>And then connect input instrument between it and<br>COM terminal.|

(Note 1): Two COM terminals are connected internally.
(Note 2): For the screw terminal block type, as indicated by the circle ● in the figure above, bundle or relay the input

wires for two channels and insert no more than two wires into the COM terminal. For the push-in terminal block
type, relay the input wires for four channels and insert one wire at the COM terminal.
(Note 3): Recommend using the twisted and shielded communication cables for analog lines and grounding the end

of shield.

3-3

<!-- page: 20 -->
Wiring

**3.2 Analog Output Unit [AFP0RDA4(U)]**

**3.2.1 Terminal Layout Diagrams**

The following figure shows the screw terminal block type. The pin assignment for the Push-in
terminal block type is same as the screw terminal block type.

|Appearance|Pin No.|Name|Function|||
|---|---|---|---|---|---|
||1|V0|Analog output|CH0|Voltage signal output|
||2|COM||---|Output common|
||3|VI||CH1|Voltage signal output|
||4|COM||---|Output common|
||5|V2||CH2|Voltage signal output|
||6|COM||---|Output common|
||7|V3||CH3|Voltage signal output|
||8|COM||---|Output common|
||9|NC|Unused|||
||<br> <br> <br> <br>|||||
||**Pin No.**|**Name**|**Function**|||
||1|I0|Analog output|CH0|Current signal output|
||2|COM||---|Output common|
||3|I1||CH1|Current signal output|
||4|COM||---|Output common|
||5|I2||CH2|Current signal output|
||6|COM||---|Output common|
||7|I3||CH3|Current signal output|
||8|COM||---|Output common|
||9|NC|Unused|||

(Note): All COM terminals are connected within the unit.

3-4

<!-- page: 21 -->
**3.2** Analog Output Unit [AFP0RDA4(U)]

**3.2.2 Wiring of Analog Output Unit**

The following figure shows the screw terminal block type. The pin assignment for the Push-in
terminal block type is same as the screw terminal block type.

 **When the voltage output**

 **When current output**

(Note): All COM terminals of the voltage output terminal block and current output terminal block are connected

internally.

3-5

<!-- page: 22 -->
Wiring

**3.3 Analog I/O Unit [AFP0RA21(U)/A42(U)]**

**3.3.1 Terminal Layout Diagrams**

The following figure shows the screw terminal block type. The pin assignment for the Push-in
terminal block type is same as the screw terminal block type.

|Appearance|Pin No.|Name||Function|||
|---|---|---|---|---|---|---|
||1|IN|V0|Analog input|CH0|Voltage signal input|
||2|IN|I0||CH0|Current signal input|
||3|IN|COM||---|Input common|
||4|IN|VI||CH1|Voltage signal input|
||5|IN|I1||CH1|Current signal input|
||6|FG||For shield connection of analog signal cable|||
||7|OUT|V0|Analog output|CH0|Voltage signal output|
||8|OUT|I0||CH0|Current signal output|
||9|OUT|COM||---|Output common|
||<br> <br> <br> <br>||||||
||**Pin No.**|**Name**||**Function**|||
||1|IN|V0|Analog input|CH2|Voltage signal input|
||2|IN|I0||CH2|Current signal input|
||3|IN|COM||---|Input common|
||4|IN|VI||CH3|Voltage signal input|
||5|IN|I1||CH3|Current signal input|
||6|FG||For shield connection of analog signal cable|||
||7|OUT|V1|Analog output|CH1|Voltage signal output|
||8|OUT|I1||CH1|Current signal output|
||9|OUT|COM||---|Output common|

(Note 1): For inputting a current signal to the analog input part, connect the V terminal and I terminal externally.
(Note 2): IN/COM and OUT/COM terminals are insulated from each other.
(Note 3): In the case of A42, two IN/COM terminals are internally connected, as are two OUT/COM terminals.

3-6

<!-- page: 23 -->
**3.3** Analog I/O Unit [AFP0RA21(U)/A42(U)]

**3.3.2 Wiring of Analog I/O Unit**

The following figure shows the screw terminal block type. The pin assignment for the Push-in
terminal block type is same as the screw terminal block type.

|Voltage input|Current input|
|---|---|
|Connect input instrument between IN/V and<br>IN/COM terminal.|First, connect both IN/V terminal and IN/I terminal.<br>And then connect input instrument between it and<br>IN/COM terminal.|
|**Voltage output**|**Current output**|
|Connect output instrument between OUT/V and<br>OUT/COM terminal.|Connect output instrument between OUT/I and<br>OUT/COM terminal.|

(Note 1): In the above figure, the input (CH0/CH1) and output CH0 are described as representative examples.

The input (CH2/CH3) and output CH1 of AFP0RA42(U) type also have the same terminal layouts.
(Note 2): IN/COM and OUT/COM terminals are insulated from each other.
(Note 3): In the case of A42, two IN/COM terminals are internally connected, as are two OUT/COM terminals.
(Note 4): For the push-in terminal block type, relay the input wires for two channels and insert one wire at the COM

terminal.

3-7

<!-- page: 24 -->
Wiring

**3.4 Common Precautions**

**3.4.1 Wiring of Analog I/O Unit**

 **Wiring diagram**
**Voltage input** **Current input**

*1: For the current input, short-circuit the V and I terminals.

**Voltage output** **Current output**

|V||
|---|---|
|I|Analog device|
|COM||

|V|Analog device||
|---|---|---|
|I||Analog device|
|COM|||

 **Precautions on Wiring**

- Use double-core twisted-pair shielded wires. It is recommended to ground the shielding.
However, depending on the conditions of the external noise, it may be better not to ground
the shielding.

- Do not have the analog input wiring close to AC wires, power wires, or load wires.

- Do not have the analog output wiring close to AC wires, power wires, or load wires.

3-8

<!-- page: 25 -->
**3.4** Common Precautions

**3.4.2 Wiring of Power Cable [AFP0RDA4(U)/A21(U)/A42(U)]**

The power needs to be supplied to the analog output unit [AFP0RDA4(U)] and analog I/O unit

[AFP0RA21(U)/A42(U)] for operation.

 **Precautions on Wiring**

- It is connected using the cable (Part number: AFPG805) supplied with the unit.

- The input voltage range of the power supply for operating the unit is 20.4 to 28.8 VDC.

- Use the power supply of SELV (Safety Extra-Low Voltage) and LIM (Limited Energy Circuit).

- In order to avoid influence of noise, the function earth terminal must be grounded.

3-9

<!-- page: 26 -->
Wiring

**3.5 Wiring of Screw Terminal Block Type**

 **Attached terminal block/Suitable wires**
A screw-down connection type is used for the terminal block. The suitable wires are given
below.

**Terminal block socket**
The terminal socket manufactured by Phoenix Contact is used.

|No. of pins|Model number|
|---|---|
|9 pins|MC1,5/9-ST-3,5|

**Suitable wires (Twisted wire)**

|Number of wires|Size|Nominal cross-sectional area|
|---|---|---|
|1 pc|AWG #28 to 16|0.08 mm2 to 1.25 mm2|
|2 pcs|AWG #28 to 20|0.08 mm2 to 0.5 mm2|

**Pole terminal**
If a pole terminal is being used, the following models manufactured by Phoenix Contact Co.
should be used.

|Manufacturer|Cross-sectional<br>area (mm2)|Size|Model number||
|---|---|---|---|---|
|**Manufacturer**|**Cross-sectional**<br>**area (mm2)**|**Size**|**With insulating**<br>**sleeve**|**Without insulating**<br>**sleeve**|
|Phoenix<br>Contact Co.|0.25 mm2|AWG#24|AI 0,25-6 BU|A 0,25-7|
|Phoenix<br>Contact Co.|0.34 mm2|AWG#22|AI 0,34-6 TQ|A 0,34-7|
|Phoenix<br>Contact Co.|0.50 mm2|AWG#20|AI 0,5-6 WH|A 0,5-6|
|Phoenix<br>Contact Co.|0.75 mm2|AWG#18|AI 0,75-6 GY|A 0,75-6|
|Phoenix<br>Contact Co.|1.00 mm2|AWG#18|-|A 1-6|
|Phoenix<br>Contact Co.|0.5 mm2×2|AWG #20 (for 2 pcs)|AI-TWIN 2×0.5-8 WH|-|

**Pressure welding tool for pole terminals**

|Manufacturer|Model number|
|---|---|
|Phoenix Contact Co.|CRIMPFOX 6|

**For tightening the terminal block**
When tightening the terminals of the terminal block, use a screwdriver (Product No. 1205037)
with a blade size of 0.4 x 2.5 (Part No. SZS 0,4x2,5).

The tightening torque should be 0.22 to 0.25 N m (2.3 to 2.5 kgf-cm) or less.

3-10

<!-- page: 27 -->
**3.5** Wiring of Screw Terminal Block Type

 **Wiring method**
(1) Remove a portion of the wire's insulation.

(2) Insert the wire into the terminal block until it contacts the back of the block socket, and

then tighten the screw clockwise to fix the wire in place. (The tightening torque: 0.22 to
0.25 N m (2.3 to 2.5 kgf-cm))

 **Notes for wiring**
When removing the wire's insulation, be careful not to scratch the core wire.

- Do not twist the wires to connect them.

- Do not solder the wires to connect them. The solder may break due to vibration.

- After wiring, make sure stress is not applied to the wire.

- In the terminal block socket construction, if the wire is fastened upon counter-clockwise
rotation of the screw, the connection is faulty. Disconnect the wire, check the terminal hole,
and then re-connect the wire.

3-11

<!-- page: 28 -->
Wiring

**3.6 Wiring of Push-in Terminal Block Type**

A connector of the spring connection type is used.

**Supplied connector socket**

|Manufacturer|Model number|
|---|---|
|Phoenix Contact Co.|FK-MCP 1,5/ 9-ST-3,5|

 **Notes for wiring**

- When removing the wire’s insulation, be careful not to scratch the core wire.

- After wiring, make sure stress is not applied to the wire.

- Do not solder the wires to connect them. The solder may break due to vibration.

- Do not apply stress on the cable after wiring.

- Handle with care to avoid injury caused by the edge of the connector.

- Insert only one wire per terminal.

**3.6.1 Wiring method of twisted wires**

**Suitable wires (Twisted wire)**

|Size|Nominal cross-sectional area|
|---|---|
|AWG#26 to 16|0.14 mm² to 1.25 mm²|

**Wiring method**
1. Remove a portion of the wire's insulation.

3-12

<!-- page: 29 -->
3.6 Wiring of Push-in Terminal Block Type

3-13
3.  While holding down the button, insert the wire until it hits the end.

4. After inserting the wire, please confirm that it cannot be disconnected.

<!-- page: 30 -->
Wiring

**3.6.2 Wiring method of pole terminals**

Please refer to the following suitable products for wiring.

**Suitable wire when connecting pole terminals (Twisted wire)**

|Connection|Size|Nominal cross-sectional area|
|---|---|---|
|Pole terminal without insulating sleeve|AWG#24 to 16|0.25 mm² to 1.25 mm²|
|Pole terminal with insulating sleeve|AWG#24 to 20|0.25 mm² to 0.5 mm²|

**Pressure welding tool for pole terminals**

|Manufacturer|Model number|
|---|---|
|Phoenix Contact Co.|CRIMPFOX 6|

**Wiring method**
1. Remove a portion of the wire's insulation.

2. Attach the pole terminal to the core wire section. When attaching, do not twist the core
wire.

3. After attaching the pole terminal, press-fit the terminal with a pressure connection tool for
the pole terminal.

4. After press-fitting the wire, insert it into this product.

3-14

r inserting the wire, confirm th

<!-- page: 31 -->
**3.6** Wiring of Push-in Terminal Block Type

3-15

|How to re|move wires|
|---|---|
|<br>** method**<br> h the flat-head screwdriver int<br> <br> le h~~ol~~ding down t~~h~~e release b<br>||

<!-- page: 32 -->
Wiring

3-16

<!-- page: 33 -->
# **4**
## **Creating Programs**

<!-- page: 34 -->
Creating Programs

**4.1 I/O Allocation**

**4.1.1 I/O Allocation**

- For analog input data and analog output data, input relays (WX) and output relays (WY) are
read and written to the control unit.

- I/O numbers do not need to be set as I/O allocation is performed automatically.

- I/O numbers vary according to installation positions.

- The allocated contents vary according to the type of units and mode. For details, refer to the
chapters 4.2 to 4.4.

4-2

<!-- page: 35 -->
**4.1** I/O Allocation

|Type of unit|Allocation content|I/O number|||
|---|---|---|---|---|
|<br>**Type of unit**|**Allocation content**|**Expansion**<br>**unit 1**|**Expansion**<br>**unit 2**|**Expansion**<br>**unit 3**|
|FP0R<br>Analog input unit<br>AFP0RAD4(U) (Note 1)<br>AFP0RAD8(U)|Input<br>CH0/CH2/CH4/CH6|WX2<br>(X20~X2F)|WX4<br>(X40~X4F)|WX6<br>(X60~X6F)|
|FP0R<br>Analog input unit<br>AFP0RAD4(U) (Note 1)<br>AFP0RAD8(U)|Input<br>CH1/CH3/CH5/CH7|WX3<br>(X30~X3F)|WX5<br>(X50~X5F)|WX7<br>(X70~X7F)|
|FP0R<br>Analog input unit<br>AFP0RAD4(U) (Note 1)<br>AFP0RAD8(U)|Output<br>14-bit mode range setting|WY2<br>(Y20~Y2F)|WY4<br>(Y40~Y4F)|WY6<br>(Y60~Y6F)|
|FP0R<br>Analog input unit<br>AFP0RAD4(U) (Note 1)<br>AFP0RAD8(U)|Output<br>14-bit mode range averaging<br>setting|WY3<br>(Y30~Y3F)|WY5<br>(Y50~Y5F)|WY7<br>(Y70~Y7F)|
|FP0R<br>Analog output unit<br> AFP0RDA4(U)|Input<br>Status information<br>(Power ON/OFF, Write state)|WX2<br>(X20~X2F)|WX4<br>(X40~X4F)|WX6<br>(X60~X6F)|
|FP0R<br>Analog output unit<br> AFP0RDA4(U)|Input<br>Status information<br>(Power ON/OFF, Write state)|WX3<br>(X30~X3F)|WX5<br>(X50~X5F)|WX7<br>(X70~X7F)|
|FP0R<br>Analog output unit<br> AFP0RDA4(U)|Output (Note 2)<br>CH0/CH2|WY2<br>(Y20~Y2F)|WY4<br>(Y40~Y4F)|WY6<br>(Y60~Y6F)|
|FP0R<br>Analog output unit<br> AFP0RDA4(U)|Output (Note 2)<br>CH1/CH3|WY3<br>(Y30~Y3F)|WY5<br>(Y50~Y5F)|WY7<br>(Y70~Y7F)|
|FP0R<br>Analog I/O unit<br>AFP0RA21(U) (Note 3)<br>AFP0RA42(U)|Input<br>CH0/CH2|WX2<br>(X20~X2F)|WX4<br>(X40~X4F)|WX6<br>(X60~X6F)|
|FP0R<br>Analog I/O unit<br>AFP0RA21(U) (Note 3)<br>AFP0RA42(U)|Input<br>CH1/CH3|WX3<br>(X30~X3F)|WX5<br>(X50~X5F)|WX7<br>(X70~X7F)|
|FP0R<br>Analog I/O unit<br>AFP0RA21(U) (Note 3)<br>AFP0RA42(U)|Output (Note 4)<br>CH0|WY2<br>(Y20~Y2F)|WY4<br>(Y40~Y4F)|WY6<br>(Y60~Y6F)|
|FP0R<br>Analog I/O unit<br>AFP0RA21(U) (Note 3)<br>AFP0RA42(U)|Output (Note 4)<br>CH1|WY3<br>(Y30~Y3F)|WY5<br>(Y50~Y5F)|WY7<br>(Y70~Y7F)|

(Note 1): On AFP0RAD4(U), data of CH0 to CH3 is handled.
(Note 2): It can be also used for switching the output range in the 14-bit mode.
(Note 3): On AFP04A21(U), data of input CH0/CH1 and output CH0 is handled.
(Note 4): It can be also used for the input range, averaging setting for input and switching the output range in the 14
bit mode.

4-3

<!-- page: 36 -->
Creating Programs

**4.2 Analog input unit [AFP0RAD4(U)/AD8(U)]**

**4.2.1 Reading of Input Data (Common to 12-bit Mode and 14-bit Mode)**

The analog input unit uses the most significant 2 bits as a flag for switching channels and
reads conversion data sequentially.

 **I/O allocation (External input WX)**

|X<br>3<br>F|X<br>3<br>E|X<br>3<br>D|X<br>3<br>C|X<br>3<br>B|X<br>3<br>A|X<br>3<br>9|X<br>3<br>8|X<br>3<br>7|X<br>3<br>6|X<br>3<br>5|X<br>3<br>4|X<br>3<br>3|X<br>3<br>2|X<br>3<br>1|X<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|A<br>1|A<br>0|Conversion data of<br>CH1/CH3/CH5/CH7<br>(14 bit with sign)||||||||||||||

|X<br>2<br>F|X<br>2<br>E|X<br>2<br>D|X<br>2<br>C|X<br>2<br>B|X<br>2<br>A|X<br>2<br>9|X<br>2<br>8|X<br>2<br>7|X<br>2<br>6|X<br>2<br>5|X<br>2<br>4|X<br>2<br>3|X<br>2<br>2|X<br>2<br>1|X<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Conversion data of<br>CH0/CH2/CH4/CH6<br>(16 bit with sign)||||||||||||||||

Conversion data switch flag

|A1|A0|WX3|WX2|
|---|---|---|---|
|0||CH1 data|CH0 data|
|0|1|CH3 data|CH2 data|
|1|0|CH5 data|CH4 data|
|1||CH7 data|CH6 data|

 **Role of conversion data switching flag**

- The analog input unit reads the analog input data of a maximum of 8 channels using two
memory areas (WX2 and WX3). The most significant two bits are allocated as a conversion
data switching flag for distinguishing channels.

- Conversion data of even numbered channels can be read as 16-bit data as they are.

- As conversion data of odd numbered channels contain the conversion data switching flag of
most significant two bits, mask processing needs to be applied to the data with a user
program. Plus conversion data should be masked by "00", and minus conversion data
should be masked by "11". Create a program in reference to the following programs.

(Example): For reading data of CH3

|CH3 data|WX3|Data after masking|Description|
|---|---|---|---|
|1|0100 0000 0000 0001|0000 0000 0000 0001|Most significant two bits are<br>masked by "00".|
|-1|0111 1111 1111 1111|1111 1111 1111 1111|Most significant two bits are<br>masked by "11".|

4-4

<!-- page: 37 -->
**4.2** Analog input unit [AFP0RAD4(U)/AD8(U)]

 **Sample program (Analog input: For ranges of -10 V to +10 V and -5 V to +5 V)**
The following program shows the case that conversion data of the first expansion analog input
unit (CH0 to CH7) is read and stored in DT0 to DT7.

ⓐ

ⓑ

ⓒ

ⓐ

ⓑ

ⓒ

ⓐ

ⓑ

ⓒ

ⓐ

ⓑ

ⓒ

|(1)|X3F|The channels of conversion data read by turning on/off the conversion data switching flags X3F<br>and X3E are distinguished.|
|---|---|---|
|(2)|X3E||
|(3)|X3D|The signs of conversion data of read odd numbered channels are distinguished. When plus,<br>OFF. When minus, ON.|
|(a)|Conversion data of even numbered channels CH0/CH2/CH4/CH6 is transferred as is.||
|(b)|When the data of odd numbered channels CH1/CH3/CH5/HC7 is positive, the most significant two bits<br>are masked by "00" with F65 WAN (AND) instruction, and the data is stored in DT1/DT3/DT5/DT7.||
|(c)|When the data of odd numbered channels CH1/CH3/CH5/HC7 is negative, the most significant two bits<br>are masked by "11" with F66 WOR (OR) instruction, and the data is stored in DT1/DT3/DT5/DT7.||

4-5

<!-- page: 38 -->
Creating Programs

 **Sample program (For ranges of 0 to 10 V, 0 to 5 V and 0 to 20 mA)**
The following program shows the case that conversion data of the first expansion analog input
unit (CH0 to CH7) is read and stored in DT0 to DT7.

① ②

ⓐ

ⓑ

ⓐ

ⓑ

ⓐ

ⓑ

ⓐ

|||[ F65 WAN, WX3, H3FFF, DT7 ] ⓑ|
|---|---|---|
|(1)|X3F|The channels of conversion data read by turning on/off the conversion data switching flags X3F<br>and X3E are distinguished.|
|(2)|X3E||
|(a)|Conversion data of even numbered channels CH0/CH2/CH4/CH6 is transferred as is.||
|(b)|When the data of odd numbered channels CH1/CH3/CH5/HC7 is positive, the most significant two bits<br>are masked by "00" with F65 WAN (AND) instruction, and the data is stored in DT1/DT3/DT5/DT7.||

**4.2.2 Setting of Input Range and Averaging Processing (14-bit Mode Only)**

When selecting the 14-bit mode in the analog input unit [AFP0RAD4(U)/AD8(U)], the input
range and averaging method can be switched by user programs. They can both be set for
each channel.

 **Default settings**
The default settings are as follows; Input range for all channels: -10 to +10 V, Averaging
processing: Moving average processing 10 times (Max. and min. removal). The averaging
processing is enabled when the mode switch No. 5 is ON.

4-6

<!-- page: 39 -->
**4.2** Analog input unit [AFP0RAD4(U)/AD8(U)]

 **I/O allocation (External output WY)**

|Y Y<br>3 3<br>F E<br>CH7<br>D D<br>1 0|Y<br>3<br>F|Y<br>3<br>E|Y<br>3<br>D|Y<br>3<br>C|Y<br>3<br>B|Y<br>3<br>A|Y<br>3<br>9|Y<br>3<br>8|Y<br>3<br>7|Y<br>3<br>6|Y<br>3<br>5|Y<br>3<br>4|Y<br>3<br>3|Y<br>3<br>2|Y<br>3<br>1|Y<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>3<br>F<br>Y<br>3<br>E<br>CH7<br>D<br>1<br>D<br>0|||||||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>CH7<br>D<br>1<br>D<br>0|CH7<br><br>||CH6<br><br>||CH5<br><br>||CH4<br><br>||CH3<br><br>||CH2<br><br>||CH1<br><br>||CH0<br><br>||
|Y<br>3<br>F<br>Y<br>3<br>E<br>CH7<br>D<br>1<br>D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|
|Y<br>3<br>F<br>Y<br>3<br>E<br>CH7<br>D<br>1<br>D<br>0|D<br>1|D<br>0|||||||||||||||
|D1|D0||Averaging (Common to each channel)<br>||||||||||||||
|0|||Moving average 10 times (Max. and min.<br>removal)||||||||||||||
|0|1||No. of averaging times: 64||||||||||||||
|1|0||No. of averaging times: 128||||||||||||||
|1|||No averaging||||||||||||||

|Y Y<br>2 2<br>F E<br>CH7<br>D D<br>1 0|Y<br>2<br>F|Y<br>2<br>E|Y<br>2<br>D|Y<br>2<br>C|Y<br>2<br>B|Y<br>2<br>A|Y<br>2<br>9|Y<br>2<br>8|Y<br>2<br>7|Y<br>2<br>6|Y<br>2<br>5|Y<br>2<br>4|Y<br>2<br>3|Y<br>2<br>2|Y<br>2<br>1|Y<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>2<br>F<br>Y<br>2<br>E<br>CH7<br>D<br>1<br>D<br>0|||||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>CH7<br>D<br>1<br>D<br>0|CH7<br><br>||CH6<br><br>||CH5<br><br>||CH4<br><br>||CH3<br><br>||CH2<br><br>||CH1<br><br>||CH0<br><br>||
|Y<br>2<br>F<br>Y<br>2<br>E<br>CH7<br>D<br>1<br>D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|D<br>1|D<br>0|
|Y<br>2<br>F<br>Y<br>2<br>E<br>CH7<br>D<br>1<br>D<br>0|D<br>1|D<br>0|||||||||||||||
|D1|D0||Range (Common to each channel)||||||||||||||
|0|||-10V to+10V||||||||||||||
|0|1||- 5V to +5V||||||||||||||
|1|0||0 to 10V||||||||||||||
|1|||0 to 5V / 0 to 20mA||||||||||||||

 **Sample program (Switching input range)**
The following program shows the case that the input range of CH0 to CH7 of the first
expansion analog input unit is set.

①

②

|①|Input a constant for specifying an input range. Set it according to the I/O allocation on the previous page.<br>In the above sample program, HFF00 is input for setting Y2F-Y28 to 1 and Y27-Y20 to 0.<br>The range for CH4 to CH7 is 0 to 5 V/0 to 20 mA, and that for CH0 to CH3 is -10 V to +10 V.||
|---|---|---|
|②|WY2|Set it for switching the input range.|

 **Sample program (Switching averaging processing method)**
The following program shows the case that the averaging processing method of CH0 to CH7
of the first expansion analog input unit is set.

①

②

|①|Input a constant for specifying an averaging method. Set it according to the I/O allocation on the previous<br>page.<br>In the above sample program, HFF00 is input for setting Y3F-Y38 to 1 and Y37-Y30 to 0.<br>The method of CH4 to CH7 is no averaging processing, and that of CH0 to CH3 is moving average 10<br>times.||
|---|---|---|
|②|WY3|Set it for switching the averaging processing method.|

4-7

<!-- page: 40 -->
Creating Programs

**4.3 Analog Output Unit [AFP0RDA4(U)]**

**4.3.1 Writing of Digital Data for Output (12-bit Mode)**

With the analog output unit, the conversion output is performed by using two bits as the
switching flags of output channels and writing data.

 **I/O allocation (12-bit FP0-A04 Compatibility mode)**
Two bits, the bits C and D, are used as the switching flags.

|X<br>3<br>F|X<br>3<br>E|X<br>3<br>D|X<br>3<br>C|X<br>3<br>B|X<br>3<br>A|X<br>3<br>9|X<br>3<br>8|X<br>3<br>7|X<br>3<br>6|X<br>3<br>5|X<br>3<br>4|X<br>3<br>3|X<br>3<br>2|X<br>3<br>1|X<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||A<br>1|A<br>0|Output data of CH1/CH3<br>(12bit)||||||||||||
||||Output data switching flag|||||||||||||

|A1|A0|WY3|
|---|---|---|
|0||D/A conversion: None|
|0|1|CH1data|
|1|0|CH3 data|
|1||D/A conversion: None|

 **Writing conversion data**

|X<br>2<br>F|X<br>2<br>E|X<br>2<br>D|X<br>2<br>C|X<br>2<br>B|X<br>2<br>A|X<br>2<br>9|X<br>2<br>8|X<br>2<br>7|X<br>2<br>6|X<br>2<br>5|X<br>2<br>4|X<br>2<br>3|X<br>2<br>2|X<br>2<br>1|X<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||A<br>1|A<br>0|Output data of CH0/CH2<br>(12bit)||||||||||||
||||Output data switching flag|||||||||||||

|A1|A0|WY2|
|---|---|---|
|0||D/A conversion: None|
|0|1|CH0 data|
|1|0|CH2 data|
|1||D/A conversion: None|

- The analog output unit writes the analog output digital data of a maximum of 4 channels to
two memory areas (WY2/WY3) by user programs. Output data switching flags for specifying
channels are allocated to the two bits of the memory area (WY2/WY3).

- In user programs, channels are specified by setting/resetting the output channel switching
flag right after setting a digital value in the memory area.

- As CH0 and CH2, and CH1 and CH3 use each common memory area, data cannot be
written to the unit in the same scan. Write data separated into two scans using scan pulse
relay R9012, etc. In the channels which are not allocated to the same memory area, data
can be written in the same scan.

|Example|Processing|Description|
|---|---|---|
|When CH0 and<br>CH1 are used|Writing CH0 data in WY2 at the time of “n” scan<br>Writing CH1 data in WY3 at the time of “n” scan|Data can be written in WY2 and WY3 at<br>the time of “n” scan.|
|When CH0 and<br>CH2 are used|Writing CH0 data in WY2 at the time of “n” scan<br>Writing CH2 data in WY2 at the time of “n+1” scan|Data can be written in WY2 once in 2<br>scanning processes (at the time of “n”<br>and “n+1” scan).|

4-8

<!-- page: 41 -->
**4.3** Analog Output Unit [AFP0RDA4(U)]

 **When data is regarded as an error**

- Digital data from the control unit is written in the analog output unit.
When more than the specified amount of data (-2000 to 2000 for voltage type Unit, 0 to 4000
for current type Unit) is written in the Unit, the Unit regards the data as an error and writes
the error flag in WX2. As a result, the D/A conversion is not performed. (For analog output,
the previous data remains unchanged. When the correct data is written, the error flag is
cleared, and D/A conversion is executed.)

- Output data and output switching flag are allocated to the same I/O number. Data error can
be detected successfully with the flags when the digital input value is within the range of K4096 to K4095. Even when the digital input value is out of the range, however, data
conversion may be mistakenly conducted as shown below. To prevent this problem, be sure
to set up the program to check the upper and lower limits of the digital value.

(Example): When writing K4096 in WY2

K4096= 0001 0000 0000 0000

Analog Output Unit regards Y2D and Y2C as output switching flags:

Y2D, Y2C = 01 <- CH0

Data =0000 0000 0000 <- 0

Consequently, the analog value that is equivalent to the digital value “0” is output from CH0.

 **Negative data**

- When the negative data (minus data) is written, set the output switching flag to two's
complement data. When specifying the minus data in the decimal data, the data
automatically becomes two's complement data. Then, set the output switching flag to two's
complement data in the same way as the plus data.

(Example): When writing -1 in CH0

-1 ＝ 1111 1111 1111 1111 <- Two’s complement

Setting the output switching flag: 1101 1111 1111 1111 (Bit C=1, Bit D=0 for CH0)

4-9

<!-- page: 42 -->
Creating Programs
4-10

 Sample program (12-bit mode: For the range of -10 V to +10 V)
The following program shows the case that the data of DT0 to DT3 is converted and output to
the CH0 to CH3 of the first expansion analog output unit. The range for checking digital values
written in the output area is changed.
<=
K-2000 , DT0
R9012
[ F0 MV
,  DT0
, WY2
]
1
< SET >
< RST >
Y2C
Y2D
>
1
>
>=
K 2000 , DT0
①
④
⑤
②
③
ⓐCH0
<=
K-2000 , DT1
R9012
[ F0 MV
,  DT1
, WY3
]
1
< SET >
< RST >
Y3C
Y3D
>
1
>
>=
K 2000 , DT1
①
②
③
ⓑCH1
< SET >
<=
K-2000 , DT2
R9012
[ F0 MV
,  DT2
, WY2
]
1
< RST >
Y2C
Y2D
>
1
>
>=
K 2000 , DT2
①
②
③
ⓒCH2
<=
K-2000 , DT3
R9012
[ F0 MV
,  DT3
, WY3
]
1
< RST >
< SET >
Y3C
Y3D
>
1
>
>=
K 2000 , DT3
①
②
③
ⓓCH3
⑥
⑦
④
⑤
⑥
⑦

<!-- page: 43 -->
**4.3** Analog Output Unit [AFP0RDA4(U)]

|(1)|R9012|Switches the timing of writing data by the scan pulse relay.|
|---|---|---|
|(2)|Checks whether the lower limit value is within the data range that the unit can convert correctly.||
|(3)|Checks whether the upper limit value is within the data range that the unit can convert correctly.||
|(4)|Y2C|Output data switching flags for even numbered channels. Channel numbers are specified by<br>the two-bit switching flags right after setting conversion data by the transfer instruction F0<br>MV.|
|(5)|Y2D||
|(6)|Y3C|Output data switching flags for odd numbered channels. Channel numbers are specified by<br>the two-bit switching flags right after setting conversion data by the transfer instruction F0<br>MV.|
|(7)|Y3D||
|(a)|It is executed when the scan pulse relay is ON and written data is within the upper and lower limits.<br>Data for CH0 is set in DT0, and CH0 is specified by the output data switching flag.||
|(b)|It is executed when the scan pulse relay is ON and written data is within the upper and lower limits.<br>Data for CH1 is set in DT1, and CH1 is specified by the output data switching flag.||
|(c)|It is executed when the scan pulse relay is OFF and written data is within the upper and lower limits.<br>Data for CH2 is set in DT2, and CH2 is specified by the output data switching flag.||
|(d)|It is executed when the scan pulse relay is OFF and written data is within the upper and lower limits.<br>Data for CH3 is set in DT3, and CH3 is specified by the output data switching flag.||

**KEY POINTS**

   - **In the FP0-A04-compatible 12-bit mode, Y2C, Y2D, Y3C and Y3D are used as**
**the output data switching flags. Note that the allocation is different from**
**that in the 14-bit mode.**

4-11

<!-- page: 44 -->
Creating Programs
4-12

 Sample program (12-bit mode: For the range of 4 to 20 mA)
The following program shows the case that the data of DT0 to DT3 is converted and output to
the CH0 to CH3 of the first expansion analog output unit. The range for checking digital values
written in the output area is changed.
<=
K      0 , DT0
R9012
[ F0 MV
,  DT0
, WY2
]
1
< SET >
< RST >
Y2C
Y2D
>
1
>
>=
K 4000 , DT0
①
④
⑤
②
③
ⓐCH0
<=
K      0 , DT1
R9012
[ F0 MV
,  DT1
, WY3
]
1
< SET >
< RST >
Y3C
Y3D
>
1
>
>=
K 4000 , DT1
①
②
③
ⓑCH1
< SET >
<=
K      0 , DT2
R9012
[ F0 MV
,  DT2
, WY2
]
1
< RST >
Y2C
Y2D
>
1
>
>=
K 4000 , DT2
①
②
③
ⓒCH2
<=
K      0 , DT3
R9012
[ F0 MV
,  DT3
, WY3
]
1
< RST >
< SET >
Y3C
Y3D
>
1
>
>=
K 4000 , DT3
①
②
③
ⓓCH3
⑥
⑦
④
⑤
⑥
⑦

<!-- page: 45 -->
**4.3** Analog Output Unit [AFP0RDA4(U)]

|(1)|R9012|Switches the timing of writing data by the scan pulse relay.|
|---|---|---|
|(2)|Checks whether the lower limit value is within the data range that the unit can convert correctly.||
|(3)|Checks whether the upper limit value is within the data range that the unit can convert correctly.||
|(4)|Y2C|Output data switching flags for even numbered channels. Channel numbers are specified by<br>the two-bit switching flags right after setting conversion data by the transfer instruction F0<br>MV.|
|(5)|Y2D||
|(6)|Y3C|Output data switching flags for odd numbered channels. Channel numbers are specified by<br>the two-bit switching flags right after setting conversion data by the transfer instruction F0<br>MV.|
|(7)|Y3D||
|(a)|It is executed when the scan pulse relay is ON and written data is within the upper and lower limits.<br>Data for CH0 is set in DT0, and CH0 is specified by the output data switching flag.||
|(b)|It is executed when the scan pulse relay is ON and written data is within the upper and lower limits.<br>Data for CH1 is set in DT1, and CH1 is specified by the output data switching flag.||
|(c)|It is executed when the scan pulse relay is OFF and written data is within the upper and lower limits.<br>Data for CH2 is set in DT2, and CH2 is specified by the output data switching flag.||
|(d)|It is executed when the scan pulse relay is OFF and written data is within the upper and lower limits.<br>Data for CH3 is set in DT3, and CH3 is specified by the output data switching flag.||

**KEY POINTS**

   - **In the FP0-A04-compatible 12-bit mode, Y2C, Y2D, Y3C and Y3D are used as**
**the output data switching flags. Note that the allocation is different from**
**that in the 14-bit mode.**

4-13

<!-- page: 46 -->
Creating Programs

**4.3.2 Writing of Digital Data for Output (14-bit Mode)**

With the analog output unit, the conversion output is performed by using two bits as the
switching flags of output channels and writing data.

 **I/O allocation (14-bit mode)**
In the 14-bit mode, the most significant two bits are used as the switching flags. They are
common to the flags for setting ranges.

|Y Y<br>3 3<br>F E<br>A A<br>1 0|Y<br>3<br>F|Y<br>3<br>E|Y<br>3<br>D|Y<br>3<br>C|Y<br>3<br>B|Y<br>3<br>A|Y<br>3<br>9|Y<br>3<br>8|Y<br>3<br>7|Y<br>3<br>6|Y<br>3<br>5|Y<br>3<br>4|Y<br>3<br>3|Y<br>3<br>2|Y<br>3<br>1|Y<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|Output data of CH1/CH3 (14bit)<br>Range setting||||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH1 output range setting||||||||||||||
|0|1||CH1 output data||||||||||||||
|1|0||CH3 output data||||||||||||||
|1|||CH3 output range setting||||||||||||||

 **Writing data for conversion**

|Y Y<br>2 2<br>F E<br>A A<br>1 0|Y<br>2<br>F|Y<br>2<br>E|Y<br>2<br>D|Y<br>2<br>C|Y<br>2<br>B|Y<br>2<br>A|Y<br>2<br>9|Y<br>2<br>8|Y<br>2<br>7|Y<br>2<br>6|Y<br>2<br>5|Y<br>2<br>4|Y<br>2<br>3|Y<br>2<br>2|Y<br>2<br>1|Y<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|Output data of CH0/CH2 (14bit)<br>Range setting||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH0 output range setting||||||||||||||
|0|1||CH0 output data||||||||||||||
|1|0||CH2 output data||||||||||||||
|1|||CH2 output range setting||||||||||||||

- The analog output unit writes the analog output digital data of a maximum of 4 channels to
two memory areas (WY2/WY3) by user programs. Output data switching flags for specifying
channels are allocated to the two bits of the memory area (WY2/WY3).

- In user programs, channels are specified by setting/resetting the output channel switching
flag right after setting a digital value in the memory area.

- As CH0 and CH2, and CH1 and CH3 use each common memory area, data cannot be
written to the unit in the same scan. Write data separated into two scans using scan pulse
relay R9012, etc. In the channels which are not allocated to the same memory area, data
can be written in the same scan.

|Example|Processing|Description|
|---|---|---|
|When CH0 and<br>CH1 are used|Writing CH0 data in WY2 at the time of “n” scan<br>Writing CH1 data in WY3 at the time of “n” scan|Data can be written in WY2 and WY3 at<br>the time of “n” scan.|
|When CH0 and<br>CH2 are used|Writing CH0 data in WY2 at the time of “n” scan<br>Writing CH2 data in WY2 at the time of “n+1” scan|Data can be written in WY2 once in 2<br>scanning processes (at the time of “n”<br>and “n+1” scan).|

4-14

<!-- page: 47 -->
**4.3** Analog Output Unit [AFP0RDA4(U)]

 **When data is regarded as an error**

- Digital data from the control unit is written in the Analog Output Unit.
When more than the specified amount of data (-8000 to 8000 for ± range, 0 to 16000 for +
range) is written in the Unit, the Unit regards the data as an error and writes the error flag in
WX2. As a result, the D/A conversion is not performed. For analog output, the previous data
remains unchanged. When the correct data is written, the error flag is cleared, and D/A
conversion is executed.

- Output data and output switching flag are allocated to the sane I/O number. Data error can
be detected successfully with the flags when the digital input value is within the range of 8192 to +8191 for ± range, 0 to 16383 for + range. Even when the digital input value is out of
the range, however, data conversion may be mistakenly conducted as shown below. To
prevent this problem, be sure to set up the program to check the upper and lower limits of
the digital value.

(Example): When writing K16384 in WY2

K16384= 0001 0000 0000 0000

Analog Output Unit regards Y2D and Y2C as output switching flags:

Y2F, Y2E = 01 <- CH0

Data =00 0000 0000 0000 <- 0

Consequently, the analog value that is equivalent to the digital value “0” is output from CH0.

 **Negative data**

- When the negative data (minus data) is written, set the output switching flag to two's
complement data. When specifying the minus data in the decimal data, the data
automatically becomes two's complement data. Then, set the output switching flag to two's
complement data in the same way as the plus data.

(Example): When writing -1 in CH0

-1 ＝ 1111 1111 1111 1111 <- Two’s complement

Setting the output switching flag: 0111 1111 1111 1111 (Bit F=1, Bit E=0 for CH0)

4-15

<!-- page: 48 -->
Creating Programs
4-16

 Sample program (14-bit mode: For ranges of -10 V to +10 V and -5 V to +5 V)
The following program shows the case that the data of DT0 to DT3 is converted and output to
the CH0 to CH3 of the first expansion analog output unit. The range for checking digital values
written in the output area is changed.
<=
K-8000 , DT0
R9012
[ F0 MV
,  DT0
, WY2
]
1
< SET >
< RST >
Y2E
Y2F
>
1
>
>=
K 8000 , DT0
①
②
③
ⓐCH0
<=
K-8000 , DT1
R9012
[ F0 MV
,  DT1
, WY3
]
1
< SET >
< RST >
Y3E
Y3F
>
1
>
>=
K 8000 , DT1
①
②
③
ⓑCH1
< SET >
<=
K-8000 , DT2
R9012
[ F0 MV
,  DT2
, WY2
]
1
< RST >
Y2E
Y2F
>
1
>
>=
K 8000 , DT2
①
②
③
ⓒCH2
<=
K-8000 , DT3
R9012
[ F0 MV
,  DT3
, WY3
]
1
< RST >
< SET >
Y3E
Y3F
>
1
>
>=
K 8000 , DT3
①
②
③
ⓓCH3
④
⑤
⑥
⑦
④
⑤
⑥
⑦

<!-- page: 49 -->
**4.3** Analog Output Unit [AFP0RDA4(U)]

|(1)|R9012|Switches the timing of writing data by the scan pulse relay.|
|---|---|---|
|(2)|Checks whether the lower limit value is within the data range that the unit can convert correctly.||
|(3)|Checks whether the upper limit value is within the data range that the unit can convert correctly.||
|(4)|Y2E|Output data switching flags for even numbered channels. Channel numbers are specified by<br>the two-bit switching flags right after setting conversion data by the transfer instruction F0<br>MV.|
|(5)|Y2F||
|(6)|Y3E|Output data switching flags for odd numbered channels. Channel numbers are specified by<br>the two-bit switching flags right after setting conversion data by the transfer instruction F0<br>MV.|
|(7)|Y3F||
|(a)|It is executed when the scan pulse relay is ON and written data is within the upper and lower limits.<br>Data for CH0 is set in DT0, and CH0 is specified by the output data switching flag.||
|(b)|It is executed when the scan pulse relay is ON and written data is within the upper and lower limits.<br>Data for CH1 is set in DT1, and CH1 is specified by the output data switching flag.||
|(c)|It is executed when the scan pulse relay is OFF and written data is within the upper and lower limits.<br>Data for CH2 is set in DT2, and CH2 is specified by the output data switching flag.||
|(d)|It is executed when the scan pulse relay is OFF and written data is within the upper and lower limits.<br>Data for CH3 is set in DT3, and CH3 is specified by the output data switching flag.||

**KEY POINTS**

   - **In the 14-bit mode, Y2E, Y2F, Y3E, and Y3F are used as the output data**
**switching flags. Note that the allocation is different from that in the FP0-**
**A04-compatible 12-bit mode.**

4-17

<!-- page: 50 -->
Creating Programs
4-18

 Sample program (14-bit mode: For ranges of 0 to 10 V, 0 to 5 V, 0 to 20 mA and 4 to
20 mA)
The following program shows the case that the data of DT0 to DT3 is converted and output to
the CH0 to CH3 of the first expansion analog output unit. The range for checking digital values
written in the output area is changed.
<=
K     0 , DT0
R9012
[ F0 MV
,  DT0
, WY2
]
1
< SET >
< RST >
Y2E
Y2F
>
1
>
>=
K16000 , DT0
①
②
③
ⓐCH0
<=
K     0 , DT1
R9012
[ F0 MV
,  DT1
, WY3
]
1
< SET >
< RST >
Y3E
Y3F
>
1
>
>=
K16000 , DT1
①
②
③
ⓑCH1
< SET >
<=
K     0 , DT2
R9012
[ F0 MV
,  DT2
, WY2
]
1
< RST >
Y2E
Y2F
>
1
>
>=
K16000 , DT2
①
②
③
ⓒCH2
<=
K     0 , DT3
R9012
[ F0 MV
,  DT3
, WY3
]
1
< RST >
< SET >
Y3E
Y3F
>
1
>
>=
K16000 , DT3
①
②
③
ⓓCH3
④
⑤
⑥
⑦
④
⑤
⑥
⑦

<!-- page: 51 -->
**4.3** Analog Output Unit [AFP0RDA4(U)]

|(1)|R9012|Switches the timing of writing data by the scan pulse relay.|
|---|---|---|
|(2)|Checks whether the lower limit value is within the data range that the unit can convert correctly.||
|(3)|Checks whether the upper limit value is within the data range that the unit can convert correctly.||
|(4)|Y2E|Output data switching flags for even numbered channels. Channel numbers are specified by<br>the two-bit switching flags right after setting conversion data by the transfer instruction F0<br>MV.|
|(5)|Y2F||
|(6)|Y3E|Output data switching flags for odd numbered channels. Channel numbers are specified by<br>the two-bit switching flags right after setting conversion data by the transfer instruction F0<br>MV.|
|(7)|Y3F||
|(a)|It is executed when the scan pulse relay is ON and written data is within the upper and lower limits.<br>Data for CH0 is set in DT0, and CH0 is specified by the output data switching flag.||
|(b)|It is executed when the scan pulse relay is ON and written data is within the upper and lower limits.<br>Data for CH1 is set in DT1, and CH1 is specified by the output data switching flag.||
|(c)|It is executed when the scan pulse relay is OFF and written data is within the upper and lower limits.<br>Data for CH2 is set in DT2, and CH2 is specified by the output data switching flag.||
|(d)|It is executed when the scan pulse relay is OFF and written data is within the upper and lower limits.<br>Data for CH3 is set in DT3, and CH3 is specified by the output data switching flag.||

**KEY POINTS**

   - **In the 14-bit mode, Y2E, Y2F, Y3E, and Y3F are used as the output data**
**switching flags. Note that the allocation is different from that in the FP0-**
**A04-compatible 12-bit mode.**

4-19

<!-- page: 52 -->
Creating Programs

**4.3.3 Switching of Output Range (14-bit Mode Only)**

When selecting the 14-bit mode in the analog output unit [AFP0RDA4(U)], the output range
can be switched by user programs. It can be set for each channel.

 **I/O allocation (External input WY)**

|Y Y<br>3 3<br>F E<br>A A<br>1 0|Y<br>3<br>F|Y<br>3<br>E|Y<br>3<br>D|Y<br>3<br>C|Y<br>3<br>B|Y<br>3<br>A|Y<br>3<br>9|Y<br>3<br>8|Y<br>3<br>7|Y<br>3<br>6|Y<br>3<br>5|Y<br>3<br>4|Y<br>3<br>3|Y<br>3<br>2|Y<br>3<br>1|Y<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|Output data of CH1/CH3 (14bit)<br>Range setting||||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH1 output range setting||||||||||||||
|0|1||CH1 output data||||||||||||||
|1|0||CH3 output data||||||||||||||
|1|||CH3 output range setting||||||||||||||

|Y Y<br>2 2<br>F E<br>A A<br>1 0|Y<br>2<br>F|Y<br>2<br>E|Y<br>2<br>D|Y<br>2<br>C|Y<br>2<br>B|Y<br>2<br>A|Y<br>2<br>9|Y<br>2<br>8|Y<br>2<br>7|Y<br>2<br>6|Y<br>2<br>5|Y<br>2<br>4|Y<br>2<br>3|Y<br>2<br>2|Y<br>2<br>1|Y<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|Output data of CH0/CH2 (14bit)<br>Range setting||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH0 output range setting||||||||||||||
|0|1||CH0 output data||||||||||||||
|1|0||CH2 output data||||||||||||||
|1|||CH2 output range setting||||||||||||||

Each output range is specified by setting the following constants.

|Item|Description|
|---|---|
|Output range setting|Input constants for specifying output ranges in the 14-bit area.<br>H30<br>-10 to +10V / 0 to 20mA<br>H31<br>-5 to +5V / 4 to 20mA<br>H32<br>0 to 10V<br>H33<br>0 to 5V|

 **Default settings**
The default settings are as follows; Output range for all channels: Voltage output range: -10 to
+10 V, Current output range: 0 to 20 mA.

4-20

<!-- page: 53 -->
**4.3** Analog Output Unit [AFP0RDA4(U)]

 **Sample program (Switching output range: For CH0/CH1)**
The following program shows the case that the output ranges of CH0 and CH1 of the first
expansion analog input unit is set.

④

Y2E

① ②

Y3E

⑥

 **Sample program (Switching output range: For CH2/CH3)**
The following program shows the case that the output ranges of CH2 and CH3 of the first
expansion analog input unit is set.

④

Y2E

① ②

< SET >

⑥

|R|[ F0 MV, H30, W R3 ① （ ） DF||WY3 ③|] < SET > < SET > Y3E Y3F ⑦|
|---|---|---|---|---|
|① <br>|Input a constant for specifying an output<br>range.||H30|-10 to +10V / 0～20mA|
|① <br>|Input a constant for specifying an output<br>range.||H31|-5 to +5V / 4～20mA|
|① <br>|Input a constant for specifying an output<br>range.||H32|0 to 10V|
|① <br>|Input a constant for specifying an output<br>range.||H33|0 to 5V|
|② <br>|WY2|Set it for switching the output range of CH0 or HC2.|||
|<br>③ <br>|WY3|Set it for switching the output range of CH1 or HC3.|||
|<br>④ <br>|Y2E|Output data switching flags for even numbered channels. When Y2E/Y2F is OFF, the output<br>range of CH0 is set. When Y2E/Y2F is ON, the output range of CH2 is set.|||
|<br>⑤ <br>|Y2F||||
|<br>⑤ <br>|Y3E|Output data switching flags for odd numbered channels. When Y3E/Y3F is OFF, the output range<br>of CH1 is set. When Y3E/Y3F is ON, the output range of CH3 is set.|||
|<br>⑦|Y3F||||

**KEY POINTS**

    - **For CH0/CH1, the output switching flags are reset. For CH2/CH3, the output**
**switching flags are set.**

    - **The output switching flags (bit F/bit E) are also used for setting output data.**
**Create a program not to overwrite each other during an operation**
**processing.**

4-21

<!-- page: 54 -->
Creating Programs

**4.3.4 Status Information (12-bit mode)**

With the analog output unit, the following information can be monitored in the external input
area WX.

|I/O No.|Description||
|---|---|---|
|X20|Analog output unit power|0: OFF, 1:ON、|
|X21-X23|Used in the system||
|X24|CH0 data writing status|0:Normal, 1:Error (Note 1)<br>An error occurs when data written to the memory area (WY2/WY3) is<br>out of each range, and the data conversion is not performed. The<br>error is cleared when data within the range is written, and the<br>conversion is performed.|
|X25|CH1 data writing status||
|X26|CH2 data writing status||
|X27|CH3 data writing status||
|X28-X2F|Used in the system||

(Note 1): Output data and output CH switch flag are allocated to the same I/O number. Data error can be detected

successfully with the flags when the digital input value is within the range of K-4096 to K4095.
Even when the digital input value is out of the range, however, data conversion may be mistakenly conducted.
To prevent this problem, be sure to set up the program to check the upper and lower limits of the digital value.

4-22

<!-- page: 55 -->
**4.3** Analog Output Unit [AFP0RDA4(U)]

**4.3.5 Status information (14-bit mode)**

With the analog output unit, the following information can be monitored in the external input
area WX.

|I/O No.|Description||
|---|---|---|
|X20|Analog output unit power|0:OFF, 1:ON、|
|X21-X23|Used in the system||
|X24|CH0 data writing status|0:Normal, 1:Error (Note 1)<br>An error occurs when data written to the memory area (WY2/WY3) is<br>out of each range, and the data conversion is not performed. The<br>error is cleared when data within the range is written, and the<br>conversion is performed.|
|X25|CH1 data writing status||
|X26|CH2 data writing status||
|X27|CH3 data writing status||
|X28-X2F|Used in the system||
|X30-X33|CH0 range setting state|The state of a specified output range can be monitored. The following<br>constants are stored for each range.<br>H0: -10V to +10V, 0mA to 20mA<br>H1: -5V to +5V,4mA to 20mA<br>H2: 0V to 10V<br>H3: 0V to 5V|
|X34-X37|CH1 range setting state|Same as above.|
|X38-X3B|CH2 range setting state|Same as above.|
|X3C-X3F|CH3 range setting state|Same as above.|

(Note 1):As output data and the output switching flag are allocated to the same I/O, a data error is detected correctly

only when a digital input value is within (K-8192 to K8191) for the ±range and (K0 to K16383) for the + range. In
the case of digital input values exceeding these ranges, data may be converted without an error, so always
insert a program which checks the upper and lower limits.
(Note 2): In the 14-bit mode, the range setting state of each channel specified in WY2 and WY3 can be confirmed.

4-23

<!-- page: 56 -->
Creating Programs

**4.4 Analog I/O Unit [AFP0RA21(U)/A42(U)]**

**4.4.1 Reading of Analog Input Values for AFP0RA21(U)**

With the analog input unit [AFP0RA21(U)], data can be read as signed 16-bit data as is.

 **I/O allocation (External input WX)**

|X<br>3<br>F|X<br>3<br>E|X<br>3<br>D|X<br>3<br>C|X<br>3<br>B|X<br>3<br>A|X<br>3<br>9|X<br>3<br>8|X<br>3<br>7|X<br>3<br>6|X<br>3<br>5|X<br>3<br>4|X<br>3<br>3|X<br>3<br>2|X<br>3<br>1|X<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Conversion data of  CH1<br>(16 bit with sign)||||||||||||||||

|X<br>2<br>F|X<br>2<br>E|X<br>2<br>D|X<br>2<br>C|X<br>2<br>B|X<br>2<br>A|X<br>2<br>9|X<br>2<br>8|X<br>2<br>7|X<br>2<br>6|X<br>2<br>5|X<br>2<br>4|X<br>2<br>3|X<br>2<br>2|X<br>2<br>1|X<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Conversion data of  CH0<br>(16 bit with sign)||||||||||||||||

|WX3|WX2|
|---|---|
|CH1data|CH0 data|

 **Sample program for AFP0RA21(U)**
The following program shows the case that conversion data of the first expansion analog input
unit [AFP0RA21(U)] (CH0 to CH7) is read and stored in DT0 to DT7.

|ⓐ|The conversion data of CH0 is stored into DT0.|
|---|---|
|ⓑ|The conversion data of CH1 is stored into DT1.|

4-24

ⓐ

ⓑ

<!-- page: 57 -->
**4.4** Analog I/O Unit [AFP0RA21(U)/A42(U)]

**4.4.2 Reading of Analog Input Values for AFP0RA42(U)**

The analog input unit uses the most significant 2 bits as a flag for switching channels and
reads conversion data sequentially.

 **I/O allocation (External input WX)**

|X<br>3<br>F|X<br>3<br>E|X<br>3<br>D|X<br>3<br>C|X<br>3<br>B|X<br>3<br>A|X<br>3<br>9|X<br>3<br>8|X<br>3<br>7|X<br>3<br>6|X<br>3<br>5|X<br>3<br>4|X<br>3<br>3|X<br>3<br>2|X<br>3<br>1|X<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|A<br>1|A<br>0|Conversion data of CH1/CH3<br>(14 bit with sign)||||||||||||||

|X<br>2<br>F|X<br>2<br>E|X<br>2<br>D|X<br>2<br>C|X<br>2<br>B|X<br>2<br>A|X<br>2<br>9|X<br>2<br>8|X<br>2<br>7|X<br>2<br>6|X<br>2<br>5|X<br>2<br>4|X<br>2<br>3|X<br>2<br>2|X<br>2<br>1|X<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Conversion data of CH0/CH2<br>(16 bit with sign)||||||||||||||||

Conversion data switch flag

|A1|A0|WX3|WX2|
|---|---|---|---|
|0||CH1 data|CH0 data|
|0|1|CH3 data|CH2 data|

 **Role of conversion data switching flag**

- The analog I/O unit [AFP0RA42(U)] reads the analog input data of a maximum of 4 channels
using two memory areas (WX2 and WX3). The most significant two bits are allocated as a
conversion data switching flag for distinguishing channels.

- Conversion data of even numbered channels can be read as 16-bit data as they are.

- As conversion data of odd numbered channels contain the conversion data switching flag of
most significant two bits, mask processing needs to be applied to the data with a user
program. Plus conversion data should be masked by "00", and minus conversion data
should be masked by "11". Create a program in reference to the following programs.

(Example): For reading data of CH3

|CH3 data|WX3|Data after masking|Description|
|---|---|---|---|
|1|0100 0000 0000 0001|0000 0000 0000 0001|Most significant two bits are<br>masked by "00".|
|-1|0111 1111 1111 1111|1111 1111 1111 1111|Most significant two bits are<br>masked by "11".|

4-25

<!-- page: 58 -->
Creating Programs

 **Sample program (AFP0RA42(U): For ranges of -10 V to +10 V and -5 V to +5 V)**
The following program shows the case that conversion data of the first expansion analog I/O
unit [AFP0RA42(U)] (CH0 to CH3) is read and stored in DT0 to DT3.

ⓑ

ⓒ

①

|||[ F65 WAN, WX3, H3FFF, DT3 ] X3D ② [ F66 WOR, WX3, HC000, DT3 ] X3D ② ⓔ ⓕ|
|---|---|---|
|(1)|X3E|The channels of conversion data read by turning on/off the conversion data switching flag X3E<br>are distinguished.|
|(2)|X3D|The signs of read conversion data of CH1/CH3 are distinguished. When plus, OFF. When minus,<br>ON.|
|(a)|The conversion data of CH0 is transferred to DT0.||
|(b)|When the data of CH1 is positive, the most significant two bits are masked by "00" with F65 WAN (AND)<br>instruction, and the data is stored in DT1.||
|(c)|When the data of CH1 is negative, the most significant two bits are masked by "11" with F66 WOR (OR)<br>instruction, and the data is stored in DT1.||
|(d)|The conversion data of CH2 is transferred to DT2.||
|(e)|When the data of CH3 is positive, the most significant two bits are masked by "00" with F65 WAN (AND)<br>instruction, and the data is stored in DT3.||
|(f)|When the data of CH3 is negative, the most significant two bits are masked by "11" with F66 WOR (OR)<br>instruction, and the data is stored in DT3.||

4-26

<!-- page: 59 -->
**4.4** Analog I/O Unit [AFP0RA21(U)/A42(U)]

 **Sample program (AFP0RA42(U): (For ranges of 0 to 10 V, 0 to 5 V and 0 to 20 mA)**

ⓑ

①

|||[ F65 WAN, WX3, H3FFF, DT3 ] ⓓ|
|---|---|---|
|(1)|X3E|The channels of conversion data read by turning on/off the conversion data switching flags X3F<br>and X3E are distinguished.|
|(a)|The conversion data of CH0 is stored into DT0.||
|(b)|The most significant two bits are masked by "00" with F65 WAN (AND) instruction, and the data is stored in<br>DT1. (Note)||
|(c)|The conversion data of CH2 is stored into DT2.||
|(d)|The most significant two bits are masked by "00" with F65 WAN (AND) instruction, and the data is stored in<br>DT3.||

(Note): In the case of data of CH1, it can be replaced with the transfer instruction F0 MV as the conversion data

switching flag is "00".

4-27

<!-- page: 60 -->
Creating Programs

**4.4.3 Writing of Digital Data for Output (12-bit Mode)**

The analog I/O unit [AFP0RA21(U)/A42(U)] writes data for conversion as the output switching
flags are not contained in the 12-bit mode.

|WY3|WY2|
|---|---|
|CH1 data|CH0 data|

 **Writing data for conversion**

- The analog I/O unit writes the analog output digital data of a maximum of 2 channels to two
memory areas (WY2/WY3) by user programs.

    - **Always insert a program which checks the upper and lower limits to make**
**written digital values be within the allowable data ranges referring the**
**programs described on the following pages.**

|Mode|Range setting|Lower limit|Upper limit|
|---|---|---|---|
|12-bit mode|± range|-2000|2000|
|12-bit mode|+ range|0|4000|

 **Sample program (12-bit mode: -10V to +10V range)**
The following program shows the case that the data of DT0 to DT1 is converted and output to
the CH0 to CH1 of the first expansion analog I/O unit [AFP0RA21(U)/A42(U)].

ⓐCH0

ⓑCH1

4-28

<!-- page: 61 -->
**4.4** Analog I/O Unit [AFP0RA21(U)/A42(U)]

 **Sample program (12-bit mode: 0 to 20mA range)**

ⓐCH0

ⓑCH1

|(1)|R9010|Always ON relay|
|---|---|---|
|(2)|Checks whether the lower limit value is within the data range that the unit can convert correctly.||
|(3)|Checks whether the upper limit value is within the data range that the unit can convert correctly.||
|(a)|It is executed when the execution condition is ON and written data is within the upper and lower limits.<br>Data for CH0 is set in DT0, and CH0 is specified by the output data switching flag.||
|(b)|It is executed when the execution condition is ON and written data is within the upper and lower limits.<br>Data for CH1 is set in DT1, and CH1 is specified by the output data switching flag.||

4-29

<!-- page: 62 -->
Creating Programs

**4.4.4 Writing of Digital Data for Output (14-bit Mode)**

With the analog I/O unit [AFP0RA21(U)/A42(U)], the conversion output is performed by using
two bits as the switching flags of output channels and writing data.

 **I/O allocation (14-bit mode)**
In the 14-bit mode, the most significant two bits are used as the switching flags. They are
common to the flags for setting ranges.

|Y Y<br>3 3<br>F E<br>A A<br>1 0|Y<br>3<br>F|Y<br>3<br>E|Y<br>3<br>D|Y<br>3<br>C|Y<br>3<br>B|Y<br>3<br>A|Y<br>3<br>9|Y<br>3<br>8|Y<br>3<br>7|Y<br>3<br>6|Y<br>3<br>5|Y<br>3<br>4|Y<br>3<br>3|Y<br>3<br>2|Y<br>3<br>1|Y<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0||Output data of CH1 (14bit)<br>Input average setting: CH0-CH3<br>CH1 output range setting|||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH1 output data setting||||||||||||||
|0|1||Input average setting||||||||||||||
|1|0||CH1 output range setting||||||||||||||
|1|||CH1 output data setting||||||||||||||

 **Writing data for conversion**

|Y Y<br>2 2<br>F E<br>A A<br>1 0|Y<br>2<br>F|Y<br>2<br>E|Y<br>2<br>D|Y<br>2<br>C|Y<br>2<br>B|Y<br>2<br>A|Y<br>2<br>9|Y<br>2<br>8|Y<br>2<br>7|Y<br>2<br>6|Y<br>2<br>5|Y<br>2<br>4|Y<br>2<br>3|Y<br>2<br>2|Y<br>2<br>1|Y<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|Output data of CH0 (14bit)<br>Input average setting: CH0-CH3<br>CH0 output range setting||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH0 output data setting||||||||||||||
|0|1||Input range setting||||||||||||||
|1|0||CH0 output range setting||||||||||||||
|1|||CH0 output data setting||||||||||||||

- The analog I/O unit writes the analog output digital data of a maximum of 2 channels to two
memory areas (WY2/WY3) by user programs.

    - **Protect output switching flags from being overwritten by a subsequent**
**program after writing data. Output data becomes invalid.**

    - **Always insert a program which checks the upper and lower limits to make**
**written digital values be within the allowable data ranges referring the**
**programs described on the following pages.**

|Mode|Range setting|Lower limit|Upper limit|
|---|---|---|---|
|14-bit mode|±range|-8000|8000|
|14-bit mode|+range|0|16000|

    - **For the analog I/O unit [AFP0RA21(U)/A42(U)], the data setting becomes**
**valid when the output switching flags (Y2F, Y2E) or (Y3F, Y3E) are (0, 0) or**
**(1, 1). When written digital values are within the range in the above table, it**
**is not necessary to add programs for setting or setting the output switching**
**flags after data transmission like the following programs because the**
**output switching flags (Y2F, Y2E) or (Y3F, Y3E) are always (0, 0) or (1, 1).**

4-30

<!-- page: 63 -->
**4.4** Analog I/O Unit [AFP0RA21(U)/A42(U)]

 **Sample program (14-bit mode: For ranges of -10 V to +10 V and -5 V to +5 V)**
The following program shows the case that the data of DT0 to DT1 is converted and output to
the CH0 to CH1 of the first expansion analog I/O unit [AFP0RA21(U)/A42(U)]. The range for
checking digital values written in the output area is changed.

ⓐCH0

ⓑCH1

 **Sample program (14-bit mode: (For ranges of 0 to 10 V, 0 to 5 V, 0 to 20 mA and 4 to**

**20 mA)**

ⓐCH0

ⓑCH1

|(1)|R9010|Always ON relay|
|---|---|---|
|(2)|Checks whether the lower limit value is within the data range that the unit can convert correctly.||
|(3)|Checks whether the upper limit value is within the data range that the unit can convert correctly.||
|(a)|It is executed when the execution condition is ON and written data is within the upper and lower limits.<br>Data for CH0 is set in DT0, and CH0 is specified by the output data switching flag.||
|(b)|It is executed when the execution condition is ON and written data is within the upper and lower limits.<br>Data for CH1 is set in DT1, and CH1 is specified by the output data switching flag.||

4-31

<!-- page: 64 -->
Creating Programs

**4.4.5 Switching of Input Range and Averaging Method (14-bit Mode Only)**

When selecting the 14-bit mode in the analog I/O unit [AFP0RA21(U)/A42(U)], the input range
or averaging method for each channel can be set by user programs.

 **I/O allocation (External output WY)**

|Y Y<br>3 3<br>F E<br>A A<br>1 0|Y<br>3<br>F|Y<br>3<br>E|Y<br>3<br>D|Y<br>3<br>C|Y<br>3<br>B|Y<br>3<br>A|Y<br>3<br>9|Y<br>3<br>8|Y<br>3<br>7|Y<br>3<br>6|Y<br>3<br>5|Y<br>3<br>4|Y<br>3<br>3|Y<br>3<br>2|Y<br>3<br>1|Y<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0||Output data of CH1 (14bit)<br>Input average setting: CH0-CH3<br>CH1 output range setting|||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH1 output data setting||||||||||||||
|0|1||Input average setting||||||||||||||
|1|0||CH1 output range setting||||||||||||||
|1|||CH1 output data setting||||||||||||||

|Y Y<br>2 2<br>F E<br>A A<br>1 0|Y<br>2<br>F|Y<br>2<br>E|Y<br>2<br>D|Y<br>2<br>C|Y<br>2<br>B|Y<br>2<br>A|Y<br>2<br>9|Y<br>2<br>8|Y<br>2<br>7|Y<br>2<br>6|Y<br>2<br>5|Y<br>2<br>4|Y<br>2<br>3|Y<br>2<br>2|Y<br>2<br>1|Y<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|Output data of CH0 (14bit)<br>Input average setting: CH0-CH3<br>CH0 output range setting||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH0 output data setting||||||||||||||
|0|1||Input range setting||||||||||||||
|1|0||CH0 output range setting||||||||||||||
|1|||CH0 output data setting||||||||||||||

Set the contents allocated to CH0 to CH3 for the input averaging processing and input range
by replacing the following 8-bit data with Hex data.

||Y<br>3<br>F|Y<br>3<br>E|Y<br>3<br>D|Y<br>3<br>C|Y<br>3<br>B|Y<br>3<br>A|Y<br>3<br>9|Y<br>3<br>8|Y<br>3<br>7|Y<br>3<br>6|Y<br>3<br>5|Y<br>3<br>4|Y<br>3<br>3|Y<br>3<br>2|Y<br>3<br>1|Y<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||A<br>1|A<br>0|||||||CH3<br><br>||CH2<br><br>||CH1<br><br>||CH0<br><br>||
||A<br>1|A<br>0|Specify 0||||||<br>D<br>1|<br>D<br>0|<br>D<br>1|<br>D<br>0|<br>D<br>1|<br>D<br>0|<br>D<br>1|<br>D<br>0|
|D1|D0||Averaging (Common to each channel)<br>||||||||||||||
|0|||Moving average 10 times (Max. and<br>min. removal)||||||||||||||
|0|1||<br>No. of averaging times: 64||||||||||||||
|1|0||No. of averaging times: 128||||||||||||||
|1|||No averaging||||||||||||||

 **Default settings**

||Y<br>2<br>F|Y<br>2<br>E|Y<br>2<br>D|Y<br>2<br>C|Y<br>2<br>B|Y<br>2<br>A|Y<br>2<br>9|Y<br>2<br>8|Y<br>2<br>7|Y<br>2<br>6|Y<br>2<br>5|Y<br>2<br>4|Y<br>2<br>3|Y<br>2<br>2|Y<br>2<br>1|Y<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||A<br>1|A<br>0|||||||CH3<br><br>||CH2<br><br>||CH1<br><br>||CH0<br><br>||
||A<br>1|A<br>0|Specify 0||||||<br>D<br>1|<br>D<br>0|<br>D<br>1|<br>D<br>0|<br>D<br>1|<br>D<br>0|<br>D<br>1|<br>D<br>0|
|D1|D0||Range (Common to each channel)||||||||||||||
|0|||-10V to +10V||||||||||||||
|0|1||-5V to +5V||||||||||||||
|1|0||0 to 10V||||||||||||||
|1|||0 to 5V / 0 to 20mA||||||||||||||

The default settings are as follows; Input range for all channels: -10 to +10 V, Averaging
processing: Moving average processing 10 times (Max. and min. removal). The averaging
processing is enabled when the mode switch No. 5 is ON.

4-32

<!-- page: 65 -->
**4.4** Analog I/O Unit [AFP0RA21(U)/A42(U)]

 **Sample program (Input range switching)**
The following program shows the case that the input range of CH0 to CH3 of the first
expansion analog I/O unit [AFP0RA21(U)/A42(U)] is set.

Y2E

①

|①|Input a constant for specifying an input range. Set it according to the I/O allocation on the previous page.<br>In the above sample program, HF0 is input for setting Y27-Y24 to 1 and Y23-Y20 to 0.<br>The range for CH3/CH2 is 0 to 5 V/0 to 20 mA, and that for CH1/CH0 is -10 V to +10 V.||
|---|---|---|
|② <br>|WY2|Set it for switching the input range.|
|<br>③ <br>|Y2E|Data switching flags. When Y2E is ON and Y2F is OFF, the input range is set.|
|<br>④|Y2F||

 **Sample program (Input averaging switching)**
The following program shows the case that the averaging processing method of CH0 to CH3
of the first expansion analog I/O unit [AFP0RA21(U)/A42(U)] is set.

Y3E

|①|Input a constant for specifying an averaging method. Set it according to the I/O allocation on the previous<br>page.<br>In the above sample program, HF0 is input for setting Y37-Y34 to 1 and Y33-Y30 to 0.<br>The method of CH3/CH2 is no averaging processing, and that of CH1/CH0 is moving average 10 times.||
|---|---|---|
|② <br>|WY3|Set it for switching the averaging processing method.|
|<br>③ <br>|Y3E|Data switching flags. When Y3E is ON and Y3F is OFF, the averaging method of input is set.|
|<br>④|Y3F||

**KEY POINTS**

- **The input range setting and the input averaging method for four channels**
**are set collectively.**

4-33

<!-- page: 66 -->
Creating Programs

**4.4.6 Switching of Output Range (14-bit Mode Only)**

When selecting the 14-bit mode in the analog I/O unit [AFP0RA21(U)/A42(U)], the output
range can be switched by user programs. It can be set for each channel.

 **I/O allocation (External output WY)**

|Y Y<br>3 3<br>F E<br>A A<br>1 0|Y<br>3<br>F|Y<br>3<br>E|Y<br>3<br>D|Y<br>3<br>C|Y<br>3<br>B|Y<br>3<br>A|Y<br>3<br>9|Y<br>3<br>8|Y<br>3<br>7|Y<br>3<br>6|Y<br>3<br>5|Y<br>3<br>4|Y<br>3<br>3|Y<br>3<br>2|Y<br>3<br>1|Y<br>3<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0||Output data of CH1 (14bit)<br>Input average setting: CH0-CH3<br>CH1 output range setting|||||||||||||
|Y<br>3<br>F<br>Y<br>3<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH1 output data setting||||||||||||||
|0|1||Input a average setting||||||||||||||
|1|0||CH1 output range setting||||||||||||||
|1|||CH1 output data setting||||||||||||||

|Y Y<br>2 2<br>F E<br>A A<br>1 0|Y<br>2<br>F|Y<br>2<br>E|Y<br>2<br>D|Y<br>2<br>C|Y<br>2<br>B|Y<br>2<br>A|Y<br>2<br>9|Y<br>2<br>8|Y<br>2<br>7|Y<br>2<br>6|Y<br>2<br>5|Y<br>2<br>4|Y<br>2<br>3|Y<br>2<br>2|Y<br>2<br>1|Y<br>2<br>0|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|||||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|Output data of CH0 (14bit)<br>Input average setting: CH0-CH3<br>CH0 output range setting||||||||||||||
|Y<br>2<br>F<br>Y<br>2<br>E<br>A<br>1<br>A<br>0|A<br>1|A<br>0|||||||||||||||
|A1|A0||Item||||||||||||||
|0|||CH0 output data setting||||||||||||||
|0|1||Input range setting||||||||||||||
|1|0||CH0 output range setting||||||||||||||
|1|||CH0 output data setting||||||||||||||

Each output range is specified by setting the following constants.

|Item|Description|
|---|---|
|Output range setting|Input constants for specifying output ranges in the 14-bit area.<br>H30<br>－10 to +10V / 0 to 20mA<br>H31<br>－5 to +5V / 4 to 20mA<br>H32<br>0 to 10V<br>H33<br>0 to 5V|

 **Default settings**
The default settings are as follows; Output range for all channels: Voltage output range: -10 to
+10 V, Current output range: 0 to 20 mA.

**KEY POINTS**

    - **The output ranges are set for two channels separately.**

4-34

<!-- page: 67 -->
**4.4** Analog I/O Unit [AFP0RA21(U)/A42(U)]

 **Sample program (Output range switching)**
The following program shows the case that the input range of CH0 and CH1 of the first
expansion analog I/O unit [AFP0RA21(U)/A42(U)] is set.

Y2E

① ②

< SET >

|R|[ F0 MV, H30, W R0 ① （ ） DF||WY3 ③|] < RST > < SET > Y3E Y3F|
|---|---|---|---|---|
|① <br>|Input a constant for specifying an output<br>range.||H30|-10 to +10V / 0 to 20mA|
|① <br>|Input a constant for specifying an output<br>range.||H31|-5 to +5V / 4 to 20mA|
|① <br>|Input a constant for specifying an output<br>range.||H32|0 to 10V|
|① <br>|Input a constant for specifying an output<br>range.||H33|0 to 5V|
|② <br>|WY2|Set it for switching the output range of CH0.|||
|<br>③ <br>|WY3|Set it for switching the output range of CH1.|||
|<br>④ <br>|Y2E|Output data switching flag for CH0. When Y2E is OFF and Y2F is ON, the output range of CH0 is<br>set.|||
|<br>⑤ <br>|Y2F||||
|<br>⑤ <br>|Y3E|Output data switching flag for CH1. When Y3E is OFF and Y3F is ON, the output range of CH1 is<br>set.|||
|<br>⑦|Y3F||||

4-35

<!-- page: 68 -->
Creating Programs

**4.5 I/O Conversion Characteristics**

**4.5.1 Input Conversion Characteristics (Voltage Range)**

|Conversion characteristic|Correspondence table of A/D Conversion<br>values|||
|---|---|---|---|
||Input voltage (V)|Digital value||
||Input voltage (V)|12-bit|14-bit|
||-10.0|-2000|-8000|
||-5.0|-1000|-4000|
||0|||
||5.0|1000|4000|
||10.0|2000|8000|
||**If the input value is out of the range**|||
||Input voltage (V)|Digital value||
||Input voltage (V)|12-bit|14-bit|
||-10V or less|-2000|-8000|
||10V or more|2000|8000|

(Note 1): In the analog input unit Ver.1.1 or earlier or the analog I/O unit, a digital conversion value equivalent to the

analog input of approx. 2 V is saved in the device (WX), for the channels to which no input is connected. The
analog input unit Ver.1.2 or later are equivalent to approx. 0V.

|Conversion characteristic|Correspondence table of A/D Conversion<br>values||
|---|---|---|
||Input voltage (V)|Digital value|
||Input voltage (V)|14-bit|
||-5.0|-8000|
||-2.5|-4000|
||0||
||2.5|4000|
||5.0|8000|
||**If the input value is out of the range**||
||Input voltage (V)|Digital value|
||Input voltage (V)|14-bit|
||-5V or less|-8000|
||5V or more|8000|

(Note 1): In the analog input unit Ver.1.1 or earlier or the analog I/O unit, a digital conversion value equivalent to the

analog input of approx. 2 V is saved in the device (WX), for the channels to which no input is connected. The
analog input unit Ver.1.2 or later are equivalent to approx. 0V.

4-36

<!-- page: 69 -->
**4.5** I/O Conversion Characteristics

|Conversion characteristic|Correspondence table of A/D Conversion<br>values||
|---|---|---|
||Input voltage (V)|Digital value|
||Input voltage (V)|14-bit|
||0.0|0|
||2.5|4000|
||5.0|8000|
||7.5|12000|
||10.0|16000|
||**Processing if the range is exceeded**||
||Input voltage (V)|Digital value|
||Input voltage (V)|14-bit|
||0V or less (including<br>negative value)|0|
||10V or more|16000|

(Note 1): In the analog input unit Ver.1.1 or earlier or the analog I/O unit, a digital conversion value equivalent to the

analog input of approx. 2 V is saved in the device (WX), for the channels to which no input is connected. The
analog input unit Ver.1.2 or later are equivalent to approx. 0V.

|Conversion characteristic|Correspondence table of A/D Conversion<br>values|||
|---|---|---|---|
||Input voltage (V)|Digital value||
||Input voltage (V)|12-bit|14-bit|
||0.0|0||
||1.25|1000|4000|
||2.5|2000|8000|
||3.75|3000|12000|
||5.0|4000|16000|
||**Processing if the range is exceeded**|||
||Input voltage (V)|Digital value||
||Input voltage (V)|12-bit|14-bit|
||0V or less (including<br>negative value)|0||
||5V or more|4000|16000|

(Note 1): In the analog input unit Ver.1.1 or earlier or the analog I/O unit, a digital conversion value equivalent to the

analog input of approx. 2 V is saved in the device (WX), for the channels to which no input is connected. The
analog input unit Ver.1.2 or later are equivalent to approx. 0V.

4-37

<!-- page: 70 -->
Creating Programs

|Conversion characteristic|Correspondence table of A/D Conversion<br>values||
|---|---|---|
||Input voltage (mV)|Digital value|
||Input voltage (mV)|12-bit|
||-100.0|-2000|
||-75.0|-1500|
||-50.0|-1000|
||-25.0|-500|
||0.0|0|
||+25.0|+500|
||+50.0|+1000|
||+75.0|+1500|
||+100.0|+2000|
||**Processing if the range is exceeded**||
||Input voltage (V)|Digital value|
||Input voltage (V)|12-bit|
||-100mV or less|-2000|
||+100mV or more|+2000|

(Note 1): Installed in the unit of Ver.1.2 and after (only 12-bit mode).

4-38

<!-- page: 71 -->
**4.5** I/O Conversion Characteristics

**4.5.2 Input conversion Characteristics (Current Range)**

|Conversion characteristic|Correspondence table of A/D Conversion<br>values|||
|---|---|---|---|
||Input current (mA)|Digital value||
||Input current (mA)|12-bit|14-bit|
||0.0|0||
||5.0|1000|4000|
||10.0|2000|8000|
||15.0|3000|12000|
||20.0|4000|16000|
||**Processing if the range is exceeded**|||
||Input current (mA)|Digital value||
||Input current (mA)|12-bit|14-bit|
||0mA or less (including<br>negative value)|0||
||20mA or more|4000|16000|

4-39

<!-- page: 72 -->
Creating Programs

**4.5.3 Output conversion Characteristics (Voltage Range)**

|Conversion characteristic|Correspondence table of D/A Conversion values|||
|---|---|---|---|
||Digital value||Output voltage (V)|
||12-bit|14-bit||
||-2000|-8000|-10.0|
||-1000|-4000|-5.0|
||0||0.0|
||1000|4000|5.0|
||2000|8000|10.0|
||**Processing if the range is exceeded**|||
||Digital input value||Output voltage (V)|
||-2001 or less|-8001 or less|Refer to the following<br>notes.|
||2001 or more|8001 or more||

|Conversion characteristic|Correspondence table of D/A Conversion values||
|---|---|---|
||Digital value<br>14-bit|Output voltage (V)|
||-8000|-5.0|
||-4000|-2.5|
||0|0.0|
||4000|2.5|
||8000|5.0|
||**Processing if the range is exceeded**||
||Digital input value|Output voltage (V)|
||-8001 or less|Refer to the following<br>notes.|
||8001 or more||

**KEY POINTS**

    - **The following operations are performed when a value exceeding the**
**allowable range is written. Always insert a program for checking the upper**
**and lower limits right before a program for writing data.**

|Mode|Data range||Description|
|---|---|---|---|
|12-bit<br>mode|-2049 or less|2048 or more|The bits D and C of a written value may be regarded as<br>channel switching flags and converted to an unintended<br>value and output.|
|12-bit<br>mode|-2048 to -2001|2001 to 2047|The value does not change, and the previous value is<br>held.|
|14-bit<br>mode|-8193 or less|8192 or more|The bits F and E of a written value may be regarded as<br>channel switching flags and converted to an unintended<br>value and output.|
|14-bit<br>mode|-8192 to -8001|8001 to 8191|The value does not change, and the previous value is<br>held.|

4-40

<!-- page: 73 -->
**4.5** I/O Conversion Characteristics

|Conversion characteristic|Correspondence table of D/A Conversion<br>values||
|---|---|---|
||Digital value<br>14-bit|Output voltage (V)|
||0|0.0|
||4000|2.5|
||8000|5.0|
||12000|7.5|
||16000|10.0|
||**Processing if the range is exceeded**||
||Digital input value|Output voltage (V)|
||Including negative value|Refer to the following<br>notes.|
||16001 or more||

|Conversion characteristic|Correspondence table of D/A Conversion<br>values||
|---|---|---|
||Digital value<br>14-bit|Output voltage (V)|
||0|0.0|
||4000|1.25|
||8000|2.5|
||12000|3.75|
||160000|5.0|
||**Processing if the range is exceeded**||
||Digital input value|Output voltage (V)|
||Including negative value|Refer to the following<br>notes.|
||16001 or more||

**KEY POINTS**

   - **The following operations are performed when a value exceeding the**
**allowable range is written. Always insert a program for checking the upper**
**and lower limits right before a program for writing data.**

|Mode|Data range||Description|
|---|---|---|---|
|14-bit<br>mode|-1 or less|16384 or more|The bits F and E of a written value may be regarded as<br>channel switching flags and converted to an unintended<br>value and output.|
|14-bit<br>mode|---|16001 to 16383|The value does not change, and the previous value is<br>held.|

4-41

<!-- page: 74 -->
Creating Programs

**4.5.4 Output conversion Characteristics (Current Range)**

|Conversion characteristic|Correspondence table of D/A Conversion<br>values|||
|---|---|---|---|
||Digital value||Output current (mA)|
||12-bit|14-bit||
||0||0.0|
||1000|4000|5.0|
||2000|8000|10.0|
||3000|12000|15.0|
||4000|16000|20.0|
||**Processing if the range is exceeded**|||
||Digital value||Output current (mA)|
||12-bit|14-bit||
||Including<br>negative value||Refer to the notes<br>on the next page.|
||4001 or more|16001 or more||

(Note): For the 12-bit mode, the values for AFP0RA21(U)/A42(U) are shown. For AFP0RDA4(U) (12-bit mode), the

range is 4 mA to 20 mA.

|Conversion characteristic|Correspondence table of D/A Conversion<br>values|||
|---|---|---|---|
||Digital value||Output current (mA)|
||12-bit|14-bit||
||0||4.0|
||1000|4000|8.0|
||2000|8000|12.0|
||3000|12000|16.0|
||4000|16000|20.0|
||**Processing if the range is exceeded**|||
||Digital value||Output current (mA)|
||12-bit|14-bit||
||Including<br>negative value||Refer to the notes<br>on the next page.|
||4001 or more|16001 or more||

(Note): For the 12-bit mode, the values for AFP0RDA4(U) are shown. For AFP0RA21(U)/A42(U) (12-bit mode), the

range is 0 mA to 20 mA.

4-42

<!-- page: 75 -->
**4.5** I/O Conversion Characteristics

**KEY POINTS**

   - **The following operations are performed when a value exceeding the**
**allowable range is written. Always insert a program for checking the upper**
**and lower limits right before a program for writing data.**

|Mode|Data range||Description|
|---|---|---|---|
|12-bit<br>mode|-4097 or less|4096 or more|The bits D and C of a written value may be regarded as<br>channel switching flags and converted to an unintended<br>value and output.|
|12-bit<br>mode|-4096 to -1|4001 to 4095|The value does not change, and the previous value is<br>held.|
|14-bit<br>mode|-1 or less|16384 or more|The bits F and E of a written value may be regarded as<br>channel switching flags and converted to an unintended<br>value and output.|
|14-bit<br>mode|---|16001 to 16383|The value does not change, and the previous value is<br>held.|

4-43

<!-- page: 76 -->
Creating Programs

4-44

<!-- page: 77 -->
# **5**
#### **Analog Input Averaging Processing**

<!-- page: 78 -->
Analog Input Averaging Processing

**5.1 Types of Averaging Processing**

**5.1.1 Moving Average 10 Times**

When the averaging function is set to on, the internal processing of the analog unit is as
shown in the diagram below.

 **Moving Average Processing**

- Averages and stores converted values obtained by sampling.

- Calculates the average of data for past eight times excluding the maximum and minimum
values from the latest data, and stores it in the external input area (WX). If a fraction results
from the calculation, it is rounded off.

|Operation item|Timing chart|
|---|---|
|Analog input value<br>Reading time||
|Internal processing<br>for ch0||
|Digital input value||

(Note): The above figure shows the processing when the number of input channels is two.

5-2

<!-- page: 79 -->
**5.1** Types of Averaging Processing

**5.1.2 Number of Averaging Times (64 times/128 times: 14-bit Mode Only)**

Only when the 14-bit mode is selected, the number of averaging times is selectable.

 **Processing when selecting the number of averaging times**

- Averages and stores converted values obtained by sampling.

- When the number of obtained analog input data reaches the specified number of averaging
times (64 or 128 times), performs the average processing, and stores the result as a digital
value.

- Stores the first obtained data in the external input area (WX) when the number of obtained
data is less than the number of averaging times.

Analog signal

Analog input

processing

Analog input

data

d o q c h n r b i m a j k l Average of a to e Average of f to j Average of k to o

(Note): To make the explanation simple, the above figure shows the processing which averages data by five times. In

the actual processing, calculation is carried out with the average of data for 64 times or 128 times.

 **Setting method of the number of averaging times processing**
The number of averaging times can be changed by being written to the output relay area (WY)
in a user program.

5-3

<!-- page: 80 -->
Analog Input Averaging Processing

**5.2 Setting of Averaging Processing**

**5.2.1 Enabling Averaging Processing**

The averaging processing can be set by the following methods.

 **12-bit FP0-A80 compatibility mode / FP0-A21 compatibility mode**
The averaging processing is enabled only when the mode switch No.5 of the unit is ON.

- The averaging method of all channels is the moving average 10 times (Max. and min.
removal).

 **14-bit mode**

- The averaging processing is enabled only when the mode switch No.5 of the unit is ON.

- The default is the moving average 10 times (Max. and min. removal).

- It is possible to specify the averaging method (Moving average 10 times / No. of averaging
times: 64 / No. of averaging times: 128 / No averaging) by a user program for each channel.

**REFERENCE**

    - **For details of the setting method of the mode switch, refer to the chapter 2**
**“Names and Functions of Parts“.**

    - **For details of the programming method for the analog input unit**

**[AFP0RAD4(U)/AD8(U)], refer to “4.2.2 Setting of Input Range and Averaging**
**Processing (14-bit Mode Only)“.**

    - **For details of the programming method for the analog I/O unit**

**[AFP0RA21(U)/A42(U)], refer to “4.4.5 Switching of Input Range and**
**Averaging Method (14-bit Mode Only)“.**

5-4

<!-- page: 81 -->
# **6**
## **Specifications**

<!-- page: 82 -->
Specifications

**6.1 Table of Specifications**

**6.1.1 General Specifications**

|Item|Description||
|---|---|---|
|Rated operating voltage|24 V DC||
|Operating voltage range|20.4 to 28.8 V DC (Unit input voltage)||
|Rated current<br>consumption|AFP0RDA4(U):180 mA or less<br>AFP0RA21(U): 80 mA or less<br>AFP0RA42(U):120 mA or less||
|Allowable instantaneous<br>power-off time|10ms||
|Current consumption<br>increases of control unit|AFP0RAD4(U)/ AFP0RAD8(U)<br>:45 mA or less (Note 1)<br>AFP0RDA4(U)<br> <br> <br>:10 mA or less<br>AFP0RA21(U)/ AFP0RA42(U)<br>:10 mA or less||
|Ambient temperature|0°C to +55°C||
|Storage temperature|-40°C to +70°C||
|Ambient humidity|10 to 95%RH (at 25°C noncondensing)||
|Storage humidity|10 to 95%RH (at 25°C noncondensing)||
|Breakdown voltage<br> (Note 2)|Between I/O terminal and control unit power supply<br>terminal / ground terminal|500 V AC for 1<br>minute|
|Breakdown voltage<br> (Note 2)|＜AFP0RA21(U)/AFP0RA42(U)＞ <br>Between analog input terminal and analog output terminal||
|Insulation resistance|Between I/O terminal and control unit power supply<br>terminal / ground terminal|Min. 100 MΩ<br>(measured with a<br>500V DC megger)|
|Insulation resistance|<AFP0RA21(U)/AFP0RA42(U)><br>Between analog input terminal and analog output terminal||
|Vibration resistance|Based on JIS B 3502 and IEC 61131-2:<br>5 to 8.4 Hz, half amplitude 3.5 mm<br>8.4 to 150 Hz, constant acceleration 9.8 m/s2 <br>X, Y and Z axes, 10 sweeps (1 octave/mm)||
|Shock resistance|Based on JIS B 3502 and IEC 61131-2<br>147 m/s2 or more, X, Y and Z axes, 3 times||
|Noise immunity|1000V [P-P] with pulse widths 50 ns, 1μs (using noise simulator)<br>(Applied to the power supply part of the control unit)||
|Operating condition|Must be free from corrosive gases and excessive dust.||
|CE and UKCA marking<br>directive compliance|CE marking (EMC Directive, RoHS Directive)<br>UKCA marking (EMC Regulations, RoHS Regulations)||
|Overvoltage category|Category II||
|Altitude|2,000m above sea level or lower||
|Pollution degree|Pollution degree 2||
|Weight|AFP0RAD4(U)/ AFP0RA21(U)<br> <br>:Approx. 75 g<br>AFP0RAD8(U)/ AFP0RDA4(U)/ AFP0RA42(U)<br>:Approx. 85 g||

(Note 1): In the case of the unit of Ver.1.2 and after; 20 mA for the unit of Ver.1.1 or older.
(Note 2): Cutoff current: 5 mA (factory default setting).

6-2

<!-- page: 83 -->
**6.1** Table of Specifications

**6.1.2 Input Specifications**

|Item||||Description||||
|---|---|---|---|---|---|---|---|
|**Item**||||<br>**Analog input unit**<br> <br>||<br>**Analog I/O unit**<br> <br>||
|**Item**||||<br>**AFP0RAD4(U)**|<br>**AFP0RAD8(U)**|<br>**AFP0RA21(U)**|<br>**AFP0RA42(U)**|
|Number of channels||||<br>4 ch<br>|<br>8 ch<br>|<br>2 ch<br>|<br>4 ch|
|<br>Input range<br>(Resolution)|<br>Voltage<br>|||<br> <br> <br> <br>-10 to 10 V DC<br>(Resolution:1/16,000) (Note 1)<br>-5 to 5 V DC<br>(Resolution:1/16,000)<br>0 to 10 V DC<br>(Resolution:1/16,000)<br>0 to  5 V DC<br>(Resolution:1/16,000)<br>||||
|<br>Input range<br>(Resolution)|<br>Voltage<br>|||<br> <br>-100 to 100 mV DC<br>(Resolution:1/4,000) (Note 4)<br> <br>||<br>- <br>||
|<br>Input range<br>(Resolution)|Current<br>|||<br>0 to 20 mA<br>(Resolution:1/16,000) (Note1)<br>||||
|Digital input<br>range<br>(Note 2)<br>|<br>-10  to 10 V DC<br>|||<br> <br>K -2000 to K2000 (12-bit mode)/ K-8000 to K8000 (14-bit mode)<br>||||
|Digital input<br>range<br>(Note 2)<br>|<br>-5 to 5 V DC<br>|||<br>K-8000 to K8000 (14-bit mode only)||||
|Digital input<br>range<br>(Note 2)<br>|<br>0 to 10 V DC<br>0 to 5 V DC<br>|||<br>K0 to K16000 (14-bit mode only)||||
|Digital input<br>range<br>(Note 2)<br>|<br>-100 to 100 mV DC<br>(Note 4)<br>|||K -2000 to K2000 (12-bit mode only)<br>||- <br>||
|Digital input<br>range<br>(Note 2)<br>|<br>0 to 20 mA<br>|||K0 to K4000 (14-bit mode)/ K0 to K16000 (14-bit mode)<br>||||
|<br>Conversion speed||||<br>2 ms / All channels (Note 3)||||
|<br>Overall<br>precision||<br>Voltage|At ±100 mV<br>(Note 4)|<br>±0.6%F.S. or less (at 25°C)<br>±1.0%F.S. or less (at 0 to +55°C)||-||
|<br>Overall<br>precision||<br>Voltage|<br>Others|<br>±0.2%F.S. or less (at 25°C), ±0.4%F.S. or less (at 0 to +55°C)||||
|<br>Overall<br>precision||Current<br>||±0.3%F.S. or less (at 25°C), ±0.6%F.S. or less (at 0 to +55°C)<br>||||
|Input<br>impedance<br>||Voltage||Approx.1 MΩ||||
|Input<br>impedance<br>||<br>Current<br>||<br>Approx.250 Ω<br>||||
|Absolute<br>maximum<br>input||<br>Voltage||<br>-15 to 15 V  (Voltage input)||||
|Absolute<br>maximum<br>input||<br>Current<br>||<br>-30 to 30 mA (Current input)||||
|<br>Insulation<br>method||Between output<br>terminal to<br>internal circuit<br>||Photocoupler<br>Insulation-type DC/DC converter||||
|<br>Insulation<br>method||<br>Between the<br>channels||Uninsulated||||
|<br>FP0 Compatibility||||Switched to the 12-bit operation by the dip switch.<br>||||
|<br>External connection method||||<br>Connection Screw terminal block:<br>AFP0RAD4/ AFP0RAD8/ AFP0RA21/ AFP0RA42<br>Connection Push-in terminal block:<br>AFP0RAD4U/ AFP0RAD8U/ AFP0RA21U/ AFP0RA42U||||

(Note 1): The resolution in the 12-bit mode is 1/4,000.
(Note 2): In the analog input unit Ver.1.1 or older or the analog I/O unit, a digital conversion value equivalent to the

analog input of approx. 2 V is saved in the device (WX), for the channels to which no input is connected. The
analog input unit Ver.1.2 or after are equivalent to approx. 0 V.
(Note 3): The time shown in the figure below is required to reflect analog input values in the input device area (WX)

read by the control unit. The following figure shows the values when the range of -10 to +10 V is used.

(Note 4): Installed in the unit of Ver.1.2 and after (only 12-bit mode)

6-3

<!-- page: 84 -->
Specifications

**6.1.3 Output Specifications**

|Item||Description|||
|---|---|---|---|---|
|**Item**||**Analog output unit**|**Analog I/O unit**||
|**Item**||**AFP0RDA4(U)**|**AFP0RA21(U)**|**AFP0RA42(U)**|
|Number of outputs||4 ch|1 ch|2 ch|
|Output<br>range<br>(Resolution|Voltage|-10 to 10 V DC<br>(Resolution:1/16,000) (Note 1)<br>-5 to 5 V DC<br>(Resolution:1/16,000)<br>0 to 10 V DC<br>(Resolution:1/16,000)<br>0 to  5 V DC<br>(Resolution:1/16,000)|||
|Output<br>range<br>(Resolution|Current|0 to 20 mA<br>(Resolution:1/16,000) (Note1)<br>4 to 20 mA<br>(Resolution:1/16,000) (Note1)|||
|Digital<br>output<br>range|-10 to 10 V DC|K-2000 to K2000 (12-bit mode)/ K-8000 to K8000 (14-bit mode)|||
|Digital<br>output<br>range|-5 to 5 V DC|K-8000 to K8000 (14-bit mode only)|||
|Digital<br>output<br>range|0 to 10 V DC<br>0 to 5 V DC|K0 to K16000 (14-bit mode only)|||
|Digital<br>output<br>range|0 to 20 mA<br>4 to 20 mA|K0 to K4000 (12-bit mode)/ K0～ K16000 (14-bit mode) (Note1)|||
|Conversion speed||500µs / All channels (Note 2)|||
|Overall<br>precision|Voltage|±0.2%F.S. or less (at 25°C) ±0.4%F.S. or less (at 0 to +55°C)|||
|Overall<br>precision|Current|±0.3%F.S. or less (at 25°C) ±0.6%F.S. or less (at 0 to +55°C)|||
|Output impedance||0.5 Ω or less (Voltage output)|||
|Maximum outputcurrent||±10 mA (Voltage output)|||
|Allowable outputload resistance||600 Ω or less (Current output)|||
|Insulation<br>method|Between input<br>terminal to<br>internal circuit|Photocoupler<br>Insulation-type DC/DC converter|||
|Insulation<br>method|Between the<br>channels|Uninsulated<br>|||
|External connection method||Connection Screw terminal block:<br>AFP0RDA4/ AFP0RA21/ AFP0RA42<br>Connection Push-in terminal block:<br>AFP0RDA4U/ AFP0RA21U/ AFP0RA42U|||

(Note 1): The resolution in the 12-bit mode is 1/4,000. Also, the output current range in the 12-bit mode is 4 to 20 mA

for AFP0RDA4(U), and 0 to 20 mA for AFP0RA21(U)/AFP0RA42(U).
(Note 2): The time shown in the figure below is required to reflect the values in the output device area (WY) of the

control unit as analog output values. The following figure shows the values when the range of -10 to +10V is
used.

6-4

<!-- page: 85 -->
**6.1** Table of Specifications

 **Precautions on the characteristics of analog output**
 When the power to the control unit turns on or off, voltage (equivalent to 2 V) may be output for approx. 2 ms from

the output terminal. If it will be a problem on your system, take necessary measures externally to avoid the
transitional condition, e.g., turning on PLC before external devices or turning off external devices before PLC.

6-5

<!-- page: 86 -->
Specifications

**6.2 Dimension**

**6.2.1 Screw Terminal Block Type**

 **AFP0RAD4 / AFP0RA21**

(Note): AFP0RAD4 has no power supply connector.

6-6

<!-- page: 87 -->
**6.2.2 Push-in Terminal Block Type**

 **AFP0RAD4U / AFP0RA21U**

(Note): AFP0RAD4U has no power supply connector.

 **AFP0RAD8U / AFP0RDA4U / AFP0RA42U**

(Note): AFP0RAD8U has no power supply connector.

**6.2** Dimension

6-7

<!-- page: 88 -->
Specifications

6-8

<!-- page: 89 -->
# **7**

### **Compatibility with Conventional**

### **Models**

<!-- page: 90 -->
Compatibility with Conventional Models

**7.1 Analog Input Unit**

**7.1.1 Compatibility with Conventional Models**

|Item||FP0-A80|AFP0RAD4(U) / AD8(U)||
|---|---|---|---|---|
|<br>Appearance||<br>|<br> <br>||
|Resolution and Operation mode<br>||12-bit (1/4000)<br>|12-bit (1/4000)<br>14-bit (1/16000) (Note 1)<br>||
|Number of channels<br>||8 ch<br>|<br>4 ch or 8 ch (Each model)<br>||
|<br>Analog input<br>voltage range<br>|<br>-10 to 10 V DC|<br>Not available|<br>Available||
|<br>Analog input<br>voltage range<br>|<br>-5 to  5 V DC<br>|<br>Not available<br>|<br>Available (Note 2)<br>||
|<br>Analog input<br>voltage range<br>|<br>0 to 10 V DC<br>|<br>Not available<br>|<br>Available (Note 2)<br>||
|<br>Analog input<br>voltage range<br>|<br>0 to  5 V DC<br>|<br>Available<br>|||
|<br>Analog input<br>voltage range<br>|<br>-100 to 100 m V DC|<br>Available|<br>Available (Note 4)||
|Analog input<br>current range<br>|<br>0 to 20 mA<br>|<br>Available<br>|||
|<br>Conversion speed||1 ms/channel|2 ms/All channels<br>||
|<br>Overall<br>precision|<br>Voltage|<br>±0.6%F.S. or less (at 25°C)<br>±1%F.S. or less (at 0 to 55°C)|<br>At ±100 mV<br>(Note 4)|<br>±0.6%F.S. or less<br>(at 25°C)<br>±1.0%F.S. or less<br>(at 0 to 55°C)<br>|
|<br>Overall<br>precision|<br>Voltage|<br>±0.6%F.S. or less (at 25°C)<br>±1%F.S. or less (at 0 to 55°C)|Others<br>|<br>±0.2%F.S. or less<br>(at 25°C)<br>±0.4%F.S. or less<br>(at 0 to 55°C)<br>|
|<br>Overall<br>precision|Current||<br>±0.3%F.S. or less (at 25°C)<br>±0.6%F.S. or less (at 0 to 55°C)<br>||
|Analog input averaging function<br>||Available (Moving average)|<br>Available (Moving average 10<br>times/ No. of averaging times: 64<br>times or 128 times) (Note 3)||
|Power supply<br>(24V DC)|External power<br>supply<br>|Needed, 60mA or less|<br>Not needed||
|Power supply<br>(24V DC)|<br>Control unit<br>consumption current<br>increment|20 mA or less|45 mA or less (Note 5)||

(Note 1): The resolution and operation mode are switched by the mode switch.
(Note 2): When selecting the 14-bit mode, the range can be set for each channel separately by user programs. Also,

the ranges of -5 to 5 V DC and 0 to 10 V DC can be set by user programs only when selecting the 14-bit mode.
(Note 3): When selecting the 14-bit mode, the averaging method can be set for each channel separately by user

programs. For details of the averaging methods, refer to the chapter 5 "Analog Input Averaging Processing".
(Note 4): Installed in the unit of Ver.1.2 and after (only 12-bit mode).
(Note 5): In the case of the unit of Ver.1.2 and after; 20 mA for the unit of Ver.1.1 or older.

7-2

<!-- page: 91 -->
**7.1** Analog Input Unit

**7.1.2 Points of Replacement**

The points for replacing the conventional model FP0-A80 with the new model
AFP0RAD4(U)/AD8(U) as an alternative are described below.

 **Specification**
This product can be used equivalently to FP0-A80. (Note 1)

 **Hardware (Note 2)**

- The mode switch is set in the same way as FP0-A80. However, if both mode switches 1 and
2 are ON, the product operates in the 14-bit mode. (Note 1)

- The supply of power (24 V DC) from an external device is not needed for the new analog
input units AFP0RAD4(U)/AD8(U).

 **Software**
User programs created for the conventional model FP0-A80 can be used as they are.

(Note 1): The units of Ver.1.1 or older cannot be set to the voltage range -100 to +100 mV DC.
(Note 2): In the unit of Ver.1.1 or older, a digital conversion value equivalent to the analog input of approx. 2 V is

saved in the device (WX), for the channels to which no input is connected.

**REFERENCE**

    - **For details of the setting method of the mode switch, refer to “2.1.2 Setting**
**of Mode Switch“.**

7-3

<!-- page: 92 -->
Compatibility with Conventional Models

**7.2 Analog Output Unit**

**7.2.1 Compatibility with Conventional Models**

|Item||FP0-A04V/ FP0-A04I|AFP0RDA4(U)|
|---|---|---|---|
|Appearance<br> <br>DIP switch<br> <br>Terminal block||||
|Appearance<br> <br>DIP switch<br> <br>Terminal block|DIP switch|None|Equipped|
|Appearance<br> <br>DIP switch<br> <br>Terminal block|Terminal block|1|2 (For voltage output / For current<br>output)|
|Resolution and Operation mode||12-bit (1/4000)|12-bit (1/4000)<br>14-bit (1/16000) (Note 1)|
|Number of channels||4 ch||
|Analog output range||Voltage/Current (Each model)|Voltage/Current<br>(Built in one unit)|
|Analog output<br>voltage range|-10 to 10 V DC|Available (FP0-A04V)|Available (Note 2)|
|Analog output<br>voltage range|-5 to5 V DC|Not available|Available (Note 2)|
|Analog output<br>voltage range|0 to 10 V DC|Not available|Available (Note 2)|
|Analog output<br>voltage range|0 to  5 V DC|Not available|Available (Note 2)|
|Analog input<br>current range|0 to 20 mA|Not available|Available (Note 2)|
|Analog input<br>current range|4 to 20 mA|Available (FP0-A04I)|Available (Note 2)|
|Conversion speed||500 μs / channel|500 μs / All channels|
|Overall<br>precision|Voltage|±0.6%F.S. or less (at 25°C)<br>±1%F.S. or less (at 0 to 55°C)|±0.2%F.S. or less (at 25°C)<br>±0.4%F.S. or less (at 0 to 55°C)|
|Overall<br>precision|Current||±0.3%F.S. or less (at 25°C)<br>±0.6%F.S. or less (at 0 to 55°C)|
|Power supply<br>(24V DC)|External power<br>supply|100 mA or less (FP0A04V)<br>130 mA or less (FP0A04I)|180 mA or less|
|Power supply<br>(24V DC)|Control unit<br>consumption current<br>increment|20 mA or less|10 mA or less|

(Note 1): The resolution and operation mode are switched by the mode switch.
(Note 2): When selecting the 14-bit mode, the range can be set for each channel separately by user programs. Also,

the ranges of -5 to +5V DC, 0 to 10V DC and 0 to 20 mA DC can be set by user programs only when selecting
the 14-bit mode.

7-4

<!-- page: 93 -->
**7.2** Analog Output Unit

**7.2.2 Points of Replacement**

The points for replacing the conventional models FP0A04V or FP0A04I with the new model
AFP0RDA4(U) as an alternative are described below.

 **Hardware**

- Turn off the mode switch No.1 and select "12-bit FP0A04 compatibility mode". The voltage
output range is "-10 to 10 V DC", and the current output range is "4 to 20 mA DC".

- The new model AFP0RDA4(U) has two terminal blocks for the voltage output and current
output. They are connected according to the application.

- In the case of AFP0RDA4(U), select whether to output signals to the voltage output or
current output for each channel with the mode switch. The factory default setting is the
voltage output for all channels. Change the mode switch setting as necessary.

|Item|FP0A04V compatibility|FP0A04I compatibility|
|---|---|---|
|Appearance|<br>||
|Terminal block|The terminal block on the voltage output<br>side is used.|The terminal block on the current output<br>side is used.|
|Mode switch|The 12-bit FP0A04 compatibility mode is<br>selected.<br>The voltage output is selected for all<br>channels.|The 12-bit FP0A04 compatibility mode is<br>selected.<br>The current output is selected for all<br>channels.|

 **Software**
User programs created for the conventional models FP0A04V and FP0A04I can be used as
they are.

**REFERENCE**

    - **For details of the setting method of the mode switch, refer to “2.2.2 Setting**
**of Mode Switch“.**

7-5

<!-- page: 94 -->
Compatibility with Conventional Models

**7.3 Analog I/O Unit**

**7.3.1 Compatibility with Conventional Models**

|Item||FP0-A21|AFP0RA21(U) / A42(U)|
|---|---|---|---|
|Appearance||||
|Resolution and Operation mode||12-bit (1/4000)|12-bit (1/4000)<br>14-bit (1/16000) (Note 1)|
|Number of channels||Input 2 ch/Output 1 ch|A21: Input 2 ch/Output 1 ch<br>A42: Input 4 ch/Output 2 ch|
|Analog input<br>voltage range|-10 to 10 V DC|Available||
|Analog input<br>voltage range|-5 to 5 V DC|Not available|Available (Note 2)|
|Analog input<br>voltage range|0 to 10 V DC|Not available|Available (Note 2)|
|Analog input<br>voltage range|0 to 5 V DC|Available||
|Analog input<br>current range|0 to 20 mA|Available||
|Analog output<br>voltage range|-10 to 10 V DC|Available||
|Analog output<br>voltage range|-5 to 5 V DC|Not available|Available (Note 3)|
|Analog output<br>voltage range|0 to 10 V DC|Not available|Available (Note 3)|
|Analog output<br>voltage range|0 to 5 V DC|Not available|Available (Note 3)|
|Analog output<br>current range|0 to 20 mA|Available||
|Analog output<br>current range|4 to 20 mA|Not available|Available (Note 3)|
|Conversion speed||1 ms/channel|Input 2 ms / All channels<br>Output 500 μs / All channels|
|Overall<br>precision|Voltage|±0.6%F.S. or less (at 25°C)<br>±1%F.S. or less (at 0 to 55°C)|±0.2%F.S. or less (at 25°C)<br>±0.4%F.S. or less (at 0 to 55°C)|
|Overall<br>precision|Current||±0.3%F.S. or less (at 25°C)<br>±0.6%F.S. or less (at 0 to 55°C)|
|Analog input averaging function||Not available|Available (Moving average 10<br>times/ No. of averaging times: 64<br>times or 128 times) (Note 4)|
|Power supply<br>(24V DC)|External power<br>supply|100 mA or less|A21:80 mA or less<br>A42:120 mA or less|
|Power supply<br>(24V DC)|Control unit<br>consumption current<br>increment|20 mA or less|10 mA or less|

(Note 1): The resolution and operation mode are switched by the mode switch.

7-6

<!-- page: 95 -->
**7.3** Analog I/O Unit

(Note 2): When selecting the 14-bit mode, the range can be set for each channel separately by user programs. Also,

the ranges of -5 to 5 V DC and 0 to 10 V DC can be set by user programs only when selecting the 14-bit mode.
(Note 3): When selecting the 14-bit mode, the range can be set for each channel separately by user programs. Also,

the ranges of 0 to 10 V DC and 4 to 20 mA DC can be set by user programs only when selecting the 14-bit
mode.
(Note 4): When selecting the 14-bit mode, the averaging method can be set for each channel separately by user

programs. For details of the averaging methods, refer to the chapter 5 "Analog Input Averaging Processing".

**7.3.2 Points of Replacement**

The points for replacing the conventional model FP0A21 with the new model AFP0RA21(U)
as an alternative are described below.

 **Hardware**

- Although the positions of the mode switch and the terminal blocks are slightly different
between the conventional model FP0A21 and the new model AFP0RA21(U), the setting
methods of the switches and the pin layout of the terminal blocks are compatible.

- The mode switch is set in the same way as FP0-A21.

- The connections of the terminal blocks are also the same.

- For the new model AFP0RA21(U), a digital conversion value equivalent to the analog input
value of approx. 2 V is shown for the channels to which no input is connected.

|Item|FP0A21|AFP0RA21(U)|
|---|---|---|
|Appearance|||
|Mode switch<br>Terminal block|<br> <br>The settings of the mode switches and the wirings of the terminal blocks are the same.||

 **Software**
User programs created for the conventional model FP0A21 can be used as they are.

 **Replacement of FP0-A21 with AFP0RA42(U)**
For replacing two FP0A21 units with AFP0RA42(U), the user program should be changed.
The output range is either 0 to 20 mA or -10 to +10 V.

**REFERENCE**

    - **For details of the setting method of the mode switch, refer to “2.3.2 Setting**
**of Mode Switch“.**

7-7

<!-- page: 96 -->
Compatibility with Conventional Models

7-8

<!-- page: 97 -->
**Record of changes**

|Manual No.|Date|Record of Changes|
|---|---|---|
|WUME-FP0RAIO-01<br>WUME-FPXHAIO-02<br>WUME-FPXHAIO-03<br>WUME-FP0RAIO-04<br>WUME-FP0RAIO-05<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>|June.2015<br>Oct.2015<br>Nov.2018<br>Apr.2024<br>Jul.2025<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>|First Edition<br>Second Edition<br>-Error correction (Chapter 3.2.1)<br>Third Edition<br>- Specification change (Chapter 2.1.2, Chapter 4.5.1,<br>Chapter 6.1.1, Chapter 6.1.2, Chapter 7.1.1, Chapter<br>7.1.2)<br>Fourth Edition<br>- Change in Corporate name<br>Fifth Edition<br>- Addition<br>   Push-in terminal block type<br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br> <br>|

<!-- page: 98 -->


<!-- page: 99 -->
105-FADBU-RD-04(R1)
Order Placement Recommendations and Considerations
The Products and Specifications listed in this document are subject to change (including
specifications, manufacturing facility and discontinuing the Products) as occasioned by the
improvements of Products. Consequently, when you place orders for these Products, Panasonic
Industry Co., Ltd. asks you to contact one of our customer service representatives and check
that the details listed in the document are commensurate with the most up-to-date information.
[Safety precautions]
Panasonic Industry Co., Ltd. is consistently striving to improve quality and reliability.
However, the fact remains that electrical components and devices generally cause failures
at a given statistical probability. Furthermore, their durability varies with use environments
or use conditions. In this respect, check for actual electrical components and devices under
actual conditions before use. Continued usage in a state of degraded condition may cause the
deteriorated insulation. Thus, it may result in abnormal heat, smoke or fire. Carry out safety
design and periodic maintenance including redundancy design, design for fire spread prevention,
and design for malfunction prevention so that no accidents resulting in injury or death, fire
accidents, or social damage will be caused as a result of failure of the Products or ending
life of the Products.
The Products are designed and manufactured for the industrial indoor environment use. Make
sure standards, laws and regulations in case the Products are incorporated to machinery, system,
apparatus, and so forth. With regard to the mentioned above, confirm the conformity of the
Products by yourself.
 Do not use the Products for the application which breakdown or malfunction of Products may
cause damage to the body or property.
i) usage intended to protect the body and ensure security of life
ii)application which the performance degradation or quality problems, such as breakdown,
of the Products may directly result in damage to the body or property
It is not allowed the use of Products by incorporating into machinery and systems indicated
below because the conformity, performance, and quality of Products are not guaranteed under
such usage.
i) transport machinery (cars, trains, boats and ships, etc.)
ii) control equipment for transportation
iii) disaster-prevention equipment / security equipment
iv) control equipment for electric power generation
v) nuclear control system
vi) aircraft equipment, aerospace equipment, and submarine repeater
vii) burning appliances
viii) military devices
ix) medical devices
except for general controls
x) machinery and systems which especially require the high level of reliability and safety
[Acceptance inspection]
In connection with the Products you have purchased from us or with the Products delivered
to your premises, please perform an acceptance inspection with all due speed and, in connection
with the handling of our Products both before and during the acceptance inspection, please
give full consideration to the control and preservation of our Products.
[Warranty period]
Unless otherwise stipulated by both parties, the warranty period of our Products is three
years after the purchase by you or after their delivery to the location specified by you.
The consumable items such as battery, relay, filter and other supplemental materials are excluded
from the warranty.
[Scope of warranty]
In the event that Panasonic Industry Co., Ltd. confirms any failures or defects of the Products
by reasons solely attributable to Panasonic Industry Co., Ltd. during the warranty period,
Panasonic Industry Co., Ltd. shall supply the replacements of the Products, parts or replace
and/or repair the defective portion by free of charge at the location where the Products were
purchased or delivered to your premises as soon as possible.
However, the following failures and defects are not covered by warranty and we are not responsible
for such failures and defects.
(1) When the failure or defect was caused by a specification, standard, handling method,
etc. which was specified by you.
(2) When the failure or defect was caused after purchase or delivery to your premises by
an alteration in construction, performance, specification, etc. which did not involve
us.
(3) When the failure or defect was caused by a phenomenon that could not be predicted by
the technology at purchasing or contracted time.
(4) When the use of our Products deviated from the scope of the conditions and environment
set forth in the instruction manual and specifications.
(5) When, after our Products were incorporated into your products or equipment for use, damage
resulted which could have been avoided if your products or equipment had been equipped
with the functions, construction, etc. the provision of which is accepted practice in
the industry.
(6) When the failure or defect was caused by a natural disaster or other force majeure.
(7) When the equipment is damaged due to corrosion caused by corrosive gases etc. in the
surroundings.
The above terms and conditions shall not cover any induced damages by the failure or defects
of the Products, and not cover your production items which are produced or fabricated by using
the Products. In any case, our responsibility for compensation is limited to the amount paid
for the Products.
[Scope of service]
The cost of delivered Products does not include the cost of dispatching an engineer, etc.
In case any such service is needed, contact our sales representative.
Panasonic Industry Co., Ltd.

<!-- page: 100 -->
Panasonic Industry Co., Ltd.

1006, Oaza Kadoma, Kadoma-shi, Osaka 571-8506, Japan
https://industry.panasonic.com/

Please visit our website for inquiries and about our sales network.

©Panasonic Industry Co., Ltd. 2015-2025

July, 2025 WUME-FP0RAIO-05
