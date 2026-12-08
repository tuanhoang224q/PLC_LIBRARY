---
doc_id: f55bcfbcd70a
source: 00_raw/02_MITSUBISHI/jy992d83901p_0676198e97d3.pdf
pages: 94
---

<!-- page: 1 -->
HARDWARE MANUAL
FX1S SERIES PROGRAMMABLE CONTROLLERS

<!-- page: 2 -->
_FX1S Series Programmable Controllers_

**Foreword**

        - This manual contains text, diagrams and explanations which will guide the reader in the correct installation
and operation of the FX1S Series Programmable Controllers. It should be read and understood before
attempting to install or use the unit.

        - Further information can be found in the FX Series Programming Manual II.

        - If in doubt at any stage of the installation of an FX1S Series Programmable Controller always consult a
professional electrical engineer who is qualified and trained to the local and national standards which apply to
the installation site.

        - If in doubt about the operation or use of FX1S Series Programmable Controller please consult your local
Mitsubishi Electric representative.

        - This manual is subject to change without notice.

<!-- page: 3 -->
_FX1S_ _Series Programmable Controllers_

# **FX1S Series Programmable Controllers**

### **Hardware Manual**

This manual confers no industrial property rights or any rights of any other kind, nor does it confer any patent
licenses. Mitsubishi Electric Corporation cannot be held responsible for any problems involving industrial
property rights which may occur as a result of using the contents noted in this manual.

i

<!-- page: 4 -->
_FX1S Series Programmable Controllers_

**Guidelines for the Safety of the User and Protection of the FX1S.**

This manual provides information for the use of the FX1S. The manual has been written to be
used by trained and competent personnel. The definition of such a person or persons is as
follows:

a) Any engineer who is responsible for the planning, design and construction of automatic

equipment using the product associated with this manual, should be of a competent
nature, trained and qualified to the local and national standards required to fulfill that
role. These engineers should be fully aware of all aspects of safety with regards to
automated equipment.

b) Any commissioning or service engineer must be of a competent nature, trained and

qualified to the local and national standards required to fulfill that job. These engineers
should also be trained in the use and maintenance of the completed product. This
includes being completely familiar with all associated documentation for said product. All
maintenance should be carried out in accordance with established safety practices.

c) All operators of the completed equipment (see Note) should be trained to use this

product in a safe manner in compliance to established safety practices. The operators
should also be familiar with documentation which is associated with the operation of the
completed equipment.

**Note :** The term ‘completed equipment’ refers to a third party constructed device which

contains or uses the product associated with this manual.

ii

<!-- page: 5 -->
_FX1S Series Programmable Controllers_

**Notes on the Symbols Used in this Manual**

At various times throughout this manual certain symbols will be used to highlight points which
are intended to ensure the users personal safety and protect the integrity of equipment.
Whenever any of the following symbols are encountered its associated note must be read and
understood. Each of the symbols used will now be listed with a brief description of its meaning.

**Hardware Warnings**

1) Indicates that the identified danger **WILL** cause physical and property damage.

2) Indicates that the identified danger could **POSSIBLY** cause physical and property
damage.

3) Indicates a point of further interest or further explanation.

**Software Warnings**

4) Indicates special care must be taken when using this element of software.

5) Indicates a special point which the user of the associate software element should
be aware.

6) Indicates a point of interest or further explanation.

iii

<!-- page: 6 -->
_FX1S Series Programmable Controllers_

     - Under no circumstances will Mitsubishi Electric be liable responsible for any consequential
damage that may arise as a result of the installation or use of this equipment.

     - All examples and diagrams shown in this manual are intended only as an aid to
understanding the text, not to guarantee operation. Mitsubishi Electric will accept no
responsibility for actual use of the product based on these illustrative examples.

     - Please contact your local Mitsubishi Electric representative for more information concerning
applications in life critical situations or high reliability.

**Registration**

     - Microsoft [®] and Windows [®] are either registered trademarks or trademarks of Microsoft
Corporation in the United States and/or other countries.

     - The company name and the product name to be described in this manual are the registered
trademarks or trademarks of each company.

iv

<!-- page: 7 -->
_FX1S Series Programmable Controllers_

**Marine standard**

The FX1S Series conforms to the marine standards listed below.

Overall, regulation conformity restrictions on various equipment are reduced when the FX1S
Series installation setup complies with marine standards.

Please consult with Mitsubishi Electric for the latest information on marine standard practices
and the corresponding types of equipment.

|Standard practice abbreviation|Standard practice name|Candidate country|
|---|---|---|
|GL|Germanischer Lloyd|Germany|
|RINA|REGISTRO ITALIANO NAVALE|Italy|
|ABS|American Bureau of Shipping|United States|
|Lloyd|Lloyd's Register of Shipping|Britain|
|BV|Bureau Veritas|France|

v

<!-- page: 8 -->
_FX1S Series Programmable Controllers_

**Note Concerning the CE Marking**

This note does not guarantee that an entire mechanical module produced in accordance with
the contents of this note will comply with the following standards. Compliance to EMC directive
and LVD directive of the entire mechanical module should be checked by the user /
manufacturer. For more details please contact the local Mitsubishi Electric sales site.

Programmable logic controllers are open-type devices that must be installed and used within
conductive control boxes.
Please use the FX1S Series programmable logic controllers while installed in conductive
shielded control boxes.
Please secure the control box lid to the control box (for conduction).
Installation within a control box greatly affects the safety of the system and aids in shielding
noise from the programmable logic controller.

vi

<!-- page: 9 -->
_FX1S Series Programmable Controllers_

**EMC**

The following products have shown compliance through direct testing (of the identified
standards below) and design analysis (through the creation of a technical construction file) to
the European Directive for Electromagnetic Compatibility (2004/108/EC) when used as
directed by the appropriate documentation.
Refer to a manual or related material of each product for details concerning products not
included below.

**Attention**

     - This product is designed for use in industrial applications.

     - Authorized Representative in the European Community:

Mitsubishi Electric Europe B.V.
Gothaer Str. 8, 40880 Ratingen, Germany

vii

<!-- page: 10 -->
_FX1S Series Programmable Controllers_

Type: Programmable Controller (Open Type Equipment)

Models : MELSEC FX1S series manufactured
from March 1st, 2000 FX1S- �� MR-ES/UL

from September 1st, 2000 FX1S- �� MR-DS FX1S- �� MT-DSS

from July 1st, 2001 FX1S- �� MT-ESS/UL
Where �� indicates:10,14,20,30

Models : MELSEC FX1N series manufactured

from March 1st, 2000 FX1N-232-BD FX1N-485-BD FX1N-422-BD
FX1N-8AV-BD FX1N-5DM FX1N-EEPROM-8L
FX1N-CNV-BD

from June 1st, 2001 FX1N-4EX-BD FX1N-2EYT-BD FX1N-2AD-BD
FX1N-1DA-BD

Models : MELSEC FX2NC series manufactured

from October 1st, 2002 FX2NC-232ADP FX2NC-485ADP

viii

<!-- page: 11 -->
_FX1S Series Programmable Controllers_

For the products shown on the previous page, PLCs manufactured
before September 30th, 2013 are compliant with EN50081-2 (EN61000-6-4) and EN61000-6-2
after October 1st, 2013 are compliant with EN61131-2:2007

|Standard|Remark|
|---|---|
|EN50081-2:1993<br>Electromagnetic compatibility<br>EN61000-6-4:2007 - Generic emission standard<br> Industrial environment|Compliance with all relevant aspects of the standard.<br>(Emission-Enclosure port, Emission-Low voltage<br>AC mains port and Emission-Telecommunications/<br>network port)|
|EN61000-6-2:2005 Electromagnetic compatibility<br>- Generic immunity standard<br> Industrial environment|Compliance with all relevant aspects of the standard.<br>(Radio-frequency electromagnetic field. Amplitude<br>modulated, Fast transients, Electrostatic<br>discharge, Surges, Voltage dips, Voltage<br>interruptions, Radio-frequency common mode and<br>Power-frequency magnetic field)|
|EN61131-2:2007<br>Programmable controllers<br>-Equipment requirements and<br> tests|Compliance with all relevant aspects of the standard.<br>(Radeiated Emission, Conducted Emission,<br>Radiated electromagnetic field, Fast transient<br>burst, Electrostatic discharge, High-energy surge,<br>Voltage drops and interruptions, Conducted RF<br>and Power frequency magnetic field)|

ix

<!-- page: 12 -->
_FX1S Series Programmable Controllers_

Type: Programmable Controller (Open Type Equipment)
Models : MELSEC FX0N series manufactured
from May 1st, 1996 FX0N-232ADP FX0N-485ADP

|Standard|Remark|
|---|---|
|EN50081-2:1993<br>Electromagnetic compatibility<br>EN61000-6-4:2007 - Generic emission standard<br> Industrial environment|Compliance with all relevant aspects of the standard.<br>(Emission-Enclosure port, Emission-Low voltage<br>AC mains port and Emission-Telecommunications/<br>network port)|
|EN61000-6-2:2005 Electromagnetic compatibility<br>- Generic immunity standard<br> Industrial environment|Compliance with all relevant aspects of the standard.<br>(Radio-frequency electromagnetic field. Amplitude<br>modulated, Fast transients, Electrostatic<br>discharge, Surges, Voltage dips, Voltage<br>interruptions, Radio-frequency common mode and<br>Power-frequency magnetic field)|

x

<!-- page: 13 -->
_FX1S Series Programmable Controllers_

**LVD**

The following products have shown compliance through direct testing (of the identified
standards below) and design analysis (through the creation of a technical construction file) to
the European Directive for Low Voltage (2006/95/EC) when used as directed by the
appropriate documentation.
Refer to a manual or related material of each product for details concerning products not
included below.
Type : Programmable Controller (Open Type Equipment)

Models : MELSEC FX1S series manufactured
from March 1st, 2000 FX1S- �� MR-ES/UL

from September 1st, 2000 FX1S- �� MR-DS

from July 1st, 2001 FX1S- �� MT-ESS/UL
Where �� indicates:10,14,20,30

For the products above, PLCs manufactured
before September 30th, 2013 are compliant with EN61010-1:2001
after October 1st, 2013 are compliant with EN61131-2:2007

|Standard|Remark|
|---|---|
|EN61010-1:2001 Safety requirements for electrical<br>equipment for measurement,<br>control,and laboratory use<br>- General requirements|The equipment has been assessed as<br>a component for fitting in a suitable enclosure<br>which meets the requirements of<br>EN61010-1:2001|
|EN61131-2:2007 Programmable controllers<br>- Equipment requirements and tests|The equipment has been assessed as a compo-<br>nent for fitting in a suitable enclosure which<br>meets the requirements of EN61131-2:2007|

xi

<!-- page: 14 -->
_FX1S Series Programmable Controllers_

**Associated Manuals**

The following manuals are recommended as essential reference material for the correct operation of a
FX1S series Programmable controller.

|Manual Name|Manual Number|Description|
|---|---|---|
|FX Programming Manual II|JY992D88101|This manual contains instruction explanation about<br>FX1S, FX1N, FX2N and FX2NC Series PLC.|
|FX Series<br>User’s Manual-Data<br>Communication Edition|JY997D16901|This manual contains explanation for N:N network,<br>parallel link, no protocol communication and<br>computer link|
|FX1N-5DM User’s Manual|JY992D84901|This manual contains hardware explanation for<br>installation, specification and operation.|
|FX-10DM-E User’s Manual|JY992D86401|This manual contains hardware explanation for<br>installation, specification and operation.|
|FX1N-422-BD|JY992D84101|This manual contains hardware explanation for<br>installation and specification.|
|FX1N-485-BD<br>User’s Guide|JY992D84201|This manual contains hardware explanation for<br>installation and specification.|
|FX1N-232-BD<br>User’s Guide|JY992D84401|This manual contains hardware explanation for<br>installation and specification.|
|FX1N-4EX-BD<br>User’s Manual|JY992D95001|This manual contains explanation for installation,<br>specification and special auxiliary relay allocation.|
|FX1N-2EYT-BD<br>User’s Manual|JY992D95201|This manual contains explanation for installation,<br>specification and special auxiliary relay allocation.|

xii

<!-- page: 15 -->
_FX1S Series Programmable Controllers_

|Manual Name|Manual Number|Description|
|---|---|---|
|FX1N-2AD-BD<br>Users Manual|JY992D96201|This manual contains explanation for installation,<br>specification and special auxiliary relay allocation.|
|FX1N-1DA-BD<br>Users Manual|JY992D96401|This manual contains explanation for installation,<br>specification and special auxiliary relay allocation.|
|FX1N-8AV-BD|JY992D84601|This manual contains hardware explanation for<br>installation and specification.|
|FX1N-CNV-BD|JY992D84701|This manual contains explanation for installation.|

