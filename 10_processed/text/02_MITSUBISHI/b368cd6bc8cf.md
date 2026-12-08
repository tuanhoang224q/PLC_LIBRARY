---
doc_id: b368cd6bc8cf
source: 00_raw/02_MITSUBISHI/jy997d33401f_41250a90debd.pdf
pages: 8
---

<!-- page: 1 -->
**JY997D33401F(ENGLISH)**

FX3G SERIES PROGRAMMABLE

CONTROLLERS

HARDWARE MANUAL

|Manual Number|JY997D33401|
|---|---|
|Revision|F|
|Date|December 2009|

This manual describes the part names, dimensions, mounting,
cabling and specifications for the product. This manual is extracted
from FX3G Series User's Manual - Hardware Edition. Refer to FX3G
Series User's Manual - Hardware Edition for more details. Before
use, read this manual and manuals of relevant products fully to
acquire proficiency in the handling and operating the product. Make
sure to learn all the product information, safety information, and
precautions.
And, store this manual in a safe place so that you can take it out and
read it whenever necessary. Always forward it to the end user.
Registration
The company name and the product name to be described in this
manual are the registered trademarks or trademarks of each
company.

Effective December 2009
Specifications are subject to change without notice.

© 2008 Mitsubishi Electric Corporation

Safety Precaution (Read these precautions before use.)

This manual classifies the safety precautions into two categories:

|and|.|
|---|---|
||Indicates that incorrect handling may cause<br>hazardous conditions, resulting in death or<br>severe injury.|
||Indicates that incorrect handling may cause<br>hazardous conditions, resulting in medium or<br>slight personal injury or physical damage.|

Depending on the circumstances, procedures indicated by
may also cause severe injury.
It is important to follow all precautions for personal safety.

|Standard|Remark|
|---|---|
|EN61131-2:2003<br>Programmable controllers<br>- Equipment<br>requirements and tests|Compliance with all relevant aspects<br>of the standard.<br> EMI<br>• Radiated Emissions<br>• Conducted Emissions<br> EMS<br>• Radiated electromagnetic field<br>• Fast transient burst<br>• Electrostatic discharge<br>• High-energy surge<br>• Voltage drops and interruptions<br>• Conducted RF<br>• Power frequency magnetic field|

**Type :** **Programmable Controller (Open Type Equipment)**
**Models :** **MELSEC FX3G series manufactured**
from June 1st, 2005 FX3U-232ADP FX3U-485ADP
FX3U-4AD-ADP FX3U-4DA-ADP
FX3U-4AD-PT-ADP FX3U-4AD-TC-ADP
from April 1st, 2007 FX3U-232ADP-MB FX3U-485ADP-MB
from December 1st, 2007 FX3U-4AD-PTW-ADP

FX3U-4AD-PNK-ADP
from November 1st, 2008 FX3G-��MT/ES(-A)

Where �� indicates:14,24,40,60
FX3G-232-BD FX3G-422-BD
FX3G-485-BD
FX3G-EEPROM-32L
FX3G-CNV-ADP
FX3G-2AD-BD FX3G-1DA-BD
FX3G-8AV-BD FX3G-5DM
from December 1st, 2008 FX3G-��MR/ES(-A)

Where �� indicates:14,24,40,60
from March 1st, 2009 FX3G-��MT/ESS
Where �� indicates:14,24,40,60
from June 1st, 2009 FX3U-3A-ADP
from December 1st, 2009 FX3G-��MR/DS FX3G-��MT/DS
FX3G-��MT/DSS
Where �� indicates:14,24,40,60

**Compliance with EC directive(CE Marking )**

This document does not guarantee that a mechanical system
including this product will comply with the following standards.
Compliance to EMC directive and LVD directive of the entire
mechanical system should be checked by the user / manufacturer.
For more details please contact the local Mitsubishi Electric sales
site.

**Requirement for Compliance with EMC directive**

The following products have shown compliance through direct
testing (of the identified standards below) and design analysis
(through the creation of a technical construction file) to the European
Directive for Electromagnetic Compatibility (2004/108/EC) when
used as directed by the appropriate documentation.

**Attention**

- This product is designed for use in industrial applications.

- Manufactured by:

Mitsubishi Electric Corporation
2-7-3 Marunouchi, Chiyoda-ku, Tokyo, 100-8310 Japan

- Manufactured at:

Mitsubishi Electric Corporation Himeji Works
840 Chiyoda-machi, Himeji, Hyogo, 670-8677 Japan

- Authorized Representative in the European Community:

Mitsubishi Electric Europe B.V.
Gothaer Str. 8, 40880 Ratingen, Germany.

<!-- page: 2 -->
**Caution for compliance with EC Directive**

**Installation in Enclosure**
Programmable logic controllers are open-type devices that must be
installed and used within conductive control boxes. Please use the
FX3G Series programmable logic controllers while installed in
conductive shielded control boxes. Please secure the control box lid
to the control box (for conduction). Installation within a control box
greatly affects the safety of the system and aids in shielding noise
from the programmable logic controller.

**Associated manuals**
FX3G Series PLC (main unit) comes with this document (hardware
manual).
For a detailed explanation of the FX3G Series hardware and
information on instructions for PLC programming and special
extension unit/block, refer to the relevant documents.

**Models :** **MELSEC FX2N series manufactured**
from July 1st, 1997 FX2N-��ER-ES/UL FX2N-��ET-ESS/UL
Where �� indicates:32,48
FX2N-16EX-ES/UL FX2N-16EYR-ES/UL
FX2N-16EYT-ESS/UL
from April 1st, 1998 FX2N-48ER-DS FX2N-48ET-DSS
from August 1st, 1998 FX2N-48ER-UA1/UL
from August 1st, 2005 FX2N-8ER-ES/UL FX2N-8EX-ES/UL
FX2N-8EYR-ES/UL FX2N-8EYT-ESS/UL

For the products above, PLCs manufactured
before March 31st, 2002 are compliant with EN50081-2 (EN610006-4) and EN50082-2
from April 1st, 2002 to April 30th, 2006 are compliant with EN500812 (EN61000-6-4) and EN61131-2:1994+A11:1996+A12:2000
after May 1st, 2006 are compliant with EN61131-2:2003