xiii

<!-- page: 16 -->
_FX1S Series Programmable Controllers_

### **MEMO**

xiv

<!-- page: 17 -->
_FX1S Series Programmable Controllers_

### **Table of Contents**

###### Guideline...................................................................................................ii Associated Manuals ................................................................................xii

1. Introduction................................................................................................. 1-1
1.1 Model Name .............................................................................................................. 1-5
1.2 World Specification.................................................................................................... 1-6
1.3 Serial Numbers.......................................................................................................... 1-7
1.4 Configuration ............................................................................................................. 1-8
1.4.1 Note for Using Expansion Board .................................................................................... 1-11
1.5 Backup Data............................................................................................................ 1-12
1.5.1 Data Backup................................................................................................................... 1-12
1.5.2 Capacitor backup ........................................................................................................... 1-12

2. Terminal Layouts........................................................................................ 2-1
2.1 FX1S-**MR-ES/UL ..................................................................................................... 2-1
2.2 FX1S-**MR-DS........................................................................................................... 2-2
2.3 FX1S-**MT-DSS......................................................................................................... 2-3
2.4 FX1S-**MT-ESS/UL ................................................................................................... 2-4

xv

<!-- page: 18 -->
_FX1S Series Programmable Controllers_

3. Installation Notes........................................................................................ 3-1
3.1 Product Outline.......................................................................................................... 3-2
3.2 FX1S RUN/STOP Control .......................................................................................... 3-3
3.3 General Specifications............................................................................................... 3-4
3.4 PLC Mounting Arrangements .................................................................................... 3-6
3.5 DIN Rail Mounting ..................................................................................................... 3-9
3.6 Direct Mounting ......................................................................................................... 3-9
3.7 Termination of Screw Terminals.............................................................................. 3-11
3.8 Installing Optional Units........................................................................................... 3-14
3.8.1 Expansion Boards .......................................................................................................... 3-14
3.8.2 FX1N-5DM Display Module............................................................................................. 3-16

4. Power Supply ............................................................................................. 4-1
4.1 Wiring Techniques..................................................................................................... 4-1
4.2 Wiring Cautions ......................................................................................................... 4-1
4.3 Power Supply ............................................................................................................ 4-2
4.4 Power Supply Characteristics.................................................................................... 4-3
4.5 Power Supply Wiring ................................................................................................. 4-4
4.6 Service Power supply ................................................................................................ 4-6
4.7 Earthing / Grounding ................................................................................................. 4-6

xvi

<!-- page: 19 -->
_FX1S Series Programmable Controllers_

5. Inputs.......................................................................................................... 5-1
5.1 24V DC Input Specifications...................................................................................... 5-1
5.2 Wiring Diagrams ........................................................................................................ 5-2
5.2.1 Input Wiring ...................................................................................................................... 5-2
5.2.2 Input Circuit Connection ................................................................................................... 5-3
5.2.3 Diodes and Inputs Connected in Series ........................................................................... 5-3
5.2.4 Resistors and Inputs Connected in Parallel ..................................................................... 5-4

6. Outputs....................................................................................................... 6-1
6.1 Output Specifications................................................................................................. 6-1
6.2 Relay Output Example............................................................................................... 6-2
6.2.1 Product life of relay contacts ............................................................................................ 6-3
6.2.2 Output circuit configuration............................................................................................... 6-5
6.3 Transistor Output Examples ...................................................................................... 6-7
6.3.1 Response Times .............................................................................................................. 6-8
6.3.2 External wiring precaution ................................................................................................ 6-9

xvii

<!-- page: 20 -->
_FX1S Series Programmable Controllers_

7. Diagnostics................................................................................................. 7-1
7.1 Preliminary Checks.................................................................................................... 7-1
7.2 ERROR LED ON (CPU ERROR) .............................................................................. 7-2
7.3 Common Errors ......................................................................................................... 7-3
7.4 Maintenance.............................................................................................................. 7-3
7.5 Operation and Error Flags ......................................................................................... 7-4
7.6 PLC Status Registers ................................................................................................ 7-5
7.7 Error Registers .......................................................................................................... 7-6
7.8 Error Codes ............................................................................................................... 7-7
7.9 Instruction List ........................................................................................................... 7-8
7.10 Device List ............................................................................................................... 7-11

8. Discontinued model.................................................................................... 8-1

xviii

<!-- page: 21 -->
_FX1S_ _Series Programmable Controllers_

###### **1 INTRODUCTION** **2 TERMINAL LAYOUTS** **3 INSTALLATION NOTES** **4 POWER SUPPLY** **5 INPUTS** **6 OUTPUTS** **7 DIAGNOSTICS** **8 DISCONTINUED MODEL**

###### **1** **2** **3** **4** **5** **6** **7** **8**

xix

<!-- page: 22 -->
_FX1S Series Programmable Controllers_

###### **1 INTRODUCTION** **2 TERMINAL LAYOUTS** **3 INSTALLATION NOTES** **4 POWER SUPPLY** **5 INPUTS** **6 OUTPUTS** **7 DIAGNOSTICS** **8 DISCONTINUED MODEL**

xx

<!-- page: 23 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

###### **1. Introduction**

This manual covers the hardware installation instructions for the FX1S Series Programmable
(Logic) Controller.

_**Table 1.1:AC Power, Relay Output Units**_

###### **2** **3** **4** **5** **6** **7** **8**

|MODEL|INPUT||OUTPUT||POWER<br>SUPPLY|DIMENSIONS<br>mm (inches)|||MASS (WEIGHT)<br>kg (lbs)|
|---|---|---|---|---|---|---|---|---|---|
|**MODEL**|**QTY**|**TYPE**|**QTY**|**TYPE**||**W**|**H**|**D**||
|FX1S-10MR-ES/UL|6|24V DC<br>Sink /<br>Source|4|Relay|85 - 264<br>VAC|60<br>(2.37)|90<br>(3.55)|75<br>(2.96)|0.30<br> (0.66)|
|FX1S-14MR-ES/UL|8||6|||||||
|FX1S-20MR-ES/UL|12||8|||75<br>(2.96)|||0.40<br>(0.88)|
|FX1S-30MR-ES/UL|16||14|||100<br>(3.94)|||0.45<br>(0.99)|

_**Table 1.2:AC Power, Transistor Output Units**_

|MODEL|INPUT||OUTPUT||POWER<br>SUPPLY|DIMENSIONS<br>mm (inches)|||MASS (WEIGHT)<br>kg (lbs)|
|---|---|---|---|---|---|---|---|---|---|
|**MODEL**|**QTY**|**TYPE**|**QTY**|**TYPE**||**W**|**H**|**D**||
|FX1S-10MT-ESS/UL|6|24V DC<br>Sink /<br>Source|4|Transistor<br>(Source)|85 - 264<br>VAC|60<br>(2.37)|90<br>(3.55)|75<br>(2.96)|0.30<br>(0.66)|
|FX1S-14MT-ESS/UL|8||6|||||||
|FX1S-20MT-ESS/UL|12||8|||75<br> (2.96)|||0.40<br>(0.88)|
|FX1S-30MT-ESS-UL|16||14|||100<br>(3.94)|||0.45<br>(0.99)|

1-1

<!-- page: 24 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

_**Table 1.3:DC Power, Relay Output Units**_

|MODEL|INPUT||OUTPUT||POWER<br>SUPPLY|DIMENSIONS<br>mm (inches)|||MASS (WEIGHT)<br>kg (lbs)|
|---|---|---|---|---|---|---|---|---|---|
|**MODEL**|**QTY**|**TYPE**|**QTY**|**TYPE**||**W**|**H**|**D**||
|FX1S-10MR-DS|6|24V DC<br>Sink /<br>Source|4|Relay|24 VDC<br>+10%,<br>-15%|60<br>(2.37)|90<br>(3.55)|49<br>(1.93)|0.22<br> (0.48)|
|FX1S-14MR-DS|8||6|||||||
|FX1S-20MR-DS|12||8|||75<br>(2.96)|||0.30<br>(0.66)|
|FX1S-30MR-DS|16||14|||100<br>(3.94)|||0.35<br>(0.77)|

_**Table 1.4:DC Power, Transistor Output Units**_

|MODEL|INPUT||OUTPUT||POWER<br>SUPPLY|DIMENSIONS<br>mm (inches)|||MASS (WEIGHT)<br>kg (lbs)|
|---|---|---|---|---|---|---|---|---|---|
|**MODEL**|**QTY**|**TYPE**|**QTY**|**TYPE**||**W**|**H**|**D**||
|FX1S-10MT-DSS|6|24V DC<br>Sink /<br>Source|4|Transistor<br>(Source)|24 VDC<br>+10%,<br> -15%|60<br>(2.37)|90<br>(3.55)|49<br>(1.93)|0.22<br>(0.48)|
|FX1S-14MT-DSS|8||6|||||||
|FX1S-20MT-DSS|12||8|||75<br>(2.96)|||0.30<br>(0.66)|
|FX1S-30MT-DSS|16||14|||100<br>(3.94)|||0.35<br>(0.77)|

1-2

<!-- page: 25 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

_**Figure 1.1: FX1S Outline Drawing**_
###### **1**

ES/UL,ESS/UL:75(2.96") Dimensions: mm (inches)
DS,DSS      :49(1.93")

W

W-8(0.32")
###### **2**

‚`‚b‚W‚T`‚Q‚U‚S‚u ‚k ‚m ‚b‚n‚l ‚w‚O ‚w‚P ‚w‚Q ‚w‚R ‚w‚S ‚w‚T ‚w‚U ‚w‚V

0 1 2 3

4 5 6 7

‚h‚m
###### **3**

POWER

RUN DIN Rail:

ERROR 35(1.37")

‚e‚w‚P‚r@ |‚P‚S‚l‚q

OUT

0 1 2 3

4 5
###### ‚Q‚S {‚b‚n‚l‚b‚n‚l‚O ‚x‚O‚b‚n‚l‚P ‚x‚P‚b‚n‚l‚Q ‚x‚Q ‚x‚R ‚x‚S ‚x‚T ‚P‚S‚l‚q 4

2-φ4.5
###### (0.17") 5

The distance between the vertical centerlines is 8mm (0.32") less than the width of the unit.
###### **6**
Please see previous page for each model’s width measurement.

###### **7** **8**

1-3

<!-- page: 26 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

_**Table 1.5:**_ _**Expansion Board and Communication Adapter**_

|MODEL|DESCRIPTION|POWER<br>SUPPLY<br>(External<br>24V DC)|DIMENSIONS<br>mm (inches)|||MASS<br>(WEIGHT)<br>kg (lbs)|
|---|---|---|---|---|---|---|
|**MODEL**|**DESCRIPTION**|**POWER**<br>**SUPPLY**<br>**(External**<br>**24V DC)**|**W**|**H**|**D**||
|FX1N-4EX-BD|Four point special input|-|Mounts directly into<br>top of PLC|||Mounts<br>directly into<br>top of PLC|
|FX1N-2EYT-BD|Two point special output|-|||||
|FX1N-2AD-BD|Two channel special analog to digital converter|-|||||
|FX1N-1DA-BD|One channel special digital to analog converter|-|||||
|FX1N-232-BD|RS-232C communication interface|-|||||
|FX1N-422-BD|RS-422 communication interface|-|||||
|FX1N-485-BD|RS-485 communication interface|-|||||
|FX1N-8AV-BD|Analog potentiometer|-|||||
|FX1N-CNV-BD|Communication adapter connection interface|-|||||
|FX2NC-232ADP*1|RS-232C communication adapter|-|19.1<br>(0.76)|90<br>(3.55)|85<br>(3.35)|0.1 (0.22)|
|FX0N-232ADP*1|RS-232C communication adapter|-|43<br>(1.70)||68<br>(2.68)||
|FX2NC-485ADP*1|RS-485 communication adapter|-|19.1<br>(0.76)||78<br>(3.08)||
|FX0N-485ADP*1|RS-485 communication adapter|50mA|43<br>(1.70)||87<br>(3.43)|0.3 (0.66)|

*1 The communication adapter needs to connect via an FX1N-CNV-BD to the FX1S Series
PLC.

1-4

<!-- page: 27 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

**1.1** **Model Name**

A)
B)

C)

_**Table 1.6: Model Table**_

###### **2** **3** **4** **5** **6** **7** **8**

F)
E)

D)

|A)||PLC type: FX1S|
|---|---|---|
|**B)**||Total number of I / O channels|
|**C)**<br>M||**Unit type**|
|**C)**<br>M|M|MPU - main unit|
|**D)**<br>R<br>T||**Output type**|
|**D)**<br>R<br>T|R|Relay|
|**D)**<br>R<br>T|T|Transistor|

|Omit<br>D<br>DS<br>E)<br>DSS<br>ES<br>ESS||Features|
|---|---|---|
|**E)**<br>Omit <br>D<br>DS<br>DSS <br>ES<br>ESS|Omit|AC Power Supply, Japanese specification|
|**E)**<br>Omit <br>D<br>DS<br>DSS <br>ES<br>ESS|D|DC Power Supply, Japanese specification|
|**E)**<br>Omit <br>D<br>DS<br>DSS <br>ES<br>ESS|DS|DC Power Supply, World specification, Relay Out-<br>put, CE & UL Registered|
|**E)**<br>Omit <br>D<br>DS<br>DSS <br>ES<br>ESS|DSS|DC Power Supply, World specification, DC source<br>transistor output, CE & UL Registered|
|**E)**<br>Omit <br>D<br>DS<br>DSS <br>ES<br>ESS|ES|AC Power Supply, World specification, relay<br>output|
|**E)**<br>Omit <br>D<br>DS<br>DSS <br>ES<br>ESS|ESS|AC Power Supply, World Specification, DC Source<br>Transistor Output|
|**F)**|UL|CE, UL registered product|

1-5

<!-- page: 28 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

**1.2** **World Specification**

_**Table 1.7: World / Japanese Specifications**_

|Input<br>Sink / Source|World spec models: SINK / SOURCE<br>Japanese models: ALWAYS SINK|
|---|---|
|**Outputs**<br>**Transistor**|World spec models: ALWAYS SOURCE<br>Japanese models: ALWAYS SINK|

1-6

<!-- page: 29 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

**1.3** **Serial Numbers**

<Product during December, 2009 or earlier> <Product from January, 2010>

1

9 Z 0 0 0

1

1 to 9 = January to September,
X = October, Y = November, Z = December

1 to 9 = January to September,
X = October, Y = November, Z = December

###### **2** **3** **4** **5** **6** **7** **8**

1-7

<!-- page: 30 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

**1.4** **Configuration**

_**Figure 1.2:**_ _**Schematic System**_

|FX1N-2AD-BD*1 FX1N-1DA-BD*1 B||
|---|---|
|**B**<br>FX1N-2AD-BD*1<br>FX1N-1DA-BD*1|**B**|
|**C**<br><br>FX1N-4EX-BD*1<br>FX1N-232-BD<br>FX1N-485-BD<br>FX1N-8AV-BD<br>FX1N-CNV-BD + FX2NC-232ADP<br>FX1N-CNV-BD + FX0N-232ADP<br>FX1N-CNV-BD + FX2NC-485ADP<br>FX1N-CNV-BD + FX0N-485ADP<br>FX1N-2EYT-BD*1<br>FX1N-422-BD||
|**C**<br><br>FX1N-4EX-BD*1<br>FX1N-232-BD<br>FX1N-485-BD<br>FX1N-8AV-BD<br>FX1N-CNV-BD + FX2NC-232ADP<br>FX1N-CNV-BD + FX0N-232ADP<br>FX1N-CNV-BD + FX2NC-485ADP<br>FX1N-CNV-BD + FX0N-485ADP<br>FX1N-2EYT-BD*1<br>FX1N-422-BD|**C**|
|1||
|**D**<br>FX1N-5DM<br>FX1N-EEPROM-8L*2||
|**D**<br>FX1N-5DM<br>FX1N-EEPROM-8L*2|**D**|

|FX1S-10MR-ES/UL FX1S-10MT-ESS/UL<br>FX1S-14MR-ES/UL FX1S-14MT-ESS/UL<br>1<br>FX1S-20MR-ES/UL FX1S-20MT-ESS/UL<br>FX1S-30MR-ES/UL FX1S-30MT-ESS/UL<br>FX1S-10MR-DS FX1S-10MT-DSS<br>FX1S-14MR-DS FX1S-14MT-DSS<br>FX1S-20MR-DS FX1S-20MT-DSS<br>1' FX1S-30MR-DS FX1S-30MT-DSS<br>A<br>1" 2<br>GOT-900 Series*3<br>FX-10DM-E<br>FX-10DU-E<br>FX-20DU-E<br>H<br>RS-232C F<br>FX-50DU-TKS-E<br>/RS-422<br>FX-40DU-TK-ES<br>FX-30P<br>Converter<br>FX-40DU-ES<br>FX-232AW FX-20P-E-SET0<br>FX-30DU-E<br>FX-232AWC FX-20P-E<br>FX-25DU-E<br>FX-232AWC-H FX-10P-E G H'<br>USB/RS-422<br>Converter<br>FX-USB-AW F'|FX1S-10MR-ES/UL FX1S-10MT-ESS/UL<br>FX1S-14MR-ES/UL FX1S-14MT-ESS/UL<br>FX1S-20MR-ES/UL FX1S-20MT-ESS/UL<br>FX1S-30MR-ES/UL FX1S-30MT-ESS/UL<br>FX1S-10MR-DS FX1S-10MT-DSS<br>FX1S-14MR-DS FX1S-14MT-DSS<br>FX1S-20MR-DS FX1S-20MT-DSS<br>' FX1S-30MR-DS FX1S-30MT-DSS<br>A||
|---|---|---|
|**A**<br>**H**<br>**H'**<br>**G**<br>1<br>1'<br>1"<br>2<br>**F**<br>**F'**<br>FX1S-10MR-ES/UL<br>FX1S-14MR-ES/UL<br>FX1S-20MR-ES/UL<br>FX1S-30MR-ES/UL<br>FX1S-10MR-DS<br>FX1S-14MR-DS<br>FX1S-20MR-DS<br>FX1S-30MR-DS<br>FX1S-10MT-ESS/UL<br>FX1S-14MT-ESS/UL<br>FX1S-20MT-ESS/UL<br>FX1S-30MT-ESS/UL<br>FX1S-10MT-DSS<br>FX1S-14MT-DSS<br>FX1S-20MT-DSS<br>FX1S-30MT-DSS<br>GOT-900 Series*3<br>FX-10DM-E<br>FX-10DU-E<br>FX-20DU-E<br>FX-50DU-TKS-E<br>FX-40DU-TK-ES<br>FX-40DU-ES<br>FX-30DU-E<br>FX-25DU-E<br>FX-30P<br>FX-20P-E-SET0<br>FX-20P-E<br>FX-10P-E<br>USB/RS-422<br>Converter<br>FX-USB-AW<br>RS-232C<br>/RS-422<br>Converter<br>FX-232AW<br>FX-232AWC<br>FX-232AWC-H|**A**<br><br>'<br><br><br>FX1S-10MR-ES/UL<br>FX1S-14MR-ES/UL<br>FX1S-20MR-ES/UL<br>FX1S-30MR-ES/UL<br>FX1S-10MR-DS<br>FX1S-14MR-DS<br>FX1S-20MR-DS<br>FX1S-30MR-DS<br>FX1S-10MT-ESS/UL<br>FX1S-14MT-ESS/UL<br>FX1S-20MT-ESS/UL<br>FX1S-30MT-ESS/UL<br>FX1S-10MT-DSS<br>FX1S-14MT-DSS<br>FX1S-20MT-DSS<br>FX1S-30MT-DSS|**A**|
|**F**<br>RS-232C<br>/RS-422<br>Converter<br>FX-232AW<br>FX-232AWC<br>FX-232AWC-H|**F**||
|**F'**<br>USB/RS-422<br>Converter<br>FX-USB-AW|||
|**F'**<br>USB/RS-422<br>Converter<br>FX-USB-AW|**F'**||

1-8

<!-- page: 31 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

*1 Available for use with FX1S version 2.00 or later.

*2 When using the FX1N-EEPROM-8L with an expansion board in group C, only the loader
function (transfer program) can be used. Remove it from the PLC after using the loader
function and attach the top cover onto the PLC.

*3 GOT-F900 Series can connect via an FX1N-232-BD to the FX1S PLC.

1-9

###### **2** **3** **4** **5** **6** **7** **8**

<!-- page: 32 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

|Table|1.8: Configuration Notes|
|---|---|
|**A**|FX1S Series Main Unit|
|**B**|FX1N Expansion Boards for Analog I/O|
|**C**|FX1NExpansion Boards without Analog I/O|
|**D**|Memory Cassette or Display Module|
|**E**|Programming Software|
|**F**|RS-232C/RS-422 Converter for PC|
|**F’**|USB/RS-422 Converter for PC|
|**G**|Dedicated Programming Tools|
|**H**|HMI Devices (GOT-F900/ GOT-A900/ DM/ DU)<br><GOT: Graphic Operation Terminal, DM: Display Module, DU: Data access Unit>|
|**H'**|DU Series (Discontinued since Sept. 2002)|

|Table|1.9: Connection Ports|
|---|---|
|**1**|Left hand side port|
|**1'**|Left hand side port + FX1N-232-BD<br>or<br>Left hand side port + FX1N-CNV-BD + FX2NC-232ADP<br>or<br>Left hand side port + FX1N-CNV-BD + FX0N-232ADP|
|**1"**|Left hand side port + FX1N-422-BD|
|**2**|Programming Port|

1-10

<!-- page: 33 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

**Note**

When connecting peripheral equipment (programming tool or GOT [direct connection to
CPU]) via the FX1N-232-BD, FX1N-422-BD, FX2NC-232ADP or the FX0N-232ADP, FX1S main
unit should be the following setting condition.

        - Set the special data register for the communication format setting of the channel
connecting the peripheral equipment (D8120) to K0.

        - Set the communication parameter to "Not set".

**1.4.1** **Note for Using Expansion Board**

The following conditions cannot be accomplished with an FX1S PLC.

        - FX1N-422-BD + FX-2PIF

        - FX1N-5DM + FX1N-422-BD + FX-10DM-E

        - FX-10DM-E + FX1N-422-BD + FX-10DM-E

        - Connect two Programming tools (FX-10P-E, FX-20P-E, FX-30P, Programming software,
etc.)

        - The use of Special function Blocks

**Caution**

Connect a programming tool (such as an FX-10P-E, FX-20P-E, FX-20P-E-SET0, FX-30P
and personal computer) to either the connector built in to the PLC or the connector on the
FX1N-422-BD or FX1N-232-BD. If a programming tool is connected to both connectors, the
program stored in the PLC may not match the program stored in the programming tool. If
the program is changed or the set value of timers or counters are changed with this configuration, the program may be partially overwritten and the PLC may malfunction.

1-11

###### **2** **3** **4** **5** **6** **7** **8**

<!-- page: 34 -->
_FX1S Series Programmable Controllers_ _**Introduction 1**_

**1.5** **Backup Data**

**1.5.1** **Data Backup**

Data includes the Program, Comment, File Register (D1000 ~ D2499), and parameter data.
This will be stored as long as the EEPROM is not damaged. Mitsubishi Electric has
guaranteed a life cycle time of **10,000** writes to the EEPROM memory. Users may experience
operational writes to the EEPROM in excess of 10,000; however, due to temperature effects a
quantitative estimation cannot be given.

If the PLC has been powered ON for five minutes or more, the following device data will be
saved in the EEPROM at power-down:

S0~S127, M384 ~ M511, C16 ~ C31, C235 ~ C255 and D128 ~ D255.

If the PLC is powered ON for less than 5 minutes, the above data is not saved!

**1.5.2** **Capacitor backup**

Only the RTC is backed up by the capacitor.

The capacitor backed memory will retain data for 10 days (Ambient temperature: 25ºC). The
capacitor requires 30 minutes to recharge upon power-up. There is no internal hardware reset
function, thus, after a 10day duration the RTC data may be unfixed and not reset to 0.

1-12

<!-- page: 35 -->
_FX1S Series Programmable Controllers_ _**Terminal Layouts 2**_

###### **2. Terminal Layouts**

The following selection of terminal layouts are taken from the FX1S product range.
Note: All layouts are schematic only and are intended to aid in the creation of wiring diagrams.

**2.1** **FX1S-**MR-ES/UL**

_**Figure 2.1:**_ _**Terminal Layouts, Relay Outputs, AC Power**_

###### **1**

|||S/S||X1||X3||X5||X7||X11||X13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|L|N||X0||X2||X4||X6||X10||X12||