|Product<br>FX3G-14M ~ Dust proof<br>FX3G-60M<br>Manuals [<br>English ve||1 unit|
|---|---|---|
|FX3G-14M ~<br>FX3G-60M <br>Product<br>Dust proof<br>Manuals [<br>English ve|protection sheet|1 sheet|
|FX3G-14M ~<br>FX3G-60M <br>Product<br>Dust proof<br>Manuals [<br>English ve|Japanese version*1, <br> rsion]|1 manual<br>each|

**Incorporated Items**

Check if the following product and items are included in the package:

**Main units**

**Requirement for Compliance with LVD directive**

The following products have shown compliance through direct
testing (of the identified standards below) and design analysis
(through the creation of a technical construction file) to the European
Directive for Low Voltage (2006/95/EC) when used as directed by
the appropriate documentation.

**Type :** **Programmable Controller (Open Type Equipment)**
**Models :** **MELSEC FX3G series manufactured**
from November 1st, 2008 FX3G-��MT/ES(-A)

Where �� indicates:14,24,40,60
from December 1st, 2008 FX3G-��MR/ES(-A)

Where �� indicates:14,24,40,60
from March 1st, 2009 FX3G-��MT/ESS
Where �� indicates:14,24,40,60
from December 1st, 2009 FX3G-��MR/DS

Where �� indicates:14,24,40,60

|Input/output extension units|||
|---|---|---|
|FX2N-32E,<br>FX2N-48E <br>Product<br>Extension<br>Input/outp||1 unit<br>|
|FX2N-32E,<br>FX2N-48E <br>Product<br>Extension<br>Input/outp|cable|1 cable|
|FX2N-32E,<br>FX2N-48E <br>Product<br>Extension<br>Input/outp|ut number label|1 sheet|

|Standard|Remark|
|---|---|
|EN61131-2:2003<br>Programmable controllers<br>- Equipment<br>requirements and tests|The equipment has been assessed<br>as a component for fitting in a<br>suitable enclosure which meets the<br>requirements of EN61131-2:2003|

|Input/output extension blocks|||
|---|---|---|
|FX2N-8E <br>FX2N-16E <br>Product<br>Input/outp||1 unit|
|FX2N-8E <br>FX2N-16E <br>Product<br>Input/outp|ut number label|1 sheet|

[2]

[1]

[11]

**Models :MELSEC FX2N series manufactured**
from July 1st, 1997 FX2N-��ER-ES/UL FX2N-��ET-ESS/UL
Where �� indicates:32,48
FX2N-16EYR-ES/UL
from April 1st, 1998 FX2N-48ER-DS
from August 1st, 1998 FX2N-48ER-UA1/UL
from August 1st, 2005 FX2N-8ER-ES/UL FX2N-8EYR-ES/UL

For the products above, PLCs manufactured
before March 31st, 2002 are compliant with IEC1010-1
from April 1st, 2002 to April 30th, 2006 are compliant with EN611312:1994+A11:1996+A12:2000
after May 1st, 2006 are compliant with EN61131-2:2003

*1 The FX3G-��M�/ES-A becomes Chinese version.

**1.** **Outline**

For the input/output extension units/blocks, refer to the following
manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**1.1** **Part names**

[5]

[6]

[7]

[8]

[9]

|Manual name|Manual No.|Description|
|---|---|---|
|FX3G Series<br>User's Manual<br>- Hardware<br>Edition|JY997D31301<br>MODEL CODE:<br>09R521|Explains FX3G Series PLC<br>specification details for I/O,<br>wiring, installation, and<br>maintenance.|
|FX3G/FX3U/<br>FX3UC Series<br>Programming<br>Manual<br>- Basic & Applied<br>Instruction Edition|JY997D16601<br>MODEL CODE:<br>09R517|Describes PLC<br>programming for basic/<br>applied instructions STL/<br>SFC programming and<br>devices.<br>|
|FX Series User’s<br>Manual - Data<br>Communication<br>Edition|JY997D16901<br>MODEL CODE:<br>09R715|Explains N:N link, parallel<br>link, computer link, no<br>protocol communication by<br>RS instructions/FX2N-<br>232IF.|
|FX3G/FX3U/<br>FX3UC Series<br>User's Manual<br>- Analog Control<br>Edition<br>FX3G/FX3U/<br>|JY997D16701<br>MODEL CODE:<br>09R619<br>|Describes specifications for<br>analog control and<br>programming methods for<br>FX3G/FX3U/FX3UC Series<br>PLC.<br>Explains the specifications<br>|
|FX3UC Series<br>User's Manual<br>- Positioning<br>Control Edition|JY997D16801<br>MODEL CODE:<br>09R620|for positioning control of<br>FX3G/FX3U/FX3UC Series<br>and programming<br>procedures|

|[3] [4]||
|---|---|
|[||
|[|10]|

**How to obtain manuals**
For the necessary product manuals or documents, consult with the
Mitsubishi Electric dealer from where you purchase your product.

|Standard|Remark|
|---|---|
|EN61000-6-4:2007<br>- Generic emission<br>standard<br>Industrial environment<br>EN50081-2:1993<br>Electromagnetic<br>compatibility|Compliance with all relevant aspects<br>of the standard.<br>•<br>Radiated Emissions<br>•<br>Mains Terminal Voltage Emissions|
|EN50082-2:1995<br>Electromagnetic<br>compatibility<br>- Generic immunity<br>standard<br>Industrial environment|Compliance with all relevant aspects<br>of the standard.<br>•<br>RF immunity<br>•<br>Fast Transients<br>•<br>ESD<br>•<br>Conducted<br>•<br>Power magnetic fields|
|EN61131-2:1994<br>           /A11:1996<br>            /A12:2000<br>Programmable controllers<br>- Equipment<br>requirements and tests<br>|Compliance with all relevant aspects<br>of the standard.<br>•<br>RF Immunity<br>•<br>Fast Transients<br>•<br>ESD<br>•<br>Damped oscillatory wave<br>|
|EN61131-2:2003<br>Programmable controllers<br>- Equipment<br>requirements and tests|Compliance with all relevant aspects<br>of the standard.<br> EMI<br>• Radiated Emissions<br>• Conducted Emissions<br> EMS<br>• Radiated electromagnetic field<br>• Fast transient burst<br>• Electrostatic discharge<br>• High-energy surge<br>• Voltage drops and interruptions<br>• Conducted RF<br>• Power frequency magnetic field|

|Standard<br>IEC1010-1:1990|Remark<br>The equipment has been assessed|
|---|---|
|/A1:1992<br>Safety requirements for<br>electrical equipment for<br>measurement, control, and<br>laboratory use<br>- General requirements|<br>as a component for fitting in a<br>suitable enclosure which meets the<br>requirements of IEC 1010-1:<br>1990+A1:1992|
|EN61131-2:1994<br>           /A11:1996<br>            /A12:2000<br>Programmable controllers<br>- Equipment<br>requirements and tests|The equipment has been assessed<br>as a component for fitting in a<br>suitable enclosure which meets the<br>requirements of EN61131-2:<br>1994+A11:1996+A12:2000|
|EN61131-2:2003<br>Programmable controllers<br>- Equipment<br>requirements and tests|The equipment has been assessed<br>as a component for fitting in a<br>suitable enclosure which meets the<br>requirements of EN61131-2:2003|

|No.|Name|
|---|---|
|[1]|Peripheral device connecting connector cover|
|[2]|Terminal names|
|[3]|Top cover(S) (40points, 60points type only)|
|[4]|Top cover|
|[5]|Terminal block covers|
|[6]|Input display LEDs (red)|
|[7]|Extension device connecting connector cover|

<!-- page: 3 -->
**1.2** **External dimensions and weight**

→ **For the input/output extension units/blocks,**
**refer to FX3G Series User's Manual - Hardware Edition.**

|Item|Specification|
|---|---|
|Grounding<br>Working|Class D grounding (grounding resistance: 100Ω or<br>less) <Common grounding with a heavy electrical<br>system is not allowed.>*3<br>Free from corrosive or flammable gas and excessive|
|<br>atmosphere<br>Working<br>altitude|<br>conductive dusts<br><2000m*4|

|No.|Name||
|---|---|---|
|[8]|Operation status display LEDs||
|[8]|POW<br>Green<br>On|while power is on the PLC.|
|[8]|RUN<br>Green<br>On|while the PLC is running.|
|[8]|ERR<br>Red<br>Fla<br>Red<br>Lig<br><br><br>Lig|shing when a program error occurs.<br>hts when a CPU error occurs.<br>hts when the battery voltage drops.|
|[9]|ALM<br>Red<br> <br>(When the optional battery is used)<br>Output display LEDs (red)||
|[10]|Model name (abbreviation)||
|[11]|<br>DIN rail mounting hooks||

86(3.39") 8(0.32")

|holes||
|---|---|
|82(3.23")|90(3.55")<br>|
|82(3.23")||

Unit: mm(inches)

Mounting hole pitches

*1 The criterion is shown in IEC61131-2.

*2 Dielectric withstand voltage and insulation resistance are
shown in the following table.

**With terminal cover open**

[6] [7] [8]

[5]

[4]

[3]

[2]

[1]

[9]

[10]

[11]

[12]

|Model name<br>m<br>FX3G-14M 9|W1:<br>W: mm (inches)<br>m (inches) Direct mounting<br>hole pitches<br>0 (3.55”) 82 (3.23”)|MASS (Weight):<br>kg (lbs)<br>0.50 (1.10lbs)|
|---|---|---|
|FX3G-24M <br>9<br>FX3G-40M <br>1<br>FX3G-60M <br>1|0 (3.55”)<br>82 (3.23”)<br>30 (5.12”)<br>122 (4.81”)<br>75 (6.89”)<br>167 (6.58”)|0.55 (1.21lbs)<br>0.70 (1.54lbs)<br>0.85 (1.87lbs)|

[5]

[14] [13] [7]

**Installation**

- 35-mm-wide DIN rail or Direct (screw) mounting (M4)

**2.** **Installation (general specifications)**

As for installation of the input/output extension units/blocks, special
adapters and expansion boards, refer to the following manual.

|Between power supply<br>terminal (AC power) and<br>ground terminal|1.5 kV AC for<br>one minute|5MΩ or more by<br>500V DC megger|
|---|---|---|
|Between power supply<br>terminal (DC power) and<br>ground terminal<br>Between input terminal|500V AC for<br>one minute<br>||
|<br>(24V DC) and ground<br>terminal<br>Between input terminal<br>(100V AC) and ground<br>terminal*5|500V AC for<br>one minute<br>1.5 kV AC for<br>one minute||
|Between output terminal<br>(relay) and ground<br>terminal|1.5 kV AC for<br>one minute||
|Between output terminal<br>(transistor) and ground<br>terminal|500V AC for<br>one minute||
|Between output terminal<br>(triac) and ground<br>terminal*5|1.5 kV AC for<br>one minute||

**2.1** **Generic specifications**

Expansion boards, Special function adapters, Special function
blocks

|Between terminal of<br>expansion board and<br>ground terminal|Not allowed||
|---|---|---|
|Between terminal of<br>special adapter and<br>ground terminal|500V AC for<br>1min|5MΩ or more by<br>500V DC megger|
|Special function block|Each manual||

For dielectric with stand voltage test and insulation resistance test of
each product, refer to the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**
*3 For common grounding, refer to section 3.3.

*4 The PLC cannot be used at a pressure higher than the
atmospheric pressure to avoid damage.

*5 Input/output extension units/blocks only

|No.|Name|
|---|---|
|[1]|Peripheral device connecting connector (USB)|
|[2]<br>|Peripheral device connecting connector (RS-422)<br>|
|[3]|RUN/STOP switch|
|[4]<br>|Variable analog potentiometers<br>Upper side : VR1, Lower side : VR2<br>|
|[5]|Terminal block mounting screws|
|[6]|Optional equipment connector1|
|[7]|Terminal cover (FX3G- M /ES-A is excluded)|
|[8]|Optional equipment connector2<br>(40points, 60points type only)|
|[9]|Power supply terminal, Input (X) terminals|
|[10]|Battery connector|
|[11]|Battery holder|
|[12]|Power supply terminal, Output (Y) terminals|
|[13]|Optional equipment connecting screw holes2<br>(40points, 60points type only)|
|[14]|Optional equipment connecting screw holes1|

|Item|Specification|||||
|---|---|---|---|---|---|
|Ambient<br>temperature|0 to 55°C (32 to 131°F) when operating and -25 to<br>75°C (-13 to 167°F) when stored|||||
|Ambient<br>humidity|5 to 95%RH (no condensation) when operating|||||
|Vibration<br>resistance*1||Fre-<br>quency<br>(Hz)|Accele-<br>ration<br>(m/s2)|Half<br>ampli-<br>tude<br>(mm)|Sweep Count<br>for X, Y, Z: 10<br>times<br>(80 min in<br>each<br>direction)|
|Vibration<br>resistance*1|When<br>installed<br>on DIN rail<br>|10 to 57|-|0.035||
|Vibration<br>resistance*1|When<br>installed<br>on DIN rail<br>|57 to 150<br>|4.9<br>|-<br>||
|Vibration<br>resistance*1|When<br>installed<br>directly|10 to 57|-|0.075||
|Vibration<br>resistance*1|When<br>installed<br>directly|57 to 150|9.8|-||
|Shock<br>resistance*1|147m/s2 Acceleration, Action time: 11ms, 3 times by<br>half-sine pulse in each direction X, Y, and Z|||||
|Noise<br>resistance|By noise simulator at noise voltage of 1,000Vp-p,<br>noise width of 1μs, rise time of 1ns and period of 30 to<br>100Hz|||||
|Dielectric<br>withstand<br>voltage*2<br>|1.5kV AC for one<br>minute||Between each terminals*2 and<br>ground terminal|||
|Dielectric<br>withstand<br>voltage*2<br>|500V AC for one<br>minute<br>|||||
|Insulation<br>resistance*2|5MΩ or more by<br>500V DC megger|||||

<!-- page: 4 -->
2.2
Installation location
Install the PLC in an environment conforming to the generic
specifications (section 2.1), installation precautions and notes.
For more details, refer to FX3G Series User's Manual - Hardware
Edition.
Installation location in enclosure
Space in enclosure
Extension devices can be connected on the left and right sides of the
main unit of the PLC.
If you intend to add extension devices in the future, keep necessary
spaces on the left and right sides.
2.2.1
Affixing The Dust Proof Sheet
The dust proof sheet should be affixed to the ventilation port before
beginning the installation and wiring work.
→ For the affixing procedure, refer to the instructions on the
dust proof sheet.
Be sure to remove the dust proof sheet when the installation and
wiring work is completed.
2.3
Procedures for installing to and detaching from
DIN rail
The products can be installed on a DIN46277 rail [35 mm (1.38”)
wide].
This section explains the installations of the main units.
For the input/output extension units/blocks and special adapters,
refer to the following manual.
→ Refer to FX3G Series User's Manual - Hardware Edition.
2.3.1
Installation
1) Push out all DIN rail mounting hooks (below fig.A).
2) Fit the upper edge of the DIN rail
mounting groove (right fig.C)
onto the DIN rail.
3) Lock the DIN rail mounting hooks
(below fig.D) while pressing the PLC against the DIN rail.
2.4
Procedures for installing directly (with M4
screws)
The product can be installed directly on the panel (with screws).
This section explains the installation of the main units.
As for the details of the installation/detaching for input/output
extension units/blocks and special adapters, refer to the following
manual.
→ Refer to FX3G Series User's Manual - Hardware Edition.
2.4.1
Mounting hole pitches
Refer to the External Dimensions (section 1.2) for the product's
mounting hole pitch information.
As for the details of the mounting hole pitches for extension unit/
block and special adapters, refer to the following manual.
→ Refer to FX3G Series User's Manual - Hardware Edition.
FX3G Series
main unit
FX2N-16EX
FX2N-16EYT
A
A
A
A
≥ 50mm (1.97")
Configuration without extension cable
A
Other equipment
Other
equipment
A
A
A
A
A
A
Other equipment
A
A
FX3G Series
main unit
FX2N-16EYT
FX3U-4AD-
ADP
Input/output
powered
extension
unit
FX3G-CNV-
ADP
Configuration in 2 stages with extension cable
≥ 50mm (1.97")
Extension
cable
·FX0N-65EC
·FX0N-30EC
FX3U-64CCL
FX2N-16EX
FX2N-CNV-
BC
1)
1)
A
A
1)
1)
C
D
D
3)
3)
2.4.2
Installation
1) Make mounting holes in the
mounting surface referring to
the external dimensions
diagram.
2) Fit the main unit (A in the right
figure) based on the holes, and
secure it with M4 screws (B in
the right figure).
The mounting hole pitches and
number of screws depend on
the product. Refer to the
external dimensions diagram
(Section 1.2).
3.
Power supply/input/output specifications
and examples of external wiring
As for the details of the power supply wiring and input/output wiring,
refer to the following manual.
→ Refer to FX3G Series User's Manual - Hardware Edition.
DESIGN
PRECAUTIONS
•
Make sure to have the following safety circuits outside of the
PLC to ensure safe system operation even during external
power supply problems or PLC failure.
Otherwise, malfunctions may cause serious accidents.
1) Most importantly, have the following: an emergency stop
circuit, a protection circuit, an interlock circuit for opposite
movements (such as normal vs. reverse rotation), and an
interlock circuit (to prevent damage to the equipment at the
upper and lower positioning limits).
2) Note that when the PLC CPU detects an error, such as a
watchdog timer error, during self-diagnosis, all outputs are
turned off. Also, when an error that cannot be detected by
the PLC CPU occurs in an input/output control block,
output control may be disabled.
External circuits and mechanisms should be designed to
ensure safe machinery operation in such a case.
3) Note that when an error occurs in a relay, triac or transistor
output device, the output could be held either on or off.
For output signals that may lead to serious accidents,
external circuits and mechanisms should be designed to
ensure safe machinery operation in such a case.
DESIGN
PRECAUTIONS
•
Do not bundle the control line together with or lay it close to the
main circuit or power line. As a guideline, lay the control line at
least 100mm (3.94") or more away from the main circuit or
power line.
Noise may cause malfunctions.
•
Install module so that excessive force will not be applied to the
built-in programming connectors, power connectors or I/O
connectors.
Failure to do so may result in wire damage/breakage or PLC
failure.
B
A
B
Notes
•
Simultaneously turn on and off the power supplies of the main
unit and extension devices.
•
Even if the AC power supply causes an instantaneous power
failure for less than 10 ms, the PLC can continue to operate.
•
Even if the DC power supply causes an instantaneous power
failure for less than 5 ms, the PLC can continue to operate.
•
If a long-time power failure or an abnormal voltage drop occurs,
the PLC stops, and output is turned off.  When the power
supply is restored, it will automatically restart (when the RUN
input is on).
WIRING
PRECAUTIONS
•
Cut off all phases of the power supply externally before
installation or wiring work in order to avoid damage to the
product or electric shock.
WIRING
PRECAUTIONS
•
Connect the AC power supply to the dedicated terminals
specified in this manual.
If an AC power supply is connected to a DC input/output
terminal or DC power supply terminal, the PLC will burn out.
•
Do not wire vacant terminals externally.
Doing so may damage the product.
•
Use class D grounding (grounding resistance of 100Ω or less)
with a wire of 2mm2 or thicker on the grounding terminal of the
FX3G Series main unit.
However, do not connect the ground terminal at the same point
as a heavy electrical system.
•
When drilling screw holes or wiring, make sure cutting or wire
debris does not enter the ventilation slits.
Failure to do so may cause fire, equipment failures or
malfunctions.
Notes
•
Input/output wiring 50 to 100m (164’1” to 328’1”) long will cause
almost no problems of noise, but, generally, the wiring length
should be less than 20m (65’7”) to ensure the safety.
•
Extension cables are easily affected by noise.  Lay the cables
at a distance of at least 30 to 50mm (1.19” to 1.97”) away from
the PLC output and other power lines.

<!-- page: 5 -->
**3.1** **Wiring**

This section explains the wiring of the terminal type.
For the connectors types, refer to the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**3.1.1** **Cable end treatment and tightening torque**

For the terminals of FX3G series PLC, M3 screws are used.
The electric wire ends should be treated as shown below.
Tighten the screws to a torque of 0.5 to 0.8 N [•] m.
Do not tighten terminal screws with a torque exceeding the
regulation torque.
Failure to do so may cause equipment failures or malfunctions.

- When one wire is connected to one terminal

**3.2** **Power supply specifications and example of**
**external wiring**

As for the details of the power supply specifications and example of
external wiring, refer to the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**3.2.1** **Power supply specifications**

**[Main unit, Input/output extension units]**

PLC Other equipment

PLC Other equipment

**3.2.2** **Example of external wiring (AC power type)**

100 to 240V AC power is supplied to the main unit and input/output
extension unit.

→ **For the details of wiring work, refer to section 3.1.**

**3.3** **Grounding**

Ground the PLC as stated below.

- Perform class D grounding. (Grounding resistance: 100 Ω or less)

- Ground the PLC independently if possible.
If it cannot be grounded independently, ground it jointly as shown
below.

|PLC|100 to 240V AC||
|---|---|---|
|Main unit|Power on<br> <br>PL<br>MC<br>MC<br>Breaker<br>*<br>L<br>N<br>L<br>Emer-<br>gency<br>Fuse||
|Main unit|||
|Main unit|N<br>L||
|Input/output<br>extension<br>unit|||
|Input/output<br>extension<br>unit||MC|
|Input/output<br>extension<br>unit|||
|Input/output<br>extension<br>unit|||

DC AC

Power supply for loads connected
to PLC output terminals

Common grounding

Shared grounding

(Good condition)

Independent grounding Shared grounding Common grounding

(Best condition) (Good condition) (Not allowed)

(Best condition)

Solderless

6.2 mm (0.24")
or less

6.2 mm (0.24")
or less

**<Reference>**

φ3.2 (0.13")

φ3.2 (0.13")

Terminal

- Use ground wires thicker than AWG14 (2 mm [2] ).

- Position the grounding point as close to the PLC as possible to
decrease the length of the ground wire.

**3.4** **Input specifications and external wiring**

As for the details of the Input specifications and external wiring, refer
to the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**3.4.1** **Input specifications (24V DC input type)**

|Terminal<br>Manufacturer|Type No.|Certification|Pressure<br>Bonding Tool|
|---|---|---|---|
|JAPAN<br>SOLDERLESS<br>TERMINAL MFG<br>CO LTD (JST)<br><br>F|V1.25-B3A|UL Listed|YA-1(JST)|
|JAPAN<br>SOLDERLESS<br>TERMINAL MFG<br>CO LTD (JST)<br><br>F|V2-MS3|||

- When two wires are connected to one terminal

φ3.2 (0.13")

*Class D grounding
See section 3.3 for
details.

**3.2.3** **Example of external wiring (DC powewr type)**

24V DC power is supplied to the main unit and input/output
extension unit.

→ **For the details of wiring work, refer to section 3.1.**

Solderless

6.2 mm (0.24")
or less

6.2 mm (0.24")
or less

**<Reference>**

Terminal

φ3.2 (0.13")

|Item||Specification||
|---|---|---|---|
|Supply voltage||**AC power type**<br>100 to 240V AC|**DC power type**<br>24V DC|
|Allowablesupply voltage <br>range<br>Rated frequency<br>||85 to 264V AC<br>50/60Hz<br>Operation can<br>be continued<br>|20.4 to 28.8V DC<br>-<br>Operation can be<br>continued upon<br>|
|Allowable instantaneous<br>power failure time<br>||upon occurrence<br>of instantaneous<br>power failure for<br>10 ms or less.|occurrence of<br>instantaneous<br>power failure for<br>5 ms or less.|
|Power fuse|FX3G-14M,<br>FX3G-24M|250V 1A|125V 2.5A|
|Power fuse|FX3G-40M,<br>FX3G-60M <br>|250V 3.15A<br>|125V 3.15A<br>|
|Power fuse|FX2N-32E|250V 3.15A|-|
|Power fuse|FX2N-48E|250V 5A||
|Rush current|Main unit|30A max.  5ms or<br>less/100 V AC<br>50A max.  5ms or<br>less/200 V AC|30A max.  1ms or<br>less/24 V DC|
|Rush current|FX2N-32E,<br>FX2N-48E <br>|40A max.  5ms or<br>less/100 V AC<br>60A max.  5ms or<br>less/200 V AC<br>|-<br>|
|Power<br>consumption *1|FX3G-14M <br>FX3G-24M|31W<br>32W|19W<br>21W|
|Power<br>consumption *1|FX3G-40M|37W|25W|
|Power<br>consumption *1|FX3G-60M|40W|29W|
|Power<br>consumption *1|FX2N-32E <br>|30W(35VA)<br>|-<br>|
|Power<br>consumption *1|FX2N-48E|35W(45VA)|30W|
|24V DC<br>service<br>power supply|Main unit|400mA|-|
|24V DC<br>service<br>power supply|FX2N-32E|250mA|-|
|24V DC<br>service<br>power supply|FX2N-48E|460mA|-|
|5V DC built-<br>in power<br>supply|FX2N-32E|690mA or less||
|5V DC built-<br>in power<br>supply|FX2N-48E|||

|PLC|24V DC||DC|
|---|---|---|---|
|Main unit|<br>PL<br>Power on<br>Emer-<br>gency<br>MC<br>MC<br>Circuit protector<br>Fuse<br>*|||
|Input/output<br>extension<br>unit||||
|Input/output<br>extension<br>unit||||
|Input/output<br>extension<br>unit||MC||
|Input/output<br>extension<br>unit||||

Power supply for loads connected
to PLC output terminals

**3.1.2** **Removal and installation of quick-release terminal**
**block**

Removal Unscrew the terminal block mounting screw [both right
and left screws] evenly, and remove the terminal block.
Installation Place the terminal block in the specified position, and
tighten the terminal block mounting screw evenly [both
right and left screws].
Tightening torque 0.4 to 0.5 N [•] m
Do not tighten the terminal block mounting screws with
a torque exceeding the regulation torque.
Failure to do so may cause equipment failures or
malfunctions.

        - Pay attention so that the center of the terminal block
is not lifted.

*1 This item shows values when all 24V DC service power
supplies are used in the maximum configuration connectable to
the main unit or input/output extension units,
For the power (current) consumed by the input/output
extension units/blocks, refer to FX3G Series User's Manual Hardware Edition. (The DC power type main unit does not have
a 24V DC service power supply.)
→ **For the power consumed by the special extension blocks,**

**refer to the respective manual.**
→ **Refer to FX3G Series User’s Manual - Hardware Edition.**

 - Class D grounding
See section 3.3 for
details.

|Item|||Specification|
|---|---|---|---|
|Number of<br>input<br>points|FX2N-8ER||4 points (8 points)*1|
|Number of<br>input<br>points|FX3G-14M ,<br>FX2N-8EX||8 points|
|Number of<br>input<br>points|FX3G-24M||14 points(16 points)*1|
|Number of<br>input<br>points|FX2N-16EX ,<br>FX2N-32E||16 points|
|Number of<br>input<br>points|FX3G-40M ,<br>FX2N-48E||24 points|
|Number of<br>input<br>points|FX3G-60M||36 points(40 points)*1|
|Input connecting type|||Refer to FX3G Series<br>User's Manual -<br>Hardware Edition|
|Input form||||
|Input<br>signal<br>voltage|Main unit|AC power type|24V DC +10%, -10%|
|Input<br>signal<br>voltage|Main unit|DC power type|20.4 to 28.8V DC|
|Input<br>signal<br>voltage|Input/output<br>extension<br>unit|AC power type|24V DC +10%, -10%|
|Input<br>signal<br>voltage|Input/output<br>extension<br>unit|DC power type|24V DC +20%, -30%|
|Input<br>impedance|Main unit|X000 to X007|3.3kΩ|
|Input<br>impedance|Main unit|X010 or more|4.3kΩ|
|Input<br>impedance|Input/output<br>extension unit/block||4.3kΩ|
|Input<br>signal<br>current|Main unit|X000 to X007|7mA/24V DC|
|Input<br>signal<br>current|Main unit|X010 or more|5mA/24V DC|
|Input<br>signal<br>current|Input/output<br>extension unit/block||5mA/24V DC|
|ON input<br>sensitivity<br>current|Main unit|X000 to X007|4.5mA or more|
|ON input<br>sensitivity<br>current|Main unit|X010 or more|3.5mA or more|
|ON input<br>sensitivity<br>current|Input/output<br>extension unit/block||3.5mA/24V DC|
|OFF input sensitivity current|||1.5mA or less|

<!-- page: 6 -->
Fuse

**3.4.3** **Examples of input wiring [DC power type]**

1.Sink input type 2.Source input type

[1] [1]

Fuse

*1

*1

S /S

S /S

3-wire type
sensor

3-wire type
sensor

**3.4.4** **Instructions for connecting input devices**

As for the details of Instructions for connecting input devices, refer to
the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**
1) In the case of no-voltage contact:
The input current of this PLC is 5 to 7mA/24V DC.
Use input devices applicable to this minute current.
If no-voltage contacts (switches) for large current are used,
contact failure may occur.

2) In the case of input device with built-in series diode:
The voltage drop of the series diode should be approx. 4V or
less.
When lead switches with a series LED are used, up to two
switches can be connected in series.
Also make sure that the input current is over the input-sensing
level while the switches are ON.

3) In the case of input device with built-in parallel resistance:
Use a device with a parallel resistance of 15kΩ or more.
When the resistance is less than 15kΩ, connect a bleeder
resistance.

4) In the case of 2-wire proximity switch:
Use a two-wire proximity switch whose leakage current is 1.5mA
or less when the switch is off.
When the current is 1.5mA or more, connect a bleeder
resistance.

**3.4.5** **Input specifications (100V AC input type)**

|Item|Specification|
|---|---|
|Input response time|Approx. 10ms<br><br>|
|Input signal form<br>Input circuit insulation|•<br>Sink input:<br>No-voltage contact<br>input<br>NPN open<br>collector transistor<br>•<br>Source input:<br>No-voltage contact<br>input<br>PNP open<br>collector transistor<br>Photocoupler<br>insulation|
|Input operation display|LED on panel lights<br>when photocoupler is<br>driven.|

|Examples of||100V AC input wiring||
|---|---|---|---|
|L<br><br>CO<br>X0<br>X0<br>X0<br>nput/<br>output<br>extension<br>unit||Fuse||
|L<br><br>CO<br>X0<br>X0<br>X0<br>nput/<br>output<br>extension<br>unit|||*|
|L<br><br>CO<br>X0<br>X0<br>X0<br>nput/<br>output<br>extension<br>unit||||
|L<br><br>CO<br>X0<br>X0<br>X0<br>nput/<br>output<br>extension<br>unit|C<br>X0|M<br>00||
|L<br><br>CO<br>X0<br>X0<br>X0<br>nput/<br>output<br>extension<br>unit|C<br>X0|M<br>00||
|L<br><br>CO<br>X0<br>X0<br>X0<br>nput/<br>output<br>extension<br>unit|X0|01||
|L<br><br>CO<br>X0<br>X0<br>X0<br>nput/<br>output<br>extension<br>unit|X0|01||
|L<br><br>CO<br>X0<br>X0<br>X0<br>nput/<br>output<br>extension<br>unit|X0|02||
|CO<br>X0<br>X0<br>Input/<br>output<br>extension<br>block||||

*1 Each value inside ( ) indicates the number of occupied points.

**3.4.2** **Examples of input wiring [AC power type]**

1. Sink input type 2. Source input type

|X0<br>X0|01<br>02|
|---|---|
|X0|03|
|X0|S|
|S/|S|
|X0|00|

*1 Class D grounding
See section 3.3 for details.

|X0<br>X0|01<br>02|
|---|---|
|X0|03|
|X0|S|
|S/|S|
|X0|00|

*2

Do not connect the [ ] terminals with others,
since they are not available.

[1]:Main unit, Input/output extension unit
(Common to both sink and source inputs)

[2]:Input/output extension block
(Common to both sink and source inputs)

*Do not take input signals from loads generating surge.

**3.5** **Relay output specifications and example of**
**external wiring**

As for the details of the relay output specifications and external
wiring, refer to the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**3.5.1** **Relay output specifications**

**Item** **Specification**

|S/|S|
|---|---|
|0|V|
|24|V|
|24||
|X0|00|
|X0|01|
|X0|01|
|X0|02|
|X0|02|
|X0|03|

|[1]<br>L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0|[1]<br>Fuse<br>L<br>*<br>100 to 240V AC<br>S S/<br>V 0<br>V 24<br>00 X0<br>01 X0<br>3-wire type<br>02 sensor X0<br>03 X0<br>[2]<br>S S/<br>00 X0||Fuse<br>*<br>N<br>100 to 240V AC<br>S|
|---|---|---|---|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|S/|S|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|0|V|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|24|V|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|24||
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|X0|00|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|X0|01|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|X0|01|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|X0|02|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|X0|02|
|L<br>N<br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br>[1]|L<br><br>S/<br>0<br>24<br>X0<br>X0<br>X0<br>X0<br><br><br>S<br>V<br>V<br>00<br>01<br>02<br>03<br>S<br>00<br>S/<br>X0<br>*<br>100 to 240V AC<br>Fuse<br>3-wire type<br>sensor<br>[1]<br>[2]|X0|03|
|S/<br>X0<br>[2]||||

|[2]||
|---|---|
|S/|S|
|X0|00|

*Class D grounding
See section 3.3 for details.

|[2]||
|---|---|
|S/|S|
|X0|00|

[1]:Main unit, Input/output extension unit
(Common to both sink and source inputs)

[2]:Input/output extension block
(Common to both sink and source inputs)

|Item||Specification|
|---|---|---|
|Number<br>of input<br>points<br>|FX2N-8EX-UA1/UL|8 points|
|Number<br>of input<br>points<br>|FX2N-48ER-UA1/UL<br>|24 points|
|Input connecting type<br>||Refer to FX3G Series<br>User's Manual - Hardware Edition|
|Input form|||
|Input signal voltage||100V AC to 120V|
|Input impedance||Approx. 21kΩ/50Hz<br>Approx. 18kΩ/60Hz|
|Input signal current||4.7mA/100V AC 50Hz<br>6.2mA/110V AC 60Hz|
|ON input sensitivity<br>current||3.8mA/80V AC|
|OFF input sensitivity<br>current||1.7mA/30V AC|
|Input response time||Approx. 25ms to 30ms|
|Input signal form||Contact input|
|Input circuit insulation||Photocoupler insulation|
|Input operation display||LED on panel lights when<br>photocoupler is driven.|

|Number<br>of output<br>points|FX2N-8ER|4 points(8 points)*1|
|---|---|---|
|Number<br>of output<br>points|FX3G-14MR|<br>6 points(8 points)*1|
|Number<br>of output<br>points|FX2N-8EYR|8 points|
|Number<br>of output<br>points|FX3G-24MR|10 points(16 points)*1|
|Number<br>of output<br>points|FX3G-40MR,<br>FX2N-32ER,<br>FX2N-16EYR <br>|16 points|
|Number<br>of output<br>points|FX3G-60MR,<br>FX2N-48ER|24 points|
|Output connecting type||Refer to FX3G Series User's<br>Manual - Hardware Edition|
|Output form||Relay|
|External power supply||30V DC or less<br>240V AC or less*2|
|Max. load|Resistance load|2A/point*3|
|Max. load|Inductive load|80VA|
|Min. load||5V DC, 2mA (reference value)|
|Open circuit leakage current||-|
|Response<br>time|OFF→ON|Approx. 10ms|
|Response<br>time|ON→OFF||
|Circuit insulation||Mechanical insulation|
|Display of output operation||LED lights when power is applied<br>to relay coil.|

*1 Each value inside ( ) indicates the number of occupied points.

*2 Between 250V and 240V CE, UL, and cUL are not compliant.

<!-- page: 7 -->
**3.6** **Transistor output specifications and example of**
**external wiring**

As for the details of the transistor output specifications and external
wiring, refer to the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**3.6.1** **Transistor output specifications**

*3 The total load current of resistance loads per common terminal
should be the following value or less.

  - 1 output point/common terminal : 2A

  - 4 output points/common terminal : 8A

  - 8 output points/common terminal : 8A

As for the number of outputs per common terminal, refer to
“Chapter 4 interpretation of partition” and the following
manual.
→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**3.5.2** **Life of relay output contact**

The product life of relay contacts considerably varies depending on
the load type used. Take care that loads generating reverse
electromotive force or rush current may cause poor contact or
deposition of contacts which may lead to considerable reduction of
the contact product life.
1) Inductive load
Inductive loads generate large reverse electromotive force
between contacts at shutdown may cause arcing. At a fixed
current consumption, as the power factor (phase between current
and voltage) gets smaller, the arc energy gets larger.
The standard life of the contact used for Inductive loads, such as
contactors and solenoid valves, is 500 thousand operations at
20VA.
The following table shows the approximate life of the relay based
on the results of our operation life test.
**Test condition: 1 sec. ON / 1 sec.OFF** .

**3.5.3** **Example of relay output wiring**

Fuse

Fuse

|Load|0<br>M0<br>1<br>M1<br>PLC|
|---|---|
|DC power<br>supply<br>Y<br>~~C~~O<br>Load<br>||
|~~C~~O<br>AC power<br>supply||

|Item||||Specification|
|---|---|---|---|---|
|Respon<br>se time|OFF<br>→<br>ON<br><br><br><br><br><br><br><br><br>I<br>|FX3G-<br>14MT,<br>FX3G-<br>24MT|Y000,<br>Y001<br>Y002 or|5μs or less/10mA or more<br>(5 to 24V DC)<br>0.2ms or less/200mA|
|Respon<br>se time|OFF<br>→<br>ON<br><br><br><br><br><br><br><br><br>I<br>|FX3G-<br>14MT,<br>FX3G-<br>24MT|<br>more|<br>or more (at 24V DC)<br>|
|Respon<br>se time|OFF<br>→<br>ON<br><br><br><br><br><br><br><br><br>I<br>|FX3G-<br>40MT,<br>FX3G-<br>60MT|Y000 to<br>Y002<br>|5μs or less/10mA or more<br>(5 to 24V DC)<br>|
|Respon<br>se time|OFF<br>→<br>ON<br><br><br><br><br><br><br><br><br>I<br>|FX3G-<br>40MT,<br>FX3G-<br>60MT|Y003 or<br>more|0.2ms or less/200mA<br>or more (at 24V DC)|
|Respon<br>se time|OFF<br>→<br>ON<br><br><br><br><br><br><br><br><br>I<br>|nput/output extension<br>units/blocks<br>||0.2ms or less/200mA<br>or more (at 24V DC)<br>|
|Respon<br>se time|ON<br>→<br>OFF<br><br><br><br><br><br><br><br><br>I<br>|FX3G-<br>14MT,<br>FX3G-<br>24MT|Y000,<br>Y001|5μs or less/10mA or more<br>(5 to 24V DC)|
|Respon<br>se time|ON<br>→<br>OFF<br><br><br><br><br><br><br><br><br>I<br>|FX3G-<br>14MT,<br>FX3G-<br>24MT|Y002 or<br>more|0.2ms or less/200mA<br>or more (at 24V DC)|
|Respon<br>se time|ON<br>→<br>OFF<br><br><br><br><br><br><br><br><br>I<br>|FX3G-<br>40MT,<br>FX3G-<br>60MT|Y000 to<br>Y002|5μs or less/10mA or more<br>(5 to 24V DC)|
|Respon<br>se time|ON<br>→<br>OFF<br><br><br><br><br><br><br><br><br>I<br>|FX3G-<br>40MT,<br>FX3G-<br>60MT|Y003 or<br>more|0.2ms or less/200mA<br>or more (at 24V DC)|
|Respon<br>se time|ON<br>→<br>OFF<br><br><br><br><br><br><br><br><br>I<br>|nput/output extension<br>units/blocks||0.2ms or less/200mA<br>or more (at 24V DC)|
|Circuit insulation||||Photocoupler insulation|
|Display of output operation||||LED on panel lights when<br>photocoupler is driven.|

|Load capacity||Contact life|
|---|---|---|
|20VA|0.2A/100V AC|3 million times|
|20VA|0.1A/200V AC||
|35VA|0.35A/100V AC|1 million times|
|35VA|0.17A/200V AC||
|80VA|0.8A/100V AC|2 hundred thousand times|
|80VA|0.4A/200V AC||

|Item|Standard|
|---|---|
|Reverse voltage<br>|5 to 10 times the load voltage<br>|
|Forward current|Load current or more|

|Item|Standard|
|---|---|
|Electrostatic capacity|Approx. 0.1μF|
|Resistance value|Approx. 100 to 200Ω|

Fuse

Fuse

*1 Each value inside ( ) indicates the number of occupied points.

*2 The total load current of resistance loads per common terminal
should be the following value or less.

  - 4 output points/common terminal : 0.8A

As for the number of outputs per common terminal, refer to
“Chapter 4 interpretation of partition” and the following
manual.
→ **Refer to FX3G Series User's Manual - Hardware Edition.**
*3 The response time is as follows in the FX2N-8EYT-H

  - OFF→ON : 0.2ms or less/1A

  - ON→OFF : 0.4ms or less/1A

*4 The total of inductive loads per common terminal should be the
following value or less.

  - 1 output point/common terminal : 12W/24V DC

  - 4 output points/common terminal : 19.2W/24V DC

As for the number of outputs per common terminal, refer to
“Chapter 4 interpretation of partition” and the following
manual.
→ **Refer to FX3G Series User’s Manual - Hardware Edition.**

**3.6.2** **External Wiring of Transistor Output**

**1. External Wiring of Sink Output Type**

The product life of relay contacts becomes considerably shorter
than the above conditions when the rush overcurrent is shut
down.

→ **For countermeasures while using inductive loads,**

**refer to Subsection 3.5.4.**
Some types of inductive loads generate rush current 5 to 15 times
the stationary current at activation. Make sure that the rush
current does not exceed the current corresponding to the
maximum specified resistance load.
2) Lamp load
Lamp loads generally generate rush current 10 to 15 times the
stationary current. Make sure that the rush current does not
exceed the current corresponding to the maximum specified
resistance load.
3) Capacitive load
Capacitive loads can generate rush current 20 to 40 times the
stationary current. Make sure that the rush current does not
exceed the current corresponding to the maximum specified
resistance load. Capacitive loads such as capacitors may be
present in electronic circuit loads including inverters.

→ **For the maximum specified resistance load,**

|Item|||Specification<br>*1|
|---|---|---|---|
|Number<br>of<br>output<br>points|FX3G-14MT <br>FX2N-8EYT <br>||6 points (8 points)<br>8 points<br>|
|Number<br>of<br>output<br>points|FX3G-24MT||10 points (16 points)*1|
|Number<br>of<br>output<br>points|FX3G-40MT,<br>FX2N-32ET,<br>FX2N-16EYT||16 points|
|Number<br>of<br>output<br>points|FX3G-60MT,<br>FX2N-48ET||24 points|
|Output connecting type|||Refer to FX3G Series<br>User's Manual<br>- Hardware Edition|
|Output<br>form<br>|FX3G- MT/ES(-A),<br>FX3G- MT/DS,<br>FX2N- ET,<br>FX2N-48ET-D,<br>FX2N- EYT,<br>FX2N-8EYT-H||Transistor(Sink)|
|Output<br>form<br>|FX3G- MT/ SS<br>FX2N- ET-ESS/UL,<br>FX2N-48ET-DSS,<br>FX2N- EYT-ESS/UL<br>||Transistor(Source)<br>|
|External power supply<br>|||5 to 30V DC|
|Max.<br>load|Resist<br>ance<br>load|FX3G- MT,<br>FX2N- ET,<br>FX2N- ET-,<br>FX2N- EYT,<br>FX2N- EYT-ESS/UL|0.5A/point*2|
|Max.<br>load|Resist<br>ance<br>load|FX2N-8EYT-H|1A/point*3|
|Max.<br>load|Resist<br>ance<br>load|FX2N-16EYT-C|0.3A/point*2|
|Max.<br>load|Induct<br>ive<br>load|FX3G- MT,<br>FX2N- ET,<br>FX2N- ET-,<br>FX2N- EYT,<br>FX2N- EYT-ESS/UL|12W/24V DC*4|
|Max.<br>load|Induct<br>ive<br>load|FX2N-8EYT-H|24W/24V DC*3|
|Max.<br>load|Induct<br>ive<br>load|FX2N-16EYT-C|7.2W/24V DC*4|
|Min. load<br>|||−<br>|
|Open circuit leakage current|||0.1mA or less/30V DC|
|ON voltage|||1.5V or less|

**refer to Subsection 3.5.1.**

**3.5.4** **Cautions in external wiring**

As for the details of Instructions for connecting input devices, refer to
the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**Protection circuit for load short-circuiting**
When a load connected to the output terminal short-circuits, the
printed circuit board may be burnt out. Fit a protective fuse on the
output circuit.

**Protection circuit of contact when inductive load is used**
An internal protection circuit for the relays is not provided for the
relay output circuit in this product. It is recommended to use
inductive loads with built-in protection circuits. When using loads
without built-in protection circuits, insert an external contact
protection circuit, etc. to reduce noise and extend the product life.
1) DC circuit
Connect a diode in parallel with the load.
Use a diode (for commutation) having the following
specifications.

2) AC circuit
Connect the surge absorber (combined CR components such as
a surge killer and spark killer, etc.) parallel to the load.
Select the rated voltage of the surge absorber suitable to the
output used. Refer to the table below for other specifications.

**Interlock**
Loads, such as contactors for normal and reverse rotations, that
must not be turned on simultaneously should have an interlock in the
PLC program and an external interlock.

**Common mode**
Use output contacts of the PLC in the common mode.

|Load<br>Y||0<br>M0<br>1<br>M1<br>PLC|
|---|---|---|
|~~Y~~<br>Load|~~Y~~|~~0~~|
|DC power<br>supply<br><br>CO<br><br>Load|||
|DC power<br>supply<br><br>CO<br><br>Load|||
|DC power<br>supply<br>~~Y~~<br>CO|~~Y~~|~~1~~|

<!-- page: 8 -->
**2. External Wiring of Source Output Type**

**3.7** **Triac output specifications and example of**
**external wiring**

As for the details of the triac output specifications and external
wiring, refer to the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**3.7.1** **Triac output specifications**

~~Y~~ ~~0~~

~~Y~~ ~~1~~

Fuse

**3.6.3** **Cautions in external wiring**

As for the details of Instructions for connecting input devices, refer to
the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**
**Protection circuit for load short-circuits**
A short-circuit at a load connected to an output terminal could cause
burnout at the output element or the PCB. To prevent this, a
protection fuse should be inserted at the output.
Use a load power supply capacity that is at least 2 times larger than
the total rated fuse capacity.