FX1S-20MR-ES/UL

||0V||Y0||Y1||Y2||Y3||Y4||Y6||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|24V||COM0||COM1||COM2||COM3||COM4||Y5||Y7|

||||S/S||X1||X3||X5|
|---|---|---|---|---|---|---|---|---|---|
|N<br>X0<br>X4<br>FX1S-10MR-ES/UL<br><br>0V<br>Y0<br>Y1<br>Y2<br>Y3<br><br>X2<br>L||||||||||
|N<br>X0<br>X4<br>FX1S-10MR-ES/UL<br><br>0V<br>Y0<br>Y1<br>Y2<br>Y3<br><br>X2<br>L|0V||Y0||Y1||Y2||Y3|
|24V||COM0||COM1||COM2||COM3||

###### **3** **4** **5** **6** **7** **8**

|||S/S||X1||X3||X5||X7|
|---|---|---|---|---|---|---|---|---|---|---|
|L|N||X0||X2||X4||X6||

|||S/S||S/S||X1||X3||X5||X7||X11||X13||X15||X17|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|L|N||S/S||X0||X2<br><br>||X4<br><br>||X6||X10||X12||<br>X14||X16<br>||

FX1S-14MR-ES/UL

FX1S-30MR-ES/UL

||0V||Y0||Y1||Y2||Y4||
|---|---|---|---|---|---|---|---|---|---|---|
|24V||COM0||COM1||COM2||Y3||Y5|

||0V||Y0||Y1||Y2||Y4||COM3||Y7||Y11||Y12||Y14||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|24V||COM0||COM1||COM2||Y3||Y5||Y6||Y10||COM4||Y13||Y15|

2-1

<!-- page: 36 -->
_FX1S Series Programmable Controllers_ _**Terminal Layouts 2**_

**2.2** **FX1S-**MR-DS**

_**Figure 2.2:**_ _**Terminal Layouts, Relay Outputs, DC Power**_

||S/S||X1||X3||X5||X7||X11||X13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+|-|X0||X2||X4||X6||X10||X12||

||S/S||X1||X3||X5|
|---|---|---|---|---|---|---|---|
|+|-|X0||X2||X4<br><br>||

||Y0||Y1||Y2||Y3||Y4||Y6||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|COM0||COM1||COM2||COM3||COM4||Y5||Y7|

||Y0||Y1||Y2||Y3|
|---|---|---|---|---|---|---|---|
|COM0||COM1||COM2||COM3||

FX1S-10MR-DS

FX1S-20MR-DS

||S/S||X1||X3||X5||X7|
|---|---|---|---|---|---|---|---|---|---|
|+|-|X0||X2||X4||X6||

|||S/S||S/S||X1||X3||X5||X7||X11||X13||X15||X17|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+|-||S/S||X0||X2<br><br>||X4<br><br>||X6||X10||X12||<br>X14||X16<br>||

FX1S-14MR-DS

FX1S-30MR-DS

||Y0||Y1||Y2||Y4||
|---|---|---|---|---|---|---|---|---|
|COM0||COM1||COM2||Y3||Y5|

||Y0||Y1||Y2||Y4||COM3||Y7||Y11||Y12||Y14||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|COM0||COM1||COM2||Y3||Y5||Y6<br>||Y10||COM4||Y13||Y15|

2-2

<!-- page: 37 -->
_FX1S Series Programmable Controllers_ _**Terminal Layouts 2**_

**2.3** **FX1S-**MT-DSS**

_**Figure 2.3:**_ _**Terminal Layouts, Transistor Outputs, DC Power**_

###### **1**

||S/S||X1||X3||X5||X7||X11||X13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+|-|X0||X2||X4||X6||X10||X12||

||S/S||X1||X3||X5|
|---|---|---|---|---|---|---|---|
|+|-|X0||X2||X4<br><br>||

||Y0||Y1||Y2||Y3||Y4||Y6||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+V0||+V1||+V2||+V3||+V4||Y5||Y7|

||Y0||Y1||Y2||Y3|
|---|---|---|---|---|---|---|---|
|+V0||+V1||+V2||+V3||

FX1S-10MT-DSS

FX1S-20MT-DSS

###### **3** **4** **5** **6** **7** **8**

||S/S||X1||X3||X5||X7|
|---|---|---|---|---|---|---|---|---|---|
|+|-|X0||X2||X4||X6||

|||S/S||S/S||X1||X3||X5||X7||X11||X13||X15||X17|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+|-||S/S||X0||X2<br><br>||X4<br><br>||X6||X10||X12||<br>X14||X16<br>||

FX1S-14MT-DSS

FX1S-30MT-DSS

||Y0||Y1||Y2||Y4||
|---|---|---|---|---|---|---|---|---|
|+V0||+V1||+V2||Y3||Y5|

||Y0||Y1||Y2||Y4||+V3||Y7||Y11||Y12||Y14||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|+V0||+V1||+V2||Y3||Y5||Y6<br>||Y10||+V4||Y13||Y15|

2-3

<!-- page: 38 -->
_FX1S Series Programmable Controllers_ _**Terminal Layouts 2**_

**2.4** **FX1S-**MT-ESS/UL**

_**Figure 2.4:**_ _**Terminal Layouts, Transistor Outputs, AC Power**_

|||S/S||X1||X3||X5|
|---|---|---|---|---|---|---|---|---|
|L|N||X0||X2||X4||

|||S/S||X1||X3||X5||X7||X11||X13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|L|N||X0||X2||X4||X6||X10||X12||

FX 1S-10M T-ESS/UL

FX 1S-20M T-ESS/UL

||0V||Y0||Y1||Y2||Y3|
|---|---|---|---|---|---|---|---|---|---|
|24V||+V0||+V1||+V2||+V3||

||0V||Y0||Y1||Y2||Y3||Y4||Y6||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|24V||+V0||+V1||+V2||+V3||+V4||Y5||Y7|

|||S/S||X1||X3||X5||X7|
|---|---|---|---|---|---|---|---|---|---|---|
|L|N||X0||X2||X4||X6||

|||S/S||S/S||X1||X3||X5||X7||X11||X13||X15||X17|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|L|N||S/S||X0||X2<br><br>||X4<br><br>||X6||X10||X12||X14||X16<br>||

FX 1S-14M T-ESS/UL

FX 1S-30M T-ESS/UL

||0V||Y0||Y1||Y2||Y4||
|---|---|---|---|---|---|---|---|---|---|---|
|24V||+V0||+V1||+V2||Y3||Y5|

||0V||Y0||Y1||Y2||Y4||+V3||Y7||Y11||Y12||Y14||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|24V||+V0||+V1||+V2||Y3||Y5<br>||Y6<br><br>||Y10||+V4||Y13||Y15|

2-4

<!-- page: 39 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

###### **3. Installation Notes**

The installation of FX1S products has been designed to be safe and easy. When the products
associated with this manual are used as a system or individually, they must be installed in a
suitable enclosure. The enclosure should be selected and installed in accordance to the local
and national standards.

3-1

###### **1** **2**

###### **4** **5** **6** **7** **8**

<!-- page: 40 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**3.1** **Product Outline**

_**Figure 3.1: Features of the FX1S PLC**_

_**Table 3.1:**_ _**Feature Table**_