**Contact protection circuit for inductive loads**
When an inductive load is connected, connect a diode (for
commutation) in parallel with the load as necessary.
The diode (for commutation) must comply with the following
specifications.

|Item|Guide|
|---|---|
|Reverse voltage|5 to 10 times of the load voltage|
|Forward current|Load current or more|

**Interlock**
Loads, such as contactors for normal and reverse rotations, that
must not be turned on simultaneously should have an interlock in the
PLC program and an external interlock.

|Item|Guide|
|---|---|
|Static electricity capacity|Approx. 0.1μF|
|Resistance value|Approx. 100 to 200Ω|

|Item||Specification|
|---|---|---|
|Number<br>of output<br>points|FX2N-16EYS,<br>FX2N-32ES|16 points|
|Output connecting type||Refer to FX3G Series<br>User's Manual - Hardware<br>Edition|
|Output form||Triac (SSR)|
|External power supply||85 to 242V AC|
|Max. load|Resistance load|0.3A/point*1|
|Max. load|Inductive load|15VA/100V AC,<br>30VA/200V AC|
|Min. load||0.4VA/100V AC,<br>1.6VA/200V AC|
|Open circuit leakage current||1mA/100V AC,<br>2mA/200V AC|
|Response<br>time|OFF→ON|1ms or less|
|Response<br>time|ON→OFF|10ms or less|
|Circuit insulation||Photo-thyristor insulation|
|Display of output operation||LED on panel lights when<br>photo-thyristor is driven.|

*1 The total load current of resistance loads per common terminal
should be the following value or less.

  - 4 output points/common terminal : 0.8A

  - 8 output points/common terminal : 0.8A

As for the number of outputs per common terminal, refer to
“Chapter 4 interpretation of partition” and the following
manual.
→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**3.7.2** **External Wiring of Triac Output**

**3.7.3** **Cautions in external wiring**

As for the details of Instructions for connecting input devices, refer to
the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**Protection circuit for load short-circuits**
A short-circuit at a load connected to an output terminal could cause
burnout at the output element or the PCB. To prevent this, a
protection fuse should be inserted at the output.

**Micro current load**
The PLC's internal Triac output circuit is equipped with a turn-off C-R
absorber. When connecting a very low current load of "0.4VA/100V
AC or less, or 1.6VA/200V AC or less", please connect a surge
absorber parallel to the load.
Select the rated voltage of a surge absorber that is suitable for the
load being used. Refer to the table below for other specifications.

**Interlock**
Loads, such as contactors for normal and reverse rotations, that must
not be turned on simultaneously should have an interlock in the PLC
program and an external interlock.

**4.** **Terminal block layouts**

For details on the terminal block layout, refer to the following manual.

→ **Refer to FX3G Series User's Manual - Hardware Edition.**

**Interpretation of partition**
The partition of the output terminals (see following figure) indicates
the range of the output connected to the same common.