|1|Direct Mounting Holes (4.5 mm<0.17"> Diameter)|7|DIN Rail Mounting Clip|
|---|---|---|---|
|**2**|Input Terminals (24V DC) and Power Supply<br>Terminals|**8**|Top Cover|
|**3**|Output Terminals and Power Supply Source<br>Terminals|**9**|Optional Equipment port - Memory Cassette, FX1N-<br>232, 422, 485, 8AV, 4EX, 2EYT, 2AD, 1DA and CNV<br>BDs, FX1N-5DM|
|**4**|Input LED Status Indicators|**10**|Programming Port|
|**5**|Output LED Status Indicators|**11**|Analog Trim Pots. D8030 read from VR1, the top trim<br>pot. D8031 read from VR2, the bottom trim pot.|
|**6**|PLC Status Indicators (POWER, RUN, ERROR)|**12**|Run/Stop Switch|

3-2

<!-- page: 41 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**3.2** **FX1S RUN/STOP Control**

RUN or STOP of the FX1S can be controlled by:

  - The RUN/STOP switch mounted next to the programming port.

  - A standard input (X000 to X017) defined by the system parameters.

  - Remotely from a personal computer or other programming peripheral.

**Note** :The FX1S RUN/STOP switch works in parallel with the RUN input terminal. Please
refer to Table 3.2.

During remote operation the FX1S RUN/STOP status is determined by the most recently
operated control.
E.g. If the RUN/STOP switch is in RUN and a remote STOP is made from a personal
computer, the PLC can only be restarted with the RUN/STOP switch by first moving the
switch to STOP and then back to RUN.

_**Figure 3.2:**_ _**RUN/STOP Input Wiring Diagram**_

_**Table 3.2:**_ _**Run Status Table**_

###### **4** **5** **6** **7** **8**

###### **1** **2**

|RUN/STOP<br>SWITCH|➊<br>RUN INPUT<br>TERMINAL|FX1S MPU<br>STATUS|
|---|---|---|
|RUN|ON|RUN|
|RUN|OFF|RUN|
|STOP|OFF|STOP|
|STOP|ON|RUN|

3-3

<!-- page: 42 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**3.3** **General Specifications**
_**Table 3.3:**_ _**General Specifications**_

|Item|Description|
|---|---|
|Operating Temperature|0 to 55 °C (32 to 131 °F)|
|Storage Temperature|-20 to 70 °C (-4 to 158 °F)|
|Operating Humidity|35 to 85% Relative Humidity, No condensation|
|Storage Humidity|35 to 90% Relative Humidity, No condensation|
|Vibration Resistance*1<br> - Direct Mounting|10 - 57 Hz: 0.075 mm Half Amplitude<br>57 - 150 Hz: 9.8 m/s2 Acceleration<br>Sweep Count for X, Y, Z: 10 times (80 min. in each direction)|
|Vibration Resistance*1<br> - DIN Rail Mounting|10 - 57 Hz: 0.035 mm Half Amplitude<br>57 - 150 Hz: 4.9 m/s2 Acceleration<br>Sweep Count for X, Y, Z: 10 times (80 min. in each direction)|
|Shock Resistance*1|147m/s2 Acceleration, Action Time: 11 ms<br>3 times in each direction X, Y, and Z|
|Noise Immunity|1000 Vp-p, 1microsecond, 30 - 100 Hz, tested by noise simulator|
|Dielectric<br>Withstand Voltage|1500 VAC > 1 min., tested between all points, terminals, and ground*2|
|Dielectric<br>Withstand Voltage|500 VAC > 1 min., tested between all points, terminals and ground*2|
|Insulation Resistance|5 MΩ > at 500 V DC, tested between power terminals and ground*2|
|Ground|Class D grounding (grounding resistance: 100Ω or less)<br><Common grounding with a heavy electrical system is not allowed>*3|
|Working atmosphere|Free from corrosive or flammable gas and excessive conductive dust|
|Working altitude|<2000m*4|
|Certification|UL/cUL (UL508)|
|EC Directive|EMC (EN61131-2:2007), LVD (EN61131-2:2007)|

*1 The criterion is shown in IEC61131-2.

3-4

<!-- page: 43 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

*2 Perform dielectric withstand voltage and insulation resistance tests at the stated voltage
between each terminal and the main unit’s ground terminal.

###### **1** **2**

|Between terminals|Dielectric strength||Insulation<br>resistance|Remarks|
|---|---|---|---|---|
|**Between terminals**|**AC Power**<br>**Supply Units**|**DC Power**<br>**Supply Units**|||
|Between power supply terminal<br>and ground terminal|1.5kV AC<br>for 1 min|500V AC<br>for 1 min|5MΩ or more on<br>500V DC Megger|−|
|Between 24V DC service power<br>supply connected to input<br>terminal (24V DC) and ground<br>terminal|500V AC<br>for 1 min|||−|
|Between output terminal (relay)<br>and ground terminal|1.5kV AC<br>for 1 min|||−|
|Between output ter minal<br>(transistor) and ground terminal|500V AC<br>for 1 min|||−|

*3 Ground the PLC independently or jointly.

PLC

Other equipment

Independent grounding

Best condition

Shared grounding

Good condition

Common grounding

Not allowed

*4 Do not use the PLC under pressure higher than the atmospheric pressure. Doing so may
damage the PLC.

3-5

###### **4** **5** **6** **7** **8**

<!-- page: 44 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**3.4** **PLC Mounting Arrangements**

To prevent a rise in temperature, mount the units to walls. Never mount them to the floor or
ceiling of an enclosure.

_**Figure 3.3: PLC Mounting Diagram**_

A - 50mm(1.97 inches)

3-6

<!-- page: 45 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**Caution**

       - Units should not be installed in areas subject to the following conditions: excessive or
conductive dust, corrosive gas (salt air, Cl2, H2S, SO2, NO2, etc.) or flammable gas,
moisture or rain, excessive heat, regular impact shocks or excessive vibration.

       - Take special care not to allow debris to fall inside the unit during installation e.g. cut
wires, shavings etc. Once installation is complete remove the protective paper band to
prevent overheating.

       - Always ensure that mounted unit is kept as far away as possible from high-voltage
cables, high-voltage equipment and power equipment.

       - Do not lay signal cables near high voltage power cabling or cabinet housing along the
same trunking duct. Effects of noise or surge induction may occur. Keep signal cables of
more than 100 mm (3.94") away from these power cables.

       - Install necessary power supply cut off precautions to the enclosure of the final system.
Attach a warning label (hazard symbol 417-IEC-5036) concerning electric shock to the
enclosure.

       - Use the FX1S series PLC with consideration for electrical noise in an environment that
does not exceed conditions provided by EN50081-2, EN61000-6-2 and EN61131-2.

       - Cut off all phases from the power source before installation or performing wiring work to
avoid electric shock. Incorrect operation can lead to serious damage to the product.

       - Cut off all phases from the power source before installing/removing extension or
communication cables to modules to avoid electric shock, incorrect operation or serious
damage to the product.

3-7

###### **1** **2**

###### **4** **5** **6** **7** **8**

<!-- page: 46 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

       - Replace the terminal cover provided, after installation or wiring work is completed, and
before supplying power and operating the unit to avoid electric shock.

       - After reading the manual’s safety instructions, initiate the operation for making program
changes while the PLC is in RUN mode, forcing ON/OFF, and switching RUN/STOP.

       - DO NOT use the “●” terminal in PLC.

       - When using an incorrect power source or performing incorrect operation, serious
damage will occur regardless of the level of the voltage and frequency.

       - When performing incorrect wiring or operation, serious damage will occur.

       - The “L” and “N” terminals are not reversible.
If the “L” and “N” terminals are reversed, the units may be seriously damaged.

       - The “24V” and “0V” terminals are not reversible.
If the “24V” and “0V” terminals are reversed, the units may be seriously damaged.

       - During transportation avoid any impact as the PLC is a precision instrument.
It is necessary to check the operation of PLC after transportation, in case of any impact
damage.

       - When storing the PLC, conform to the environmental conditions specified by the general
specification.

3-8

<!-- page: 47 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**3.5** **DIN Rail Mounting**
###### **1**

Units can be snap mounted to 35mm(1.37") DIN rail. To release, pull the spring loaded clips
away from the rail and slide the unit off and up.

###### **2**

**3.6** **Direct Mounting**

###### **Table 3.4: Hole positions 3**

**mm** **inches** ES/UL,ESS/UL:75(2.96")
**UNIT**

DS,DSS      :49(1.93")

**± 0.2** **± 0.01** W
###### A = W-8mm (0.32") A 4

FX1S-10M✩ 52 2.05

FX1S-14M✩ 2-∅ 52 2.05 ‚`‚b‚W‚T`‚Q‚U‚S‚u ‚k ‚m ‚b‚n‚l ‚w‚O ‚w‚P ‚w‚Q ‚w‚R ‚w‚S ‚w‚T ‚w‚U ‚w‚V

0 1 2 3 DIN Rail:
###### FX1S-20M✩ ( → ) 67 2.64 4 5 6 ‚h‚m7 35(1.37") 5

POWER

FX1S-30M✩ 92 3.63 RUN

ERROR

‚e‚w‚P‚r@ |‚P‚S‚l‚q

∅ = 4.5 mm (0.17") OUT

0 1 2 3
###### 4 5 6

‚Q‚S {‚b‚n‚l‚b‚n‚l‚O ‚x‚O‚b‚n‚l‚P ‚x‚P‚b‚n‚l‚Q ‚x‚Q ‚x‚R ‚x‚S ‚x‚T ‚P‚S‚l‚q

###### 2-φ4.5 7

(0.17")

###### **8**

3-9

<!-- page: 48 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

_**Table 3.5:**_ _**Hole positions**_

Unit : mm(inches)

|10(0.40")<br>16.1(0.64")<br>C<br>W<br>19.1(0.76") 7(0.28")<br>74(2.92")||16.1(0.64")||
|---|---|---|---|
|19.1(0.76")<br>16.1(0.64")<br>74(2.92")<br>7(0.28")<br>C<br>10(0.40")<br>W|C|||
|19.1(0.76")<br>16.1(0.64")<br>74(2.92")<br>7(0.28")<br>C<br>10(0.40")<br>W|C||(0.28")|
|19.1(0.76")<br>16.1(0.64")<br>74(2.92")<br>7(0.28")<br>C<br>10(0.40")<br>W|C||.92")|

3-10

|UNIT||mm<br>± 0.2|inches<br>± 0.01|
|---|---|---|---|
|||**B = W**||
|FX0N-232ADP<br>FX0N-485ADP|2-∅<br>( → )|43|1.70|
|||**C = W-24.5mm (0.97")**||
|FX2NC-232ADP|2-∅<br>( → )|65.5|2.58|
|FX2NC-485ADP||||

∅ = 4.5 mm (0.17")

|F<br>80±0.2(3.15"±0.01)<br>90(3.55")<br>4(0.16")|X0N-232ADP<br>POWER<br>RD<br>SD<br>B|68(2.|
|---|---|---|
|F<br>4(0.16")<br>90(3.55")<br>80±0.2(3.15"±0.01)|||

*: FX0N-485ADP is 87(3.43’’)

<!-- page: 49 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**3.7** **Termination of Screw Terminals**

Terminal screws should be tightened to between 0.5 to 0.8 N     - m. Terminal screws must be
secured to prevent a loose connection thus avoiding a malfunction.
Do not tighten terminal screws with a torque outside the above-mentioned range. Failure to do
so may cause equipment failures or malfunctions.
The terminal screws for the FX1S Series PLC are M3.0. The crimp style terminal (see Figure
3.4 and 3.6) is suitable for use with these screws and should be fitted to the cable for wiring.
When installing 1 or 2 crimp terminals to a terminal, see explanation Figure 3.5 and 3.7.
However, 3 crimp terminals or more should not be installed to a single terminal.

3-11

###### **1** **2**

###### **4** **5** **6** **7** **8**

<!-- page: 50 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

1) Handle the crimp terminal of the following size when 1 wire is used per terminal. Refer to
Figure 3.5 for installation instructions.

_**Figure 3.4:**_ _**Crimp Terminal for M3 Screws**_

6.2 mm (0.24" )
or less

φ 3.2 (0.13")

6.2 mm (0.24")
or less

φ 3.2 (0.13")

3-12

_**Figure 3.5:**_ _**Installing 1 wire Per a Terminal**_

Terminal

Crimp

<!-- page: 51 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

2) Handle the crimp terminal of the following size when 2 wires are used per terminal. Refer to
Figure 3.7 for installation instructions.

_**Figure 3.6:**_ _**Crimp Terminal for M3 Screws**_

###### **1** **2**

6.2 mm (0.24" )
or less

φ 3.2 (0.13")
6.2 mm (0.24")
or less

_**Figure 3.7:**_ _**Installing 2 Wires Per a Terminal**_

Terminal

Crimp

**Caution**

  - Make sure to turn OFF the power before starting the wiring work.

  - The rated temperature of the cable should be 80°C or more.

###### **4** **5** **6** **7** **8**

3-13

<!-- page: 52 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**3.8** **Installing Optional Units**

**3.8.1** **Expansion Boards**

The following is a generic explanation of how to install an expansion board onto the FX1S PLC.
For greater detail and specifications of each optional unit, please see the relevant products
manual.

|MODEL|USE WITH FX1N-5DM|USE WITH FX1N-EEPROM-8L|
|---|---|---|
|FX1N-232-BD|✔|Possible for program upload and<br>download while the PLC is in the<br>STOP mode.|
|FX1N-422-BD|✔||
|FX1N-485-BD|✔||
|FX1N-CNV-BD|✔||
|FX1N-8AV-BD|✔||
|FX1N-4EX-BD|✔||
|FX1N-2EYT-BD|✔||
|FX1N-2AD-BD|✘||
|FX1N-1DA-BD|✘||

3-14

<!-- page: 53 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

Always make sure the power is turned off, before installing a special function board. Only one
board can be used at one time, do not try to stack multiple boards.

A) Special function or optional equipment board.
B) Optional equipment connector port.
C) M3 screw to secure board.
D) Top cover for board.
E) M3 screw to secure top cover.
Note: Do not remove this screw.

                  - Remove base unit top cover.

                   - Plug board A) into connector B).

                   - Fix board to base unit using screws C).

                  - Attach top cover for board D) removing section D)’ to expose
connector etc. (if applicable)

                  - Secure top cover with M3 screw E).

3-15

###### **1** **2**

###### **4** **5** **6** **7** **8**

<!-- page: 54 -->
_FX1S Series Programmable Controllers_ _**Installation Notes 3**_

**3.8.2** **FX1N-5DM Display Module**

Always make sure the power is turned off, before installing the 5DM.

A) Top cover for DM
B) Optional equipment connector.
C) M3 screw to secure top cover.

      - Remove the base unit top cover.

      - Attach the top cover for DM A), and
secure with screw C) (if 5DM is to be
permanently mounted)

      - Plug in the 5DM at connector B)

For further information please refer to the FX1N-5DM user’s manual.

3-16

<!-- page: 55 -->
_FX1S Series Programmable Controllers_ _**Power Supply 4**_

###### **4. Power Supply**

**4.1** **Wiring Techniques**

Wiring for FX1S products has been designed to be safe and easy. If the user is concerned
about the correct installation of these products or associated products, please contact a
professional electrician who is trained to the local and national standards applicable to the
installation site.

**4.2** **Wiring Cautions**

      - Do not run input signals in the same multicore cable as output signals or allow them to
share the same wire.

      - Do not lay I/O signal cables next to power cables or allow them to share the same trunking
duct. Low voltage cables should be reliably separated or insulated with regard to high
voltage cabling.

      - Where I/O signal lines are used over an extended distance consideration for voltage drop
and noise interference should be made.

      - The rated temperature of the cable should be 80°C or more.

4-1

###### **1** **2** **3**

###### **5** **6** **7** **8**

<!-- page: 56 -->
_FX1S Series Programmable Controllers_ _**Power Supply 4**_

**4.3** **Power Supply**

        - When wiring an AC supply, the “Live” cable should be connected to the “L” terminal and
the “Neutral” cable should be connected to the “N” terminal. Do NOT connect the “Live”
wire to the “N” terminal, otherwise, the user may receive a dangerous shock upon
powerup.

        - When wiring a DC supply, the “Live” cable should be connected to the “+” terminal and
the “Neutral” cable should be connected to the “-” terminal. Do NOT connect the “Live”
wire to the “-” terminal, otherwise, the user may receive a dangerous shock upon
powerup.

4-2

<!-- page: 57 -->
_FX1S Series Programmable Controllers_ _**Power Supply 4**_

**4.4** **Power Supply Characteristics**

_**Table 4.1:**_ _**AC Input Power Requirements, FX1S-**M*-ES/UL, ESS/UL**_

|Description|FX1S-10M|FX1S-14M|FX1S-20M|FX1S-30M|
|---|---|---|---|---|
|Power supply|100 - 240V AC, +10% -15%, 50/60 Hz||||
|Max. allowable momentary<br>power failure period|10ms; if less than 10ms, the PLC will continue operation.<br>      If 10ms or more, the PLC will shut down||||
|Fuse rating|250V 1.0A Time-lag Fuse||||
|In-rush current|100V AC - Max. 15A for 5ms<br>           200V AC - Max. 25A for 5ms<br><br><br><br>||||
|Power consumption|19W*1||20W*1|21W*1|
|24V DC Service Supply|400 mA||||

*1 Includes the input current (5 or 7mA per point).

_**Table 4.2:**_ _**DC Input Power Requirements, FX1S-**M*-DS, DSS**_

|Description|FX1S-10M|FX1S-14M|FX1S-20M|FX1S-30M|
|---|---|---|---|---|
|Power supply|24 V DC, +10% -15%||||
|Max. allowable momentary<br>power failure period|5 ms;<br>If less than 5 ms, the PLC will continue operation.<br>If 5 ms or more, the PLC will shut down||||
|Fuse rating|250V 0.8A Time-lag Fuse||||
|In-rush current|24V DC - Max.10A for 100μs||||
|Power consumption*1|6W|6.5W|7W|8W|

*1 Includes the input current (5 or 7mA per point).

4-3

###### **1** **2** **3**

###### **5** **6** **7** **8**

<!-- page: 58 -->
_FX1S Series Programmable Controllers_ _**Power Supply 4**_

**4.5** **Power Supply Wiring**

_**Figure 4.1:**_ _**AC Power Supply Example Wiring**_

100-240
V AC
50/60 Hz

|➊|Power supply 100 - 240V AC, +10% -15%,<br>50/60 Hz|
|---|---|
|➋|Circuit protector or Fuse|
|➌|Emergency stop|
|➍|Power supply switch|
|➎|Power ON pilot indicator|
|➏|Power supply for loads|
|➐|Grounding resistor 100Ω or less|
|➑|Fuse|
|➒|Main unit|
|➓|Breaker|

4-4

|➓||||
|---|---|---|---|
|➊<br>➌➍<br>➎<br>➏<br>➐<br>➑<br>➒<br>➋<br>MC<br>L<br>24V<br>N<br>0V<br>AC/DC<br>Converter<br>24+ 24-<br>➏|➋||➐|
|➊<br>➌➍<br>➎<br>➏<br>➐<br>➑<br>➒<br>➋<br>MC<br>L<br>24V<br>N<br>0V<br>AC/DC<br>Converter<br>24+ 24-<br>➏|➋|||
|➊<br>➌➍<br>➎<br>➏<br>➐<br>➑<br>➒<br>➋<br>MC<br>L<br>24V<br>N<br>0V<br>AC/DC<br>Converter<br>24+ 24-<br>➏|➋|||
|➊<br>➌➍<br>➎<br>➏<br>➐<br>➑<br>➒<br>➋<br>MC<br>L<br>24V<br>N<br>0V<br>AC/DC<br>Converter<br>24+ 24-<br>➏|➋|➑<br>➒<br>L<br>24V<br>N<br>0V<br>AC/DC<br>Converter<br>24+ 24-||

<!-- page: 59 -->
_FX1S Series Programmable Controllers_ _**Power Supply 4**_

_**Figure 4.2:**_ _**DC Power Supply Example Wiring**_

➓

###### **1** **2** **3**

➊

24V DC

|➊|Power supply 24V DC, +10% -15%|
|---|---|
|➋|Circuit protector or Fuse|
|➌|Emergency stop|
|➍|Power supply switch|
|➎|Power ON pilot indicator|
|➏|Power supply for loads|
|➐|Grounding resistor 100Ω or less|
|➑|Fuse|
|➒|Main unit|
|➓|Breaker|

4-5

###### **5** **6** **7** **8**

|➋|||
|---|---|---|
|➋||➐|
|➋|||
|➋|➑<br>➒<br>DC/DC<br>Converter||

<!-- page: 60 -->
_FX1S Series Programmable Controllers_ _**Power Supply 4**_

**4.6** **Service Power supply**

An AC powered FX1S can supply a service current of 24V DC at 400mA.

A DC powered FX1S does not have the capacity to supply a service current.

**4.7** **Earthing / Grounding**

Use a cable at least 0.2mm [2] (AWG24) to ground equipment. Ground resistance must be less
than 100Ω. Note that the ground cable must not be connected to the same ground as the
power circuits.

4-6

<!-- page: 61 -->
_FX1S Series Programmable Controllers_ _**Inputs 5**_

###### **5. Inputs**

**5.1** **24V DC Input Specifications**

_**Table 5.1:**_ _**FX1S Input Specifications**_

###### **1** **2** **3** **4**

###### **6** **7** **8**

|||FX1S Main Unit||||
|---|---|---|---|---|---|
|||**AC power supply units**||**DC power supply units**||
|||**X0 - X7**|**X10 - X17**|**X0 - X7**|**X10 - X17**|
|Input voltage||24V DC ±10%||24V DC +10% - 15%||
|Input current||24V DC, 7mA|24V DC, 5mA|24V DC, 7mA|24V DC, 5mA|
|Input switching current|OFF➔ ON|>4.5mA|>3.5mA|>4.5mA|>3.5mA|
|Input switching current|ON➔ OFF|<1.5mA||||
|Response time||10ms (default)||||
|Variable response time||0 - 15ms for X000-X017 via use<br>of the FX1S digital filter.||||
|Circuit isolation||Photocoupler||||
|Operation indication||LED is lit||||

5-1

<!-- page: 62 -->
_FX1S Series Programmable Controllers_ _**Inputs 5**_

**5.2** **Wiring Diagrams**

**5.2.1** **Input Wiring**

_**Figure 5.1:**_ _**Input Wiring Diagrams**_

|FX1S-S|Sink|➌|
|---|---|---|
||NPN|➌|
|24V<br>0V<br>S/S<br>X0<br>X1<br>X2<br>FX1S-**M*-ES/UL, ESS/UL<br>➊<br>➎|||

5-2

24V 0V S/S X0 X1 X2 FX1S-**M*-ES/UL, ESS/UL ➊ ➎

|➊|24V DC Service Supply|
|---|---|
|➋|PNP Sensor|
|➌|NPN Sensor|
|➍|Input Device Contact|
|➎|FX1S Controller Main Body|

<!-- page: 63 -->
_FX1S Series Programmable Controllers_ _**Inputs 5**_

**5.2.2** **Input Circuit Connection**

_**Figure 5.2:**_ _**Input Circuit Diagrams (Source/Sink)**_

###### **1** **2** **3** **4**

Source (-ve S/S)

Sink (+ve S/S)

|S|/S|
|---|---|
|0|V|

**5.2.3** **Diodes and Inputs Connected in Series**

_**Figure 5.3:**_ _**Diode Connection Diagram**_

|S|/S|
|---|---|
|0|V|

Voltage drop across the diode is Max. 4V.
No more than 2 LEDs should be connected in series.

###### **6** **7** **8**

5-3

<!-- page: 64 -->
_FX1S Series Programmable Controllers_ _**Inputs 5**_

**5.2.4** **Resistors and Inputs Connected in Parallel**

Parallel resistance Rp: FX1S = 15kΩ. If resistance Rp is less than the stated value, then add the
Rb value using the Equation 1 calculation.

Alternatively; Current leakage: FX1S = 1.5mA. If the current leakage is greater than the stated
value, then add the Rb value using the equation 2 calculation.

_**Figure 5.4:**_ _**Parallel LED Diagram**_

4 _Rp_
Eqn 1 : _Rb_ ≤
15 - _Rp_

6
Eqn 2 : _Rb_ ≤
Ι - 1.5

5-4

<!-- page: 65 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

###### **6. Outputs**

**6.1** **Output Specifications**

_**Table 6.1: Output Specifications**_

###### **1** **2** **3** **4** **5**

###### **7** **8**

|Description||Relay Output|Transistor Output|
|---|---|---|---|
|**Switched voltages (resistive load)**||≤ 240V AC,≤ 30V DC|5 - 30V DC|
|**Rated current / N points**<br>**(resistive load)**||2A/1 point, 8A/COM|0.5A/1 point, 0.8A/COM|
|**Max. Inductive load**||80VA, 120/240 VAC,<br>See table 6.2 for more details|12W/24V DC|
|**Minimum load**||When supply voltage < 5V DC<br>allow at least 2mA flow|-|
|**Response time**<br>**(approx.)**|**OFF**➔** ON**|10ms|< 0.2ms; <5μs (Y0,Y1 only)|
|**Response time**<br>**(approx.)**|**ON**➔** OFF**|10ms|< 0.2ms (I > 0.2 A); <5μs (Y0,Y1<br>only)|
|**Circuit isolation**||By Relay|PhotoCoupler|
|**Open circuit current leakage**||-|0.1mA/30V DC|
|**Operation indication**||LED is lit when coil is energized||
|**Output protection**|Internal device|None||
|**Output protection**|Outside device<br>(Fuse)|Rated value according to the load.||

6-1

<!-- page: 66 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

**6.2** **Relay Output Example**

|COM0|Y0|COM1|Y1|COM2|Y2|Y3|Y4|Y5|
|---|---|---|---|---|---|---|---|---|
|COM0|Y0|COM1|Y1|COM2|MC2<br>MC1<br>MC2<br>MC1<br>➍||||

|e 6.1: Typical Relay Wiring Diagram|ypical Relay Wiring Diagram|||
|---|---|---|---|
|MC2<br>MC1<br>COM0<br>MC2<br>MC1<br>➒<br>➌<br>➋<br>➑<br>➋<br>➍<br>Y0<br>COM1<br>Y1<br>COM2<br>Y2<br>Y3<br>Y4<br>Y5<br>➎<br>➎<br>➓<br>➏<br>➊<br>➐<br>➐|COM0<br>Y0<br>COM1<br>Y1<br>COM2<br>Y2<br>Y3<br>Y4<br>Y5|||
|MC2<br>MC1<br>COM0<br>MC2<br>MC1<br>➒<br>➌<br>➋<br>➑<br>➋<br>➍<br>Y0<br>COM1<br>Y1<br>COM2<br>Y2<br>Y3<br>Y4<br>Y5<br>➎<br>➎<br>➓<br>➏<br>➊<br>➐<br>➐|COM0<br>Y0<br>COM1<br>Y1<br>COM2<br>Y2<br>Y3<br>Y4<br>Y5|MC2<br>MC1<br>MC2<br>MC1<br>➋<br>➍<br>➎<br>➓|➏<br>➊<br>➐|

|➐|Inductive load|
|---|---|
|➑|Incandescent Lamp|
|➒|DC Power Supply|
|➓|AC Power Supply|

|➊|Do not use this terminal|
|---|---|
|➋|Fuse|
|➌|Reverse-current protection diode (See section 6.4)|
|➍|External Mechanical Interlock|
|➎|Emergency Stop|
|➏|Surge abxorber (0.1μF capacitor + 100-200Ω resistor)<br>(See section 6.4)|

6-2

<!-- page: 67 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

**6.2.1** **Product life of relay contacts**

The product life of relay contacts varies considerably depending on the load type used. Take
care that loads generating reverse electromotive force or rush current may cause poor contact
or deposition of contacts which may lead to considerable reduction of the contact product life.

1) Inductive load

Inductive loads generate large reverse electromotive force between contacts at shutdown
which may cause arcing. At a fixed current consumption, as the power factor (phase
between current and voltage) gets smaller, the arc energy gets larger.
The test results in table 6.2 were gathered from a 1 sec ON/OFF test cycle.
Please note that the over current induced by in-rush greatly reduces the relay contacts life.
The rated life for an inductive AC load such as a contactor or solenoid valve is 500,000
operations at 20VA.

6-3

###### **1** **2** **3** **4** **5**

###### **7** **8**

<!-- page: 68 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

_**Table 6.2:**_

||20VA|35VA|80VA|
|---|---|---|---|
|Load capacity|0.2A/100V AC<br>0.1A/200V AC|0.35A/100V AC<br>0.17A/200V AC|0.8A/100V AC<br>0.4A/200V AC|
|Life of contact (cycles)|3,000,000|1,000,000|200,000|

The product life of relay contacts becomes considerably shorter than the above conditions
when the rush overcurrent is shut down.

    - For countermeasures while using inductive loads, refer to "Output circuit configuration" below
in this section.

Some types of inductive loads generate rush current 5 to 15 times the stationary current at
activation. Make sure that the rush current does not exceed the current corresponding to the
maximum specified resistance load.

2) Lamp load

Lamp loads generally generate rush current 10 to 15 times the stationary current.
Make sure that the rush current does not exceed the current corresponding to the maximum
specified resistance load.

3) Capacitive load

Capacitive loads can generate rush current 20 to 40 times the stationary current.
Make sure that the rush current does not exceed the current corresponding to the maximum
specified resistance load. Capacitive loads such as capacitors may be present in electronic
circuit loads including inverters.

      - For the maximum specified resistance load, refer to Section 6.1.

6-4

<!-- page: 69 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

**6.2.2** **Output circuit configuration**

An internal protection circuit for the relays is not provided in the relay output circuit for this
product. It is recommended to use inductive loads with built-in protection circuits. When using
loads without built-in protection circuits, insert an external contact protection circuit, etc. to
reduce noise and extend the product life.

1) DC load

###### **1** **2** **3** **4** **5**