Example: FX3G-40MT/ES

Output terminal

|0V Y0 Y1<br>24V COM0 COM1||0V||Y0||Y1|
|---|---|---|---|---|---|---|
|Y1<br>COM0 COM1<br>Y0<br>0V<br>24V|24V||COM0||COM1||

Partition

This manual confers no industrial property rights or any rights of any other kind,

held responsible for any problems involving industrial property rights which may
occur as a result of using the contents noted in this manual.

**Warranty**
Mitsubishi will not be held liable for damage caused by factors found not to be
the cause of Mitsubishi; opportunity loss or lost profits caused by faults in the
Mitsubishi products; damage, secondary damage, accident compensation
caused by special factors unpredictable by Mitsubishi; damages to products
other than Mitsubishi products; and to other duties.

Fuse

|Load||0<br>U<br>M1<br>4<br>U<br>M2<br>PLC|
|---|---|---|
|Load|||
|~~Y~~<br>~~CO~~<br>AC power<br>supply||~~0~~<br>~~1~~<br>U|
|~~Y~~<br>~~CO~~<br>AC power<br>supply|~~CO~~|~~1~~|
|Load|||
|Load|||
|~~Y~~<br><br>AC power<br>supply|~~Y~~|~~4~~|
|~~Y~~<br><br>AC power<br>supply|||
|~~CO~~||~~M2~~|

HEAD OFFICE : TOKYO BUILDING, 2-7-3 MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310,

JAPAN

HIMEJI WORKS : 840, CHIYODA CHO, HIMEJI, JAPAN