Connect a diode in parallel with the load.
The diode (for commutation) must comply with the
following specifications.

|Item|Guide|
|---|---|
|Reverse voltage|5 to 10 times the load voltage|
|Forward current|Load current or more|

2) AC load

Connect the surge absorber shown below
(combined CR components such as a surge killer
and spark killer, etc.) parallel to the load.
Select the rated voltage of the surge absorber
suitable to the output used. Refer to the table below
for other specifications.

6-5

###### **7** **8**

|Item|Guide|
|---|---|
|Electrostatic capacity|Approx. 0.1μF|
|Resistance value|Approx. 100 to 200Ω|

<!-- page: 70 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

3) Interlock

For loads such as forward/reverse contactors, etc.,
where a hazardous condition could result if switched
ON simultaneously, an external interlock should be
provided for interlocking the PLC's internal
programs as shown to the right.

4) In-phase

PLC output contacts (*) should be used in an "inphase" manner.

##### Bad

* *

6-6

##### Good

<!-- page: 71 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

**6.3** **Transistor Output Examples**

###### **1** **2** **3** **4** **5**

|➊|Do not use this terminal|
|---|---|
|➋|Emergency Stop|
|➌|Fuse|
|➍<br>|External Mechanical<br>Interlock (See Section 6.4)|
|➎|DC Power Supply|
|➏|Incandescent Lamp|
|➐|Reverse-current protection<br>diode (See Section 6.4)|
|➑|Inductive load|

6-7

|igure 6.2: Transistor Output Wiring Diagram|2: Transistor Output Wiring Diagram||
|---|---|---|
|+V0<br>Y0<br>Y1<br>Y2<br>Y3<br>+V1<br>+V2<br>Y4<br>Y5<br>➍<br>➎<br>➌<br>➋<br>MC1<br>MC2<br>MC2<br>MC1<br>➊<br>➑<br>➐<br>➏<br>➏|+V0<br>Y0<br>Y1<br>Y2<br>Y3<br>+V1<br>+V2<br>Y4<br>Y5||
|+V0<br>Y0<br>Y1<br>Y2<br>Y3<br>+V1<br>+V2<br>Y4<br>Y5<br>➍<br>➎<br>➌<br>➋<br>MC1<br>MC2<br>MC2<br>MC1<br>➊<br>➑<br>➐<br>➏<br>➏|+V0<br>Y0<br>Y1<br>Y2<br>Y3<br>+V1<br>+V2<br>Y4<br>Y5|➊<br>➏|

➌

_**Figure 6.3:**_ _**Japanese Model Transistor Output**_

###### **7** **8**

|COM0 Y0 COM1 Y1 COM2 Y2 Y3 Y4 Y5<br>➊<br>MC1 MC2<br>➐ ➑ ➏ ➏<br>➍<br>MC2 MC1<br>➋ ➌|COM0 Y0 COM1 Y1 COM2 Y2 Y3 Y4 Y5||
|---|---|---|
|COM0<br>Y0<br>Y1<br>Y2<br>Y3<br>COM1<br>COM2<br>Y4<br>Y5<br>➊<br>➍<br><br>➌<br>➋<br>MC1<br>MC2<br>MC2<br>MC1<br>➏<br>➏<br>➑<br>➐|COM0<br>Y0<br>Y1<br>Y2<br>Y3<br>COM1<br>COM2<br>Y4<br>Y5|➊<br>➏|

➌

<!-- page: 72 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

**6.3.1** **Response Times**

OFF times increase as the load current decreases.
For improved response times use a 'dummy' resistor, see Figure 6.4. If a response time of 0.5
ms or better is required when using 'light loads' use a 'dummy' resistor and ensure the signal
line has a current greater than 60mA/24V DC.

_**Figure 6.4:**_ _**Dummy load**_

Dummy load Load

Y000 and Y001 are high speed response outputs with
the following characteristics:
10 - 100 mA at 5 - 24V DC, 100 kHz maximum output
signal.
If the high speed response is required, a current of 10 100mA must be used.

6-8

<!-- page: 73 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

**6.3.2** **External wiring precaution**

1) Contact protection circuit for inductive loads DC (+) DC (-)

as protection circuitry. When driving the inductive
load with transistor output, a reverse-current

load if necessary.
The reverse-current protection diode needs to satisfy the following specifications.

    - Choose a commutating diode that has a reverse voltage strength over 5 - 10 times the
load voltage, and a forward current over the load current.

###### **1** **2** **3** **4** **5**

DC (+) DC (-)

2) Mechanical Interlock
Ensure all loads are applied to the same side of
each PLC output, see previous figures. Loads
which should NEVER simultaneously operate
(e.g. direction control of a motor), because of a
critical safety situation, should not rely on the
PLC’s sequencing alone. Mechanical interlocks
MUST be fitted to all critical safety circuits. (See
proceeding figure.)

Forward
operation

Reverse
operation

###### **7** **8**

6-9

<!-- page: 74 -->
_FX1S Series Programmable Controllers_ _**Outputs 6**_

### **MEMO**

6-10

<!-- page: 75 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

###### **7. Diagnostics**

**7.1** **Preliminary Checks**

###### **1** **2** **3** **4** **5** **6**

|Table 7.1:|Preliminary Checks|
|---|---|
|POWER<br>RUN<br>ERROR|Check power supply, ground and I/O cables are wired correctly.|
|POWER<br>RUN<br>ERROR|Turn the power supply on. Check that the power LED is lit. Down load a<br>small test program to the PLC. Verify the program to ensure it has been<br>written to the PLC correctly. Using the programming device, force each<br>output ON/OFF. Check the output LEDs for operation.|
|POWER<br>RUN<br>ERROR|Put the PLC into RUN. Check the RUN LED is lit. Check that the previously<br>down loaded program works correctly. Once all checks are complete take<br>the PLC out of run and turn OFF the power supply.|
||During this testing stage take extreme care not to touch any live or<br>hazardous parts.|

###### **8**

7-1

<!-- page: 76 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

**7.2** **ERROR LED ON (CPU ERROR)**

_**Table 7.2:**_ _**Error LED Checks**_

|POWER<br>RUN<br>ERROR|Fault<br>ERROR<br>LED ON|Remedy<br>Reset PLC.<br>Turn power<br>OFF, then<br>ON and<br>trigger RUN<br>input.|Possible<br>results|LED OFF|Has the memory cassette been<br>installed or removed while the unit<br>was still powered On?|
|---|---|---|---|---|---|
|POWER<br>RUN<br>ERROR|**Fault**<br>ERROR<br>LED ON|**Remedy**<br>Reset PLC.<br>Turn power<br>OFF, then<br>ON and<br>trigger RUN<br>input.|**Possible**<br>**results**|LED is lit|A|

|A|Remedy<br>Power OFF<br>Disconnect<br>earth/ground<br>terminal<br>Power ON|Possible<br>results|LED is lit|B|
|---|---|---|---|---|
|A|**Remedy**<br>Power OFF<br>Disconnect<br>earth/ground<br>terminal<br>Power ON|**Possible**<br>**results**|LED is<br>flashing|Check for programming error. Ensure the earth/<br>ground cable is correctly rewired.<br>PLC<br>M/C<br>PLC<br>M/C<br>PLC<br>M/C<br>9<br>9<br>8|

7-2

<!-- page: 77 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

**7.3** **Common Errors**

        - Corroded contact points at some point in an I/O line.

        - An I/O device has been used outside its specified operating range.

        - An input signal occurs in a shorter time period than that taken by one program scan.

**7.4** **Maintenance**

        - Check interior temperature of the panel.

        - Check panel air filters if fitted.

        - Check for loosening of terminals or mounting facilities (due to vibration).

7-3

###### **1** **2** **3** **4** **5** **6**

###### **8**

<!-- page: 78 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

**7.5** **Operation and Error Flags**

_**Table 7.3:**_ _**Operation and Error Flags**_

|M8062<br>(ref. D8062)|PLC/PP communication error|
|---|---|
|**M8063**<br>(ref. D8063)|Parallel link error|
|**M8064**<br>(ref. D8064)|Parameter error|
|**M8065**<br>(ref. D8065, D8069)|Syntax error|
|**M8066**<br>(ref. D8066, D8069)|Program (circuit) error|
|**M8067**<br>(ref. D8067, D8069)|Program execution error|
|**M8068**<br>(ref. D8068)|Execution error latch|

7-4

|M8004<br>(ref. 8004)|Error occurance<br>(ON when M8060-7 are ON)|
|---|---|
|**M8035**|Forced RUN mode|
|**M8036**|Forced RUN signal|
|**M8037**|Forced STOP signal|
|**M8039**<br>(ref. D8039)|Constant scan mode|

<!-- page: 79 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

**7.6** **PLC Status Registers**

_**Table 7.4:**_ _**PLC Status Registers**_

###### **1** **2** **3** **4** **5** **6**

|D8000<br>(default 200msec)|Watchdog timer|
|---|---|
|**D8001**<br>PLC version<br>22100 = FX1S Version 1.00<br>22 = FX1S, 100 = Version 1.00|PLC version|
|**D8002**<br>Memory capacity<br>0002=2K steps|Memory capacity|
|02H=EEPROM protect switch OFF<br>0AH=EEPROM protect switch ON<br>10H=MPU memory<br>**D8003**<br>Memory type|Memory type|
|**D8004**<br>Error flag number<br>8060=M8060, (8060-8068)|Error flag number|

###### **8**

7-5

<!-- page: 80 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

**7.7** **Error Registers**

_**Table 7.5:**_ _**Error Registers**_

|D8062|Error code for PLC/PP<br>communication error|
|---|---|
|**D8063**|Error code for parallel link fault|
|**D8064**|Parameter error code|
|**D8065**|Syntax error code|
|**D8066**|Program (circuit) error code|
|**D8067**|Program execution error code|
|**D8068**|Latched step<br>number of execution error|
|**D8069**|Step number of errors associated<br>with error flags M8065-M8067|

7-6

<!-- page: 81 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

**7.8** **Error Codes**

_**Table 7.6:**_ _**Error Codes**_

###### **1** **2** **3** **4** **5** **6**

|D8063<br>0000<br>6301<br>6302<br>6303<br>6304<br>6305<br>6306||Check both power and<br>communications connections|
|---|---|---|
|**D8063**<br>0000<br>6301<br>6302<br>6303<br>6304<br>6305<br>6306|0000|No error|
|**D8063**<br>0000<br>6301<br>6302<br>6303<br>6304<br>6305<br>6306|6301|Parity/overrun/framing error|
|**D8063**<br>0000<br>6301<br>6302<br>6303<br>6304<br>6305<br>6306|6302|Character error|
|**D8063**<br>0000<br>6301<br>6302<br>6303<br>6304<br>6305<br>6306|6303|Data sum check error|
|**D8063**<br>0000<br>6301<br>6302<br>6303<br>6304<br>6305<br>6306|6304|Data format error|
|**D8063**<br>0000<br>6301<br>6302<br>6303<br>6304<br>6305<br>6306|6305|Command error|
|**D8063**<br>0000<br>6301<br>6302<br>6303<br>6304<br>6305<br>6306|6306|Watchdog timer error|

7-7

|D8062<br>0000<br>6201<br>6202<br>6203<br>6204<br>6205||Check the programmer/PC<br>connections|
|---|---|---|
|**D8062**<br>0000<br>6201<br>6202<br>6203<br>6204<br>6205|0000|No error|
|**D8062**<br>0000<br>6201<br>6202<br>6203<br>6204<br>6205|6201|Parity, overrun or framing error|
|**D8062**<br>0000<br>6201<br>6202<br>6203<br>6204<br>6205|6202|Communication character error|
|**D8062**<br>0000<br>6201<br>6202<br>6203<br>6204<br>6205|6203|Communication data sum check error|
|**D8062**<br>0000<br>6201<br>6202<br>6203<br>6204<br>6205|6204|Data format error|
|**D8062**<br>0000<br>6201<br>6202<br>6203<br>6204<br>6205|6205|Command error|

###### **8**

<!-- page: 82 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

**7.9** **Instruction List**

_**Table 7.7:**_ _**Numerically Sorted**_

|||0|1|2|3|4|5|6|7|8|9|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**000**<br>|PROGRAM FLOW<br>|CJ<br>|CALL<br>|SRET<br>|IRET<br>|EI<br>|DI<br>|FEND<br>|WDT<br>|FOR<br>|NEXT|
|**010**<br>|TRANSFERS, COMP<br>|CMP<br>|ZCP<br>|MOV|||BMOV|||BCD<br>|BIN|
|**020**<br>|+-×÷, LOGICS<br>|ADD<br>|SUB<br>|MUL<br>|DIV<br>|INC<br>|DEC<br>|WAND<br>|WOR|WXOR||
|**030**<br>|SHIFT|||||SFTR<br>|SFTL|||SFWR<br>|SFRD|
|**040**<br>|DATA OPERATION 1<br>|ZRST<br>|DECO<br>|ENCO||||||||
|**050**<br>|HIGH-SPEED<br>|REF||MTR<br>|HSCS<br>|HSCR||SPD<br>|PLSY<br>|PWM<br>|PLSR|
|**060**<br>|HANDY INSTR. 1<br>|IST||ABSD<br>|INCD|||ALT<br>|RAMP|||
|**070**<br>|FX I/O DEVICES|||DSW||SEGL||||||
|**080**<br>|FX SERIAL DEVICES<br>|RS<br>|PRUN<br>|ASCI<br>|HEX<br>|CCD<br>|VRRD<br>|VRSC||PID||
|**150**|POSITIONING||||||ABS<br>|ZRN<br>|PLSV|DRVI|DRVA|
|**160**|REAL TIME CLOCK<br>|TCMP<br>|TZCP|TADD|TSUB|||TRD|TWR||HOUR|
|**220**|IN-LINE COMPARE<br> <br>|||||LD=<br>|LD><br>|LD<||LD≠<br>|LD≤|
|**230**||LD≥||AND=<br>|AND><br>|AND<||AND≠<br>|AND≤<br>|AND≥||
|**240**||OR=<br>|OR><br>|OR<||OR≠<br>|OR≤<br>|OR≥||||

7-8

<!-- page: 83 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

_**Table 7.8:**_ _**Alphabetically sorted**_

###### **1** **2** **3** **4** **5** **6**

||Symbol|FNC No.|D|P|
|---|---|---|---|---|
|<br> <br>**D**<br> <br> <br> <br> <br>|DEC|025|||
|<br> <br>**D**<br> <br> <br> <br> <br>|DECO|041|||
|<br> <br>**D**<br> <br> <br> <br> <br>|DI|005|||
|<br> <br>**D**<br> <br> <br> <br> <br>|DIV|023|||
|<br> <br>**D**<br> <br> <br> <br> <br>|DRVA|159|||
|<br> <br>**D**<br> <br> <br> <br> <br>|DRVI|158|||
|<br> <br>**D**<br> <br> <br> <br> <br>|DSW|072|||
|**E**<br> <br>|EI|004|||
|**E**<br> <br>|ENCO|042|||
|**F**<br> <br>|FEND|006|||
|**F**<br> <br>|FOR|008|||

||Symbol|FNC No.|D|P|
|---|---|---|---|---|
|**A**<br> <br> <br> <br> <br> <br>|ABS|155|||
|**A**<br> <br> <br> <br> <br> <br>|ABSD|062|||
|**A**<br> <br> <br> <br> <br> <br>|ADD|020|||
|**A**<br> <br> <br> <br> <br> <br>|ALT|066|||
|**A**<br> <br> <br> <br> <br> <br>|AND|232-238|||
|**A**<br> <br> <br> <br> <br> <br>|ASCI|082|||
|**B**<br> <br> <br>|BCD|018|||
|**B**<br> <br> <br>|BIN|019|||
|**B**<br> <br> <br>|BMOV|015|||
|<br> <br>**C** <br>|CALL|001|||
|<br> <br>**C** <br>|CCD<br>|084|||
|<br> <br>**C** <br>|CJ|000|||
|<br> <br>**C** <br>|CMP|010|||

||Symbol|FNC No.|D|P|
|---|---|---|---|---|
|**H**|HEX|083|||
|**H**|HOUR|169|||
|**H**|HSCR|054|||
|**H**|HSCS|053|||
|**I**|INC|024|||
|**I**|INCD|063|||
|**I**|IRET|003|||
|**I**|IST|060|||
|**L**|LD|224-230|||
|**M**|MOV|012|||
|**M**|MTR|052|||
|**M**|MUL|022|||
|**N**|NEXT|009|||
|**O**|OR|240-246|||

###### **8**

7-9

<!-- page: 84 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

||Symbol|FNC No.|D|P|
|---|---|---|---|---|
|**V**|VRRD|085|||
|**V**|VRSC|086|||
|**W**|WAND|026|||
|**W**|WDT|007|||
|**W**|WOR|027|||
|**W**|WXOR|028|||
|**Z**|ZCP|011|||
|**Z**|ZRN|156|||
|**Z**|ZRST|040|||

||Symbol|FNC No.|D|P|
|---|---|---|---|---|
|<br>**S**<br> <br> <br>|SFWR|038|||
|<br>**S**<br> <br> <br>|SPD|056|||
|<br>**S**<br> <br> <br>|SRET|002|||
|<br>**S**<br> <br> <br>|SUB|021|||
|**T**<br> <br> <br> <br> <br> <br>|TADD|162|||
|**T**<br> <br> <br> <br> <br> <br>|TCMP|160|||
|**T**<br> <br> <br> <br> <br> <br>|TRD|166|||
|**T**<br> <br> <br> <br> <br> <br>|TSUB|163|||
|**T**<br> <br> <br> <br> <br> <br>|TWR|167|||
|**T**<br> <br> <br> <br> <br> <br>|TZCP|161|||

||Symbol|FNC No.|D|P|
|---|---|---|---|---|
|**P**<br> <br> <br> <br> <br> <br>|PID|088|||
|**P**<br> <br> <br> <br> <br> <br>|PLSR|059|||
|**P**<br> <br> <br> <br> <br> <br>|PLSV|157|||
|**P**<br> <br> <br> <br> <br> <br>|PLSY|057|||
|**P**<br> <br> <br> <br> <br> <br>|PRUN|081|||
|**P**<br> <br> <br> <br> <br> <br>|PWM|058|||
|<br>**R**<br> <br>|RAMP|067|||
|<br>**R**<br> <br>|REF|050|||
|<br>**R**<br> <br>|RS|080|||
|**S**<br> <br> <br> <br>|SEGL|074|||
|**S**<br> <br> <br> <br>|SFRD|039|||
|**S**<br> <br> <br> <br>|SFTL|035|||
|**S**<br> <br> <br> <br>|SFTR|034|||

7-10

<!-- page: 85 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

**7.10** **Device List**

_**Table 7.9:**_ _**Device List**_

###### **1** **2** **3** **4** **5** **6**

###### **8**

|Device Type||Specification|Remarks|
|---|---|---|---|
|Program capacity||2k steps by FX1S internal EEPROM<br> or<br>2k steps by FX1N-EEPROM-8L||
|I/O configuration||Max total I/O set by Main Processing Unit||
|Auxiliary relay<br>(M coils)|General|384 points|M0 to M383|
|Auxiliary relay<br>(M coils)|Latched<br>(EEPROM<br> backed-up)|128 points|M384 to M511|
|Auxiliary relay<br>(M coils)|Special|256 points|From the range M8000 to M8255|
|State relays<br>(S coils)|Latched<br>(EEPROM<br> backed-up)|128 points|S0 to S127|
|State relays<br>(S coils)|Initial|10 points (subset)|S0 to S9|
|Timers (T)|100 msec|63 points<br>Range: 0.1 to 3,276.7 sec|T0 to T62|
|Timers (T)|10 msec|31 points<br>Range: 0.01 to 327.67 sec|T32 to T62 when special M coil<br>M8028 is driven ON|
|Timers (T)|1 msec|1 point<br>Range: 0.001 to 32.767 sec|T63|

7-11

<!-- page: 86 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

|Device Type||Specification|Remarks|
|---|---|---|---|
|Counters (C)|General|16 points<br>Range: 1 to 32,767 counts|C0 to C15<br>Type: 16 bit up counter|
|Counters (C)|Latched<br>(EEPROM<br> backed-up)|16 points<br>Range: 1 to 32,767 counts|C16 to C31<br>Type: 16 bit up counter|
|High speed<br>counters (C)<br>Max. 6 points|1 phase|Range: -2,147,483,648 to<br>+2,147,483,647 counts<br>General rule: Select counter<br>combinations with a combined<br>counting frequency of 60kHz or<br>less.<br>Note;<br>all counters are latched<br>(EEPROM backed-up)<br>If high speed counter is used with<br>the HSCS or HSCR instruction, a<br>combined counting frequency of<br>30kHz or less.|C235 to C240, 6 points|
|High speed<br>counters (C)<br>Max. 6 points|1 phase<br>c/w start<br>stop input||C241to C245, 5 points|
|High speed<br>counters (C)<br>Max. 6 points|2 phase||C246 to C250, 5 points|
|High speed<br>counters (C)<br>Max. 6 points|A/B phase||C251 to C255, 5 points|

7-12

<!-- page: 87 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

###### **1** **2** **3** **4** **5** **6**

|Device Type||Specification|Remarks|
|---|---|---|---|
|Data<br>registers (D)|General|128 points|D0 to D127<br>Type: 16 bit data storage register<br>pair for 32 bit device|
|Data<br>registers (D)|Latched<br>(EEPROM<br> backed-up)|128 points|D128 to D255<br>Type: 16 bit data storage register<br>pair for 32 bit device|
|Data<br>registers (D)|File|Maximum 1500 points|D1000 to D2499 set by parameter<br>in 3 blocks of 500 program steps<br>Type: 16 bit data storage register|
|Data<br>registers (D)|Externally<br>adjusted|2 points<br>Range: 0 to 255|D8030 & D8031<br>Data is entered indirectly through<br>the external setting potentiometer|
|Data<br>registers (D)|Special|256 points<br>(inclusive of D8013)|From the range D8000 to D8255<br>Type: 16 bit data storage register|
|Data<br>registers (D)|Index|16 points|V0 to V7, Z0 to Z7<br>Type: 16 bit data storage register|
|Pointers (P)|For use<br>with CJ, CALL|64 points|P0 to P63|
|Pointers (P)|For use with<br>interrupts|6 points|I00❏ to I50❏<br>(rising trigger❏ = 1,<br> falling trigger❏ = 0)|
|Nest levels||8 points for use with MC and MCR|N0 to N7|

7-13

###### **8**

<!-- page: 88 -->
_FX1S Series Programmable Controllers_ _**Diagnostics 7**_

|Device Type||Specification|Remarks|
|---|---|---|---|
|Constants|Decimal K|16 bit: -32,768 to +32,767<br>32 bit: -2,147,483,648 to +2,147,483,647||
|Constants|Hexadecimal H|16 bit: 0000 to FFFF<br>32 bit: 00000000 to FFFFFFFF||

7-14

<!-- page: 89 -->
_FX1S Series Programmable Controllers_ _**Discontinued model 8**_

###### **8. Discontinued model**

The table below shows discontinued models of MELSEC-F Series PLCs described in this manual.

|Discontinued model|Production stop date|Repair acceptance period|
|---|---|---|
|FX0N-232ADP|January 31, 2006|Until January 31, 2013|
|FX0N-485ADP|||
|FX-50DU-TK(S)-E|September 30, 2002|Until September 30, 2009|
|FX-40DU(-TK-ES)(-ES)|||
|FX-30DU-E|||
|FX-25DU-E|||
|FX-232AW|September 30, 2004|Until September 30, 2011|
|FX-232AWC|June 30, 2004|Until June 30, 2011|

8-1

###### **1** **2** **3** **4** **5** **6** **7**

<!-- page: 90 -->
_FX1S Series Programmable Controllers_ _**Discontinued model 8**_

### **MEMO**

8-2

<!-- page: 91 -->
_FX1S_ _Series Programmable Controllers_

###### **1 INTRODUCTION** **2 TERMINAL LAYOUTS** **3 INSTALLATION NOTES** **4 POWER SUPPLY** **5 INPUTS** **6 OUTPUTS** **7 DIAGNOSTICS** **8 DISCONTINUED MODEL**

###### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 92 -->
_FX1S Series Programmable Controllers_

###### **1 INTRODUCTION** **2 TERMINAL LAYOUTS** **3 INSTALLATION NOTES** **4 POWER SUPPLY** **5 INPUTS** **6 OUTPUTS** **7 DIAGNOSTICS** **8 DISCONTINUED MODEL**

<!-- page: 93 -->


<!-- page: 94 -->
HEAD OFFICE: TOKYO BUILDING, 2-7-3 MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310, JAPAN

|MODEL|FX1S-HW-E|
|---|---|
|MODEL CODE|09R510|

JY992D83901P
(MEE)

Effective April 2015
Specifications are subject to change without notice.
