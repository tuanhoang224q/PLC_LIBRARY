---
doc_id: ac3c9b3ae9e3
source: 00_raw/02_MITSUBISHI/jy997d48601g_75dde952b16f.pdf
pages: 218
---

<!-- page: 1 -->
FX3S SERIES PROGRAMMABLE CONTROLLERS
USER'S MANUAL
Hardware Edition
Main Unit
AC Power Type
FX3S-MR/ES
FX3S-MT/ES
FX3S-MT/ESS
FX3S-30MR/ES-2AD
FX3S-30MT/ES-2AD
FX3S-30MT/ESS-2AD
DC Power Type
FX3S-MR/DS
FX3S-MT/DS
FX3S-MT/DSS
Display Module
FX3S-5DM
Memory Cassette
FX3G-EEPROM-32L

<!-- page: 2 -->


<!-- page: 3 -->
#### **Safety Precautions**

**(Read these precautions before use.)**

Before installation, operation, maintenance or inspection of this product, thoroughly read through and
understand this manual and all of the associated manuals. Also, take care to handle the module properly and
safely.
If the equipment is used in a manner not specified by the manufacturer, the protection provided by the
equipment may be impaired.

Indicates that incorrect handling may cause hazardous conditions, resulting in death or severe injury. Indicates that incorrect handling may cause hazardous conditions, resulting in medium or slight personal injury or physical damage.

It is important to follow all precautions for personal safety.
Store this manual in a safe place so that it can be taken out and read whenever necessary. Always forward it
to the end user.

**1.** **DESIGN PRECAUTIONS**

||Reference|
|---|---|
|•<br>Make sure to have the following safety circuits outside of the PLC to ensure safe system operation even during<br>external power supply problems or PLC failure.<br>Otherwise, malfunctions may cause serious accidents.<br>1) Most importantly, have the following: an emergency stop circuit, a protection circuit, an interlock circuit for<br>opposite movements (such as normal vs. reverse rotation), and an interlock circuit (to prevent damage to the<br>equipment at the upper and lower positioning limits).<br>2) Note that when the PLC CPU detects an error, such as a watchdog timer error, during self-diagnosis, all outputs<br>are turned off. Also, when an error that cannot be detected by the PLC CPU occurs in an input/output control<br>block, output control may be disabled.<br>External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.<br>3) If an overload of the 24 V DC service power supply occurs, the voltage automatically drops, inputs in the PLC<br>are disabled, and all outputs are turned off.<br>External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.<br>4) Note that when an error occurs in a relay or transistor output device, the output could be held either on or off.<br>For output signals that may lead to serious accidents, external circuits and mechanisms should be designed to<br>ensure safe machinery operation in such a case.|53<br>66<br>76<br>110<br>120|

||Reference|
|---|---|
|•<br>Do not bundle the control line together with or lay it close to the main circuit or power line. As a guideline, lay the<br>control line at least 100 mm (3.94") or more away from the main circuit or power line.<br>Noise may cause malfunctions.<br>•<br>Install module so that excessive force will not be applied to peripheral device connectors.<br>Failure to do so may result in wire damage/breakage or PLC failure.|53<br>66<br>76<br>110<br>120|

**2.** **SECURITY PRECAUTIONS**

||Reference|
|---|---|
|•<br>To maintain the security (confidentiality, integrity, and availability) of the programmable controller and the system<br>against unauthorized access, denial-of-service (DoS) attacks, computer viruses, and other cyberattacks from<br>unreliable networks and devices via network, take appropriate measures such as firewalls, virtual private networks<br>(VPNs), and antivirus solutions.|53<br>66<br>76<br>110<br>120|

(1)

<!-- page: 4 -->
#### **Safety Precautions**

(Read these precautions before use.)

**3.** **INSTALLATION PRECAUTIONS**

||Reference|
|---|---|
|•<br>Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.<br>Failure to do so may cause electric shock or damage to the product.|53|

||Reference|
|---|---|
|•<br>Use the product within the generic environment specifications described in Section 4.1 of this manual.<br>Never use the product in areas with excessive dust, oily smoke, conductive dusts, corrosive gas (salt air, Cl2, H2S,<br>SO2 or NO2), flammable gas, vibration or impacts, or expose it to high temperature, condensation, or rain and wind.<br>If the product is used in such conditions, electric shock, fire, malfunctions, deterioration or damage may occur.<br>•<br>Do not touch the conductive parts of the product directly.<br>Doing so may cause device failures or malfunctions.<br>•<br>Install the product securely using a DIN rail or mounting screws.<br>•<br>Install the product on a flat surface.<br>If the mounting surface is rough, undue force will be applied to the PC board, thereby causing nonconformities.<br>•<br>Make sure to affix the expansion board with tapping screws.<br>Tightening torque should follow the specifications in the manual.<br>If the screws are tightened outside of the specified torque range, poor connections may cause malfunctions.<br>•<br>When drilling screw holes or wiring, make sure that cutting and wiring debris do not enter the ventilation slits.<br>Failure to do so may cause fire, equipment failures or malfunctions.<br>•<br>Be sure to remove the dust proof sheet from the PLC's ventilation port when installation work is completed.<br>Failure to do so may cause fire, equipment failures or malfunctions.<br>•<br>Connect the peripheral device cables securely to their designated connectors.<br>Loose connections may cause malfunctions.<br>•<br>Connect the display module, memory cassette and expansion board securely to their designated connectors.<br>Loose connections may cause malfunctions.<br>•<br>Turn off the power to the PLC before attaching or detaching the following devices.<br>Failure to do so may cause device failures or malfunctions.<br>-<br>Peripheral devices, display module, expansion boards, special adapters and memory cassette<br>•<br>Connect the memory cassette securely to the appropriate connector.<br>Loose connections may cause malfunctions.<br>Installing the cassette in a raised or tilted posture can also cause malfunctions.|54|

(2)

<!-- page: 5 -->
#### **Safety Precautions**

(Read these precautions before use.)

**4.** **WIRING PRECAUTIONS**

||Reference|
|---|---|
|•<br>Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.<br>Failure to do so may cause electric shock or damage to the product.<br>•<br>Make sure to attach the terminal cover, offered as an accessory, before turning on the power or initiating operation<br>after installation or wiring work.<br>Failure to do so may cause electric shock.<br>•<br>The temperature rating of the cable should be 80°C or more.|54<br>67<br>77<br>100<br>111<br>121|

||Reference|
|---|---|
|•<br>Do not supply power to the [24V] terminal (24 V DC service power supply) on the main unit.<br>Doing so may cause damage to the product.<br>•<br>Perform class D grounding (grounding resistance: 100 Ω or less) to the grounding terminal on the main unit with a<br>wire 2 mm2 or thicker.<br>Do not use common grounding with heavy electrical systems (refer to Section 8.3).<br>•<br>Connect the AC power supply wiring to the dedicated terminals described in this manual.<br>If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn<br>out.<br>•<br>Noise resistance may be lower when the L and N wires of an AC power supply are not wired correctly.<br>Please wire using the correct polarity.<br>•<br>Connect the DC power supply wiring to the dedicated terminals described in this manual.<br>If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn<br>out.<br>•<br>Do not wire vacant terminals externally.<br>Doing so may damage the product.<br>•<br>When drilling screw holes or wiring, make sure cutting or wire debris does not enter the ventilation slits.<br>Failure to do so may cause fire, equipment failures or malfunctions.<br>•<br>Make sure to observe the following precautions in order to prevent any damage to the machinery or accidents due<br>to abnormal data written to the PLC under the influence of noise:<br>1) Do not bundle the power line or shield of the analog input/output cable together with or lay it close to the main<br>circuit, high-voltage line, or load line.<br>Otherwise, noise disturbance and/or surge induction are likely to take place. As a guideline, lay the control line<br>at least 100 mm (3.94") or more away from the main circuit, high-voltage line, or load line.<br>2) Ground the shield of the analog input/output cable at one point on the signal receiving side.<br>However, do not use common grounding with heavy electrical systems.<br>•<br>Make sure to properly wire to the main unit in accordance with the following precautions.<br>Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or<br>damage to the product.<br>-<br>Make sure to properly wire to the main unit in accordance with the rated voltage, current, and frequency of each<br>terminal.<br>-<br>The disposal size of the cable end should follow the dimensions described in the manual.<br>-<br>Tightening torque should follow the specifications in the manual.<br>-<br>Tighten the screws using a Phillips-head screwdriver No.2 (shaft diameter 6mm (0.24”) or less). Make sure that<br>the screwdriver does not touch the partition part of the terminal block.<br>•<br>Make sure to properly wire to the terminal block (European type) in accordance with the following precautions.<br>Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or<br>damage to the product.<br>-<br>The disposal size of the cable end should follow the dimensions described in the manual.<br>-<br>Tightening torque should follow the specifications in the manual.<br>-<br>Twist the end of strand wire and make sure that there are no loose wires.<br>-<br>Do not solder-plate the electric wire ends.<br>-<br>Do not connect more than the specified number of wires or electric wires of unspecified size.<br>-<br>Affix the electric wires so that neither the terminal block nor the connected parts are directly stressed.|54<br>67<br>77<br>100<br>111<br>114<br>118<br>119<br>121|

(3)

<!-- page: 6 -->
#### **Safety Precautions**

(Read these precautions before use.)

**5.** **STARTUP AND MAINTENANCE PRECAUTIONS**

||Reference|
|---|---|
|•<br>Do not touch any terminal while the PLC's power is on.<br>Doing so may cause electric shock or malfunctions.<br>•<br>Before cleaning or retightening terminals, cut off all phases of the power supply externally.<br>Failure to do so may cause electric shock.<br>•<br>Before modifying or disrupting the program in operation or running the PLC, carefully read through this manual and<br>the associated manuals and ensure the safety of the operation.<br>An operation error may damage the machinery or cause accidents.<br>•<br>Do not change the program in the PLC from two or more peripheral equipment devices at the same time. (i.e. from<br>a programming tool and a GOT)<br>Doing so may cause destruction or malfunction of the PLC program.|127<br>154|

||Reference|
|---|---|
|•<br>Turn off the power to the PLC before attaching or detaching the memory cassette. If the memory cassette is<br>attached or detached while the PLC's power is on, the data in the memory may be destroyed, or the memory<br>cassette may be damaged.<br>•<br>Do not disassemble or modify the PLC.<br>Doing so may cause fire, equipment failures, or malfunctions.<br>For repair, contact your local Mitsubishi Electric representative.<br>•<br>Turn off the power to the PLC before connecting or disconnecting any connection cable.<br>Failure to do so may cause equipment failures or malfunctions.<br>•<br>Turn off the power to the PLC before attaching or detaching the following devices.<br>Failure to do so may cause equipment failures or malfunctions.<br>-<br>Peripheral devices, display module, expansion boards, special adapters and memory cassette<br>•<br>Do not use the chemicals for cleaning.<br>•<br>If there is the possibility of touching the PLC inside a control panel in maintenance, make sure to discharge to avoid<br>the influence of static electricity.|127<br>154<br>179|

**6.** **DISPOSAL PRECAUTIONS**

||Reference|
|---|---|
|•<br>Please contact a certified electronic waste disposal company for the environmentally safe recycling and disposal of<br>your device.|127|

**7.** **TRANSPORTATION AND STORAGE PRECAUTIONS**

||Reference|
|---|---|
|•<br>The PLC is a precision instrument. During transportation, avoid impacts larger than those specified in the general<br>specifications (Section 4.1) using dedicated packaging boxes and shock-absorbing palettes. Failure to do so may<br>cause failures in the PLC.<br>After transportation, verify operation of the product and check for damage of the mounting part, etc.|127|

(4)

<!-- page: 7 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

## **FX3S Series Programmable Controllers**

#### **User's Manual [Hardware Edition]**

|Manual number|JY997D48601|
|---|---|
|Manual revision|G|
|Date|12/2021|

**Foreword**

This manual contains text, diagrams and explanations which will guide the reader in the correct installation,
safe use and operation of the FX3S Series Programmable Controllers and should be read and understood
before attempting to install or use the unit.
And, store this manual in a safe place so that you can take it out and read it whenever necessary. Always
forward it to the end user.

This manual confers no industrial property rights or any rights of any other kind, nor does it confer any patent licenses. Mitsubishi
Electric Corporation cannot be held responsible for any problems involving industrial property rights which may occur as a result of
using the contents noted in this manual.

© 2013 MITSUBISHI ELECTRIC CORPORATION

**1**

<!-- page: 8 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**Outline Precautions**

       - This manual provides information for the use of the FX3S Series Programmable Controllers. The manual
has been written to be used by trained and competent personnel. The definition of such a person or
persons is as follows;

a) Any engineer who is responsible for the planning, design and construction of automatic equipment

using the product associated with this manual should be of a competent nature, trained and qualified
to the local and national standards required to fulfill that role. These engineers should be fully aware of
all aspects of safety with regards to automated equipment.
b) Any commissioning or service engineer must be of a competent nature, trained and qualified to the

local and national standards required to fulfill that job. These engineers should also be trained in the
use and maintenance of the completed product. This includes being completely familiar with all
associated documentation for the said product. All maintenance should be carried out in accordance
with established safety practices.
c) All operators of the completed equipment should be trained to use that product in a safe and

coordinated manner in compliance to established safety practices. The operators should also be
familiar with documentation which is connected with the actual operation of the completed equipment.
**Note:** The term 'completed equipment' refers to a third party constructed device which contains or uses

the product associated with this manual

       - This product has been manufactured as a general-purpose part for general industries, and has not been
designed or manufactured to be incorporated in a device or system used in purposes related to human life.

       - Before using the product for special purposes such as nuclear power, electric power, aerospace, medicine
or passenger movement vehicles, consult with Mitsubishi Electric.

       - This product has been manufactured under strict quality control. However when installing the product
where major accidents or losses could occur if the product fails, install appropriate backup or failsafe
functions in the system.

       - When combining this product with other products, please confirm the standard and the code, or regulations
with which the user should follow. Moreover, please confirm the compatibility of this product to the system,
machine, and apparatus with which a user is using.

       - If in doubt at any stage during the installation of the product, always consult a professional electrical
engineer who is qualified and trained to the local and national standards. If in doubt about the operation or
use, please consult your local Mitsubishi Electric representative.

       - Since the examples indicated by this manual, technical bulletin, catalog, etc. are used as a reference,
please use it after confirming the function and safety of the equipment and system. Mitsubishi Electric will
accept no responsibility for actual use of the product based on these illustrative examples.

       - This manual content, specification etc. may be changed without a notice for improvement.

       - The information in this manual has been carefully checked and is believed to be accurate; however, if you
have noticed a doubtful point, a doubtful error, etc., please contact your local Mitsubishi Electric
representative.

**Registration**

The company names, system names and product names mentioned in this manual are either registered
trademarks or trademarks of their respective companies.
In some cases, trademark symbols such as ' [] ' or ' [] ' are not specified in this manual.

**2**

<!-- page: 9 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Table of Contents_

#### **Table of Contents**

**SAFETY PRECAUTIONS ..................................................................................................(1)**
**Standards................................................................................................................................. 10**

Certification of UL, cUL standards ..................................................................................................... 10
Compliance with EC directive (CE Marking) ...................................................................................... 10

Requirement for Compliance with EMC directive.................................................................................. 10
Requirement for Compliance with LVD directive................................................................................... 11
Caution for compliance with EC Directive ............................................................................................. 12
Compliance with UKCA marking........................................................................................................ 13

**1. Introduction** **15**

1.1 Introduction of Manuals................................................................................................................. 15
1.1.1 Classification of major components in this manual........................................................................ 15
1.1.2 Manual organization and position of this manual .......................................................................... 16
1.1.3 List of manuals .............................................................................................................................. 17
1.2 Generic Names and Abbreviations Used in Manuals.................................................................... 20

**2. Features and Part Names** **21**

2.1 Major Features.............................................................................................................................. 21
2.2 Names and Functions of Parts...................................................................................................... 23
2.2.1 Front Panel.................................................................................................................................... 23
2.2.2 Sides.............................................................................................................................................. 25

**3. Introduction of Products** **26**

3.1 List of Products and Interpretation of Model Names..................................................................... 26
3.1.1 Main units ...................................................................................................................................... 27
3.1.2 Expansion boards.......................................................................................................................... 28
3.1.3 Connector conversion adapter ...................................................................................................... 28
3.1.4 Special adapters............................................................................................................................ 28
3.1.5 Display module.............................................................................................................................. 28
3.1.6 Memory cassette ........................................................................................................................... 28
3.2 Connector Types and Cables for Program Communication.......................................................... 29
3.2.1 Programming tool .......................................................................................................................... 30
3.2.2 Communication cables .................................................................................................................. 30
3.2.3 Converters and interface ............................................................................................................... 30

**4. Specifications, External Dimensions and Terminal Layout (Main Units)** **31**

4.1 Generic Specifications .................................................................................................................. 31
4.1.1 Dielectric withstand voltage test and insulation resistance test..................................................... 32
4.2 Power Supply Specifications......................................................................................................... 32
4.2.1 AC power type............................................................................................................................... 32
4.2.2 DC power type............................................................................................................................... 32
4.3 Input Specifications....................................................................................................................... 33
4.3.1 24 V DC Input (sink/source) .......................................................................................................... 33
4.4 Output Specifications .................................................................................................................... 34
4.4.1 Relay output specifications............................................................................................................ 34
4.4.2 Transistor output specifications..................................................................................................... 35
4.5 Performance Specifications .......................................................................................................... 36
4.6 External Dimensions (Weight/Accessories/Installation)................................................................ 38
4.6.1 Main units ...................................................................................................................................... 38

**3**

<!-- page: 10 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Table of Contents_

4.7 Terminal Layout ............................................................................................................................ 39
4.7.1 Interpretation of terminal block layout............................................................................................ 39
4.7.2 FX3S-10M................................................................................................................................... 40
4.7.3 FX3S-14M................................................................................................................................... 40
4.7.4 FX3S-20M................................................................................................................................... 41
4.7.5 FX3S-30M................................................................................................................................... 41

**5. Version Information and Peripheral Equipment Connectability** **42**

5.1 Version Information....................................................................................................................... 42
5.1.1 Manufacturer's serial number check method................................................................................. 42
5.1.2 Version check method................................................................................................................... 43
5.1.3 Version upgrade history................................................................................................................. 43
5.2 Programming Tool Applicability..................................................................................................... 43
5.2.1 Applicable versions of programming tool....................................................................................... 43
5.2.2 In the case of programming tool (version) not applicable.............................................................. 43
5.2.3 Program transfer speed and programming tools........................................................................... 44
5.2.4 Cautions on connecting peripheral equipment by way of expansion board or special adapter..... 44
5.2.5 Cautions on write during RUN....................................................................................................... 45
5.3 Use of (Built-in USB) Programming Port....................................................................................... 47
5.3.1 Installation of USB driver............................................................................................................... 47
5.3.2 Setting in GX Works2 .................................................................................................................... 47
5.4 Cautions on using FA transparent function in GOT1000 Series ................................................... 48
5.5 Cautions on using transparent port (2-port) function of GOT-F900 Series ................................... 49
5.6 Other Peripheral Equipment Applicability...................................................................................... 50
5.6.1 Other peripheral equipment applicability ....................................................................................... 50

**6. Examination of System Configuration** **51**

6.1 Configuration of a Whole System.................................................................................................. 51
6.1.1 Expansion board/connector conversion adapter/memory cassette system configuration............. 51
6.1.2 Special adapter system configuration............................................................................................ 52

**7. Installation In Enclosure** **53**

7.1 Installation location........................................................................................................................ 55
7.1.1 Installation location in enclosure.................................................................................................... 55
7.1.2 Space in enclosure........................................................................................................................ 55
7.2 Examination for Installing Method in Enclosure ............................................................................ 56
7.3 Procedures for Installing on and Detaching from DIN Rail............................................................ 56
7.3.1 Preparation for installation............................................................................................................. 56
7.3.2 Installation of main unit.................................................................................................................. 57
7.3.3 Removal of main unit..................................................................................................................... 58
7.4 Procedures for Installing Directly (with M4 screws) ...................................................................... 59
7.4.1 Hole pitches for direct mounting.................................................................................................... 59
7.4.2 Example of mounting hole pitches................................................................................................. 60
7.4.3 Installation of main unit.................................................................................................................. 60
7.5 Connecting Methods for Main Unit and Extension Devices .......................................................... 60
7.5.1 Connection of extension devices................................................................................................... 60
7.5.2 Connecting method A - connection of expansion board................................................................ 61
7.5.3 Connecting method B - connection of connector conversion adapter........................................... 62
7.5.4 Connecting method C - connection of special adapter.................................................................. 63
7.6 Application of labels ...................................................................................................................... 64
7.6.1 Application of Station No. label (FX3G-485-BD)............................................................................ 64
7.6.2 Application of Station No. label (FX3G-485-BD-RJ) ...................................................................... 64
7.6.3 Application of trimmer layout Label (FX3G-8AV-BD)..................................................................... 65

**4**

<!-- page: 11 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Table of Contents_

**8. Preparation for Wiring and Power Supply Wiring Procedures** **66**

8.1 Preparation for Wiring ................................................................................................................... 68
8.1.1 Wiring procedures ......................................................................................................................... 68
8.2 Cable Connecting Procedures ...................................................................................................... 69
8.2.1 Terminal block [Main unit].............................................................................................................. 69
8.2.2 Terminal block (for European) [expansion board and special adapters] ....................................... 70
8.2.3 Grounding terminal of the FX3G-485-BD-RJ ................................................................................. 71
8.2.4 Grounding terminal of the FX3U-ENET-ADP................................................................................. 72
8.3 Grounding ..................................................................................................................................... 73
8.4 Examples of External Wiring [AC power type] .............................................................................. 74
8.5 Examples of External Wiring [DC power type] .............................................................................. 75

**9. Input Wiring Procedures** **76**

9.1 Before Starting Input Wiring.......................................................................................................... 78
9.1.1 Sink and source input.................................................................................................................... 78
9.2 24 V DC input (Sink and source input type).................................................................................. 79
9.2.1 Handling of 24 V DC input............................................................................................................. 79
9.2.2 Instructions for connecting input devices....................................................................................... 80
9.2.3 Examples of external wiring [AC power type]................................................................................ 82
9.2.4 Examples of external wiring [DC power type]................................................................................ 83
9.3 Input Interruption (I00 to I50) .................................................................................................. 84
9.3.1 Allocation of pointers to input numbers (input signal ON/OFF duration) ....................................... 84
9.3.2 Cautions for input interruption ....................................................................................................... 84
9.3.3 Examples of external wiring........................................................................................................... 85
9.4 Pulse Catch (M8170 to M8175) .................................................................................................... 86
9.4.1 Allocation of special memories to input numbers (ON duration of input signals) .......................... 86
9.4.2 Cautions for pulse catch................................................................................................................ 86
9.4.3 Examples of external wiring........................................................................................................... 87

**10. Use of High-speed Counters** **88**

10.1 Outline......................................................................................................................................... 88
10.2 Types of Counting and Operations ............................................................................................. 88
10.2.1 Types and input signal forms....................................................................................................... 88
10.2.2 High-speed counter device notations .......................................................................................... 88
10.2.3 Cautions in connecting mating device......................................................................................... 88
10.3 List of Device Numbers and Functions ....................................................................................... 89
10.4 Allocation of Device Numbers to Input Numbers ........................................................................ 90
10.4.1 Allocation table ............................................................................................................................ 90
10.4.2 Restriction of redundant use of input numbers............................................................................ 90
10.5 Handling of High-speed Counters............................................................................................... 91
10.5.1 1-phase 1-count input.................................................................................................................. 91
10.5.2 1-phase 2-count input.................................................................................................................. 92
10.5.3 2-phase 2-count input.................................................................................................................. 93
10.6 Timing of Updating of Current Value and Comparison of Current Value .................................... 94
10.6.1 Timing of updating of current value ............................................................................................. 94
10.6.2 Comparison of current value ....................................................................................................... 94
10.7 Response Frequency and Overall Frequency............................................................................. 95
10.8 Examples of External Wiring (Rotary Encoder)........................................................................... 96
10.8.1 1-phase 1-input [C235 to C245] .................................................................................................. 96
10.8.2 2-phase 2-input [C251 to C255] .................................................................................................. 97
10.9 Related Devices and Function Switching Procedures ................................................................ 98
10.9.1 Related devices........................................................................................................................... 98
10.9.2 [Function switching] switching of allocation and functions of input terminals .............................. 99
10.10 Cautions on Use........................................................................................................................ 99

**5**

<!-- page: 12 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Table of Contents_

**11. Use of Built-in Analog** **100**

11.1 Outline....................................................................................................................................... 101
11.2 Built-in variable analog potentiometer function ......................................................................... 101
11.2.1 Outline of functions.................................................................................................................... 101
11.2.2 Applicable PLC.......................................................................................................................... 101
11.2.3 Special data register.................................................................................................................. 101
11.2.4 Use example of variable analog potentiometer ......................................................................... 102
11.3 Built-in analog input function..................................................................................................... 103
11.3.1 Outline of functions.................................................................................................................... 103
11.3.2 Applicable PLC.......................................................................................................................... 103
11.3.3 Analog input performance specifications................................................................................... 103
11.3.4 Analog input terminal block ....................................................................................................... 104
11.3.5 Terminal layout.......................................................................................................................... 105
11.3.6 Analog input line........................................................................................................................ 105
11.3.7 Special data register.................................................................................................................. 105
11.3.8 Program example ...................................................................................................................... 107
11.3.9 Changing of input characteristics .............................................................................................. 107
11.3.10 Troubleshooting when using built-in analog input ................................................................... 108

**12. Output Wiring Procedures** **110**

12.1 External Wiring for Relay Output Type...................................................................................... 112
12.1.1 Product life of relay contacts ..................................................................................................... 112
12.1.2 Handling of relay output............................................................................................................. 112
12.1.3 External wiring precautions ....................................................................................................... 113
12.1.4 Example of external wiring ........................................................................................................ 114
12.2 External Wiring of Transistor Output (Sink/Source) Type ......................................................... 115
12.2.1 Transistor Output Sink and Source ........................................................................................... 115
12.2.2 Handling of transistor output...................................................................................................... 115
12.2.3 External wiring precautions ....................................................................................................... 117
12.2.4 Example of external wiring ........................................................................................................ 118

**13. Examples of Wiring for Various Uses** **120**

13.1 Notes about Examples of Wiring............................................................................................... 121
13.2 Digital Switch [DSW Instruction (FNC 72)/BIN Instruction (FNC 19)] ....................................... 122
13.2.1 When DSW instruction (FNC 72) is used .................................................................................. 122
13.2.2 When BIN instruction (FNC 19) is used..................................................................................... 123
13.3 Input Matrix [MTR Instruction (FNC 52)] ................................................................................... 124
13.4 Seven Segment with Latch [SEGL Instruction (FNC 74)/BCD Instruction (FNC 18)] ............... 125
13.4.1 When SEGL instruction (FNC 74) is used................................................................................. 125
13.4.2 When BCD instruction (FNC 18) is used................................................................................... 126

**14. Test Operation, Adjustment, Maintenance and Troubleshooting** **127**

14.1 Preparation for Test Operation.................................................................................................. 128
14.1.1 Preliminary inspection [power OFF] .......................................................................................... 128
14.1.2 Connection to peripheral device connecting connector (RS-422) ............................................. 128
14.1.3 Connection to peripheral device connecting connector (USB).................................................. 129
14.1.4 Writing of program and program check [power ON and PLC stopped] ..................................... 129
14.2 Running and Stopping Procedures [Power ON]........................................................................ 130
14.2.1 Methods of running and stopping .............................................................................................. 130
14.2.2 Use of several running/stopping methods ................................................................................. 131

**6**

<!-- page: 13 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Table of Contents_

14.3 Operation and Test [Power ON and PLC Running] .................................................................. 132
14.3.1 Self-diagnostic function ............................................................................................................. 132
14.3.2 Test functions ............................................................................................................................ 132
14.3.3 Program modification function................................................................................................... 132
14.4 Maintenance and Periodic Inspection ....................................................................................... 133
14.4.1 Periodic inspection .................................................................................................................... 133
14.4.2 Maintenance - product life of relay contacts............................................................................. 133
14.5 Troubleshooting with LEDs ....................................................................................................... 134
14.5.1 POW LED [on/flashing/off]......................................................................................................... 134
14.5.2 ERR LED [on/flashing/off].......................................................................................................... 134
14.6 Judgment by Error Codes and Representation of Error Codes ................................................ 135
14.6.1 Operation and check by GX Works2 ......................................................................................... 135
14.6.2 Representation of errors............................................................................................................ 136
14.6.3 Error Code List and Action ........................................................................................................ 137
14.7 Troubleshooting ........................................................................................................................ 142
14.7.1 Output does not operate............................................................................................................ 142
14.7.2 24 V DC input does not operate ................................................................................................ 142
14.7.3 Cautions in registering keyword ................................................................................................ 143

**15. Other Extension Devices and Optional Units**
**(External Dimensions and Terminal Arrangement)** **144**

15.1 Special Adapters....................................................................................................................... 144
15.1.1 FX3U-4AD-ADP ......................................................................................................................... 144
15.1.2 FX3U-4DA-ADP ......................................................................................................................... 144
15.1.3 FX3U-3A-ADP............................................................................................................................ 145
15.1.4 FX3U-4AD-PT(W)-ADP ............................................................................................................. 145
15.1.5 FX3U-4AD-PNK-ADP ................................................................................................................ 145
15.1.6 FX3U-4AD-TC-ADP ................................................................................................................... 146
15.1.7 FX3U-232ADP(-MB) .................................................................................................................. 146
15.1.8 FX3U-485ADP(-MB) .................................................................................................................. 147
15.1.9 FX3U-ENET-ADP ...................................................................................................................... 147
15.2 Expansion Board....................................................................................................................... 148
15.2.1 FX3G-4EX-BD ........................................................................................................................... 148
15.2.2 FX3G-2EYT-BD ......................................................................................................................... 148
15.2.3 FX3G-232-BD ............................................................................................................................ 149
15.2.4 FX3G-422-BD ............................................................................................................................ 149
15.2.5 FX3G-485-BD ............................................................................................................................ 150
15.2.6 FX3G-485-BD-RJ....................................................................................................................... 150
15.2.7 FX3G-2AD-BD ........................................................................................................................... 151
15.2.8 FX3G-1DA-BD ........................................................................................................................... 151
15.2.9 FX3G-8AV-BD ........................................................................................................................... 152
15.3 Connector Conversion Adapter................................................................................................. 153
15.3.1 FX3S-CNV-ADP......................................................................................................................... 153
15.4 Interface Module ....................................................................................................................... 153
15.4.1 FX-232AWC-H........................................................................................................................... 153

**16. Display Module (FX3S-5DM)** **154**

16.1 Specifications............................................................................................................................ 154
16.1.1 Applicable PLC.......................................................................................................................... 154
16.1.2 Display Specifications................................................................................................................ 154
16.1.3 External Dimensions and Part Names....................................................................................... 155
16.2 Installation and Removal........................................................................................................... 155
16.2.1 Installation and Removal
(when the expansion board/connector conversion adapter is not used together)...................... 155
16.2.2 Installation and Removal
(when the expansion board/connector conversion adapter is used together)............................ 156
16.3 Summary of Functions .............................................................................................................. 157
16.4 Flowing of the Screen Display................................................................................................... 158

**7**

<!-- page: 14 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Table of Contents_

16.5 Monitor/Test .............................................................................................................................. 159
16.5.1 Relevant devices ....................................................................................................................... 159
16.5.2 Selecting a device ..................................................................................................................... 159
16.5.3 When "Input (X)", "Output (Y)", "Auxiliary relay (M)" or "State (S)" is selected ......................... 160
16.5.4 When "Timer (T)" is selected..................................................................................................... 162
16.5.5 When "Counter (C)" is selected................................................................................................. 164
16.5.6 When "Data register (D)" is selected ......................................................................................... 166
16.6 Time Display and Setting .......................................................................................................... 168
16.7 Error Display ............................................................................................................................. 168
16.8 5DM Control Functions (Restrictions From PLC)...................................................................... 169
16.8.1 System information list .............................................................................................................. 169
16.8.2 System information setting program example ........................................................................... 170
16.9 Specified Device Monitor Function............................................................................................ 170
16.9.1 System information - specified device monitor function ............................................................ 170
16.9.2 Program example1 .................................................................................................................... 171
16.9.3 Program example2 (when monitoring consecutive timers using operation button)................... 172
16.9.4 Program example3 (when monitoring non-consecutive timers using operation buttons).......... 173
16.9.5 Specified device editing function ............................................................................................... 174
16.10 Back light off function.............................................................................................................. 176
16.10.1 System Information - Back light off function ............................................................................ 176
16.11 Display Screen Protect Function............................................................................................. 177
16.11.1 System information - display screen protect function.............................................................. 177
16.11.2 Program example (screen protect function setting)................................................................. 177
16.12 Error display enable/disable.................................................................................................... 177
16.13 Operation Button ON/OFF Information ................................................................................... 178
16.13.1 Various applications ................................................................................................................ 178
16.13.2 System information - operation button ON/OFF information ................................................... 178
16.14 Specifying a Decimal/Hexadecimal Current Value Display Format ........................................ 178

**17. Memory Cassette** **179**

17.1 Outline....................................................................................................................................... 179
17.2 Specifications............................................................................................................................ 179
17.2.1 Electrical specifications ............................................................................................................. 179
17.2.2 Part names and external dimensions ........................................................................................ 179
17.3 Installation................................................................................................................................. 180
17.3.1 Installation (when the expansion board/connector conversion adapter is not used together)... 180
17.3.2 Installation (when the expansion board/connector conversion adapter is used together)......... 181
17.4 Removal.................................................................................................................................... 183
17.4.1 Removal (when the expansion board/connector conversion adapter are not used together) ... 183
17.4.2 Removal (when the expansion board/connector conversion adapter are used together) ......... 184
17.5 Saved Data Content.................................................................................................................. 185
17.6 PROTECT Switch ..................................................................................................................... 186
17.6.1 PROTECT switch setting........................................................................................................... 186
17.6.2 PROTECT switch operation ...................................................................................................... 186
17.6.3 Precautions when setting and using the switch......................................................................... 186
17.7 Memory Cassette <-> PLC (EEPROM Memory) Transfers by Loader Function....................... 187
17.7.1 Writing (WR: FX3G-EEPROM-32L -> PLC)............................................................................... 187
17.7.2 Reading (RD: FX3G-EEPROM-32L <- PLC) ............................................................................. 188
17.8 Memory cassette precautions for use ....................................................................................... 188

**8**

<!-- page: 15 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Table of Contents_

**Appendix A: Special Device List** **189**

Appendix A-1 Special Auxiliary Relay (M8000 to M8511) ........................................................ 189
Appendix A-2 Special Data Register (D8000 to D8511)........................................................... 195
Appendix A-3 Analog expansion boards [M8260 to M8269 and D8260 to D8269] .................. 200

Appendix A-3-1 Special auxiliary relays (M8260 to M8269)................................................................. 200
Appendix A-3-2 Special data registers (D8260 to D8269).................................................................... 200
Appendix A-4 Analog special adapters [M8280 to M8289 and D8280 to D8289]..................... 201

Appendix A-4-1 Special auxiliary relays (M8280 to M8289)................................................................. 201
Appendix A-4-2 Special data registers (D8280 to D8289).................................................................... 202

**Appendix B: Instruction List** **203**

Appendix B-1 Basic Instructions ............................................................................................... 203
Appendix B-2 Step Ladder Instructions .................................................................................... 203
Appendix B-3 Applied Instructions ... in Ascending Order of FNC Number.............................. 204

**Appendix C: Discontinued models** **207**

**Warranty................................................................................................................................. 209**
**Revised History ..................................................................................................................... 210**

**9**

<!-- page: 16 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

#### **Standards**

**Certification of UL, cUL standards**

_Standards_

FX3S series main units, FX3S series interface adapter and FX3U series special adapters supporting UL, cUL
standards are as follows:

**UL, cUL file number: E95239**
**Models: MELSEC FX3S/FX3U series manufactured**

FX3S-MR/ES FX3S-MT/ES FX3S-MT/ESS

FX3S-MR/DS FX3S-MT/DS FX3S-MT/DSS

Where  indicates:10, 14, 20, 30

FX3S-30MR/ES-2AD FX3S-30MT/ES-2AD FX3S-30MT/ESS-2AD

FX3S-CNV-ADP

FX3U-232ADP(-MB) FX3U-485ADP(-MB) FX3U-ENET-ADP

FX3U-4AD-ADP FX3U-4DA-ADP FX3U-3A-ADP FX3U-4AD-PT-ADP

FX3U-4AD-PTW-ADP FX3U-4AD-PNK-ADP FX3U-4AD-TC-ADP

**Compliance with EC directive (CE Marking)**

This product complies with EC directive, however, this document does not guarantee that a mechanical
system including this product will comply with EC directive.
Compliance to EMC directive and LVD directive of the entire mechanical module should be checked by the
user / manufacturer. For more details please contact to the local Mitsubishi Electric sales site.

**Requirement for Compliance with EMC directive**

The following products have shown compliance through direct testing (of the identified standards below) and
design analysis (through the creation of a technical construction file) to the European Directive for
Electromagnetic Compatibility (2014/30/EU) when used as directed by the appropriate documentation.

**10**

<!-- page: 17 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**Type:   Programmable Controller (Open Type Equipment)**

**Models: MELSEC FX3S series, FX3G series, FX3U series manufactured**

from June 1st, 2005 FX3U-232ADP FX3U-485ADP

_Standards_

FX3U-4AD-ADP FX3U-4DA-ADP FX3U-4AD-PT-ADP FX3U-4AD-TC-ADP

from April 1st, 2007 FX3U-232ADP-MB FX3U-485ADP-MB

from December 1st, 2007 FX3U-4AD-PTW-ADP FX3U-4AD-PNK-ADP

from November 1st, 2008 FX3G-232-BD FX3G-422-BD FX3G-485-BD

FX3G-EEPROM-32L

FX3G-2AD-BD FX3G-1DA-BD FX3G-8AV-BD

from June 1st, 2009 FX3U-3A-ADP

from February 1st, 2012 FX3U-ENET-ADP

from March 1st, 2013 FX3S-MR/ES FX3S-MT/ES FX3S-MT/ESS

Where  indicates:10, 14, 20, 30

FX3S-CNV-ADP

from September 1st, 2013 FX3S-MR/DS FX3S-MT/DS FX3S-MT/DSS

Where  indicates:10, 14, 20, 30

FX3S-30MR/ES-2AD FX3S-30MT/ES-2AD FX3S-30MT/ESS-2AD

FX3G-4EX-BD FX3G-2EYT-BD FX3G-485-BD-RJ

from September 1st, 2014 FX3S-5DM

|Standard|Remark|
|---|---|
|EN61131-2: 2007<br>Programmable controllers<br>- Equipment requirements and tests|Compliance with all relevant aspects of the standard.<br>EMI<br>•<br>Radiated Emission<br>•<br>Conducted Emission<br>EMS<br>•<br>Radiated electromagnetic field<br>•<br>Fast transient burst<br>•<br>Electrostatic discharge<br>•<br>High-energy surge<br>•<br>Voltage drops and interruptions<br>•<br>Conducted RF<br>•<br>Power frequency magnetic field|

**Requirement for Compliance with LVD directive**

The following products have shown compliance through direct testing (of the identified standards below) and
design analysis (through the creation of a technical construction file) to the European Directive for Low
Voltage (2014/35/EU) when used as directed by the appropriate documentation.

**Type:   Programmable Controller (Open Type Equipment)**

**Models: MELSEC FX3S series manufactured**

from March 1st, 2013 FX3S-MR/ES FX3S-MT/ES FX3S-MT/ESS

Where  indicates:10, 14, 20, 30

from September 1st, 2013 FX3S-MR/DS

Where  indicates:10, 14, 20, 30

FX3S-30MR/ES-2AD FX3S-30MT/ES-2AD FX3S-30MT/ESS-2AD

For the products above,
PLCs manufactured before April 30th, 2018 are compliant with EN61131-2: 2007,
PLCs manufactured after May 1st, 2018 are compliant with EN61131-2: 2007 and EN61010-2-201: 2013. [*1]

*1. For some models, PLCs manufactured in March, 2018 are compliant with LVD directive successively.

|Standard|Remark|
|---|---|
|EN61131-2: 2007 Programmable controllers<br>- Equipment requirements and tests|The equipment has been assessed as a component for fitting in a suitable<br>control box which meets the requirements of EN61131-2: 2007|
|EN61010-2-201: 2013 Safety of electrical equipment for<br>measurement, control, and test|The equipment has been assessed as a component for fitting in a suitable<br>control box which meets the requirements of EN61010-2-201: 2013|

**11**

<!-- page: 18 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**Caution for compliance with EC Directive**

_Standards_

  - Please use the FX3S Series programmable controllers while installed in conductive shielded control panels
under a general industrial environment.

  - Programmable controllers are open-type devices that must be installed and used within conductive control
panels. Please secure the control panel lid to the control panel (for conduction). Installation within a control
panel greatly affects the safety of the system and aids in shielding noise from the programmable controller.

  - For the control panel, use the product having sufficient strength, fire protectiveness and shielding property
to an installation environment.

  - 24 V DC of the power supply must be supplied from the circuit double/reinforced insulated from the main
power supply (MAINS).

**Caution for compliance with the LVD directive (EN61010-2-201:2013)** **[*1]**

  - To an external connection port other than AC power supply terminal and AC input/output terminal, connect
the circuit separated from a dangerous voltage by a double/reinforced insulation.

  - Between the commons having the adjacent relay output terminals, if an external power supply is higher
than 120 V AC, the insulation is basic.
Therefore, when using 120 V AC or higher external power supply and 30 V DC/AC or lower external power
supply between the adjacent commons, do not handle 30 V DC/AC or lower external power supply as a
touchable part, (When handling 30 V DC/AC or lower external power supply as a touchable part, add a
basic insulation.)

  - Do not wire two or more crimp terminals to one terminal. (If the wiring with two or more wires is needed,
take an appropriate action such as adding an external terminal.)

  - For crimp terminals to be used for the wiring applied with 30 V AC or higher, use the products with
insulating sleeves.

  - Cutoff device such as a breaker or a circuit protector should be installed in accordance with the following
precautions.

    - Use EN60947-1 or EN60947-3 standards.

    - Use CP30-BA 2P 1-MD 0.5A or the cutoff device having the cutoff performance equivalent to CP30-BA
2P 1-MD 0.5A.

    - Place the cutoff device so that it can be operated easily.

    - Specify that the cutoff device is for this equipment.

*1. For the time of compliance with the LVD directive (EN61010-2-201:2013), refer to Requirement for
Compliance with LVD directive.

**Caution for Analog Products in use**

The analog products have been found to be compliant to the European standards in the aforesaid manual
and directive. However, for the very best performance from what are in fact delicate measuring and controlled
output devices, Mitsubishi Electric would like to make the following points;
As analog devices are sensitive by nature, their use should be considered carefully. For users of proprietary
cables (integral with sensors or actuators), these users should follow those manufacturers' installation
requirements.
Mitsubishi Electric recommends that shielded cables be used. If NO other EMC protection is provided, users
may experience temporary loss or accuracy between +10% / -10% in very heavy industrial areas.
However, Mitsubishi Electric suggests that if adequate EMC precautions are followed for the users complete
control system.

    - Sensitive analog cables should not be laid in the same trunking or cable conduit as high voltage cabling.
Where possible, users should run analog cables separately.

    - Good cable shielding should be used. When terminating the shield at Earth - ensure that no earth loops
are accidentally created.

    - When reading analog values, EMC accuracy can be improved by averaging the readings. This can be
achieved either through functions on the analog product or through a user's program in the FX3S Series
PLC main unit.

**12**

<!-- page: 19 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**Compliance with UKCA marking**

_Standards_

The requirements for compliance with the UKCA marking are the same as those with the EC Directive (CE
marking).

**13**

<!-- page: 20 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**14**

_Standards_

**MEMO**

<!-- page: 21 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

#### **1. Introduction**

1 Introduction

_1.1 Introduction of Manuals_

This manual explains the procedures for selecting the system components, main unit specifications and
procedures for installing the main unit, and procedures for operating the display module etc. FX3S PLCs can
make various kinds of control in combination with the main unit functions and many extension devices
(expansion board and special adapters).
The detailed explanation of the sequence instructions, communication control, analog control and positioning
control are given in separate manuals.

 **For information on manual organization, refer to Subsection 1.1.2.**
**1.1** **Introduction of Manuals**

**1.1.1** **Classification of major components in this manual**

1) Main unit (Chapter 1 to Chapter 14)

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

|Division|Outline|Reference|
|---|---|---|
|Introduction of manuals|This chapter contains explanations of the procedures for obtaining the manuals and<br>the abbreviations.|Chapter 1|
|Features and part names|This chapter contains explanations of the product features and the names of the parts.|Chapter 2|
|Introduction of product|This chapter contains explanations of the structures for model names, extension<br>products.|Chapter 3|
|Specifications|This chapter contains explanations of the specifications for power supply and input/<br>output, performance specifications, external dimensions and terminal block layout.|Chapter 4|
|Version information|This chapter contains explanation for upgrading of FX3S PLCs and information for the<br>application of programming tools.|Chapter 5|
|System configuration|Procedure for determining whether or not a system configuration is possible.|Chapter 6|
|Installation|This chapter contains explanations for the panel layout and the procedures for<br>installing with DIN rail or screws.|Chapter 7|
|Power supply wiring|This chapter contains explanations of the procedures for preparing for wiring, power<br>supply wiring and wiring precautions.|Chapter 8|
|Input wiring|This chapter contains explanations of the input wiring and wiring precautions.|Chapter 9|
|High-speed counter|This chapter contains explanations of the procedures for using the high-speed counter<br>examples of programming.|Chapter 10|
|Built-in analog|This chapter contains explanations of the procedures for using the built-in variable<br>analog potentiometer and the built-in analog input and programming examples.|Chapter 11|
|Output wiring|This chapter contains explanations for the output wiring and wiring precautions.|Chapter 12|
|Examples of wiring for each use|This chapter contains explanations of the procedures for wiring input/output devices<br>for main uses.|Chapter 13|
|Test operation, adjustment,<br>maintenance and error check|This chapter contains explanations of the procedures for test operation and<br>adjustment, maintenance and error check items and measures to be taken upon<br>occurrence of error.|Chapter 14|

2) Extension devices (Chapter 15)

|Division|Outline|Reference|
|---|---|---|
|Extension products for special<br>functions, such as communication<br>control and analog.|This chapter contains explanations for the external dimensions and terminal layout<br>(For details, refer to the manual for each extension device).|Chapter 15|

3) Optional products (Chapter 16 to Chapter17)

|Division|Outline|Reference|
|---|---|---|
|Display module|This chapter contains explanation of the specifications, external dimensions, mounting<br>procedures and operating procedures for display modules (FX3S-5DM).|Chapter 16|
|Memory cassette|This chapter contains explanations of the specifications for the memory cassette and<br>the installation procedures.|Chapter 17|

4) Others (Appendix A to Appendix C)

|Division|Outline|Reference|
|---|---|---|
|List of special devices|This chapter contains an explanation list of the special auxiliary relays (M8000 to<br>M8511) and special data registers (D8000 to D8511).<br>(For details, refer to the programming manual.)|Appendix A|
|List of instructions|This chapter contains an explanation list of the basic instructions and applied<br>instructions. (For details, refer to the programming manual.)|Appendix B|
|List of discontinued models|The discontinued MELSEC-F Series PLC models and programming tools described in<br>this manual.|Appendix C|

**15**

<!-- page: 22 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**1.1.2** **Manual organization and position of this manual**

1 Introduction

_1.1 Introduction of Manuals_

This manual describes detail on the hardware, including the system configuration, installation and wiring. The
instructions, communication control, analog control and positioning control are explained in separate
manuals. Refer to the manuals as needed.

**FX3S Series**

Main unit

Built-in functions

- Sequence instructions

- High-speed counter

- PID instruction

- Positioning instructions

- Built-in analog

Manual for each use (separate volume)

Refer to the manual for each purpose of use.

User's Manual - Hardware Edition
JY997D48601 (Model: FX3S-HW-E)

**This manual**

Details of hardware, including
input/output specifications, wiring,
installation and maintenance of PLC
main unit

              - Analog

             - Communication

Manuals supplied with product

Each product comes with the installation manual or
the User's Manual.

Installation manual

The part names, installation procedures and
specifications are shown.
As for the functions and program examples, refer to
the separate User's Manual - ���Edition).

User's manual

The procedures for wiring and installing, specifications
and functions are explained.

To use some products, separate manuals may be necessary.

**16**

Programming Manual - Basic & Applied Instruction
JY997D16601 (Model: FX-P3-E)

Details of sequence program,
including basic and applied
instructions and various devices

The manuals for FX3S Series will be
available in or after May, 2013.

FX
separate

manual

For details on structured programming,
refer to the following manual.

MELSEC-Q/L/F Structured
Programming Manual (Fundamentals)
SH-080782 (Model: Q/FX-KP-KI-E)
FXCPU Structured Programming
Manual [Device & Common]
JY997D26001 (Model: FX-KP-DK-E)
FXCPU Structured Programming
Manual [Basic & Applied instruction]
JY997D34701 (Model: FX-KP-SM-E)
FXCPU Structured Programming
Manual [Application Functions]
JY997D34801 (Model: FX-KP-OK-E)

User's Manual - Data Communication Edition
JY997D16901 (Model: FX-U-COMMU-E)

FX
separate

manual

Details of N:N Network, parallel link,
computer link, non-protocol
communication and programming
communication

The manuals for FX3S Series will be
available in or after May, 2013.

User's Manual - Analog Control Edition
JY997D16701 (Model: FX3U-U-ANALOG-E)

FX3S/FX3G/FX3GC/

Details of analog expansion boards
and analog special adapters

FX3U/FX3UC
separate manual The manuals for FX3S Series will be
available in or after May, 2013.

User's Manual - Positioning Control Edition
JY997D16801 (Model: FX3U-U-POS-E)

Details of wiring, instructions and
operations of positioning functions in
PLC main unit

The manuals for FX3S Series will be
available in or after May, 2013.

<!-- page: 23 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**1.1.3** **List of manuals**

1 Introduction

_1.1 Introduction of Manuals_

FX3S Series PLC main units supplied only with the hardware manual.
For the details of the hardware of FX3S Series, refer to this manual.
For instructions for programming and hardware information on special function devices, refer to the relevant
manuals.

: Indispensable manuals

: Manuals necessary for some purposes
: Manuals with separate volumes for details

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

 **FX3S PLC main unit**

||Supplied<br>with<br>product|FX3S Series Hardware Manual|JY997D48301|Extractions of descriptions of input/output specifications,<br>wiring and installation of FX3S Series PLC main unit from<br>FX3S Series User's Manual - Hardware Edition.<br>For the detailed explanation, refer to this manual.|-|
|---|---|---|---|---|---|
||Supplied<br>with<br>product|FX3S-30M/E-2AD<br>Hardware Manual|JY997D51701|Extractions of descriptions of input/output specifications,<br>wiring and installation of FX3S-30M/E-2AD PLC main<br>unit from FX3S Series User's Manual - Hardware Edition.<br>For the detailed explanation, refer to this manual.|-|
||Additional<br>Manual|FX3S Series User's Manual<br>- Hardware Edition (this manual)|JY997D48601|Details of hardware of FX3S Series PLC main unit,<br>including input/output specifications, wiring, installation<br>and maintenance.|09R535|

 **Programming**

||Additional<br>Manual|FX3S/FX3G/FX3GC/FX3U/FX3UC<br>Series Programming Manual -<br>Basic & Applied Instruction Edition|JY997D16601|Details of sequence programming for FX3S Series,<br>including explanation for basic instructions, applied<br>instructions and various devices.|09R517|
|---|---|---|---|---|---|
||Additional<br>Manual|MELSEC-Q/L/F<br>Structured Programming Manual<br>(Fundamentals)|SH-080782|Programming methods, specifications, functions, etc.<br>required to create structured programs.|13JW06|
||Additional<br>Manual|FX CPU<br>Structured Programming Manual<br>[Device & Common]|JY997D26001|Devices, parameters, etc. provided in structured projects<br>of GX Works2.|09R925|
||Additional<br>Manual|FX CPU<br>Structured Programming Manual<br>[Basic & Applied Instruction]|JY997D34701|Sequence instructions provided in structured projects of<br>GX Works2.|09R926|
||Additional<br>Manual|FX CPU<br>Structured Programming Manual<br>[Application Functions]|JY997D34801|Application functions provided in structured projects of<br>GX Works2.|09R927|

**Manuals for communication control**

 **Common**

||Additional<br>Manual|FX Series User's Manual<br>- Data Communication Edition|JY997D16901|Details of N:N Network, parallel link, computer link and<br>non-protocol communication (RS instruction and RS2<br>instruction).|09R715|
|---|---|---|---|---|---|
||Additional<br>Manual|FX3S/FX3G/FX3GC/FX3U/FX3UC<br>Series User's Manual<br>- MODBUS Serial Communication<br>Edition|JY997D26201|Details on MODBUS serial communication in FX3S/FX3G/<br>FX3GC/FX3U/FX3UC PLCs.|09R626|

 **Ethernet**
When using each product, refer also to the User's Manual - Hardware Edition for the PLC main unit to be installed.

||Supplied<br>with<br>product|FX3U-ENET-ADP<br>Installation Manual|JY997D47401|Describes installation and specifications for the FX3U-<br>ENET-ADP Ethernet communication special adapter<br>extracted from the FX3U-ENET-ADP User's Manual.<br>When using, refer to FX3U-ENET-ADP User's Manual.|-|
|---|---|---|---|---|---|
||Additional<br>Manual|FX3U-ENET-ADP<br>User's Manual|JY997D45801|Describes FX3U-ENET-ADP Ethernet communication<br>special adapter details.|09R725|

**17**

<!-- page: 24 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

1 Introduction

_1.1 Introduction of Manuals_

 **RS-232C/RS-422/RS-485**
When using each product, refer also to the User's Manual - Hardware Edition for the PLC main unit to be installed and FX Series User's
Manual - Data Communication Edition. For the MODBUS communication, refer to the FX3S/FX3G/FX3GC/FX3U/FX3UC Series User's
Manual - MODBUS Serial Communication Edition.

||Supplied<br>with<br>product|FX3G-232-BD<br>Installation Manual|JY997D32001|Procedures for handling the RS-232C communication<br>special adapter.|-|
|---|---|---|---|---|---|
||Supplied<br>with<br>product|FX3U-232ADP-MB<br>Installation Manual|JY997D26401|Procedures for handling the RS-232C communication<br>special adapter.|-|
||Supplied<br>with<br>product|FX3U-232ADP<br>Installation Manual|JY997D13701|Procedures for handling the RS-232C communication<br>special adapter.|-|
||Supplied<br>with<br>product|FX3G-422-BD<br>Installation Manual|JY997D32101|Procedures for handling the RS-422 communication<br>expansion board.|-|
||Supplied<br>with<br>product|FX3G-485-BD<br>Installation Manual|JY997D32201|Procedures for handling the RS-485 communication<br>expansion board.|-|
||Supplied<br>with<br>product|FX3G-485-BD-RJ<br>Installation Manual|JY997D51501|Procedures for handling the RS-485 communication<br>expansion board.|-|
||Supplied<br>with<br>product|FX3U-485ADP-MB<br>Installation Manual|JY997D26301|Procedures for handling the RS-485 communication<br>special adapter.|-|
||Supplied<br>with<br>product|FX3U-485ADP<br>Installation Manual|JY997D13801|Procedures for handling the RS-485 communication<br>special adapter.|-|
||Supplied<br>with<br>product|FX-485PC-IF<br>Hardware Manual|JY992D81801|Procedures for handling the RS-232C/RS-485 conversion<br>interface.|-|
|**Manuals for analog/temperature control**||||||

 **Common**

 **Analog input and temperature input**
When using each product, refer to the User's Manual - Hardware Edition for the PLC main unit to be installed and FX3S/FX3G/FX3GC/
FX3U/FX3UC Series User's Manual - Analog Control Edition.

||Supplied<br>with<br>product|FX3G-2AD-BD<br>Installation Manual|JY997D33501|Procedures for handling the 2-ch analog input expansion<br>board.|-|
|---|---|---|---|---|---|
||Supplied<br>with<br>product|FX3U-4AD-ADP<br>User's Manual|JY997D13901|Procedures for handling the 4-ch analog input special<br>adapter.|-|
||Supplied<br>with<br>product|FX3U-4AD-PT-ADP<br>User's Manual|JY997D14701|Procedures for handling the 4-ch Pt100 temperature<br>sensor input special adapter.|-|
||Supplied<br>with<br>product|FX3U-4AD-PTW-ADP<br>User's Manual|JY997D29101|Procedures for handling the 4-ch Pt100 temperature<br>sensor input special adapter.|-|
||Supplied<br>with<br>product|FX3U-4AD-PNK-ADP<br>User's Manual|JY997D29201|Procedures<br>for<br>handling<br>the<br>4-ch<br>Pt1000/Ni1000<br>temperature sensor input special adapter.|-|
||Supplied<br>with<br>product|FX3U-4AD-TC-ADP<br>User's Manual|JY997D14801|Procedures for handling the 4-ch thermocouple input<br>special adapter.|-|

**18**

<!-- page: 25 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

1 Introduction

_1.1 Introduction of Manuals_

 **Analog output**
When using each product, refer to the User's Manual - Hardware Edition for the PLC main unit to be installed and FX3S/FX3G/FX3GC/
FX3U/FX3UC Series User's Manual - Analog Control Edition.

||Supplied<br>with<br>product|FX3G-1DA-BD<br>Installation Manual|JY997D33601|Procedures for handling the 1-ch analog output expansion<br>board.|-|
|---|---|---|---|---|---|
||Supplied<br>with<br>product|FX3U-4DA-ADP<br>User's Manual|JY997D14001|Procedures for handling the 4-ch analog output special<br>adapter.|-|

 **Analog input/output**
When using each product, refer to the User's Manual - Hardware Edition for the PLC main unit to be installed and FX3S/FX3G/FX3GC/
FX3U/FX3UC Series User's Manual - Analog Control Edition.

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

 **Common**

**Manuals for FX-30P**

||Supplied<br>with<br>product|FX-30P<br>Installation Manual|JY997D34201|Describes FX-30P specification extracted from the FX-<br>30P Operation manual.<br>For details, refer to FX-30P Operation manual.|-|
|---|---|---|---|---|---|
||Additional<br>Manual|FX-30P<br>Operation Manual|JY997D34401|Describes Handy Programming Panel FX-30P details.|09R924|

**Other manuals**

When using each product, refer also to the User's Manual - Hardware Edition for the PLC main unit to be installed.

 **Input extension**

 **Output extension**

 **Variable analog potentiometers**

 **Connector conversion**

 **Display module**

 **Memory cassette**

**19**

<!-- page: 26 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

1 Introduction

_1.2 Generic Names and Abbreviations Used in Manuals_

**1.2** **Generic Names and Abbreviations Used in Manuals**

**Abbreviation/generic name** **Description**

**PLCs**

|FX3S Series|Generic name for FX3S Series PLCs|
|---|---|
|FX3G Series|Generic name for FX3G Series PLCs|
|FX3U Series|Generic name for FX3U Series PLCs|
|FX3S PLCs or main units|Abbreviation of FX3S Series PLC main units|
|Expansion boards|Generic name for the following models<br>FX3G-4EX-BD, FX3G-2EYT-BD, FX3G-232-BD, FX3G-422-BD, FX3G-485-BD, FX3G-485-BD-RJ,<br>FX3G-2AD-BD, FX3G-1DA-BD, FX3G-8AV-BD|
|Special adapters|Generic name for communication special adapters and analog special adapters|
|Communication special<br>adapters|Generic name for the following models<br>FX3U-232ADP(-MB), FX3U-485ADP(-MB), FX3U-ENET-ADP|
|Analog special adapters|Generic name for the following models<br>FX3U-4AD-ADP, FX3U-4DA-ADP, FX3U-3A-ADP, FX3U-4AD-PT-ADP, FX3U-4AD-PTW-ADP,<br>FX3U-4AD-PNK-ADP, FX3U-4AD-TC-ADP|
|Display module|Generic name for the following model<br>FX3S-5DM|
|Memory cassettes|Generic name for the following model<br>FX3G-EEPROM-32L|
|Peripheral devices|Generic name for programming software, handy programming panel (HPP) and indicator|
|Programming tool|Generic name for programming software and handy programming panel (HPP)|
|Programming software|Generic name for GX Works2 and GX Developer|
|GX Works2|Abbreviation of programming software package SWDNC-GXW2-E|
|GX Developer|Abbreviation of programming software package SWD5C-GPPW-E|
|Handy programming panels<br>(HPP)|Generic name for the following model<br>FX-30P|
|RS-232C/RS-422 converters|Generic name for the following model<br>FX-232AWC-H|
|RS-232C/RS-485 converters|Abbreviation of FX-485PC-IF|

**Indicators**

|GOT1000 Series|Generic name for GT16, GT15, GT14, GT11 and GT10|
|---|---|
|GOT-900 Series|Generic name for GOT-A900 Series and GOT-F900 Series|
|GOT-A900 Series|Generic name for GOT-A900 Series|
|GOT-F900 Series|Generic name for GOT-F900 Series|

**Manuals**

|FX3S Hardware Edition|Abbreviation of FX3S Series User's Manual - Hardware Edition|
|---|---|
|Programming manual|Abbreviation of FX3S/FX3G/FX3GC/FX3U/FX3UC Series Programming Manual<br>- Basic & Applied Instruction Edition|
|Data Communication Edition|Abbreviation of FX Series User's Manual - Data Communication Edition|
|MODBUS Serial<br>Communication Edition|Abbreviation of FX3S/FX3G/FX3GC/FX3U/FX3UC Series User's Manual<br>- MODBUS Serial Communication Edition|
|Analog Control Edition|Abbreviation of FX3S/FX3G/FX3GC/FX3U/FX3UC Series User's Manual - Analog Control Edition|
|Positioning Control Edition|Abbreviation of FX3S/FX3G/FX3GC/FX3U/FX3UCSeries User's Manual - Positioning Control Edition|
|ENET-ADP User's Manual|Abbreviation of FX3U-ENET-ADP User's Manual|

**20**

<!-- page: 27 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

#### **2. Features and Part Names**

**2.1** **Major Features**

**1.** **Basic functions**

**[Up to 30 input/output points]**
Main units are available in models of 10, 14, 20
and 30 total input/output points.

**[Memory capacity]**
The PLC has a 16 K-step EEPROM memory.
(Program capacity is 4 K-steps.)

**[Built-in USB port]**
The PLC has a built-in USB port for the
programming communication function to enable
high-speed communication at 12 Mbps.

**[Built-in RUN/STOP switch]**
The PLC can be started and stopped with the
built-in switch.
RUN and STOP commands can be given to the
PLC through a general-purpose input terminal or
peripheral device.

**[Built-in Variable analog potentiometers]**
(except FX3S-30M  /E  -2AD)
The PLC has two built-in variable analog
potentiometers available for adjusting the timer
set time.
Up to 8 points can be added by using the
optional analog potentiometer expansion board.

**[Built-in analog inputs]**
(only FX3S-30M  /E  -2AD)
The PLC has two built-in analog inputs available
for voltage input.
Additional analog input points can be added by
using an optional expansion board or special
adapter.

**[Writing during RUN]**
The programming software for personal
computer enables you to modify the program
while the PLC is running.

**[Built-in clock function]**
The PLC has a clock function to control the time.

**[Programming tool]**
Use a version of a programming tool supporting
the FX3S.

 **Refer to Chapter 5.**

**[Remote debugging of program]**
Programming software enables you to remotely
transfer programs and monitor PLC operation
through a modem connected to the RS-232C
expansion board or the RS-232C communication
special adapter.

|Input terminal|Signal ON/OFF width|
|---|---|
|X000, X001|10s|
|X002 to X005|50s|

|Instruction|Description|
|---|---|
|DSZR|Mechanical zero return instruction with<br>DOG search function.|
|ABS|Instruction to read the current value from<br>our servo amplifier with absolute position<br>(ABS) detecting function.|
|DRVI|Positioning (relative positioning) to specify<br>the movement from the current position.|
|DRVA|Positioning<br>(absolute<br>positioning)<br>to<br>specify the target position based on the<br>current value 0.|
|PLSV|Instruction to change the pulse train output<br>frequency.|

 **Refer to Positioning Control Edition.**

**21**

2 Features and Part Names

_2.1 Major Features_

**2.** **Input/output high-speed processing**
**functions of main unit**

**[High-speed counter function]**

   - 1-phase 60 kHz × 2 points + 10 kHz × 4 points

   - 2-phase 30 kHz × 1 points + 5 kHz × 1 point
 **Refer to Chapter 10 and Programming Manual.**

**[Pulse catch function]**
Signals with short ON width or OFF width can be
captured without a complicated program.
 **Refer to Chapter 9 and Programming Manual.**

**[Input interruption function]**
The PLC can process interruption routines with
higher priority using external signals whose
minimum ON duration or OFF duration is 10 s
(X000, X001) or 50 s (X002 to X005).
(The timer interruption function is also provided.)
 **Refer to Chapter 9 and Programming Manual.**

**[Pulse output function]**
When output terminals in the transistor output
type main unit are used, pulses of up to 100 kHz
can be output simultaneously to 2 axes (Y000
and Y001).
Using a number of instructions programming is
simplified.

 **Refer to Positioning Control Edition.**

**[Various positioning instructions]**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

<!-- page: 28 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**3.** **Display functions (display module)**
**(Supported in Ver. 1.20 or later)**
FX3S-5DM Display Module (option) can be
installed on the PLC.

**[Monitor/test function]**
Devices can be monitored and tested by
operating the buttons on the display module.
The button operations can be inhibited by the
user program.

**[Other functions]**
On the display module, you can set the time and
display error codes.

 **Refer to Chapter 16.**

2 Features and Part Names

_2.1 Major Features_

**5.** **Analog functions**
The expansion board and special adapter for
each analog function are connected.

 **Refer to Analog Control Edition.**

**[Kinds of analog functions]**

  - Voltage/current input

  - Voltage/current output

  - Temperature sensor input (thermocouple and
platinum resistance thermometer sensor)

**4.** **Communication and network functions**
The expansion board and special adapter for
each communication function can be connected.

 **Refer to Data Communication Edition.**

 **Refer to MODBUS Serial**

**Communication Edition.**
 **Refer to ENET-ADP User's Manual.**

**[Kinds of communication functions]**

- Programming communication
(RS-232C/RS-422/USB)

- N:N Network

- Parallel link

- Computer link

- Inverter communication

- Non-protocol communication
(RS-232C/RS-485)

- MODBUS communication

- Ethernet

**22**

<!-- page: 29 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**2.2** **Names and Functions of Parts**

**2.2.1** **Front Panel**

**Factory default configuration (standard)**

[3]

[2]

[1]

[4]

[5]

[6]

[7]

2 Features and Part Names

_2.2 Names and Functions of Parts_

[10] [9] [8]

**[1]** **Top cover** Mount the expansion board, display module and memory cassette under this cover.

**[2]** **Terminal names** The signal names for power supply, input and output terminals are shown.

shows a function grounding terminal.

**[3]** **Terminal block covers** The covers can be opened for wiring.
Keep the covers closed while the PLC is running (the unit power is on).

**[4]** **Input display LEDs (red)** When an input terminal (X000 or more) is turned on, the corresponding LED lights.

**[5]** **Peripheral device connecting**

**connector cover**

The peripheral device connector, variable analog potentiometers, analog inputs and RUN/
STOP switch are located under this cover.

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

**[6]** **Operation status display LEDs** The operation status of the PLC can be checked with the LEDs.
The LEDs turn off, light and flash according to the following table.

 **For details on the operation status, refer to Section 14.5.**

|LED name|Display c|olor Description|
|---|---|---|
|POW|Green|ON while power is on the PLC.|
|RUN|Green|ON while the PLC is running.|
|ERR|Red|Flashing when a program error occurs.|
|ERR|Red|Lights when a CPU error occurs.|

**[7]** **Output display LEDs (red)** When an output terminal (Y000 or more) is turned on, the corresponding LED lights.

**[8]** **The year and month of production** The year and month of production of the main unit is indicated.

 **For details on the year and month of production,**

**refer to Subsection 5.1.1.**

**[9]** **Model name (abbreviation)** The model name of the main unit is indicated.
Check the nameplate on the right side for the model name.

**[10]** **DIN rail mounting hooks** The main unit can be installed on DIN46277 rail (35 mm (1.38") wide).

**23**

<!-- page: 30 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**When the top covers are open**

[1]

[2]

2 Features and Part Names

_2.2 Names and Functions of Parts_

[4]

||□<br>[In the case of FX3S-30M /|
|---|---|
|[3]|[In the case of FX3S-30|

[7]

**[1]** **Optional equipment connector** These holes are designed to secure the expansion board, display module and memory
cassette with screws.

**[2]** **RUN/STOP switch** To stop writing (batch) of the sequence program or operation, set the switch to STOP (slide
it downward).
To start operation (run the machine), set it to RUN (slide it upward).

**[3]** **Variable analog potentiometers**

**(except FX3S-30M**  **/E**  **-2AD)**

**[4]** **Analog input terminal block**

**(only FX3S-30M**  **/E**  **-2AD)**

**[5]** **Peripheral device connecting**

**connector (USB)**

**[6]** **Peripheral device connecting**

**connector (RS-422)**

**[7]** **Optional equipment connecting**

**screw holes (2 places)**

Two variable analog potentiometers are built in.
Upper side: VR1, Lower side: VR2

Two analog inputs are built in.
These terminals are for wiring the analog inputs.

Connect a programming tool (PC) to program a sequence.

 **For details on applicable peripheral devices, refer to Chapter 5.**

Connect a programming tool to program a sequence.

 **For details on applicable peripheral devices, refer to Chapter 5.**

These holes are designed to secure the expansion board and memory cassette with screws.

**When the terminal block covers are open**

[1] [2]

[5] [4] [3]

**[1]** **Power supply terminals** Connect the power supply to the main unit.

**[2]** **Input (X) terminals** Wire switches and sensors to the terminals.

**[3]** **Output (Y) terminals** Wire loads (contactors, solenoid valves, etc.) to be driven to the terminals.

**[4]** **Terminal cover** A protective terminal cover (refer to the following drawing) is fitted to the lower stage of each
terminal block.
The cover prevents fingers from touching terminals, thereby improving safety.

**[5]** **Service power supply terminals**

**(only AC power type)**

Wire sensors or other external equipment to these terminals when the service power supply
(24 V DC) is used for such equipment.

**24**

<!-- page: 31 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**2.2.2** **Sides**

[AC Power Type]

Left side Right side

[1]

[DC power type]

2 Features and Part Names

_2.2 Names and Functions of Parts_

[2]

[3]

[4]

[5]

[3]

[4]

[5]

Left side

[1]

**[1]** **Connector conversion adapter**

**connecting screw holes (2 places)**

**[2]** **Analog input terminal block**

**(only FX3S-30M**  **/E**  **-2AD)**

These holes are designed to secure the connector conversion adapter with screws.

Two analog inputs are built in.
These terminals are for wiring the analog inputs.

Right side

**[3]** **Label of authenticity** The label of authenticity is affixed to the right side of the product and indicates that the
product is genuine.
Product without the label or nameplate is not covered by the warranty.

**[4]** **Nameplate** The product model name, serial number and power supply specifications are shown.

 **For details on the manufacturer's serial number,**

**refer to Subsection 5.1.1.**

is a mark that instructs to use the cable with an appropriate temperature rating (80°C or
more) for wiring.

**[5]** **DIN rail mounting groove** The unit can be installed on DIN46277 rail (35 mm (1.38") wide).

**25**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

<!-- page: 32 -->
3 Introduction of Products
26
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
3.1 List of Products and Interpretation of Model Names
3.
Introduction of Products
3.1
List of Products and Interpretation of Model Names
The following system configuration is classified into product groups A to F in the product introduction sections
given below.
Analog
Communication
Analog volume
Analog
Output
Input
Communication
Input/output
• FX3U-4AD-ADP
• FX3U-4DA-ADP
• FX3U-3A-ADP
• FX3U-4AD-PT-ADP
• FX3U-4AD-PTW-ADP
• FX3U-4AD-PNK-ADP
• FX3U-4AD-TC-ADP
• FX3S-CNV-ADP
• FX3U-232ADP (-MB)
• FX3U-485ADP (-MB)
• FX3U-ENET-ADP
• FX3S-10MR/ES
• FX3S-14MR/ES
• FX3S-20MR/ES
• FX3S-30MR/ES
• FX3S-30MR/ES-2AD
• FX3S-10MR/DS
• FX3S-14MR/DS
• FX3S-20MR/DS
• FX3S-30MR/DS
• FX3S-10MT/ES(S)
• FX3S-14MT/ES(S)
• FX3S-20MT/ES(S)
• FX3S-30MT/ES(S)
• FX3S-30MT/ES(S)-2AD
• FX3S-10MT/DS(S)
• FX3S-14MT/DS(S)
• FX3S-20MT/DS(S)
• FX3S-30MT/DS(S)
Special adapters
D
Expansion boards
B
Main unit
A
Connector conversion adapter
C
• FX3G-4EX-BD
• FX3G-2EYT-BD
• FX3G-8AV-BD
• FX3G-232-BD
• FX3G-422-BD
• FX3G-485-BD
• FX3G-485-BD-RJ
• FX3G-2AD-BD
• FX3G-1DA-BD
• FX3S-5DM
Display module
E
• FX3G-EEPROM-32L
Memory cassette
F

<!-- page: 33 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**3.1.1** **Main units**

3 Introduction of Products

_3.1 List of Products and Interpretation of Model Names_

###### **A**

The main unit incorporates a CPU, memory, input and output terminals and power supply.
To establish a system, at least one main unit is necessary.
### FX3S M Incorporating power supply •

CPU • memory • input/output

Total number of Main unit
input and output points

- R/ES(-2AD) : AC power supply/24 V DC (sink/source) input/Relay output

- T/ES(-2AD) : AC power supply/24 V DC (sink/source) input/Transistor (sink) output

- T/ESS(-2AD): AC power supply/24 V DC (sink/source) input/Transistor (source) output

- R/DS : DC power supply/24 V DC (sink/source) input/Relay output

- T/DS : DC power supply/24 V DC (sink/source) input/Transistor (sink) output

- T/DSS : DC power supply/24 V DC (sink/source) input/Transistor (source) output

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

|Model name|Number of input/output points|||Input type|Output type|Connection<br>form|
|---|---|---|---|---|---|---|
|**Model name**|**Total**<br>**number of**<br>**points**|**Number of**<br>**input**<br>**points**|**Number of**<br>**output**<br>**points**||||

**AC power supply common to 24 V DC sink and source input**

|10|6|4|24 V DC (sink/source)|Relay|
|---|---|---|---|---|
|10|6|4|24 V DC (sink/source)|Transistor (sink)|
|10|6|4|24 V DC (sink/source)|Transistor (source)|
|14|8|6|24 V DC (sink/source)|Relay|
|14|8|6|24 V DC (sink/source)|Transistor (sink)|
|14|8|6|24 V DC (sink/source)|Transistor (source)|
|20|12|8|24 V DC (sink/source)|Relay|
|20|12|8|24 V DC (sink/source)|Transistor (sink)|
|20|12|8|24 V DC (sink/source)|Transistor (source)|
|30|16|14|24 V DC (sink/source)|Relay|
|30|16|14|24 V DC (sink/source)|Transistor (sink)|
|30|16|14|24 V DC (sink/source)|Transistor (source)|
|30|16|14|24 V DC (sink/source)|Relay|
|30|16|14|24 V DC (sink/source)|Transistor (sink)|

FX3S-30MT/ESS-2AD 30 16 14 24 V DC (sink/source) Transistor (source) Terminal block

**DC power supply common to 24 V DC sink and source input**

|FX3S-10MR/DS|10|6|4|24 V DC (sink/source)|Relay|Terminal block|
|---|---|---|---|---|---|---|
|FX3S-10MT/DS|10|6|4|24 V DC (sink/source)|Transistor (sink)|Terminal block|
|FX3S-10MT/DSS|10|6|4|24 V DC (sink/source)|Transistor (source)|Terminal block|
|FX3S-14MR/DS|14|8|6|24 V DC (sink/source)|Relay|Terminal block|
|FX3S-14MT/DS|14|8|6|24 V DC (sink/source)|Transistor (sink)|Terminal block|
|FX3S-14MT/DSS|14|8|6|24 V DC (sink/source)|Transistor (source)|Terminal block|
|FX3S-20MR/DS|20|12|8|24 V DC (sink/source)|Relay|Terminal block|
|FX3S-20MT/DS|20|12|8|24 V DC (sink/source)|Transistor (sink)|Terminal block|
|FX3S-20MT/DSS|20|12|8|24 V DC (sink/source)|Transistor (source)|Terminal block|
|FX3S-30MR/DS|30|16|14|24 V DC (sink/source)|Relay|Terminal block|
|FX3S-30MT/DS|30|16|14|24 V DC (sink/source)|Transistor (sink)|Terminal block|
|FX3S-30MT/DSS|30|16|14|24 V DC (sink/source)|Transistor (source)|Terminal block|

**27**

<!-- page: 34 -->
FX3S Series Programmable Controllers 3 Introduction of Products
User's Manual - Hardware Edition _3.1 List of Products and Interpretation of Model Names_

**3.1.2** **Expansion boards**

###### **B**

|Model name|Description|
|---|---|
|FX3G-4EX-BD*1|4 points general-purpose input|
|FX3G-2EYT-BD*1|2 points transistor output|
|FX3G-232-BD|For RS-232C communication|
|FX3G-422-BD|For RS-422 communication|
|FX3G-485-BD|For RS-485 communication (European type)|
|FX3G-485-BD-RJ|For RS-485 communication (RJ45 connector)|
|FX3G-8AV-BD|For 8-ch analog volume|
|FX3G-2AD-BD|2-ch voltage/current input|
|FX3G-1DA-BD|1-ch voltage/current output|

*1. Supported in FX3S PLC Ver. 1.10 or later.

**3.1.3** **Connector conversion adapter**

###### **C**

|Model name|Description|
|---|---|
|FX3S-CNV-ADP|Special adapter connection conversion adapter|

**3.1.4** **Special adapters**

###### **D**

|Model name|Description|
|---|---|
|FX3U-232ADP(-MB)|For RS-232C communication|
|FX3U-485ADP(-MB)|For RS-485 communication|
|FX3U-ENET-ADP*1|For Ethernet communication|
|FX3U-4AD-ADP|4-ch voltage/current input|
|FX3U-4DA-ADP|4-ch voltage/current output|
|FX3U-3A-ADP|2-ch voltage/current input 1-ch voltage/current output|
|FX3U-4AD-PT-ADP|4-ch platinum resistance thermometer sensor input (-50 to +250C)|
|FX3U-4AD-PTW-ADP|4-ch platinum resistance thermometer sensor input (-100 to +600C)|
|FX3U-4AD-PNK-ADP|4-ch Pt1000/Ni1000 resistance thermometer sensor input|
|FX3U-4AD-TC-ADP|4-ch thermocouple (K, J type) temperature sensor input|

*1. The FX3U-ENET-ADP Ver. 1.20 or later is applicable to the FX3S PLC.

**3.1.5** **Display module**

###### **E**

|Model name|Description|
|---|---|
|FX3S-5DM*1|Display module that can be installed on FX3S Series main unit|

*1. Supported in FX3S PLC Ver. 1.20 or later.

**3.1.6** **Memory cassette**

###### **F**

|Model name|Description|
|---|---|
|FX3G-EEPROM-32L|32k-step EEPROM memory (with transfer switch)<br>The FX3S Series PLC can hold 16,000 steps of memory, but user program capacity is limited to 4,000 steps.|

**28**

<!-- page: 35 -->
FX3S Series Programmable Controllers 3 Introduction of Products
User's Manual - Hardware Edition _3.2 Connector Types and Cables for Program Communication_
#### **1**

**3.2** **Connector Types and Cables for Program Communication**

RS-232C/RS-422 cable
Connection cabling
Connection cabling for

Peripheral device connector

extension device
#### **2**

FX-232AWC-H

**6**

RS-232C **1** 2 RS-422

**1**

FX-30P

**7** **8** **9**
#### 3 FX-20P-CAB0 3

**2**

USB **4**

**3**
#### **4**

Special adapter **4** FX3U-232ADP(-MB) **6** FX3S-CNV-ADP

RS-232C **5**

**1**

#### Expansion board 5

**4** FX3G-232-BD

RS-232C **5**

**1**

FX-232AWC-H

**5** FX3G-422-BD

RS-232C **1** **2** RS-422
#### **6**

FX-30P

**2**

**3** FX-20P-CAB0

#### **No. Shape of connector or combination with cable No. Shape of connector or combination with cable 7**

**2** "FX-422CAB0" + **1** "F2-232CAB-1" FX3G-232-BD D-SUB 9 Pin [RS-232C]
#### + "FX-232AWC-H" 4 FX3U-232ADP(-MB) D-SUB 9 Pin [RS-232C]

D-SUB 9 Pin

**5** FX-232CAB-1 FX3G-422-BD MINI DIN 8 Pin [RS-422]
#### **5** 2 "FX-422CAB0" + 1 "F2-232CAB-2" FX3S-CNV-ADP 8 + "FX-232AWC-H" 6

Half pitch 14 Pin
#### **1**

**5** FX-232CAB-2 Expansion board connector
#### **7**

**2** "FX-422CAB0" + **1** "F2-232CAB" Peripheral device connector [RS-422]
#### + "FX-232AWC-H" 8 MINI DIN 8 Pin D-SUB 25 Pin 9

Peripheral device connector [USB]
#### 5 F2-232CAB-1 9 Mini-B connector [USB 2.0]

FX-30P MINI DIN
#### 2 8 Pin [RS-422] 3 FX-20P-CAB0

USB A connector **4** USB cable
#### 3  Refer to Subsection 3.2.2. 10

**29**

<!-- page: 36 -->
FX3S Series Programmable Controllers 3 Introduction of Products
User's Manual - Hardware Edition _3.2 Connector Types and Cables for Program Communication_

**3.2.1** **Programming tool**

The following programming tools support FX3S Series PLCs.

 **For more information, refer to 5. Version Information and Peripheral Equipment Connectability.**

**3.2.2** **Communication cables**

#### **1** **2** **3** **4** **5**

|1<br>F2-232CAB-1||3 m<br>(9’10")|D-SUB 9 Pin <-> D-SUB 25 Pin<br>For connection between personal computer and RS-232C/RS-422 converter|
|---|---|---|---|
|F2-232CAB|**1**|3 m<br>(9’10")|D-SUB 25 Pin <-> D-SUB 25 Pin<br>For connection between personal computer and RS-232C/RS-422 converter|
|F2-232CAB-2<br>**1**||3 m<br>(9’10")|Half-pitch 14 Pin <-> D-SUB 25 Pin<br>For connection between personal computer and RS-232C/RS-422 converter|
|FX-232CAB-1<br>**5**||3 m<br>(9’10")|D-SUB 9 Pin <-> D-SUB 9 Pin<br>For connection between personal computer and RS-232C/RS-422 converter FX3G-232-BD,<br>FX3U-232ADP(-MB)|
|FX-232CAB-2<br>**5**||3 m<br>(9’10")|Half-pitch 14 Pin <-> D-SUB 9 Pin<br>For connection between personal computer and RS-232C/RS-422 converter FX3G-232-BD,<br>FX3U-232ADP(-MB)|

|RS-422 cable|||
|---|---|---|
|FX-422CAB0<br>**2**|1.5 m<br>(4’11")|D-SUB 25 Pin <-> MINI DIN 8 Pin<br>For connection between RS-232C/RS-422 converter and FX3S programming port (RS-422),<br>FX3G-422-BD|
|FX-20P-CAB0<br>**3**|1.5 m<br>(4’11")|MINI DIN 8 Pin <-> MINI DIN 8 Pin<br>For connection between FX-30P and FX3S programming port (RS-422), FX3G-422-BD|

*1. The following USB cables are applicable.

|Model name|Description|
|---|---|
|MR-J3USBCBL3M|USB cable 3 m (9’10")|
|GT09-C30USB-5P|USB cable to transfer personal computer data (USB A plug) 3 m (9’10")|

**3.2.3** **Converters and interface**

*2. When the programming software is not applicable to FX3S or FX3G, the converter is applicable only to
9,600 or 19,200 bps.

**30**

<!-- page: 37 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.1 Generic Specifications_

#### **4. Specifications, External Dimensions and** **Terminal Layout (Main Units)**

This chapter explains the specifications, external dimensions and terminal layout of the main units.

**4.1** **Generic Specifications**

The generic specifications for the main unit are explained below.

|Item|Specification|||||
|---|---|---|---|---|---|
|Ambient temperature|0 to 55 °C (32 to 131 °F) when operating and -25 to 75 °C (-13 to 167 °F) when stored|||||
|Ambient humidity|5 to 95 %RH (no condensation) when operating|||||
|Vibration resistance*1||Frequency (Hz)|Acceleration (m/s2)|Half amplitude (mm)||
|Vibration resistance*1|When installed on<br>DIN rail|10 to 57|-|0.035|Sweep Count for<br>X, Y, Z: 10 times<br>(80 min in each<br>direction)|
|Vibration resistance*1|When installed on<br>DIN rail|57 to 150|4.9|-||
|Vibration resistance*1|When installed<br>directly|10 to 57|-|0.075||
|Vibration resistance*1|When installed<br>directly|57 to 150|9.8|-||
|Shock resistance*1|147 m/s2 Acceleration, Action time: 11 ms, 3 times by half-sine pulse in each direction X, Y, and Z|||||
|Noise resistance|By noise simulator at noise voltage of 1,000 Vp-p, noise width of 1s, rise time of 1 ns and period of 30 to 100 Hz|||||
|Dielectric withstand<br>voltage|1.5 kV AC for 1 min||Between each terminals and ground terminal*2|||
|Dielectric withstand<br>voltage|500 V AC for 1 min|||||
|Insulation resistance|5 M or higher by 500 V DC insulation<br>resistance tester|||||
|Grounding|Class D grounding (grounding resistance: 100 or less)<br><Common grounding with a heavy electrical system is not allowed.>*3|||||
|Working atmosphere|Free from corrosive or flammable gas and excessive conductive dust|||||
|Working altitude|<2000 m*4|||||
|Installation location|Inside a control panel*5|||||
|Overvoltage category| or less|||||
|Pollution degree|2 or less|||||

*1. The criterion is shown in IEC61131-2.

*2. For more information on the dielectric withstand voltage test and the insulation resistance test of the
terminals of each product, refer to the following.

 **Refer to Subsection 4.1.1.**

*3. Ground the PLC independently or jointly.

 **Refer to Section 8.3.**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

PLC

Other equipment

Independent grounding Shared grounding

Best condition Good condition Not allowed

Shared grounding

Common grounding

Best condition

Good condition

*4. The PLC cannot be used at a pressure higher than the atmospheric pressure to avoid damage.

*5. The programmable controller is assumed to be installed in an environment equivalent to indoor.

**31**

<!-- page: 38 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.2 Power Supply Specifications_

**4.1.1** **Dielectric withstand voltage test and insulation resistance test**

Perform dielectric withstand voltage test and insulation resistance test at the following voltage between each
terminals and the main unit ground terminal.

|Terminal Terminals of main unit|Dielectric strength|Insulation resistance|Remark|
|---|---|---|---|
|Between power supply terminal (AC power) and<br>ground terminal|1.5 kV AC for 1 min|5 M or higher by<br>500 V DC insulation<br>resistance tester|-|
|Between power supply terminal (DC power) and<br>ground terminal|500 V AC for 1 min||-|
|Between input terminal (24 V DC) and ground<br>terminal|||-|
|Between output terminal (relay) and ground<br>terminal|1.5 kV AC for 1 min||-|
|Between output terminal (transistor) and ground<br>terminal|500 V AC for 1 min||-|
|Main unit analog input terminal and ground<br>terminal|Not allowed||-|

**Terminals of expansion boards, special adapters**

|Between terminal of expansion board (except<br>FX3G-4EX-BD and FX3G-2EYT-BD) and ground<br>terminal|Not allowed||Since the expansion board and the main<br>unit CPU are not insulated, it is not<br>allowed to perform the dielectric withstand<br>voltage test and insulation resistance test<br>between them.|
|---|---|---|---|
|Between FX3G-4EX-BD input terminal (24 V DC)<br>and ground terminal|500 V AC for 1 min|5 M or higher by<br>500 V DC insulation<br>resistance tester|-|
|Between FX3G-2EYT-BD output terminal<br> (transistor) and ground terminal|||-|
|Between terminal of special adapter and ground<br>terminal|||-|

**4.2** **Power Supply Specifications**

The power supply specifications for the main unit are explained below.

**4.2.1** **AC power type**

|Item|Specification||||
|---|---|---|---|---|
|**Item**|**FX3S-10M****/E**|**FX3S-14M****/E**|**FX3S-20M****/E**|**FX3S-30M****/E**|
|Supply voltage|100 to 240 V AC||||
|Voltage fluctuation range|-15%, +10%||||
|Rated frequency|50/60 Hz||||
|Allowable instantaneous power<br>failure time|Operation can be continued upon occurrence of instantaneous power failure for 10 ms or less.||||
|Power fuse|250 V 1 A||||
|Rush current|15 A max. 5 ms or less/100 V AC, 28 A max. 5 ms or less/200 V AC||||
|Power consumption*1|19 W||20 W|21 W|
|24 V DC service power supply|400 mA||||

*1. This item shows values when all 24 V DC service power supplies are used in the maximum
configuration connectable to the main unit, and includes the input current (5 or 7 mA per point).
**4.2.2** **DC power type**

|Item|Specification||||
|---|---|---|---|---|
|**Item**|**FX3S-10M****/D**|**FX3S-14M****/D**|**FX3S-20M****/D**|**FX3S-30M****/D**|
|Supply voltage|24 V DC||||
|Voltage fluctuation range|-15%, +10%||||
|Allowable instantaneous power<br>failure time|Operation can be continued upon occurrence of instantaneous power failure for 5 ms or less.||||
|Power fuse|250 V 1.6 A||||
|Rush current|20 A max. 1 ms or less/24 V DC||||
|Power consumption*2|6 W|6.5 W|7 W|8.5 W|
|24 V DC service power supply|-||||

*2. There power consumption values are maximum values which include consumption of all expansion
equipment and input current (5 or 7 mA per point).

**32**

<!-- page: 39 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**4.3** **Input Specifications**

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.3 Input Specifications_

The input specifications for the main unit are explained below.

 **For the specifications of the built-in analog input, refer to Chapter 11.**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

**4.3.1** **24 V DC Input (sink/source)**

 **For details on sink input and source input, refer to Subsection 9.1.1.**

|Item||Specification||||
|---|---|---|---|---|---|
|**Item**||**FX3S-10M**|**FX3S-14M**|**FX3S-20M**|**FX3S-30M**|
|Number of input points||6 points|8 points|12 points|16 points|
|Input connecting type||Fixed terminal block (M3 screw)||||
|Input form||Sink/Source||||
|Input signal voltage||AC power type: 24 V DC ±10 %<br>DC power type: 20.4-26.4 V DC||||
|Input impedance|X000 to X007|3.3 k||||
|Input impedance|X010 to X017|-||4.3 k||
|Input signal<br>current|X000 to X007|7 mA/24 V DC||||
|Input signal<br>current|X010 to X017|-||5 mA/24 V DC||
|ON input<br>sensitivity current|X000 to X007|4.5 mA or more||||
|ON input<br>sensitivity current|X010 to X017|-||3.5 mA or more||
|OFF input sensitivity current||1.5 mA or less||||
|Input response time||Approx. 10 ms||||
|Input signal form<br>(Input sensor form)|Sink input|No-voltage contact input<br>NPN open collector transistor||||
|Input signal form<br>(Input sensor form)|Source input|No-voltage contact input<br>PNP open collector transistor||||
|Input circuit insulation||Photocoupler insulation||||
|Input operation display||LED on panel lights when photocoupler is driven.||||
|Input circuit configuration||•<br>AC power type<br>Sink input wiring<br>•<br>DC power type<br>Sink input wiring<br>Source input wiring<br>Source input wiring<br>24V<br>N<br>L<br>X<br>S/S<br>0V<br>Fuse<br>*1<br>*2<br>*2<br>100 to 240 V AC<br>X<br>S/S<br>Fuse<br>*1<br>24 V DC<br>24V<br>N<br>L<br>X<br>S/S<br>0V<br>100 to 240 V AC<br>Fuse<br>*1<br>*2<br>*2<br>X<br>S/S<br>Fuse<br>*1<br>24 V DC||||

**33**

|||L||
|---|---|---|---|
|2<br><br>0<br>*2<br>*2|2<br><br>*2|||
|2<br><br>0<br>*2<br>*2|2<br><br>*2|2|4V|
|2<br><br>0<br>*2<br>*2|2<br><br>*2|||
|2<br><br>0<br>*2<br>*2|2<br><br>*2|0|V|
|2<br><br>0<br>*2<br>*2|2<br><br>*2|||

|||L||
|---|---|---|---|
|2<br><br><br>*2<br>*2|*2|||
|2<br><br><br>*2<br>*2|*2||4V|
|2<br><br><br>*2<br>*2|*2|2||
|2<br><br><br>*2<br>*2|*2|||
|2<br><br><br>*2<br>*2|*2|0|V|

*1. Input impedance.

*2. The "24V" and "0V" terminals are located on the output terminal side.
For details on the terminal layout, refer to Section 4.7.

<!-- page: 40 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**4.4** **Output Specifications**

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.4 Output Specifications_

The output specifications for the main unit are explained below.

**4.4.1** **Relay output specifications**

|Item||Relay output specification||||
|---|---|---|---|---|---|
|**Item**||**FX3S-10MR**|**FX3S-14MR**|**FX3S-20MR**|**FX3S-30MR**|
|Number of output points||4 points|6 points|8 points|14 points|
|Output connecting type||Fixed terminal block (M3 screw)||||
|Output form||Relay||||
|External power supply||30 V DC or less,<br>240 V AC or less (250 V AC or less when the unit does not comply with CE, UL or cUL standards.)||||
|Max. load|Resistance load|2 A/point<br>The total load current of resistance loads per common terminal should be the following value.<br>**For details on the common terminal for each model, refer to the Section 4.7.**<br>•<br>1 output point/common terminal: 2 A or less<br>•<br>4 output points/common terminal: 8 A or less||||
|Max. load|Inductive load|80 VA (UL and cUL standards approved at 120 and 240 V AC.)<br>**For the product life, refer to Subsection 14.4.2.**<br>**For cautions on external wiring, refer to Subsection 12.1.3.**||||
|Min. load||5 V DC, 2 mA (reference value)||||
|Open circuit leakage current||-||||
|Response time|OFFON<br>ONOFF|Approx. 10 ms||||
|Output circuit insulation||Mechanical insulation||||
|Output operation display||LED on panel lights when power is applied to relay coil.||||
|Output circuit configuration||Load<br>Y<br>Fuse<br>AC power<br>supply<br>COM<br>Load<br>Y<br>Fuse<br>DC power<br>supply<br>COM<br>A common number applies to the     of [COM     ].||||

**34**

<!-- page: 41 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**4.4.2** **Transistor output specifications**

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.4 Output Specifications_

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

|Item||Transistor output specification||||
|---|---|---|---|---|---|
|**Item**||**FX3S-10MT**|**FX3S-14MT**|**FX3S-20MT**|**FX3S-30MT**|
|Number of output points||4 points|6 points|8 points|14 points|
|Output connecting type||Fixed terminal block (M3 screw)||||
|Output form||Transistor/sink output (FX3S-MT/S, FX3S-30MT/ES-2AD)<br>Transistor/source output (FX3S-MT/SS, FX3S-30MT/ESS-2AD)||||
|External power supply||5-30 V DC||||
|Max. load|Resistance load|0.5 A/point<br>The total load current of resistance loads per common terminal should be the following value.<br>**For details on the common terminal for each model,**<br>**refer to the Section 4.7.**<br>•<br>1 output point/common terminal: 0.5 A or less<br>•<br>4 output points/common terminal: 0.8 A or less||||
|Max. load|Inductive load|12 W/24 V DC<br>The total of inductive loads per common terminal should be the following value.<br>**For details on the common terminal for each model,**<br>**refer to the Section 4.7.**<br>•<br>1 output point/common terminal: 12 W or less/24 V DC<br>•<br>4 output points/common terminal: 19.2 W or less/24 V DC||||
|Open circuit leakage current||0.1 mA or less/30 V DC||||
|ON voltage||1.5 V or less||||
|Response time|OFFON<br>ONOFF|Y000, Y001: 5s or less/10 mA or more (5-24 V DC)<br>Y002 to Y015: 0.2 ms or less/200 mA or more (at 24 V DC)||||
|Output circuit insulation||Photocoupler insulation||||
|Output operation display||LED on panel lights when photocoupler is driven.||||
|Output circuit configuration||Sink output wiring<br>Source output wiring<br>Load<br>Y<br>Fuse<br>DC power<br>supply<br>COM<br>A common number applies to the  of<br>[COM   ].<br>Load<br>Y<br>Fuse<br>DC power<br>supply<br>+V<br>A common number applies to the  of<br>[+V  ].||||

**35**

<!-- page: 42 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.5 Performance Specifications_

**4.5** **Performance Specifications**

The performance specifications for the main unit are explained below.

|Item||Performance|||
|---|---|---|---|---|
|Operation control system||Stored program repetitive operation system with interruption function.|||
|Input/output control system||Batch processing system (when END instruction is executed)<br>Input/output refresh instruction and pulse catch function are provided.|||
|Programming language||Relay symbol system + step-ladder system (SFC notation possible)|||
|Program memory|Built-in memory capacity/type|16,000 steps/EEPROM memory (Program capacity is 4000 steps.)<br>Max. allowable write: 20,000 times|||
|Program memory|Memory cassette (Option)|32,000 steps/EEPROM memory (with loader function)<br>The FX3S Series PLC is available only to 16,000 steps. (Program capacity is 4000<br>steps.)<br>Max. allowable write: 10,000 times|||
|Program memory|Writing function during running|Provided (Program can be modified while the PLC is running.)<br>**For the writing function during running, refer to Subsection 5.2.5.**|||
|Program memory|Keyword function|With keyword/Customer keyword function|||
|Real-time clock|Clock function*1|Built-in<br>1980 to 2079 (with correction for leap year)<br>2- or 4-digit year, accuracy within 45 seconds/month at 25 °C|||
|Kinds of instructions|Basic instructions|Sequence instructions: 29<br>Step-ladder instructions: 2|||
|Kinds of instructions|Applied instructions|116 kinds|||
|Processing speed|Basic instructions|0.21s/instruction|||
|Processing speed|Applied instructions|0.5s to several hundreds/instruction|||
|Number<br>of<br>input/<br>output points|Input points|16 points or less (Extension is impossible.)|||
|Number<br>of<br>input/<br>output points|Output points|14 points or less (Extension is impossible.)|||
|Input/output relay|Input relay|X000 to X017|The device numbers are octal.||
|Input/output relay|Output relay|Y000 to Y015|||
|Auxiliary relay|For general|M0 to M383|384 points||
|Auxiliary relay|EEPROM keep|M384 to M511|128 points||
|Auxiliary relay|For general|M512 to M1535|1024 points||
|Auxiliary relay|For special|M8000 to M8511|512 points||
|State|For initial state<br>(EEPROM keep)|S0 to S9|10 points||
|State|EEPROM keep|S10 to S127|118 points||
|State|For general|S128 to S255|128 points||
|Timer<br>(on-delay timer)|100 ms|T0 to T31|32 points|0.1 to 3,276.7 sec|
|Timer<br>(on-delay timer)|100 ms/10 ms|T32 to T62|31 points|0.1 to 3,276.7 sec/0.01 to 327.67 sec<br>When M8028 is driven ON, timers T32 to<br>T62 (31 points) are changed to 10 ms<br>resolution.|
|Timer<br>(on-delay timer)|1 ms|T63 to T127|65 points|0.001 to 32.767 sec|
|Timer<br>(on-delay timer)|1 ms accumulating type|T128 to T131|4 points|0.001 to 32.767 sec|
|Timer<br>(on-delay timer)|100 ms accumulating type|T132 to T137|6 points|0.1 to 3,276.7 sec|
|Variable analog potentiometers||Available as analog timers<br>VR1: D8030<br>VR2: D8031<br>**For compatible PLCs, refer to Chapter 11.**|||
|Analog inputs||Available as voltage inputs<br>ch1: D8270<br>ch2: D8271<br>**For compatible PLCs, refer to Chapter 11.**|||
|Counter|16 bits up (For general)|C0 to C15|16 points|Counting from 0 to 32,767|
|Counter|16 bits up (EEPROM keep)|C16 to C31|16 points|Counting from 0 to 32,767|
|Counter|32 bits up/down (For general)|C200 to C234|35 points|Counting from -2,147,483,648 to<br>+2,147,483,647|

**36**

<!-- page: 43 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.5 Performance Specifications_

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

|Item||Performance|||
|---|---|---|---|---|
|High-speed counter|1-phase 1-count input in both<br>directions (32 bits up/down)<br>(EEPROM keep)|C235 to C245|Counting from -2,147,483,648 to +2,147,483,647||
|High-speed counter|1-phase 2-count input in both<br>directions (32 bits up/down)<br>(EEPROM keep)|C246 to C250|||
|High-speed counter|2-phase 2-count input in both<br>directions (32 bits up/down)<br>(EEPROM keep)|C251 to C255|||
|Data register<br>(32 bits when<br>paired)|For general (16 bits)|D0 to D127|128 points||
|Data register<br>(32 bits when<br>paired)|For EEPROM keep (16 bits)|D128 to D255|128 points||
|Data register<br>(32 bits when<br>paired)|For general (16 bits)|D256 to D2999|2744 points||
|Data register<br>(32 bits when<br>paired)|File register<br>(EEPROM keep)|D1000 to D2999|Max. 2000 points|Can be set as file registers in units of<br>500 points from D1000 in the program<br>area (EEPROM) using parameters.|
|Data register<br>(32 bits when<br>paired)|For special (16 bits)|D8000 to D8511|512 points||
|Data register<br>(32 bits when<br>paired)|For index (16 bits)|V0 to V7<br>Z0 to Z7|16 points||
|Pointer|For branching of JUMP and<br>CALL|P0 to P255|256 points|For CJ instructions and CALL<br>instructions|
|Pointer|Input interruption|I0 to I5|6 points||
|Pointer|Timer interruption|I6 to I8|3 points||
|Nesting|For master control|N0 to N7|8 points|For MC instructions|
|Constant|Decimal number (K)|16 bits|-32,768 to +32,767||
|Constant|Decimal number (K)|32 bits|-2,147,483,648 to +2,147,483,647||
|Constant|Hexadecimal number (H)|16 bits|0 to FFFF||
|Constant|Hexadecimal number (H)|32 bits|0 to FFFFFFFF||
|Constant|Real number (E)|32 bits|-1.0 x 2128 to -1.0 x 2-126, 0, 1.0 x 2-126 to 1.0 x 2128<br>Decimal-point and exponential notations are possible.||

*1. The current time of the clock is backed up by the capacitor built-in the PLC. Supply the power to the
PLC for 30 minutes or more to completely charge this large-capacity capacitor.
(The capacitor works for 10 days (atmosphere: 25 °C)

**37**

<!-- page: 44 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.6 External Dimensions (Weight/Accessories/Installation)_

**4.6** **External Dimensions (Weight/Accessories/Installation)**

The external dimensions of the main unit are explained.

**4.6.1** **Main units**

2-φ4.5 mounting holes

Unit: mm (inches)

|8 (0.32'')|32'')|
|---|---|
|8 (0.32'')|32'')|

49 (1.93") : DC power type

FX3S-10M

FX3S-14M

FX3S-20M

FX3S-30M

|Model name|W: mm (inches)|W1: mm (inches)<br>Direct mounting hole pitches|MASS (Weight): kg (lbs)|
|---|---|---|---|
|FX3S-10MR/ES<br>FX3S-10MT/ES<br>FX3S-10MT/ESS<br>FX3S-10MR/DS<br>FX3S-10MT/DS<br>FX3S-10MT/DSS|60 (2.37”)|52 (2.05”)|Approx. 0.30 (0.66 lbs)|
|FX3S-10MR/ES<br>FX3S-10MT/ES<br>FX3S-10MT/ESS<br>FX3S-10MR/DS<br>FX3S-10MT/DS<br>FX3S-10MT/DSS|60 (2.37”)|52 (2.05”)|Approx. 0.22 (0.48 lbs)|
|FX3S-14MR/ES<br>FX3S-14MT/ES<br>FX3S-14MT/ESS<br>FX3S-14MR/DS<br>FX3S-14MT/DS<br>FX3S-14MT/DSS|60 (2.37”)|52 (2.05”)|Approx. 0.30 (0.66 lbs)|
|FX3S-14MR/ES<br>FX3S-14MT/ES<br>FX3S-14MT/ESS<br>FX3S-14MR/DS<br>FX3S-14MT/DS<br>FX3S-14MT/DSS|60 (2.37”)|52 (2.05”)|Approx. 0.22 (0.48 lbs)|
|FX3S-20MR/ES<br>FX3S-20MT/ES<br>FX3S-20MT/ESS<br>FX3S-20MR/DS<br>FX3S-20MT/DS<br>FX3S-20MT/DSS|75 (2.96”)|67 (2.64”)|Approx. 0.40 (0.88 lbs)|
|FX3S-20MR/ES<br>FX3S-20MT/ES<br>FX3S-20MT/ESS<br>FX3S-20MR/DS<br>FX3S-20MT/DS<br>FX3S-20MT/DSS|75 (2.96”)|67 (2.64”)|Approx. 0.30 (0.66 lbs)|
|FX3S-30MR/ES(-2AD)<br>FX3S-30MT/ES(-2AD)<br>FX3S-30MT/ESS(-2AD)<br>FX3S-30MR/DS<br>FX3S-30MT/DS<br>FX3S-30MT/DSS|100 (3.94”)|92 (3.63”)|Approx. 0.45 (0.99 lbs)|
|FX3S-30MR/ES(-2AD)<br>FX3S-30MT/ES(-2AD)<br>FX3S-30MT/ESS(-2AD)<br>FX3S-30MR/DS<br>FX3S-30MT/DS<br>FX3S-30MT/DSS|100 (3.94”)|92 (3.63”)|Approx. 0.35 (0.77 lbs)|

1) Accessories
Dust proof protection sheet
Manual supplied with product

2) Installation
35 mm (1.38") wide DIN rail or Direct installation (with M4 screws)

**38**

<!-- page: 45 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**4.7** **Terminal Layout**

4 Specifications, External Dimensions and Terminal Layout (Main Units)

_4.7 Terminal Layout_

The terminal layout of the main unit are explained.

**4.7.1** **Interpretation of terminal block layout**

Input terminals

power supply (4 points/common terminal)

- Indication of power supply terminals
The AC power supply type has [L] and [N] terminals.

For external wiring, make sure to read the power supply wiring described later.

 **Refer to Chapter 8.**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

- Indication of 24 V DC service power supply
The AC power supply type has [0V] and [24V] terminals, whereas the DC power supply type shows [•]
since the DC power supply type does not have the service power supply.

[•] represents vacant terminals.
Do not connect with vacant terminals.
For external wiring, make sure to read the power supply wiring described later.

 **Refer to Chapter 8.**

- Indication of input terminal
Both AC and DC power supply type have the same input terminals, however, the external input wiring
differs from each other.
For external wiring, make sure to read the input wiring described later.

 **Refer to Chapter 9.**

- Indication of output terminals connected to common terminal
One common terminal covers 1 or 4 output points.
The output numbers (Y) connected to a common terminal are enclosed with heavy partition lines.
For transistor output (source) type, [COM  ] is [+V  ].

**39**

<!-- page: 46 -->
40
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
4 Specifications, External Dimensions and Terminal Layout (Main Units)
4.7 Terminal Layout
4.7.2
FX3S-10M
•
AC power type
•
DC power type
4.7.3
FX3S-14M
•
AC power type
•
DC power type
S/S
N
L
X1
X2
X3
X4
X5
Y2
Y0
COM1 COM2
COM0
COM3
Y3
FX3S-10MR/ES, FX3S-10MT/ES
0V
24V
Y1
X0
FX3S-10MT/ESS
Y2
Y0
+V1
+V2
+V0
+V3
Y3
0V
24V
Y1
•
•
•
•
•
•
S/S
X1
X2
X3
X4
X5
Y2
Y0
COM1 COM2
COM0
COM3
Y3
FX3S-10MR/DS, FX3S-10MT/DS
•
•
Y1
X0
FX3S-10MT/DSS
Y2
Y0
+V1
+V2
+V0
+V3
Y3
•
•
Y1
•
•
•
•
•
•
S/S
N
L
X1
X2
X3
X4
X5
X6
X7
Y2
Y0
COM1 COM2
COM0
Y3
Y4
Y5
0V
24V
Y1
X0
FX3S-14MR/ES, FX3S-14MT/ES
FX3S-14MT/ESS
Y2
Y0
+V1
+V2
+V0
Y3
Y4
Y5
0V
24V
Y1
•
•
S/S
X1
X2
X3
X4
X5
X6
X7
Y2
Y0
COM1 COM2
COM0
Y3
Y4
Y5
•
•
Y1
X0
FX3S-14MR/DS, FX3S-14MT/DS
FX3S-14MT/DSS
Y2
Y0
+V1
+V2
+V0
Y3
Y4
Y5
•
•
Y1
•
•

<!-- page: 47 -->
41
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
1
Introduction
2
Features and
Part Names
3
Product
Introduction
4
Specifications
5
Version and
Peripheral
Devices
6
System
Configuration
7
Installation
8
Preparation and
Power Supply
Wiring
9
Input Wiring
10
High-Speed
Counters
4 Specifications, External Dimensions and Terminal Layout (Main Units)
4.7 Terminal Layout
4.7.4
FX3S-20M
•
AC power type
•
DC power type
4.7.5
FX3S-30M
•
AC power type
•
DC power type
S/S
N
L
X1
X2
X3
X4
X5
X6
X7
X10
X11
X12
X13
Y2
Y0
Y3
Y6
0V
Y1
Y4
•
Y2
Y0
COM1 COM2
COM0
COM3
Y3
COM4
Y6
Y7
Y5
0V
24V
Y1
Y4
X0
FX3S-20MR/ES, FX3S-20MT/ES
+V1
+V2
+V0
+V3
+V4
Y7
Y5
24V
FX3S-20MT/ESS
•
S/S
X1
X2
X3
X4
X5
X6
X7
X10
X11
X12
X13
Y2
Y0
Y3
Y6
•
Y1
Y4
•
Y2
Y0
COM1 COM2
COM0
COM3
Y3
COM4
Y6
Y7
Y5
•
•
Y1
Y4
X0
FX3S-20MR/DS, FX3S-20MT/DS
+V1
+V2
+V0
+V3
+V4
Y7
Y5
•
FX3S-20MT/DSS
•
X1
S/S
S/S
X0
N
L
X2
X3
X4
X5
X6
X7
X10
X11
X12
X13
X14
X15
Y2
Y0
COM1 COM2
COM0
0V
24V
Y3
Y5
Y7
Y10 COM4
Y14
Y15
Y6
Y13
X16
X17
Y11
Y1
Y4
COM3
Y12
S/S
FX3S-30MR/ES(-2AD), FX3S-30MT/ES(-2AD)
Y2
Y0
+V1
+V2
+V0
0V
24V
Y3
Y5
Y7
Y10
+V4
Y14
Y15
Y6
Y13
Y11
Y1
Y4
+V3
Y12
FX3S-30MT/ESS(-2AD)
•
•
V1+
V2+
V-
An analog input terminal is
built into FX3S-30M□/E□-2AD.
X1
S/S
S/S
X0
X2
X3
X4
X5
X6
X7
X10
X11
X12
X13
X14
X15
Y2
Y0
COM1 COM2
COM0
•
•
Y3
Y5
Y7
Y10 COM4
Y14
Y15
Y6
Y13
X16
X17
Y11
Y1
Y4
COM3
Y12
S/S
FX3S-30MR/DS, FX3S-30MT/DS
Y2
Y0
+V1
+V2
+V0
•
•
Y3
Y5
Y7
Y10
+V4
Y14
Y15
Y6
Y13
Y11
Y1
Y4
+V3
Y12
FX3S-30MT/DSS
•
•

<!-- page: 48 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

5 Version Information and Peripheral Equipment Connectability

_5.1 Version Information_

#### **5. Version Information and Peripheral Equipment** **Connectability**

**5.1** **Version Information**

**5.1.1** **Manufacturer's serial number check method**

The year and month of production of the product can be checked on the nameplate, and "LOT" indicated on
the front of the product.

**1.** **Checking the name plate**
The year and month of production of the product can be checked from the manufacturer's serial number S/N
indicated on the label adhered to the right side of the product.

Example nameplate
(manufacturer’s serial number: 1340001)

1 to 9=January to September,
X=October, Y=November, Z=December

Ye product uction of the product ca tom) of the product.

Month (Example: April):
1 to 9=January to September,
X=October, Y=November, Z=December

**42**

<!-- page: 49 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**5.1.2** **Version check method**

5 Version Information and Peripheral Equipment Connectability

_5.2 Programming Tool Applicability_

The PLC version number can be checked by reading the last three digits of device D8001/D8101.

|1 0 0||
|---|---|
||Vers|

PLC type (Example: 28=FX3S PLC)

2 8

**5.1.3** **Version upgrade history**

FX3S Series performed the following upgrade.

|Version|Manufacturer's serial number|Contents of version upgrade|
|---|---|---|
|Ver. 1.00|133****<br>(March, 2013)|First product|
|Ver. 1.10|13X****<br>(October, 2013)|•<br>FX3S-30M/E-2AD (First product)<br>•<br>Supports connection of following expansion boards:<br>FX3G-4EX-BD, FX3G-2EYT-BD|
|Ver. 1.20|14X****<br>(October, 2014)|•<br>Supports connection of display module (FX3S-5DM).|

**5.2** **Programming Tool Applicability**

**5.2.1** **Applicable versions of programming tool**

**1.** **GX Works2**
GX Works2 is applicable to FX3S PLCs from the following versions.

|FX3S PLC version|Applicable GX Works2 version|
|---|---|
|Ver. 1.00|Ver. 1.492N or later|

**2.** **FX-30P**
FX-30P is applicable to FX3S PLCs from the following version.

|FX3S PLC version|Applicable FX-30P version|
|---|---|
|Ver. 1.00|Ver. 1.50 or later|

**5.2.2** **In the case of programming tool (version) not applicable**

Inapplicable programming tools can be used by selecting an alternative PLC model.

**1.** **Alternative model setting**

|Model to be programmed|Model to be set Priority High  Low|
|---|---|
|FX3S PLC|FX3S<br><br>FX3G<br><br>FX1N*1<br><br>FX2N*1|

*1. "FX2N" is selected when the FX-10P(-E) is used.

**2.** **Contents of restrictions**

       - Programming is enabled only in the function range such as instructions, device ranges and program sizes
available in both the FX3S PLC and the PLC selected as the alternative model.

       - When the FX-10P(-E) is used, the function range such as instructions, device ranges and program sizes is
limited to that available in both the FX3S PLC and the FX2N PLC.

       - Use a programming tool that can select either FX3G to change parameters, i.e. memory capacity, file
register capacity, etc.

       - Memory capacity must be set to 4000 steps or less.

       - Use a programming tool that can select the FX3G model to program using the built-in USB port.

**43**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

<!-- page: 50 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

5 Version Information and Peripheral Equipment Connectability

_5.2 Programming Tool Applicability_

**5.2.3** **Program transfer speed and programming tools**

**1.** **Built-in USB communication**
The FX3S PLC has a built-in USB communication port, and performs program writing, program reading and
monitoring at high speed (12 Mbps) with a personal computer that supports USB.

1) Supported programming tools [*1]

GX Works2, GX Developer

2) In programming tools not supporting USB
Communication is performed via RS-422 or RS-232C.

**2.** **RS-422/RS-232C communication**
The FX3S PLC can write and read programs and perform monitoring at 115.2 kbps through RS-422/RS-232C
communication.

1) 115.2 kbps supported programming tools [*1]

GX Works2, GX Developer, FX-30P

2) 115.2 kbps supported interfaces

         - Standard built-in port (RS-422) or expansion board FX3G-422-BD for RS-422
When the RS-232C/RS-422 converter FX-232AWC-H is connected.

         - Expansion board FX3G-232-BD for RS-232C

         - Special adapter FX3U-232ADP(-MB) for RS-232C

3) In programming tools not supporting 115.2 kbps
Communication is executed at 9,600 or 19,200 bps.

*1. When the currently used programming tool does not support the FX3S PLC, use a programming tool
which allows selection of the FX3G PLC as the alternative model.

**5.2.4** **Cautions on connecting peripheral equipment by way of expansion board or**
**special adapter**

When connecting peripheral equipment (programming tool or GOT [CPU direct connection]) by way of the
FX3G-232-BD, FX3G-422-BD or FX3U-232ADP(-MB), set as follows. If the setting is not specified with the
status below, communication error may occur in the connected peripheral equipment.

 **For details, refer to the Data Communication Edition.**

         - Set to "K0" the special data register (D8120 or D8400) for communication format setting.

         - Set the communication parameter "PLC system(2)" of the channel connecting the peripheral equipment
to "Not set" (as shown in the window below).

Leave this unchecked.

**44**

<!-- page: 51 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**5.2.5** **Cautions on write during RUN**

5 Version Information and Peripheral Equipment Connectability

_5.2 Programming Tool Applicability_

Write during RUN (program changes during RUN) is available in the FX3S PLC when GX Works2 is used.
However, list programs and SFC programs cannot be written during RUN.
When programming software not supporting the FX3S PLC is used, write during RUN is available within the
function range available in both the FX3S PLC and the PLC selected as the alternative model.

 **Refer to the manual of the used programming software for the operations**

**for and cautions on write during RUN.**

**Cautions on write during RUN**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

*1. Circuit blocks cannot be edited to insert a label as shown below when written during RUN.

Step 0

interrupt

I001

||FNC 04<br>EI||
|---|---|---|
||FNC 04<br>EI||
||Added, deleted, or changed||
|r|Label I is inserted by editing the circuit block<br>FNC 06<br>FEND||
||Added, deleted, or changed||
|||FNC 03<br>IRET|

**45**

<!-- page: 52 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

5 Version Information and Peripheral Equipment Connectability

_5.2 Programming Tool Applicability_

|Instruction for<br>rising edge pulse|Instruction for<br>falling edge pulse|
|---|---|
|Not executed||
|Executed*1|Not executed|

|MEP instruction|MEF instruction|
|---|---|
|OFF (nonconducting)||
|ON (conducting)|OFF (nonconducting)|

|Item|Caution|
|---|---|
|Circuit<br>blocks<br>which<br>require<br>attention on operation after write<br>during RUN|Avoid write during RUN to a circuit block including the following instructions during execution.<br>If write during RUN is executed to such a circuit block, the PLC decelerates and stops pulse output.<br>•<br>DSZR (FNC150), ZRN (FNC156), PLSV (FNC157) instructions [with acceleration/deceleration<br>operation], DRVI (FNC158) and/or DRVA (FNC159) instructions|
|Circuit<br>blocks<br>which<br>require<br>attention on operation after write<br>during RUN|Avoid write during RUN to a circuit block including the following instruction during execution.<br>If write during RUN is executed to such a circuit block, the PLC immediately stops pulse output.<br>•<br>PLSV (FNC157) instruction [without acceleration/deceleration operation]|
|Circuit<br>blocks<br>which<br>require<br>attention on operation after write<br>during RUN|Avoid write during RUN to a circuit block including the following instructions during execution.<br>•<br>PLSY (FNC 50), PWM (FNC 58) and/or PLSR (FNC 59) instructions|
|Circuit<br>blocks<br>which<br>require<br>attention on operation after write<br>during RUN|Avoid write during RUN to a circuit block including the following instructions during execution of<br>communication.<br>If write during RUN is executed to such a circuit block, the PLC may stop communication after that.<br>If the PLC stops communication, set the PLC to the STOP mode once, and then set it to the RUN<br>mode again.<br>•<br>IVCK (FNC270), IVDR (FNC271), IVRD (FNC272), IVWR (FNC273), IVMC (FNC275) and<br>ADPRW (FNC276) instructions|
|Circuit<br>blocks<br>which<br>require<br>attention on operation after write<br>during RUN|•<br>Instructions for falling edge pulse<br>When write during RUN is completed for a circuit including an instruction for falling edge pulse<br>(LDF, ANDF, or ORF instruction), the instruction for falling edge pulse is not executed without<br>regard to the ON/OFF status of the target device.<br>When write during RUN is completed for a circuit including an instruction for falling edge pulse<br>(PLF instruction), the instruction for falling edge pulse is not executed without regard to the ON/<br>OFF status of the device that is set as the operation condition.<br>It is necessary to set to ON the target device or operation condition device once and then set it<br>to OFF for executing the instruction for falling edge pulse.<br>•<br>Instructions for rising edge pulse<br>When write during RUN is completed for a circuit including an instruction for rising edge pulse,<br>the instruction for rising edge pulse is executed if a target device of the instruction for rising<br>edge pulse or the operation condition device is ON.<br>Target instructions for rising edge pulse: LDP, ANDP, ORP, and pulse operation type applied<br>instructions (such as MOVP)<br>     *1 The PLS instruction is not executed.<br>**Contact ON/OFF status**<br>**(while write during RUN is executed)**<br>**Instruction for**<br>**rising edge pulse**<br>**Instruction for**<br>**falling edge pulse**<br>OFF<br>Not executed<br>Not executed<br>ON<br>Executed*1<br>Not executed|
|Circuit<br>blocks<br>which<br>require<br>attention on operation after write<br>during RUN|Writing in RUN mode to circuit blocks including the following instructions results in the following<br>operation<br>•<br>MEP instruction (Conversion of operation result to leading edge pulse instruction)<br>When completing Write during RUN to a circuit including the MEP instruction, the execution<br>result of the MEP instruction turns ON (conducting state) if the operation result up to the MEP<br>instruction is ON.<br>•<br>MEF instruction (Conversion of operation result to trailing edge pulse instruction)<br>When completing Write during RUN to a circuit including the MEF instruction, the execution<br>result of the MEF instruction turns OFF (nonconducting state) regardless of the operation result<br>(ON or OFF) up to the MEF instruction.<br>When the operation result up to the MEF instruction is set to ON once and then set to OFF, the<br>execution result of the MEF instruction turns ON (conducting state)<br>**Operation result up to MEP/MEF instruction**<br>**MEP instruction**<br>**MEF instruction**<br>OFF<br>OFF (nonconducting) OFF (nonconducting)<br>ON<br>ON (conducting)<br>OFF (nonconducting)|
|Others|•<br>When writing during RUN with GX Works2 the program is as follows.<br>When the number of program steps is reduced by deletion of contacts, coils and applied<br>instructions, the program capacity becomes smaller by as many as the reduced number of<br>steps.<br>•<br>Errors cannot be detected in write during RUN even in a circuit which causes errors.<br>Errors are detected after the PLC is stopped once, and then run again.|

**46**

<!-- page: 53 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

5 Version Information and Peripheral Equipment Connectability

_5.3 Use of (Built-in USB) Programming Port_

**5.3** **Use of (Built-in USB) Programming Port**

Make sure to set the contents described in this section when executing circuit monitor, device monitor,
program reading/writing, etc. in the FX3S PLC using the (built-in USB) programming port and GX Works2.

**5.3.1** **Installation of USB driver**

It is necessary to install the USB driver to execute USB communication using the (built-in USB) programming
port.
For the USB driver installation method and procedure, refer to the following manual.

 **Refer to the GX Works2 Version 1 Operating Manual (Common)**

**5.3.2** **Setting in GX Works2**

**1.** **Double-click the Connection Destination view**  **[Connection Destination]**  **[(Connection**
**target data name)] in the Navigation window of GX Works2.**
**The [Transfer Setup Connection1] is displayed.**

**2.** **Double-click [Serial USB] of the PC side I/F to display [PC side I/F Serial Setting].**

**3.** **Select [USB].**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

Select [USB]

**4.** **Click the [OK] button to finish the setting.**

**47**

<!-- page: 54 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

5 Version Information and Peripheral Equipment Connectability

_5.4 Cautions on using FA transparent function in GOT1000 Series_

**5.4** **Cautions on using FA transparent function in GOT1000 Series**

When monitoring circuits, device monitor, etc. or reading/writing programs in an FX3GC PLC from GX Works2
using the FA transparent function by way of USB in the GOT1000 Series, make sure to execute the following
setting.

**1.** **Double-click the Connection Destination view**  **[Connection Destination]**  **[(Connection**
**target data name)] in the Navigation window of GX Works2.**
**The [Transfer Setup Connection1] is displayed.**

**2.** **Double-click [Serial USB] of the PC side I/F to display [PC side I/F Serial Setting].**

**3.** **Select [USB].**

Select [USB]

**4.** **Double-click [GOT] of the PLC side I/F to display [PLC side I/F Detailed Setting of GOT].**

**5.** **Select [FXCPU], [via GOT[direct coupled] transparent mode].**

Select [FXCPU]

Select

[via GOT[direct coupled] transparent mode]

**6.** **Click the [OK] button to finish the setting.**

**48**

<!-- page: 55 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

5 Version Information and Peripheral Equipment Connectability

_5.5 Cautions on using transparent port (2-port) function of GOT-F900 Series_

**5.5** **Cautions on using transparent port (2-port) function of GOT-F900**
**Series**

When monitoring circuits, device monitor, etc. in an FX3S PLC from GX Works2 using the transparent (2-port)
function in the GOT-F900 Series, make sure to execute the following setting.

**1.** **Double-click the Connection Destination view**  **[Connection Destination]**  **[(Connection**
**target data name)] in the Navigation window of GX Works2.**
**The [Transfer Setup Connection1] is displayed.**

**2.** **Double-click [Serial USB] of the PC side I/F to display [PC side I/F Serial Setting].**

**3.** **Select [RS-232C] in setting shown below, and set [COM port] and [Transmission Speed].**

**4.** **Double-click [GOT] of the PLC side I/F to display [PLC side I/F Detailed Setting of GOT].**

**5.** **Select [FXCPU], [via GOT[direct coupled] transparent mode] in setting shown below and put**
**a check mark to the check box [via GOT-F900 transparent mode] .**

Select [FXCPU]

Select [via GOT[direct coupled] transparent mode]

Put a check mark to the check box

[via GOT-F900 transparent mode]

**6.** **Click the [OK] button to finish the setting.**

**49**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

<!-- page: 56 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

5 Version Information and Peripheral Equipment Connectability

_5.6 Other Peripheral Equipment Applicability_

**5.6** **Other Peripheral Equipment Applicability**

**5.6.1** **Other peripheral equipment applicability**

|Model name|Applicability|Remarks|
|---|---|---|
|GOT1000 Series|Applicable|Standard monitor OS, communication driver and option OS which support the FX3S<br>PLC are required.<br>For details, refer to the GOT manual.<br>This series is subject to the following restrictions when connected using unsupported<br>standard monitor OS, communication driver or option OS.<br>**Contents of restrictions**<br>•<br>When connected using standard monitor OS, communication driver and option<br>OS which support the FX3G PLC<br>-<br>Programming is enabled only in the function range such as instructions,<br>device ranges and program sizes available in both the FX3S PLC and the<br>FX3G PLC.<br>•<br>When connected using standard monitor OS, communication driver and option<br>OS which do not support the FX3G PLC<br>-<br>Programming is enabled only in the function range such as instructions,<br>device ranges and program sizes available in both the FX3S PLC and the<br>FX1N PLC.<br>-<br>The list editor function for MELSEC-FX is not available. When using the list<br>editor function for MELSEC-FX, upgrade the standard monitor OS,<br>communication driver and option OS to the version compatible with the FX3S <br>PLC.<br>Check the applicability of other items in the GOT manual.|
|GOT-F900 Series|Not available|The following restriction applies when connected.<br>**Contents of restrictions**<br>Programming is enabled only in the function range such as instructions, device<br>ranges and program sizes available in both the FX3S PLC and the FX1N PLC.<br>For applicable models, refer to the GOT manual.<br>For connection using the 2-port interface function, refer to Section 5.5.|
|FX-10DM(-SET0)|Not available|The following restriction applies when connected.<br>**Contents of restrictions**<br>Programming is enabled only in the function range such as instructions, device<br>ranges and program sizes available in both the FX3S PLC and the FX1N PLC.<br>For supported models and device ranges, refer to the FX-10DM USER'S MANUAL<br>(Manual No. JY992D86401).|

**50**

<!-- page: 57 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

#### **6. Examination of System Configuration**

**6.1** **Configuration of a Whole System**

The configuration of a whole system is shown below as an example.

6 Examination of System Configuration

_6.1 Configuration of a Whole System_

#### **1** **2**

#### **3** **4**

**6.1.1** **Expansion board/connector conversion adapter/memory cassette system**
**configuration**

One expansion board or connector conversion adapter, and one memory cassette can be connected.
The figure below shows the combination of each product and the available connection positions.

       - 1st position: An expansion board, connector conversion adapter, display module or memory cassette can
be connected.

       - 2nd position: A display module or memory cassette can be connected.

#### **5** **6**

#### **7** **8**

#### **9** **10**

**51**

<!-- page: 58 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**Restrictions in the use of the FX3G-422-BD**

6 Examination of System Configuration

_6.1 Configuration of a Whole System_

When connecting a device (such as GOT) which consumes an internal 5 V DC to each of the RS-422 port
built in the main unit and the FX3G-422-BD at the same time, avoid continuous use of either device.
If both devices are used continuously, their life may be shortened due to heat generation.

**<Configuration example>**
RS-422 port built-in main unit + GT1020LBL (5 V DC type)
FX3G-422-BD + GT1020LBL (5 V DC type)
Avoid continuous use of two GT1020LBL (5 V DC type) units.

**6.1.2** **Special adapter system configuration**

One special communication adapter and one special analog adapter can be connected.
A connector conversion adapter is required to use special adapters.

|Com<br>speci|munication Analog Connect a connector<br>al adapter special adapter conversion adapter.<br>• FX3U-4AD-ADP • FX3U-4DA-ADP • FX3U-3A-ADP<br>Max. 1 unit • FX3U-4AD-PT-ADP • FX3U-4AD-PTW-ADP • FX3U-4AD-PNK-ADP<br>• FX3U-4AD-TC-ADP<br>Max. 1 unit • FX3U-232ADP(-MB) • FX3U-485ADP(-MB) • FX3U-ENET-ADP*1|||
|---|---|---|---|
|Com<br>speci|• FX3U-232ADP(-MB) • FX3U-485ADP(-MB) • FX3U-ENET-ADP*1<br>• FX3U-4AD-ADP • FX3U-4DA-ADP           • FX3U-3A-ADP<br>• FX3U-4AD-PT-ADP   • FX3U-4AD-PTW-ADP  • FX3U-4AD-PNK-ADP<br>• FX3U-4AD-TC-ADP<br>Analog<br>special adapter<br>munication<br>al adapter<br>Connect a connector<br>conversion adapter.<br>Max. 1 unit<br>Max. 1 unit|• FX3U-23<br>Max. 1 unit|2ADP(-MB) • FX3U-485ADP(-MB) • FX3U-ENET-ADP*1|

*1. When using the FX3U-ENET-ADP, connect it to the last adapter position (leftmost position).

**52**

<!-- page: 59 -->
7 Installation In Enclosure
53
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
1
Introduction
2
Features and
Part Names
3
Product
Introduction
4
Specifications
5
Version and
Peripheral
Devices
6
System
Configuration
7
Installation
8
Preparation and
Power Supply
Wiring
9
Input Wiring
10
High-Speed
Counters

7.
Installation In Enclosure
DESIGN PRECAUTIONS
•
Make sure to have the following safety circuits outside of the PLC to ensure safe system operation even during external power supply
problems or PLC failure.
Otherwise, malfunctions may cause serious accidents.
1) Most importantly, have the following: an emergency stop circuit, a protection circuit, an interlock circuit for opposite movements
(such as normal vs. reverse rotation), and an interlock circuit (to prevent damage to the equipment at the upper and lower
positioning limits).
2) Note that when the PLC CPU detects an error, such as a watchdog timer error, during self-diagnosis, all outputs are turned off.
Also, when an error that cannot be detected by the PLC CPU occurs in an input/output control block, output control may be
disabled.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
3) If an overload of the 24 V DC service power supply occurs, the voltage automatically drops, inputs in the PLC are disabled, and all
outputs are turned off.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
4) Note that when an error occurs in a relay or transistor output device, the output could be held either on or off.
For output signals that may lead to serious accidents, external circuits and mechanisms should be designed to ensure safe
machinery operation in such a case.
DESIGN PRECAUTIONS
•
Do not bundle the control line together with or lay it close to the main circuit or power line. As a guideline, lay the control line at least
100 mm (3.94") or more away from the main circuit or power line.
Noise may cause malfunctions.
•
Install module so that excessive force will not be applied to peripheral device connectors.
Failure to do so may result in wire damage/breakage or PLC failure.
SECURITY PRECAUTIONS
•
To maintain the security (confidentiality, integrity, and availability) of the programmable controller and the system against
unauthorized access, denial-of-service (DoS) attacks, computer viruses, and other cyberattacks from unreliable networks and devices
via network, take appropriate measures such as firewalls, virtual private networks (VPNs), and antivirus solutions.
INSTALLATION PRECAUTIONS
•
Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.
Failure to do so may cause electric shock or damage to the product.

<!-- page: 60 -->
7 Installation In Enclosure
54
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

INSTALLATION PRECAUTIONS
•
Use the product within the generic environment specifications described in Section 4.1 of this manual.
Never use the product in areas with excessive dust, oily smoke, conductive dusts, corrosive gas (salt air, Cl2, H2S, SO2 or NO2),
flammable gas, vibration or impacts, or expose it to high temperature, condensation, or rain and wind.
If the product is used in such conditions, electric shock, fire, malfunctions, deterioration or damage may occur.
•
Do not touch the conductive parts of the product directly.
Doing so may cause device failures or malfunctions.
•
Install the product securely using a DIN rail or mounting screws.
•
Install the product on a flat surface.
If the mounting surface is rough, undue force will be applied to the PC board, thereby causing nonconformities.
•
Make sure to affix the expansion board with tapping screws.
Tightening torque should follow the specifications in the manual.
If the screws are tightened outside of the specified torque range, poor connections may cause malfunctions.
•
When drilling screw holes or wiring, make sure that cutting and wiring debris do not enter the ventilation slits.
Failure to do so may cause fire, equipment failures or malfunctions.
•
Be sure to remove the dust proof sheet from the PLC's ventilation port when installation work is completed.
Failure to do so may cause fire, equipment failures or malfunctions.
•
Connect the peripheral device cables securely to their designated connectors.
Loose connections may cause malfunctions.
•
Connect the display module, memory cassette and expansion board securely to their designated connectors.
Loose connections may cause malfunctions.
•
Turn off the power to the PLC before attaching or detaching the following devices.
Failure to do so may cause device failures or malfunctions.
-
Peripheral devices, display module, expansion boards, special adapters and memory cassette
•
Connect the memory cassette securely to the appropriate connector.
Loose connections may cause malfunctions.
Installing the cassette in a raised or tilted posture can also cause malfunctions.
WIRING PRECAUTIONS
•
Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.
Failure to do so may cause electric shock or damage to the product.
•
Make sure to attach the terminal cover, offered as an accessory, before turning on the power or initiating operation after installation or
wiring work.
Failure to do so may cause electric shock.
•
The temperature rating of the cable should be 80°C or more.
WIRING PRECAUTIONS
•
Do not supply power to the [24V] terminal (24 V DC service power supply) on the main unit.
Doing so may cause damage to the product.
•
Perform class D grounding (grounding resistance: 100  or less) to the grounding terminal on the main unit with a wire 2 mm2 or thicker.
Do not use common grounding with heavy electrical systems (refer to Section 8.3).
•
Connect the AC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Noise resistance may be lower when the L and N wires of an AC power supply are not wired correctly.
Please wire using the correct polarity.
•
Connect the DC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Do not wire vacant terminals externally.
Doing so may damage the product.
•
When drilling screw holes or wiring, make sure cutting or wire debris does not enter the ventilation slits.
Failure to do so may cause fire, equipment failures or malfunctions.
•
Make sure to properly wire to the main unit in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
Make sure to properly wire to the main unit in accordance with the rated voltage, current, and frequency of each terminal.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Tighten the screws using a Phillips-head screwdriver No.2 (shaft diameter 6mm (0.24”) or less). Make sure that the screwdriver
does not touch the partition part of the terminal block.
•
Make sure to properly wire to the terminal block (European type) in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Twist the end of strand wire and make sure that there are no loose wires.
-
Do not solder-plate the electric wire ends.
-
Do not connect more than the specified number of wires or electric wires of unspecified size.
-
Affix the electric wires so that neither the terminal block nor the connected parts are directly stressed.

<!-- page: 61 -->
7 Installation In Enclosure
55
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
1
Introduction
2
Features and
Part Names
3
Product
Introduction
4
Specifications
5
Version and
Peripheral
Devices
6
System
Configuration
7
Installation
8
Preparation and
Power Supply
Wiring
9
Input Wiring
10
High-Speed
Counters
7.1 Installation location
7.1
Installation location
Use the PLC under the environmental conditions complying with the generic specifications (Section 4.1).
7.1.1
Installation location in enclosure
7.1.2
Space in enclosure
Special adapter can be connected on the left sides of the main unit.
If you intend to add special adapter in the future, keep necessary spaces on the left sides.
Notes
•
Keep a space of 50 mm (1.97") or more between the unit main body and another device or structure.
Install the unit as far away as possible from high-voltage lines, high-voltage devices and power equipment. Failure to do so may cause
fire, equipment failures or malfunctions.
•
To prevent temperature rise, do not install the PLC on a floor, a ceiling or a vertical surface.
Install it horizontally on a wall as shown in Subsection 7.1.1.
≥ 50 mm (1.97˝)
A
A
A
A
A
FX3S Series
main unit
FX3U-4AD-ADP
FX3S-CNV-ADP

<!-- page: 62 -->
FX3S Series Programmable Controllers 7 Installation In Enclosure
User's Manual - Hardware Edition _7.2 Examination for Installing Method in Enclosure_

**7.2** **Examination for Installing Method in Enclosure**

Examine the installation location of PLC in consideration of the environmental conditions (generic
specifications).
The PLC can be installed by the following two methods.

**1.** **Installing on DIN rail**

       - The PLC can be installed on a DIN46277 rail (35 mm (1.38") wide).

       - The PLC can be easily moved and removed.

       - The PLC is installed higher by the height of the DIN rail.

 **For details on the procedures on mounting and removing the DIN rail, refer to Section 7.3.**

**2.** **Direct installing (with screws)**

       - The PLC can be installed directly in the enclosure with M4 screws.

 **For the mounting hole pitch, refer to Section 7.4.**

**7.3** **Procedures for Installing on and Detaching from DIN Rail**

The main unit can be installed on a DIN46277 rail (35 mm (1.38") wide).

**7.3.1** **Preparation for installation**

**1.** **Connecting extension devices**
Some extension devices must be mounted on the main unit before the unit is installed in the enclosure.

       - Mount the special adapter or connector conversion adapter (FX3S-CNV-ADP) on the main unit before
installing the main unit to the enclosure.

       - The expansion boards, display module and memory cassette can be fitted to the main unit after it is
installed.

**2.** **Affixing the dust proof sheet**
The dust proof sheet should be affixed to the ventilation port before beginning the installation and wiring work
Be sure to remove the dust proof sheet when the installation and wiring work is completed.

 **For the affixing procedure, refer to the instructions on the dust proof sheet.**

**56**

<!-- page: 63 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**7.3.2** **Installation of main unit**

7 Installation In Enclosure

_7.3 Procedures for Installing on and Detaching from DIN Rail_

The main unit must be installed before installing a special adapter or connector conversion adapter (FX3SCNV-ADP) on the enclosure.

 **For the connection procedure, refer to Subsection 7.5.3 and Subsection 7.5.4.**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

**Installation procedure**
# **1 Push out all DIN rail mounting hooks (A in the**

**right figure).**

# **2 Fit the upper edge of the DIN rail mounting**

**groove (B in the right figure) onto the DIN rail.**

B

# **3 Lock the DIN rail mounting hooks (C in the following figure) while pressing**

**the PLC against the DIN rail.**

**57**

<!-- page: 64 -->
FX3S Series Programmable Controllers 7 Installation In Enclosure
User's Manual - Hardware Edition _7.3 Procedures for Installing on and Detaching from DIN Rail_

**7.3.3** **Removal of main unit**

**Removal procedure**
# **1 Open the terminal block cover, and remove the**

**lower terminal block cover (A in the right figure).**

A
# **2 Disconnect the connecting cables (including**

**expansion board and special adapters).**
# **3 Insert the tip of a flathead screwdriver into the**

**hole of the DIN rail mounting hook (B in the right**
**figure).**

This step also applies for the DIN rail mounting hooks of the
special adapters.
# **4 Move the flathead screwdriver as shown in the**

**right figure to draw out the DIN rail mounting**
**hooks of all devices.**
# **5 Remove the product from the DIN rail (C in the**

**right figure).**
# **6 Push in the DIN rail mounting hooks (D in the**

**right figure).**

C

B

**58**

<!-- page: 65 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

7 Installation In Enclosure

_7.4 Procedures for Installing Directly (with M4 screws)_

**7.4** **Procedures for Installing Directly (with M4 screws)**

The product can be installed directly in the enclosure (with screws).

**7.4.1** **Hole pitches for direct mounting**

The product mounting hole pitches are shown below.

**1.** **Main unit (A)**

Unit: mm (inches)

||W|||
|---|---|---|---|
||||90 (3.55˝)|
|A||82 (3.23˝)||
|A||||

||Model name|Mounting hole pitch (W)|
|---|---|---|
|**A**|FX3S-10MR/ES|52 (2.05")|
|**A**|FX3S-10MT/ES||
|**A**|FX3S-10MT/ESS||
|**A**|FX3S-10MR/DS||
|**A**|FX3S-10MT/DS<br>||
|**A**|FX3S-10MT/DSS||
|**A**|FX3S-14MR/ES||
|**A**|FX3S-14MT/ES||
|**A**|FX3S-14MT/ESS||
|**A**|FX3S-14MR/DS||
|**A**|FX3S-14MT/DS||
|**A**|FX3S-14MT/DSS||
|**A**|FX3S-20MR/ES|67 (2.64")|
|**A**|FX3S-20MT/ES||
|**A**|FX3S-20MT/ESS||
|**A**|FX3S-20MR/DS||
|**A**|FX3S-20MT/DS||
|**A**|FX3S-20MT/DSS||
|**A**|FX3S-30MR/ES(-2AD)|92 (3.63")|
|**A**|FX3S-30MT/ES(-2AD)||
|**A**|FX3S-30MT/ESS(-2AD)||
|**A**|FX3S-30MR/DS||
|**A**|FX3S-30MT/DS||
|**A**|FX3S-30MT/DSS||

Unit: mm (inches)

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

**2.** **Special adapter (B)**

2.5 (0.1˝)

||Model name|Mounting hole pitch (W)|
|---|---|---|
|**B**|FX3U-4AD-ADP<br>FX3U-4DA-ADP<br>FX3U-3A-ADP<br>FX3U-4AD-PT-ADP<br>FX3U-4AD-PTW-ADP<br>FX3U-4AD-PNK-ADP<br>FX3U-4AD-TC-ADP<br>FX3U-232ADP(-MB)<br>FX3U-485ADP(-MB)|15.1 (0.6")|
|**B**|FX3U-ENET-ADP|20.5 (0.81″)|

**59**

<!-- page: 66 -->
FX3S Series Programmable Controllers 7 Installation In Enclosure
User's Manual - Hardware Edition _7.5 Connecting Methods for Main Unit and Extension Devices_

**7.4.2** **Example of mounting hole pitches**

The figure below shows an example when the FX3S-30MT/ES, FX3S-CNV-ADP and FX3U-232ADP(-MB) are
used.

|15.1 (0.6˝)|18.6 (0.74˝)||92 (3.63˝)|Unit: m||
|---|---|---|---|---|---|
|FX3S-30MT/ES<br>98 (3.86˝)<br>82 (3.23˝)<br>FX3S-CNV-ADP<br>FX3U-232ADP (-MB)||||||
|FX3S-30MT/ES<br>98 (3.86˝)<br>82 (3.23˝)<br>FX3S-CNV-ADP<br>FX3U-232ADP (-MB)|FX3S-CNV-ADP|||||
|FX3S-30MT/ES<br>98 (3.86˝)<br>82 (3.23˝)<br>FX3S-CNV-ADP<br>FX3U-232ADP (-MB)|FX3S-CNV-ADP|FX3S-30MT/ES|||82 (3.23˝)|
|FX3S-30MT/ES<br>98 (3.86˝)<br>82 (3.23˝)<br>FX3S-CNV-ADP<br>FX3U-232ADP (-MB)|FX3S-CNV-ADP|FX3S-30MT/ES||||

**7.4.3** **Installation of main unit**

Mount the special adapters and connector conversion adapter (FX3S-CNV-ADP) on the main unit before
installing the unit in the enclosure.

 **For the connection procedure, refer to Subsection 7.5.3 and Subsection 7.5.4.**

**Installation procedure**
# **1 Make mounting holes in the mounting surface**

**according to the external dimensions diagram.**
# **2 Fit the main unit (A in the right figure) based on the**

**holes, and secure it with M4 screws (B in the right**
**figure).**

The positions of screws, refer to Subsection 7.4.1.

**7.5** **Connecting Methods for Main Unit and Extension Devices**

This section explains the connecting methods for extension devices.

**7.5.1** **Connection of extension devices**

This subsection explains the method for connecting the main unit, expansion board, connector conversion
adapter and special adapters using the connection configuration example shown below.

**Example of configuration**

Connector
conversion

Expansion

Special conversion
adapter adapter board

adapter

FX3S Series

main unit

 **For the connection method A, refer to Subsection 7.5.2.**
 **For the connection method B, refer to Subsection 7.5.3.**
 **For the connection method C, refer to Subsection 7.5.4.**

**60**

<!-- page: 67 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

7 Installation In Enclosure

_7.5 Connecting Methods for Main Unit and Extension Devices_

**7.5.2** **Connecting method A - connection of expansion board**

This subsection explains how to connect the expansion board to the main unit.

**Connection procedure**
# **1 Remove the top cover (A in the right**

**figure) from the front face of the main unit.**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

# **2 Connect the expansion board to the**

**option connector (B in the right figure).**

# **3 Fix the expansion board (D in the right**

**figure) to the main unit with M3 tapping**
**screws (C in the right figure) supplied as**
**accessories of the expansion board.**

     - Tightening torque: 0.3 to 0.6 N•m

**61**

<!-- page: 68 -->
FX3S Series Programmable Controllers 7 Installation In Enclosure
User's Manual - Hardware Edition _7.5 Connecting Methods for Main Unit and Extension Devices_

**7.5.3** **Connecting method B - connection of connector conversion adapter**

This subsection explains how to connect the connector conversion adapter to the main unit.

**Connection procedure**
# **1 Remove the top cover (A in the right**

**figure) from the front face of the main unit.**

# **2 Connect the connector conversion**

**adapter (board) to the option connector**
**(B in the right figure) as shown in the right**
**figure, and fix it with M3 tapping screws**
**(C in the right figure) supplied as**
**accessories of the connector conversion**
**adapter.**

     - Tightening torque: 0.3 to 0.6 N•m

 **Proceed to the step 4 when using the AC power type**

**main unit.**
 **Proceed to the step 3 when using the DC power type**

**main unit.**
# **3 Attach the connector cover provided on**

**the DC power type connector (D in the**
**right figure) to the AC power type**
**connector (E in the right figure).**

# **4 Connect the connector conversion adapter (main body) to the connector**

**(F in the follow figure) provided on the connector conversion adapter (board)**
**as shown in the follow figure.**

**[In the case of AC power type main unit]** **[In the case of DC power type main unit]**

**62**

<!-- page: 69 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

7 Installation In Enclosure

_7.5 Connecting Methods for Main Unit and Extension Devices_

# **5 Fix the connector conversion adapter (main body) to the main unit with M3**

**tapping screws (G in the follow figure) supplied as accessories of the**
**connector conversion adapter.**

       - Tightening torque: 0.3 to 0.6 N•m

**Caution**

Mounting holes to be used vary depending on the power type of the main unit.
Make sure to connect the connector conversion adapter (main body) using the proper mounting holes. The
main unit may be damaged if the proper mounting holes are not used.

**[In the case of AC power type main unit]** **[In the case of DC power type main unit]**

**7.5.4** **Connecting method C - connection of special adapter**

This subsection explains how to connect the special adapter to the main unit.
When connecting the special adapter, it is necessary to attach the connector conversion adapter before the
special adapter using the method described in the preceding subsection.

**Connection procedure**
# **1 Slide the special adapter connecting hooks**

**(A in the right figure) of the main unit.**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

When adding a special adapter to the special adapter
that has been connected to the connector conversion
adapter, read "connector conversion adapter" as
"special adapter." (This applies to the following steps.)

# **2 Connect the special adapter (B in**

**the right figure) to the connector**
**conversion adapter as shown in the**
**right figure.**

# **3 Slide the special adapter connecting**

**hooks (A in the right figure) of the**
**connector conversion adapter to**
**secure the special adapter (B in the**
**right figure).**

2

**63**

<!-- page: 70 -->
FX3S Series Programmable Controllers 7 Installation In Enclosure
User's Manual - Hardware Edition _7.6 Application of labels_

**7.6** **Application of labels**

The label is packed together with the expansion board (FX3G-485-BD, FX3G-485-BD-RJ, FX3G-8AV-BD).
Place it in a position where it can be seen easily for simple reference.

**7.6.1** **Application of Station No. label (FX3G-485-BD)**

The station No. label is packed together with the FX3G-485-BD.
Place it in a position where it can be seen easily for simple reference (as shown in the figure below).

When the memory cassette When the mem

is not used together

is used together

**7.6.2** **Application of Station No. label (FX3G-485-BD-RJ)**

The "station No." label is packed together with the FX3G-485-BD-RJ.
Place it in a position where it can be seen easily for simple reference (as shown in the figure below).

when the memory cassette   when the me

**64**

<!-- page: 71 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**7.6.3** **Application of trimmer layout Label (FX3G-8AV-BD)**

7 Installation In Enclosure

_7.6 Application of labels_

The trimmer layout label is packed together with the FX3G-8AV-BD.
Adhere it in a position where it can be seen easily for quick reference (as shown in the figure below).

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

**65**

<!-- page: 72 -->
66
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
8 Preparation for Wiring and Power Supply Wiring Procedures

8.
Preparation for Wiring and Power Supply Wiring
Procedures
DESIGN PRECAUTIONS
•
Make sure to have the following safety circuits outside of the PLC to ensure safe system operation even during external power supply
problems or PLC failure.
Otherwise, malfunctions may cause serious accidents.
1) Most importantly, have the following: an emergency stop circuit, a protection circuit, an interlock circuit for opposite movements
(such as normal vs. reverse rotation), and an interlock circuit (to prevent damage to the equipment at the upper and lower
positioning limits).
2) Note that when the PLC CPU detects an error, such as a watchdog timer error, during self-diagnosis, all outputs are turned off.
Also, when an error that cannot be detected by the PLC CPU occurs in an input/output control block, output control may be
disabled.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
3) If an overload of the 24 V DC service power supply occurs, the voltage automatically drops, inputs in the PLC are disabled, and all
outputs are turned off.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
4) Note that when an error occurs in a relay or transistor output device, the output could be held either on or off.
For output signals that may lead to serious accidents, external circuits and mechanisms should be designed to ensure safe
machinery operation in such a case.
DESIGN PRECAUTIONS
•
Do not bundle the control line together with or lay it close to the main circuit or power line. As a guideline, lay the control line at least
100 mm (3.94") or more away from the main circuit or power line.
Noise may cause malfunctions.
•
Install module so that excessive force will not be applied to peripheral device connectors.
Failure to do so may result in wire damage/breakage or PLC failure.
SECURITY PRECAUTIONS
•
To maintain the security (confidentiality, integrity, and availability) of the programmable controller and the system against
unauthorized access, denial-of-service (DoS) attacks, computer viruses, and other cyberattacks from unreliable networks and devices
via network, take appropriate measures such as firewalls, virtual private networks (VPNs), and antivirus solutions.

<!-- page: 73 -->
67
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
1
Introduction
2
Features and
Part Names
3
Product
Introduction
4
Specifications
5
Version and
Peripheral
Devices
6
System
Configuration
7
Installation
8
Preparation and
Power Supply
Wiring
9
Input Wiring
10
High-Speed
Counters
8 Preparation for Wiring and Power Supply Wiring Procedures

WIRING PRECAUTIONS
•
Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.
Failure to do so may cause electric shock or damage to the product.
•
Make sure to attach the terminal cover, offered as an accessory, before turning on the power or initiating operation after installation or
wiring work.
Failure to do so may cause electric shock.
•
The temperature rating of the cable should be 80°C or more.
WIRING PRECAUTIONS
•
Do not supply power to the [24V] terminal (24 V DC service power supply) on the main unit.
Doing so may cause damage to the product.
•
Perform class D grounding (grounding resistance: 100  or less) to the grounding terminal on the main unit with a wire 2 mm2 or
thicker.
Do not use common grounding with heavy electrical systems (refer to Section 8.3).
•
Connect the AC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Noise resistance may be lower when the L and N wires of an AC power supply are not wired correctly.
Please wire using the correct polarity.
•
Connect the DC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Do not wire vacant terminals externally.
Doing so may damage the product.
•
When drilling screw holes or wiring, make sure cutting or wire debris does not enter the ventilation slits.
Failure to do so may cause fire, equipment failures or malfunctions.
•
Make sure to properly wire to the main unit in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
Make sure to properly wire to the main unit in accordance with the rated voltage, current, and frequency of each terminal.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Tighten the screws using a Phillips-head screwdriver No.2 (shaft diameter 6mm (0.24”) or less). Make sure that the screwdriver
does not touch the partition part of the terminal block.
•
Make sure to properly wire to the terminal block (European type) in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Twist the end of strand wire and make sure that there are no loose wires.
-
Do not solder-plate the electric wire ends.
-
Do not connect more than the specified number of wires or electric wires of unspecified size.
-
Affix the electric wires so that neither the terminal block nor the connected parts are directly stressed.

<!-- page: 74 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**8.1** **Preparation for Wiring**

**8.1.1** **Wiring procedures**

8 Preparation for Wiring and Power Supply Wiring Procedures

_8.1 Preparation for Wiring_

Before starting wiring work, make sure that the main power is off.
# **1 Prepare the parts for wiring.**

Prepare the solderless terminals and cables necessary for wiring.

 **For details, refer to Section 8.2.**
# **2 Wire the power supply terminals.**

In the case of AC power type

     - Connect the power supply to the terminals [L] and [N].

In the case of DC power type

Provide the power supply circuit with the protection circuit shown in this subsection.

 **For details, refer to Section 8.4.**

**(Class D).**

Connect a class D ground wire to the terminal.

 **For details, refer to Section 8.3 and Section 8.4.**
# **4 Wire the input [X] terminals.**

For input, select sink or source input by the following connection.

In the case of AC power type

     - For sink input, connect the [24V] and [S/S] terminals.

     - For source input, connect the [0V] and [S/S] terminals.

In the case of DC power type

Connect sensors and switches to the terminals.

 **For details, refer to Chapter 9.**
# **5 Wire the output [Y] terminals.**

Connect loads to the terminals.

 **For details, refer to Chapter 12.**

**68**

<!-- page: 75 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**8.2** **Cable Connecting Procedures**

8 Preparation for Wiring and Power Supply Wiring Procedures

_8.2 Cable Connecting Procedures_

The cable connecting procedures are explained below.

**8.2.1** **Terminal block [Main unit]**

The terminal block of main unit is the M3 screw.

 **For the terminal block of a built-in analog input, refer to Chapter 11.**

**1.** **Terminal block screw size and tightening torque**
The terminal block screw and tightening torque is shown below.

|Product|Terminal screw|Tightening torque|
|---|---|---|
|Main unit|M3|0.5 to 0.8 N•m|

**2.** **Wire end treatment**
The solderless terminal size depends on the terminal screw size and wiring method.

         - Use solderless terminals of the following size.

         - Tighten the terminals to a torque of 0.5 to 0.8 N•m.
Do not tighten terminal screws with a torque outside the above-mentioned range. Failure to do so may
cause equipment failures or malfunctions.

       - When one wire is connected to one terminal

Crimp
terminal

Terminal
screw

6.2 mm (0.24˝)
or less

6.2 mm (0.24˝)
or less

**<Reference>**

φ3.2 (0.13˝)

φ3.2 (0.13˝)

|Terminal manufacturer|Type No.|Applicable cable|Certification|Pressure bonding tool|
|---|---|---|---|---|
|J.S.T. Mfg. Co., Ltd.|FV1.25-B3A|AWG22 to 16|UL Listed|YA-1 (J.S.T. Mfg. Co., Ltd.)|
|J.S.T. Mfg. Co., Ltd.|FV2-MS3|AWG16 to 14|||

- When two wires are connected to one terminal [*1]

Terminal
screw

Terminal Crimp

or less

φ3.2 (0.13˝) 6.3 mm ( or more

6.2 mm (0.24˝)
or less

**<Reference>**

φ3.2 (0.13˝)

|Terminal manufacturer|Type No.|Applicable cable|Certification|Pressure bonding tool|
|---|---|---|---|---|
|J.S.T. Mfg. Co., Ltd.|FV1.25-B3A|AWG22 to 16|UL Listed|YA-1 (J.S.T. Mfg. Co., Ltd.)|

*1. To adapt the LVD directive (EN61010-2-201:2013) of the EC directive, avoid the wiring with two wires
to the built-in terminal, and take an appropriate action such as adding an external terminal.
For the time of compliance with the LVD directive (EN61010-2-201:2013), refer to Requirement for
Compliance with LVD directive.

**69**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

<!-- page: 76 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

8 Preparation for Wiring and Power Supply Wiring Procedures

_8.2 Cable Connecting Procedures_

**8.2.2** **Terminal block (for European) [expansion board and special adapters]**

The expansion boards and special adapters of a terminal block type have terminal blocks for European.

**1.** **Applicable products**

|Classification|Model name|
|---|---|
|Expansion board|FX3G-4EX-BD, FX3G-2EYT-BD, FX3G-485-BD, FX3G-2AD-BD, FX3G-1DA-BD|
|Special adapters|FX3U-485ADP(-MB), FX3U-4AD-ADP, FX3U-4DA-ADP, FX3U-3A-ADP, FX3U-4AD-PT-ADP, FX3U-4AD-PTW-ADP,<br>FX3U-4AD-PNK-ADP, FX3U-4AD-TC-ADP|

**2.** **Compliant electric wires and tightening torque**

||Electric wire size<br>(stranded wire/solid wire)|Tightening<br>torque|End treatment|
|---|---|---|---|
|One electric wire|0.3 to 0.5 mm2<br>(AWG 22 to 20)|0.22 to 0.25 N•m|•<br>Remove the coating of the stranded wire, twist the core<br>wires, and connect the wires directly.<br>•<br>Remove the coating from the solid wire, and connect the wire<br>directly.|
|Two electric wires|0.3 mm2 (AWG 22)2|||
|Bar terminal with<br>insulating sleeve|0.3 to 0.5 mm2<br>(AWG 22 to 20)<br>(Refer to the following outline<br>drawing of bar terminal.)||•<br>Bar terminal with insulating sleeve (recommended product)<br>AI 0.5-8WH: Phoenix Contact<br>•<br>Caulking tool<br>CRIMPFOX 6*1: Phoenix Contact<br>(CRIMPFOX 6T-F*2: Phoenix Contact)|

*1. Old model name: CRIMPFOX ZA 3

*2. Old model name: CRIMPFOX UD 6

**3.** **Treatment of electric wire ends**
Treat the ends of stranded wires and solid wires without coating or using bar terminals with insulating sleeve.
Tighten the terminals to a torque of 0.22 to 0.25 N•m.
Do not tighten terminal screws with a torque outside the above-mentioned range. Failure to do so may cause
equipment failures or malfunctions.

  - Treatment of stranded wires and solid wires without coating

    - Twist the ends of stranded wires tightly so that loose wires will not stick
out.

    - Do not solder-plate the electric wire ends.

  - Treatment using bar terminal with insulating sleeve
It may be difficult to insert the electric wire into the insulating sleeve
depending on the thickness of the electric wire sheath. Select the electric
wire referring to the outline drawing.

**<Reference>**

|Manufacturer|Model name|Caulking tool|
|---|---|---|
|Phoenix Contact Co., Ltd|AI 0.5-8WH|CRIMPFOX 6*3<br>( or CRIMPFOX 6T-F*4)|

*3. Old model name : CRIMPFOX ZA 3

*4. Old model name : CRIMPFOX UD 6

**4.** **Tool**
For tightening the terminal, use a commercially available small screwdriver
having a straight form that is not widened toward the end as shown right.

**Note**

If the diameter of screwdriver grip is too small, tightening torque will not be
able to be achieved. To achieve the appropriate tightening torque shown in
the table above, use the following screwdriver or appropriate replacement
(grip diameter: approximately 25 mm (0.98")).

**<Reference>**

- Stranded wire/solid wire

- Bar terminal with insulating sleeve

Insulating sleeve

Contact area

0.4 mm (0.02˝)

With straight tip 2.5 mm (0.1˝)

**70**

<!-- page: 77 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

8 Preparation for Wiring and Power Supply Wiring Procedures

_8.2 Cable Connecting Procedures_

**8.2.3** **Grounding terminal of the FX3G-485-BD-RJ**

The grounding terminal of the FX3G-485-BD-RJ is a terminal blocks for Europe.

**1.** **Applicable cables**

**Electric wire size**

AWG 20 to 16

**2.** **Treatment of electric wire ends**

       - When using a stranded cable or solid cable as it is

         - Twist the end of the stranded cable so that loose wires will not stick out.

         - Do not solder-plate the end of the cable.

**3.** **Tightening torque**
Set the tightening torque to 0.5 to 0.6 N•m.
Do not tighten terminal screws with a torque outside the above-mentioned range.
Failure to do so may cause equipment failures or malfunctions.

**Caution**

When tightening a grounding terminal, use a screwdriver suitable for the terminal screw. The screwdriver
which does not suit the thread groove is used, tightening torque will not be able to be achieved. To achieve
the appropriate tightening torque shown in the above, use the following screwdriver or an appropriate
replacement.

**<Reference>**

**71**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

|Manufacturer|Model name|
|---|---|
|Phoenix Contact Co., Ltd|SZF 1-0.63.5|

<!-- page: 78 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

8 Preparation for Wiring and Power Supply Wiring Procedures

_8.2 Cable Connecting Procedures_

**8.2.4** **Grounding terminal of the FX3U-ENET-ADP**

The grounding terminal of the FX3U-ENET-ADP is a M2.5 screw.

**1.** **Applicable cables**

**Electric wire size**

0.5 to 1.5 mm [2 ] (AWG 20 to 16)

**2.** **Treatment of electric wire ends**

       - When using a stranded cable or solid cable as it is

         - Twist the end of the stranded cable so that loose wires will not stick out.

         - Do not solder-plate the end of the cable.

**3.** **Tightening torque**
Set the tightening torque to 0.4 to 0.5 N•m.
Do not tighten terminal screws with a torque outside the above-mentioned range.
Failure to do so may cause equipment failures or malfunctions.

**Caution**

When tightening a grounding terminal, use a screwdriver suitable for the terminal screw. The screwdriver
which does not suit the thread groove is used, tightening torque will not be able to be achieved. To achieve
the appropriate tightening torque shown in the above, use the following screwdriver or an appropriate
replacement.

**<Reference>**

**72**

|Manufacturer|Model name|Model number|
|---|---|---|
|Weidmuller Interface GmbH & Co. KG|SDIK PH0|9008560000|
|Weidmuller Interface GmbH & Co. KG|SD 0.6×3.5×100|9008330000|

<!-- page: 79 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**8.3** **Grounding**

Ground the PLC as stated below.

8 Preparation for Wiring and Power Supply Wiring Procedures

_8.3 Grounding_

- Perform class D grounding. (Grounding resistance: 100 or less)

- Ground the PLC independently if possible.
If it cannot be grounded independently, ground it jointly as shown below.

Independent grounding Shared grounding

Best condition Good condition Not allowed

Common grounding

Best condition

Shared grounding

Good condition

**Extension devices of PLC (except expansion board and special adapter)**

Independent grounding

Class D grounding
(grounding resistance: 100 Ω or less)

- Use ground wires thicker than AWG14 (2 mm [2] ).

- Position the grounding point as close to the PLC as possible to decrease the length of the ground wire.

**73**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

<!-- page: 80 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

8 Preparation for Wiring and Power Supply Wiring Procedures

_8.4 Examples of External Wiring [AC power type]_

**8.4** **Examples of External Wiring [AC power type]**

24 V DC service power supply of the main unit can be used as a power supply for loads.

Main unit

|||100 to 240 V AC|
|---|---|---|
|||PL<br>Power ON<br>Emergency<br>stop<br>MC<br>MC<br>Breaker|
||Class D grounding|MC|
|N|||

|S|/S|
|---|---|
|0|V|
|24|V|

|S|/S|
|---|---|
|0<br>|V<br>|

Power supply for load
connected to PLC output

For details on emergency stop
operation, refer to "DESIGN
PRECAUTIONS" at "Safety
Precautions" field.

**In the case of source input wiring**

*2 0V

||||*2|
|---|---|---|---|
||||*2|
||||*2|
|X<br>||7<br>0<br>1<br>M0||
||X|1||
||C|M0||
||Y|0||
||C|M3||
|||7||

*1. Connect the AC power supply to the L and N terminals (in any case of 100 V AC system and 200 V AC
system).
As for the details, see "WIRING PRECAUTIONS" at "Safety Precautions" field.

*2. The "0V" and "24V" terminals are located on the output terminal side.
For details on the terminal layout, refer to Section 4.7.

**74**

<!-- page: 81 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

8 Preparation for Wiring and Power Supply Wiring Procedures

_8.5 Examples of External Wiring [DC power type]_

**8.5** **Examples of External Wiring [DC power type]**

Main unit

||24 V DC|
|---|---|
||PL<br>Power ON<br>Emergency<br>stop<br>MC<br>MC<br>Circuit protector|
|Class D<br>grounding|MC|

*2

|X||0<br>1<br>7|
|---|---|---|
||CO<br>|M0<br>|
|||0|

Load

Power supply for load
connected to PLC output

For details on emergency stop
operation, refer to "DESIGN
PRECAUTIONS" at "Safety
Precautions" field.

**In the case of source input wiring**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

|S|/S|
|---|---|
||•|
||•|

|C|M3|
|---|---|
|Y|7|

||||Class D<br>grounding|
|---|---|---|---|
|S<br><br>||||
|S<br><br>|S|/S||
|||•||
|||•||

*1. Connect DC power to [+] and [-] terminals.
As for the details, see "WIRING PRECAUTIONS" at "Safety Precautions" field.

*2. Do not connect with vacant terminal.

**75**

<!-- page: 82 -->
9 Input Wiring Procedures

76
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
9.
Input Wiring Procedures
DESIGN PRECAUTIONS
•
Make sure to have the following safety circuits outside of the PLC to ensure safe system operation even during external power supply
problems or PLC failure.
Otherwise, malfunctions may cause serious accidents.
1) Most importantly, have the following: an emergency stop circuit, a protection circuit, an interlock circuit for opposite movements
(such as normal vs. reverse rotation), and an interlock circuit (to prevent damage to the equipment at the upper and lower
positioning limits).
2) Note that when the PLC CPU detects an error, such as a watchdog timer error, during self-diagnosis, all outputs are turned off.
Also, when an error that cannot be detected by the PLC CPU occurs in an input/output control block, output control may be
disabled.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
3) If an overload of the 24 V DC service power supply occurs, the voltage automatically drops, inputs in the PLC are disabled, and all
outputs are turned off.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
4) Note that when an error occurs in a relay or transistor output device, the output could be held either on or off.
For output signals that may lead to serious accidents, external circuits and mechanisms should be designed to ensure safe
machinery operation in such a case.
DESIGN PRECAUTIONS
•
Do not bundle the control line together with or lay it close to the main circuit or power line. As a guideline, lay the control line at least
100 mm (3.94") or more away from the main circuit or power line.
Noise may cause malfunctions.
•
Install module so that excessive force will not be applied to peripheral device connectors.
Failure to do so may result in wire damage/breakage or PLC failure.
SECURITY PRECAUTIONS
•
To maintain the security (confidentiality, integrity, and availability) of the programmable controller and the system against
unauthorized access, denial-of-service (DoS) attacks, computer viruses, and other cyberattacks from unreliable networks and devices
via network, take appropriate measures such as firewalls, virtual private networks (VPNs), and antivirus solutions.

<!-- page: 83 -->
9 Input Wiring Procedures

77
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
1
Introduction
2
Features and
Part Names
3
Product
Introduction
4
Specifications
5
Version and
Peripheral
Devices
6
System
Configuration
7
Installation
8
Preparation and
Power Supply
Wiring
9
Input Wiring
10
High-Speed
Counters
WIRING PRECAUTIONS
•
Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.
Failure to do so may cause electric shock or damage to the product.
•
Make sure to attach the terminal cover, offered as an accessory, before turning on the power or initiating operation after installation or
wiring work.
Failure to do so may cause electric shock.
•
The temperature rating of the cable should be 80°C or more.
WIRING PRECAUTIONS
•
Do not supply power to the [24V] terminal (24 V DC service power supply) on the main unit.
Doing so may cause damage to the product.
•
Perform class D grounding (grounding resistance: 100  or less) to the grounding terminal on the main unit with a wire 2 mm2 or
thicker.
Do not use common grounding with heavy electrical systems (refer to Section 8.3).
•
Connect the AC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Noise resistance may be lower when the L and N wires of an AC power supply are not wired correctly.
Please wire using the correct polarity.
•
Connect the DC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Do not wire vacant terminals externally.
Doing so may damage the product.
•
When drilling screw holes or wiring, make sure cutting or wire debris does not enter the ventilation slits.
Failure to do so may cause fire, equipment failures or malfunctions.
•
Make sure to properly wire to the main unit in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
Make sure to properly wire to the main unit in accordance with the rated voltage, current, and frequency of each terminal.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Tighten the screws using a Phillips-head screwdriver No.2 (shaft diameter 6mm (0.24”) or less). Make sure that the screwdriver
does not touch the partition part of the terminal block.
•
Make sure to properly wire to the terminal block (European type) in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Twist the end of strand wire and make sure that there are no loose wires.
-
Do not solder-plate the electric wire ends.
-
Do not connect more than the specified number of wires or electric wires of unspecified size.
-
Affix the electric wires so that neither the terminal block nor the connected parts are directly stressed.

<!-- page: 84 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**9.1** **Before Starting Input Wiring**

**9.1.1** **Sink and source input**

9 Input Wiring Procedures

_9.1 Before Starting Input Wiring_

The input terminals (X) of the main unit are common to sink/source input of 24 V DC internal power.

**1.** **Differences between the sink input circuit and the source input circuit**

- Sink input [-common]
Sink input means a DC input signal with current-flow from the input
(X) terminal. When a sensor with a transistor output is connected,
NPN open collector transistor output can be used.

- Source input [+common]
Source input means a DC input signal with current-flow into the input
(X) terminal. When a sensor with a transistor output is connected,
PNP open collector transistor output can be used.

|L<br>N<br>24<br>0<br>S/<br>X||||
|---|---|---|---|
|24<br>N<br>L<br>X<br>S/<br>0||||
|24<br>N<br>L<br>X<br>S/<br>0||||
|24<br>N<br>L<br>X<br>S/<br>0||||
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0||V<br><br>|
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|||
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|2|V|
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|0||
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|||
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|S/|S|

|L<br>N<br>24<br>0<br>S/<br>X||||
|---|---|---|---|
|24<br>N<br>L<br>X<br>S/<br>0||||
|24<br>N<br>L<br>X<br>S/<br>0||||
|24<br>N<br>L<br>X<br>S/<br>0||||
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0||V<br><br><br>S<br>V|
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0||V|
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|2||
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|0||
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|||
|24<br>N<br>L<br>X<br>S/<br>0|24<br><br>0|S/|S|

**2.** **Method of switching between sink/source input**
To switch the input type to sink or source input, wire the [S/S] terminal to the [0V] or [24V] ([-] or [+]) terminal.

  - In the case of AC power type

    - Sink input: [24V] terminal and [S/S] terminal are connected.

    - Source input: [0V] terminal and [S/S] terminal are connected.

 **For wiring examples, refer to Subsection 9.2.3.**

  - In the case of DC power type

    - Sink input: [+] terminal and [S/S] terminal are connected.

    - Source input: [-] terminal and [S/S] terminal are connected.

 **For wiring examples, refer to Subsection 9.2.4.**

**3.** **Cautions for using**
Mixed use of sink/source inputs.
It is possible to set all input terminals (X) of the main unit to either sink input or source input mode.
However, a mixture of sink and source input terminals cannot be set within a single unit.

**Differences from FX1S PLCs in input specifications (reference)**

Sink input type only FX1S PLCs (manuals in Japanese are supplied) and sink/source input type FX1S PLCs
(manuals in English are supplied) have different model names.

  - For sink input type only FX1S PLCs, the [S/S] terminal and the [24V] terminal are connected internally,
unlike in FX3S PLCs.
When replacing a sink input type only FX1S PLC with a FX3S PLC, short-circuit the [S/S] and [24V]
terminals, and use the [0V] terminal of the FX3S as the [COM] terminal of the FX1S for wiring.

  - Sink/source input type FX1S PLCs are configured in sink or source input mode using external wiring in the
same way as FX3S PLCs.

**78**

<!-- page: 85 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**9.2** **24 V DC input (Sink and source input type)**

9 Input Wiring Procedures

_9.2 24 V DC input (Sink and source input type)_

This section explains handling of 24 V DC inputs in the main unit, precautions on input device connection, and
external wiring examples.

 **For the input specifications, refer to Section 4.3.**
 **For specifications and wiring examples of the built-in analog inputs, refer to Chapter 11.**

**9.2.1** **Handling of 24 V DC input**

**1.** **Input terminals**

**Sink input**
When a no-voltage contact or NPN open collector transistor
output is connected between an input (X) terminal and the [0V]
terminal and the circuit is closed, the input (X) turns on.
Then, the input display LED lights.

**Source input**
When a no-voltage contact or PNP open collector transistor
output is connected between an input (X) terminal and the

[24V] terminal and the circuit is closed, the input (X) turns on.
Then, the input display LED lights.

|L<br>N<br>S/<br>0<br>24<br>*<br>X0<br>X0<br>X0|||Fuse<br>100 to 240 V AC<br>S<br>V|
|---|---|---|---|
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/||||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/||||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/||||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/||||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/||||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S|S||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S||V|
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S|0||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S|||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S|2|V|
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S|X0|00|
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S|X0|01|
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S|||
|N<br>L<br>X0<br>X0<br>X0<br>*<br>24<br>0<br>S/|*<br>24<br>0<br>S|X0|07|

||L||
|---|---|---|
|*<br>24<br>0<br>S|S||
|*<br>24<br>0<br>S||V|
|*<br>24<br>0<br>S|0||
|*<br>24<br>0<br>S||V|
|*<br>24<br>0<br>S|2||
|*<br>24<br>0<br>S|X0|00|
|*<br>24<br>0<br>S|X0|01|
|*<br>24<br>0<br>S|||
|*<br>24<br>0<br>S|X0|07|

**RUN terminal setting**
X000 to X017 (up to the largest input number in the main unit [*1] ) of the main unit can be used as RUN input
terminals by setting parameters.

*1. X000 to X005 in the FX3S-10M  main unit, X000 to X007 in the FX3S-14M  main unit and X000 to
X013 in the FX3S-20M  main unit

 **For the functions of the RUN terminals, refer to Subsection 14.2.1.**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

**2.** **Input circuit**

**Function of input circuit**
The primary and secondary circuits for input are insulated with a photocoupler, and the second circuit is
provided with a C-R filter.
The C-R filter is designed to prevent malfunctions caused by chattering of the input contact and noise from
the input line.
There is a delay of approx. 10 ms in response to input-switching from ON to OFF and from OFF to ON.

**Change of filter time**
X000 to X017 have digital filters, and the filter time can be changed in increments of 1 ms in the range from 0
to 15 ms through special data register (D8020). When 0 is specified for the time, the input filter values are set
as shown in the following table.

**79**

|Input number|Input filter value when 0 is specified|
|---|---|
|X000, X001|10s<br>|
|X002 to X007|50s<br>|
|X010 to X017|200s|

<!-- page: 86 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

9 Input Wiring Procedures

_9.2 24 V DC input (Sink and source input type)_

**3.** **Input sensitivity**
The PLC input current and input sensitivity are shown in the following table.
When there is a series diode or resistance at the input contact or there is a parallel resistance or leakage
current at the input contact, wire the terminals in accordance with the Subsection 9.2.2.

**Item** **X000 to X007** **X010 to X017**

Input signal voltage

Input sensitivity current

||AC power type: 2 DC power type:|
|---|---|
||7 mA|
|ON|4.5 mA or more|
|OFF||

**9.2.2** **Instructions for connecting input devices**

**1.** **In the case of no-voltage contact**
The input current of this PLC is 7 mA/24 V DC. (5 mA/24 V DC in X010 or later)
Use input devices applicable to this minute current.
If no-voltage contacts (switches) for large current are used, contact failure may occur.

|Input number|Input current|
|---|---|
|X000 to X007|7 mA/24 V DC|
|X010 to X017|5 mA/24 V DC|

**<Example> Products of OMRON**

|Type|Model name|
|---|---|
|Microswitch|Models Z, V and D2RV|
|Proximity switch|Model TL|

|Type|Model name|
|---|---|
|Operation switch<br>|Model A3P|
|Photoelectric switch<br>|Model E3S|

**2.** **In the case of input device with built-in series diode**
The voltage drop of the series diode should be approx. 4 V or less.
When lead switches with a series LED are used, up to two switches can be connected in series.
Also make sure that the input current is over the input-sensing level while the switches are ON.

**80**

<!-- page: 87 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

9 Input Wiring Procedures

_9.2 24 V DC input (Sink and source input type)_

**3.** **In the case of input device with built-in parallel resistance**
Use a device having a parallel resistance, Rp, of 15 k or more.
If the resistance is less than 15 k, connect a bleeder resistance, Rb (k), obtained by the following formula
as shown in the following figure.

4Rp
Rb (k Ω ) ≤
15-Rp

**4.** **In the case of 2-wire proximity switch**

Use a two-wire proximity switch whose leakage current, I, is 1.5 mA or less when the switch is off.
When the current is larger than 1.5 mA, connect a bleeder resistance, Rb (k), determined by the following
formula.

6
Rb (kΩ) ≤
I -1.5

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

**81**

<!-- page: 88 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**9.2.3** **Examples of external wiring [AC power type]**

9 Input Wiring Procedures

_9.2 24 V DC input (Sink and source input type)_

*1

|*4|0 V|
|---|---|
|*4||
|*4||
|*4||

|X<br>|||
|---|---|---|
|X||1|
||X|~~2~~|

|Sink input|||
|---|---|---|
|X<br>S<br>0<br>24<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance||Fuse<br>Class D<br>grounding|
|X<br>S<br>0<br>24<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance|||
|X<br>S<br>0<br>24<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance|||
|X<br>S<br>0<br>24<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance|N||

**2.** **Source input**

*1

*4 0 V *4

X

|Main unit<br>S<br>0<br>24<br>X<br>X<br>X<br>Input<br>impedance||Fuse<br>Class D<br>grounding|
|---|---|---|
|Main unit<br>Input<br>impedance<br>X<br>S<br>0<br>24<br><br><br>X<br>X|||
|Main unit<br>Input<br>impedance<br>X<br>S<br>0<br>24<br><br><br>X<br>X|||
|Main unit<br>Input<br>impedance<br>X<br>S<br>0<br>24<br><br><br>X<br>X|N||

*1. Handle the power supply circuit correctly in accordance with Chapter 8 "Preparation for Wiring and
Power Supply Wiring Procedures."

*2. For an input device having a parallel resistance or a two-wire proximity switch, a bleeder resistance
may be required.

*3. In the case of sink input wiring, short-circuit the [S/S] terminal and the [24V] terminal of the main unit.
In the case of source input wiring, short-circuit the [S/S] terminal and the [0V] terminal of the main unit.

*4. The "0V" and "24V" terminals are located on the output terminal side.
For details on the terminal layout, refer to Section 4.7.

**82**

<!-- page: 89 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**9.2.4** **Examples of external wiring [DC power type]**

9 Input Wiring Procedures

_9.2 24 V DC input (Sink and source input type)_

*1

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

|X<br>|||
|---|---|---|
|X||1|
||X|~~2~~|

|Sink input||
|---|---|
|X<br>S<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance|Fuse<br>Class D<br>grounding|
|X<br>S<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance||
|X<br>S<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance||
|X<br>S<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance||
|X<br>S<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance||
|X<br>S<br><br><br>X<br>X<br>Main unit<br>Input<br>impedance||

**2.** **Source input**

*1

X

|Main unit<br>S<br>X<br>X<br>X<br>Input<br>impedance|Fuse<br>Class D<br>grounding|
|---|---|
|Main unit<br>Input<br>impedance<br>X<br>S<br><br><br>X<br>X||
|Main unit<br>Input<br>impedance<br>X<br>S<br><br><br>X<br>X||
|Main unit<br>Input<br>impedance<br>X<br>S<br><br><br>X<br>X||
|Main unit<br>Input<br>impedance<br>X<br>S<br><br><br>X<br>X||
|Main unit<br>Input<br>impedance<br>X<br>S<br><br><br>X<br>X||

*1. Handle the power supply circuit correctly in accordance with Chapter 8 "Preparation for Wiring and
Power Supply Wiring Procedures."

*2. For an input device having a parallel resistance or a two-wire proximity switch, a bleeder resistance
may be required.

*3. In the case of sink input wiring, short-circuit the [S/S] terminal and the [+] terminal of the main unit.
In the case of source input wiring, short-circuit the [S/S] terminal and the [-] terminal of the main unit.

*4. Do not connect with vacant terminal.

**83**

<!-- page: 90 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**9.3** **Input Interruption (I00**  **to I50**  **)**

9 Input Wiring Procedures

_9.3 Input Interruption (I00_  _to I50_  _)_

The main unit is provided with an input interruption function and has 6 interruption input points.
Make sure that the ON duration or OFF duration of interruption input signals is 10 s or more (X000, X001) or
50 s or more (X002 to X005).
 **For details on programming, refer to the programming manual.**

**9.3.1** **Allocation of pointers to input numbers (input signal ON/OFF duration)**

**Input**
**number**

10 s or more

50 s or more

|Interrupt pointer||Interrupt disable control|
|---|---|---|
|**Interruption on**<br>**leading edge**|**Interruption on**<br>**trailing edge**||
|I001|I000|M8050|
|I101|I100|M8051|
|I201|I200|M8052|
|I301|I300|M8053|
|I401|I400|M8054|
|I501|I500|M8055|

**9.3.2** **Cautions for input interruption**

**1.** **Non-overlap of input numbers**
The input terminals X000 to X005 can be used for high-speed counter, input interruption, pulse catch, SPD
instruction, ZRN instruction, DSZR instruction and general-purpose inputs.
Take care not to overlap the input numbers.

**2.** **Cautions in wiring**
It is recommended to use shielded twisted-pair cables for connection cables.

**84**

<!-- page: 91 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**9.3.3** **Examples of external wiring**

9 Input Wiring Procedures

_9.3 Input Interruption (I00_  _to I50_  _)_

It is recommended to use shielded twisted-pair cables for connection cables.
Ground the shield of each shielded cable only on the PLC side.

**1.** **Examples of input interruption (I000 or I001) wiring using X000**
When another input terminal is used, wire it according to the following diagrams.

1) When 24 V DC service power supply is used

**Sink wiring** **Source wiring**

|L||
|---|---|
|L|Class D grounding*1|
|N||

|L||
|---|---|
|L|Class D grounding*1|
|N||

|S/|S|
|---|---|
|0|V|
|24|V|

|S/|S|
|---|---|
|0|V|
|24|V|

2) When 24 V DC external power supply is used

**Sink wiring** **Source wiring**

24 V DC

|L||
|---|---|
|L|Class D grounding*1|
|N||

|L||
|---|---|
|L|Class D grounding*1|
|N||

|S/|S|
|---|---|
|0|V|
|24|V|

|S/|S|
|---|---|
|0|V|
|24|V|

24 V DC

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

*1. The grounding resistance should be 100  or less.

**85**

<!-- page: 92 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**9.4** **Pulse Catch (M8170 to M8175)**

9 Input Wiring Procedures

_9.4 Pulse Catch (M8170 to M8175)_

The main unit is provided with a pulse catch function and has 6 pulse catch input points.

 **For details on programming, refer to the programming manual.**

**9.4.1** **Allocation of special memories to input numbers (ON duration of input signals)**

**9.4.2** **Cautions for pulse catch**

**1.** **Non-overlap of input numbers**
The input terminals X000 to X005 can be used for high-speed counter, input interruption, pulse catch, SPD
instruction, ZRN instruction, DSZR instruction and general-purpose inputs.
Take care not to overlap the input numbers.

**2.** **Cautions in wiring**
It is recommended to use shielded twisted-pair cables for connection cables.

**86**

<!-- page: 93 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**9.4.3** **Examples of external wiring**

It is recommended to use shielded twisted-pair cables for connection cables.
Ground the shield of each shielded cable only on the PLC side.

9 Input Wiring Procedures

_9.4 Pulse Catch (M8170 to M8175)_

**1.** **Examples of pulse catch (M8170) wiring using X000**
When another input terminal is used, wire it according to the following diagrams.

1) When 24 V DC service power supply is used

**Sink wiring** **Source wiring**

|L||
|---|---|
|L|Class D grounding*1|
|N||

|L||
|---|---|
|L|Class D grounding*1|
|N||

|S/|S|
|---|---|
|0|V|
|24|V|

|S/|S|
|---|---|
|0|V|
|24|V|

2) When 24 V DC external power supply is used

**Sink wiring** **Source wiring**

24 V DC

|L||
|---|---|
|L|Class D grounding*1|
|N||

|L||
|---|---|
|L|Class D grounding*1|
|N||

|S/|S|
|---|---|
|0|V|
|24|V|

|S/|S|
|---|---|
|0|V|
|24|V|

24 V DC

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

*1. The grounding resistance should be 100  or less.

**87**

<!-- page: 94 -->
FX3S Series Programmable Controllers 10 Use of High-speed Counters
User's Manual - Hardware Edition _10.1 Outline_

#### **10. Use of High-speed Counters**

**10.1** **Outline**

High-speed counters use input terminals (X000 to X007) of the main unit for inputs, and offer counting up to
60 kHz (1-phase).
Input terminals not used for high-speed counters are available for general-purpose inputs.

 **For the input specifications, refer to Section 4.3.**

**10.2** **Types of Counting and Operations**

The main unit has built-in 32-bit high speed bi-directional counters (1-phase 1-count input, 1-phase 2-count
input and 2-phase 2-count input).
For some high-speed counters, external reset input terminals or external start input terminals (start of
counting) can be selected.

**10.2.1** **Types and input signal forms**

The types and input signals (waveforms) of high-speed counters (1-phase 1-count input, 1-phase 2-count
input and 2-phase 2-count input) are shown below.

|High-speed<br>counter type|Input signal form|Counting direction|
|---|---|---|
|1-phase 1-count<br>input|UP/DOWN|Down-count or up-count is specified by turning on or off<br>M8235 to M8245.<br>ON  : Down-counting<br>OFF: Up-counting|
|1-phase 2-count<br>input|UP<br>DOWN<br>+1<br>+1<br>-1<br>-1|Up-count or down-count<br>The counting direction can be checked with M8246 to M8250.<br>ON  : Down-counting<br>OFF: Up-counting|
|2-phase 2-count<br>input|A-phase<br>B-phase<br>+1<br>+1<br>Up-counting<br>-1<br>-1<br>Down-counting|Automatic up-count or down-count according to change in<br>input status of phase A/B<br>The counting direction can be checked with M8251 to M8255.<br>ON  : Down-counting<br>OFF: Up-counting|

**10.2.2** **High-speed counter device notations**

The input terminal assignments for FX3S PLC high-speed counters can be switched when used in
combination with a special auxiliary relay. This section classifies these high-speed counter devices under the
following notations. Note that an "(OP)" input cannot be programmed.

|Standard device numbers|Switched device numbers|
|---|---|
|C248|C248 (OP)|
|C253|C253 (OP)|

**10.2.3** **Cautions in connecting mating device**

Encoders with the output forms in the following table can be connected to the input terminals. (The encoders
may not function correctly depending on electrical compatibility. Check the specifications in advance.)
Voltage output type encoders and absolute encoders cannot be connected to the high-speed counter input
terminals.

**88**

<!-- page: 95 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**10.3** **List of Device Numbers and Functions**

10 Use of High-speed Counters

_10.3 List of Device Numbers and Functions_

 **For details on the high-speed counter number (OP), refer to Subsection 10.2.2.**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

|High-speed counter type|Device No.<br>(counter)|Response<br>Frequency*1<br>(kHz)|External reset<br>input terminal|External start<br>input terminal|Data length|
|---|---|---|---|---|---|
|1-phase 1-count input|C235|60|None||32-bit<br>bi-directional<br>counter|
|1-phase 1-count input|C236|||||
|1-phase 1-count input|C237|10|None|||
|1-phase 1-count input|C238|||||
|1-phase 1-count input|C239|||||
|1-phase 1-count input|C240|||||
|1-phase 1-count input|C241|60|Provided|None||
|1-phase 1-count input|C242|10|Provided|None||
|1-phase 1-count input|C243|||||
|1-phase 1-count input|C244|10|Provided|||
|1-phase 1-count input|C245|||||
|1-phase 2-count input|C246|60|None||32-bit<br>bi-directional<br>counter|
|1-phase 2-count input|C248 (OP)|10|None|||
|1-phase 2-count input|C247|10|Provided|None||
|1-phase 2-count input|C248|||||
|1-phase 2-count input|C249|10|Provided|||
|1-phase 2-count input|C250|||||
|2-phase 2-count input|C251|30|None||32-bit<br>bi-directional<br>counter|
|2-phase 2-count input|C253 (OP)|5|None|||
|2-phase 2-count input|C252|5|Provided|None||
|2-phase 2-count input|C253|||||
|2-phase 2-count input|C254|5|Provided|||
|2-phase 2-count input|C255|||||

*1. When using multiple high-speed counters, make sure that the sum of used frequency does not exceed
the overall frequency.

 **For details on the overall frequency, refer to Section 10.7.**

**89**

<!-- page: 96 -->
FX3S Series Programmable Controllers 10 Use of High-speed Counters
User's Manual - Hardware Edition _10.4 Allocation of Device Numbers to Input Numbers_

**10.4** **Allocation of Device Numbers to Input Numbers**

The high-speed counter numbers are allocated to the input terminals X000 to X007 as shown in the following
table. The input terminals not allocated for high-speed counters can be used as general input terminals.

**10.4.1** **Allocation table**

U: Up-count input D: Down-count input A: A-phase input B: B-phase input
R: External reset input S: External start input

|High-speed counter type|High-speed counter No.|Input allocation||||||||
|---|---|---|---|---|---|---|---|---|---|
|**High-speed counter type**|**High-speed counter No.**|**X000**|**X001**|**X002**|**X003**|**X004**|**X005**|**X006**|**X007**|
|1-phase 1-count input|C235|**U/D**||||||||
|1-phase 1-count input|C236||**U/D**|||||||
|1-phase 1-count input|C237|||**U/D**||||||
|1-phase 1-count input|C238||||**U/D**|||||
|1-phase 1-count input|C239|||||**U/D**||||
|1-phase 1-count input|C240||||||**U/D**|||
|1-phase 1-count input|C241|**U/D**|**R**|||||||
|1-phase 1-count input|C242|||**U/D**|**R**|||||
|1-phase 1-count input|C243|||||**U/D**|**R**|||
|1-phase 1-count input|C244|**U/D**|**R**|||||**S**||
|1-phase 1-count input|C245|||**U/D**|**R**||||**S**|
|1-phase 2-count input|C246|**U**|**D**|||||||
|1-phase 2-count input|C247|**U**|**D**|**R**||||||
|1-phase 2-count input|C248||||**U**|**D**|**R**|||
|1-phase 2-count input|C248 (OP)*1||||**U**|**D**||||
|1-phase 2-count input|C249|**U**|**D**|**R**||||**S**||
|1-phase 2-count input|C250||||**U**|**D**|**R**||**S**|
|2-phase 2-count input|C251|**A**|**B**|||||||
|2-phase 2-count input|C252|**A**|**B**|**R**||||||
|2-phase 2-count input|C253||||**A**|**B**|**R**|||
|2-phase 2-count input|C253 (OP)*1||||**A**|**B**||||
|2-phase 2-count input|C254|**A**|**B**|**R**||||**S**||
|2-phase 2-count input|C255||||**A**|**B**|**R**||**S**|

*1. When a special auxiliary relay is driven in a program, the input terminals and their associated
functions are switched.

 **For the function switching method, refer to Subsection 10.9.2.**

**10.4.2** **Restriction of redundant use of input numbers**

The input terminals X000 to X007 can be used for high-speed counters, input interruption, pulse catch, SPD
instruction, ZRN instruction and DSZR instruction and general-purpose inputs.
Take care not to overlap the input numbers.

**90**

<!-- page: 97 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**10.5** **Handling of High-speed Counters**

**10.5.1** **1-phase 1-count input**

These counters are 32-bit up-count/down-count binary counters.

**Examples of program**

1) For C235

10 Use of High-speed Counters

_10.5 Handling of High-speed Counters_

#### **1** **2**

#### **3** **4** **5** **6** **7** **8**

Count input

2) For C244

Count input

External reset

Reset

The setting is (D1, D0)

- C235 counts the number of times the input terminal X000
switches from OFF to ON while X012 is on.

- While X011 is on, the counter resets when RST instruction
is executed.

- The counters C235 to C245 switch to the down-count or upcount mode by turning on or off M8235 to M8245.

- C244 starts counting immediately when the input terminal
X006 turns on while X012 is on. The count input terminal is
X000. The setting for this example is the data of the
indirectly designated data register (D1, D0).

- C244 can be reset by X011 on the sequence. For C244,
X001 is allocated as the external reset input. The counter
resets immediately when X001 turns on.

- The counters C235 to C245 switch to the down-count or upcount mode by turning on or off M8235 to M8245.

External start

**Example of operation**
The above counter C235 operates as shown below.

X010

Up-count Down-count Up-count

#### **9** **10**

**91**

<!-- page: 98 -->
FX3S Series Programmable Controllers 10 Use of High-speed Counters
User's Manual - Hardware Edition _10.5 Handling of High-speed Counters_

       - C235 is set to the up-count or down-count mode through interruption by the count input X000.

       - When the current value increases from -6 to -5, the output contact is set, and when the value decreases
from -5 to -6, it is reset.

       - The current value increases and decreases regardless of the operation of the output contact. However,
when the counter’s value increments from 2,147,483,647, it changes to -2,147,483,648. In the same
manner, when it decrements from -2,147,483,648, it changes to 2,147,483,647. (This type of counter is
called a ring counter.)

       - When RST instruction is executed after the reset input X011 turns on, the current counter's value resets to
0, and the output contact is restored.

       - The current value, output contact operation and reset status of counters are backed up (kept) even if the
power is turned off.

**10.5.2** **1-phase 2-count input**

These counters are 32-bit up-count/down-count binary counters.
The operations of the output contact according to the current value are the same as those of the abovementioned 1-phase 1-count input high-speed counters.

**Examples of program**

1) For C246

Up-counting

input

The setting is (D3, D2)

Down-counting

input

- While X012 is on, C246 increments the value when the
input terminal X000 switches from OFF to ON and
decrements the value when the input terminal X001
switches from OFF to ON.

- The down-count/up-count operations of C246 to C250 can
be monitored through the ON/OFF operations of M8246 to
M8250.

ON : Down-counting
OFF: Up-counting

- While X012 is on, C249 starts counting immediately when
the input terminal X006 turns on. The up-counting input
terminal is X000, and the down-counting input terminal is
X001.

- C249 can be reset on the sequence by X011. For C249,
X002 is allocated as reset input. When X002 turns on, C249
is immediately reset.

- The down-count/up-count operations of C246 to C250 can
be monitored through the ON/OFF operations of M8246 to
M8250.

ON : Down-counting
OFF: Up-counting

2) For C249

Down-counting

External start

input

input

**92**

<!-- page: 99 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**10.5.3** **2-phase 2-count input**

10 Use of High-speed Counters

_10.5 Handling of High-speed Counters_

These counters are 32-bit up-count/down-count binary counters.
The operations of the output contact according to the current value are the same as those of the abovementioned 1-phase 1-count input high-speed counters.

**Examples of program**

1) For C251

#### **1** **2** **3** **4** **5** **6** **7** **8**

A-phase

input

B-phase

input

2) For C254

- While X012 is on, C251 counts the operation of the input
terminals X000 (A-phase) and X001 (B-phase) through
interruption.

- While X011 is turned on, the counter is reset when RST
instruction is executed.

- When the current value exceeds the setting, Y002 turns on, and
when the current value becomes lower than the setting, Y002
turns off.

- Y003 turns on (down-count) or off (up-count) according to the
counting direction.

- C254 starts counting immediately when the input terminal X006
is turned on while X012 is on. The count input terminals are
X000 (A-phase) and X001 (B-phase).

- C254 is reset by X011 on the sequence, and it is reset
immediately when X002 is turned on.

- When the current value exceeds the setting (D1, D0), Y004
operates, and when the current value becomes lower than the
setting, Y004 turns off.

- Y005 turns on (down-count) or off (up-count) according to the
counting direction.

B-phase

External start

input

input

- A 2-phase encoder generates A-phase output and B-phase output between which there is a 90 phase
difference. The high-speed counter automatically counts up or down according to the output as shown
below.

A-phase

+1 -1

Down-counting

B-phase

Up-counting

- The down-count/up-count operations of C251 to C255 can be monitored through the ON/OFF operations
of M8251 to M8255.
ON : Down-counting
OFF: Up-counting

**93**

#### **9** **10**

<!-- page: 100 -->
FX3S Series Programmable Controllers 10 Use of High-speed Counters
User's Manual - Hardware Edition _10.6 Timing of Updating of Current Value and Comparison of Current Value_

**10.6** **Timing of Updating of Current Value and Comparison of Current Value**

**10.6.1** **Timing of updating of current value**

When pulses are input to an input terminal for a high-speed counter, the high-speed counter executes upcounting or down-counting. The current values of devices are updated when counting is input.

**10.6.2** **Comparison of current value**

To compare and output the current value of a high-speed counter, the following two methods are available.

**1.** **Use of comparison instruction (CMP instruction), band comparison instruction**
**(ZCP instruction) or contact comparison instruction**
Use the comparison instruction (CMP instruction), band comparison instruction (ZCP instruction) or contact
comparison instruction if the comparison result is necessary at counting. Use these instructions only when
high-speed processing is not required because these instructions are processed in the operation cycle of the
PLC, and operation delay is generated before the comparison output result is obtained. Use the comparison
instructions for high-speed counters (HSCS instruction, HSCR instruction and HSZ instruction) described
below if it is necessary to execute comparison and change the output contact (Y) at the same time when the
current values of high-speed counters change.

**2.** **Use of Comparison instruction for high-speed counters**
**(HSCS instruction/HSCR instruction/HSZ instruction)**
Comparison instructions for high-speed counters (HSCS instruction, HSCR instruction and HSZ instruction)
perform comparison and output the comparison results with the relevant high-speed counting operation.
These instructions have limitations on the number of simultaneously driven instructions as shown in the
following table.
When the output relay (Y) has been designated for comparison results, the ON/OFF status of the output is
affected directly until the END instruction output is refreshed.
When the PLC is a relay output type, a mechanical delay in operation (approx. 10 ms) is caused.
Therefore, it is best to use a transistor output type PLC.

|Applied instruction|Limitation in number of instructions driven at same time|
|---|---|
|HSCS instruction*1|6 instructions|
|HSCR instruction*1||
|HSZ instruction*1||

*1. The overall frequency changes when the HSCS instruction, HSCR instruction or HSZ instruction is
used.

 **For details on the overall frequency, refer to Section 10.7.**

**94**

<!-- page: 101 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

10 Use of High-speed Counters

_10.7 Response Frequency and Overall Frequency_

**10.7** **Response Frequency and Overall Frequency**

**1.** **Response frequency and overall frequency**
When any of the following functions/instructions is used, the overall frequency is restricted without regard to
the operand of the instruction.
Consider this restriction when examining the system or creating programs, and observe the specified overall
frequency range.

       - When two or more high-speed counters are used.

       - When the HSCS instruction, HSCR instruction, HSZ instruction, PLSY instruction, PLSR instruction, DSZR
instruction, ZRN instruction, PLSV instruction, DRVI instruction or DRVA instruction is used.

|High-speed counter type||Response<br>frequency|Overall frequency determined by condition of used instruction||
|---|---|---|---|---|
|**High-speed counter type**||**Response**<br>**frequency**|**When HSCS instruction, HSCR**<br>**instruction or HSZ instruction**<br>**is not used**|**When HSCS instruction, HSCR**<br>**instruction or HSZ instruction**<br>**is used**|
|1-phase<br>1-count<br>input|C235, C236, C241|60 kHz|200 kHz -<br>Number of positioned axes*1 × 40 kHz|60 kHz -<br>Number of positioned axes*1 × 5 kHz|
|1-phase<br>1-count<br>input|C237, C238, C239, C240,<br>C242, C243, C244, C245|10 kHz|||
|1-phase<br>2-count<br>input|C246|60 kHz|||
|1-phase<br>2-count<br>input|C247, C248, C248 (OP),<br>C249, C250|10 kHz|||
|2-phase<br>2-count<br>input|C251|30 kHz|||
|2-phase<br>2-count<br>input|C252, C253, C253 (OP),<br>C254, C255|5 kHz|||

*1. Number of axes used in the following positioning instructions:
PLSY (FNC 57), PLSR (FNC 59), DSZR (FNC150), ZRN (FNC156), PLSV (FNC157), DRVI
(FNC158), DRVA (FNC159)

**2.** **Calculation of overall frequency**
Obtain the overall frequency using the following expression:
**Overall frequency**  **[(Sum of used frequency of 1-phase counters) + (Sum of used frequency of 2-**
**phase counters)]**

**3.** **Example of calculation**
**Example 1:**
When HSCS instruction, HSCR instruction or HSZ instruction is not used, and instructions related to
positioning (DRVI instruction [Y000] and DRVA instruction [Y001]) are used
Overall frequency : 200 kHz - (2 axes × 40 kHz) = 120 kHz

<High-speed counter No.> <Contents of use>
C235 (1-phase 1-count input): 50 kHz is input.
C236 (1-phase 1-count input): 50 kHz is input.
C237 (1-phase 1-count input): 10 kHz is input.
C253 (2-phase 2-count input): 5 kHz is input.

Total  115 k Hz  120 kHz (Overall frequency)

**Example 2:**
When HSCS instruction, HSCR instruction or HSZ instruction is used, and instructions related to positioning
(DRVI instruction [Y000]) is used
Overall frequency : 60 kHz - (1 axis × 5 kHz) = 55 kHz

<High-speed counter No.> <Contents of use>
C237 (1-phase 1-count input): 10 kHz is input.
C253 (2-phase 2-count input): 5 kHz is input.

Total  15 k Hz  55 kHz (Overall frequency)

**95**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

<!-- page: 102 -->
FX3S Series Programmable Controllers 10 Use of High-speed Counters
User's Manual - Hardware Edition _10.8 Examples of External Wiring (Rotary Encoder)_

**10.8** **Examples of External Wiring (Rotary Encoder)**

**10.8.1** **1-phase 1-input [C235 to C245]**

The following examples of wiring apply to the cases where C235 is used.
When another high-speed counter number is used, wire the counter referring to the following diagrams.
It is recommended to use shielded twisted-pair cables for connection cables. Ground the shield of each
shielded cable only on the PLC side.

1) NPN open collector transistor output rotary encoder

**Sink wiring**

24 V DC

|L||
|---|---|
||Class D grounding*1|
|N||

|S/|S|
|---|---|
|S/|S|
|0|V|
|24<br>|V<br>|

X000

||Rot|
|---|---|
|2|V|
|0<br>|V<br>|

PLC

2) PNP open collector transistor output rotary encoder

**Source wiring**

24 V DC

|L||
|---|---|
||Class D grounding*1|
|N||

|S|/S|
|---|---|
|0|V|
|24<br>|V<br>|

X000

||Rot|
|---|---|
|2|V|
|0<br>|V<br>|

PLC

*1. The grounding resistance should be 100  or less.

**96**

<!-- page: 103 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**10.8.2** **2-phase 2-input [C251 to C255]**

10 Use of High-speed Counters

_10.8 Examples of External Wiring (Rotary Encoder)_

The following examples of wiring apply to the cases where C251 is used.
When another high-speed counter number is used, wire the counter referring to the following diagrams.
It is recommended to use shielded twisted-pair cables for connection cables. Ground the shield of each
shielded cable only on the PLC side.

1) NPN open collector transistor output rotary encoder

**Sink wiring**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

24 V DC

||Rot|
|---|---|
|2|V|
|0<br>|V<br>|

|L||
|---|---|
||Class D grounding*1|
|N||

|S/|S|
|---|---|
|S/|S|
|0|V|
|24<br>|V<br>|

PLC

2) PNP open collector transistor output rotary encoder

**Source wiring**

24 V DC

||Rot|
|---|---|
|2|V|
|0<br>|V<br>|

|L||
|---|---|
||Class D grounding*1|
|N||

|S|/S|
|---|---|
|0|V|
|24<br>|V<br>|

PLC

*1. The grounding resistance should be 100  or less.

**97**

<!-- page: 104 -->
FX3S Series Programmable Controllers 10 Use of High-speed Counters
User's Manual - Hardware Edition _10.9 Related Devices and Function Switching Procedures_

**10.9** **Related Devices and Function Switching Procedures**

**10.9.1** **Related devices**

**1.** **For switching 1-phase 1-count input counter mode to up-count or down-count**

|High-speed counter type|High-speed counter No.|Specifying device|Up-counting|Down-counting|
|---|---|---|---|---|
|1-phase 1-count input|C235|M8235|OFF|ON|
|1-phase 1-count input|C236|M8236|||
|1-phase 1-count input|C237|M8237|||
|1-phase 1-count input|C238|M8238|||
|1-phase 1-count input|C239|M8239|||
|1-phase 1-count input|C240|M8240|||
|1-phase 1-count input|C241|M8241|||
|1-phase 1-count input|C242|M8242|||
|1-phase 1-count input|C243|M8243|||
|1-phase 1-count input|C244|M8244|||
|1-phase 1-count input|C245|M8245|||

**2.** **For monitoring of up-count/down-count counting direction of 1-phase 2-count input and 2-**
**phase 2-count input counters**

|High-speed counter type|High-speed counter No.|Monitoring device|OFF|ON|
|---|---|---|---|---|
|1-phase 2-count input|C246|M8246|Up-counting|Down-counting|
|1-phase 2-count input|C247|M8247|||
|1-phase 2-count input|C248|M8248|||
|1-phase 2-count input|C249|M8249|||
|1-phase 2-count input|C250|M8250|||
|2-phase 2-count input|C251|M8251|||
|2-phase 2-count input|C252|M8252|||
|2-phase 2-count input|C253|M8253|||
|2-phase 2-count input|C254|M8254|||
|2-phase 2-count input|C255|M8255|||

**3.** **For switching high-speed counter function**

|Device No.|Name|Description|Reference|
|---|---|---|---|
|M8388|Contact for changing high-speed counter<br>function|Changes the function of high-speed counter|-|
|M8392|Function switching devices|Switches the function of C248 and C253|Subsection 10.9.2|

**98**

<!-- page: 105 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

10 Use of High-speed Counters

_10.10 Cautions on Use_

**10.9.2** **[Function switching] switching of allocation and functions of input terminals**

When the counters C248 and C253 are combined with the auxiliary relays (M8388), the allocation of the input
terminals and functions are changed.
Program the special auxiliary relays just before the counters.

**10.10** **Cautions on Use**

 **For programming details, refer to the Programming Manual.**

       - If the operation of a high-speed counter is triggered by a device such as a switch, the counter may
malfunction due to extra noise from switch chattering or contact bounce.

       - The input filter of an input terminal for a high-speed counter in the main unit is automatically set to 10 s
(X000, X001) or 50 s (X002 to X007).
Accordingly, it is not necessary to use special data register D8020 (input filter adjustment).
The input filter for input relays not being used for high-speed counters remains at 10 ms (initial value).

       - The input terminals X000 to X007 can be used for high-speed counters, input interruption, pulse catch,
SPD instruction, ZRN instruction and DSZR instruction and general-purpose inputs.
Take care not to overlap the input numbers.

       - Make sure that the signal speed for high-speed counters does not exceed the response frequency
described above. If an input signal exceeds the response frequency, a WDT error may occur, or the
communication functions such as a parallel link may malfunction.

       - The response frequency changes depending on the number of used counters, but the input filter value is
fixed to 10 s (X000, X001) or 50 s (X002 to X007). Note that noise above the response frequency may
be counted depending on the filter value of the used input.

**99**

#### **1** **2** **3** **4** **5** **6** **7** **8** **9** **10**

<!-- page: 106 -->
11 Use of Built-in Analog
100
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

11. Use of Built-in Analog
WIRING PRECAUTIONS
•
Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.
Failure to do so may cause electric shock or damage to the product.
•
The temperature rating of the cable should be 80°C or more.
WIRING PRECAUTIONS
•
When drilling screw holes or wiring, make sure cutting or wire debris does not enter the ventilation slits.
Failure to do so may cause fire, equipment failures or malfunctions.
•
Make sure to observe the following precautions in order to prevent any damage to the machinery or accidents due to abnormal data
written to the PLC under the influence of noise:
1) Do not bundle the power line or shield of the analog input/output cable together with or lay it close to the main circuit, high-voltage
line, or load line.
Otherwise, noise disturbance and/or surge induction are likely to take place. As a guideline, lay the control line at least 100 mm
(3.94") or more away from the main circuit, high-voltage line, or load line.
2) Ground the shield of the analog input/output cable at one point on the signal receiving side.
However, do not use common grounding with heavy electrical systems.
•
Make sure to properly wire to the terminal block (European type) in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Twist the end of strand wire and make sure that there are no loose wires.
-
Do not solder-plate the electric wire ends.
-
Do not connect more than the specified number of wires or electric wires of unspecified size.
-
Affix the electric wires so that neither the terminal block nor the connected parts are directly stressed.

<!-- page: 107 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**11.1** **Outline**

11 Use of Built-in Analog

_11.1 Outline_

This section explains handling of the built-in variable analog potentiometer and built-in analog input.

 **For the built-in variable analog potentiometer function, refer to Section 11.2.**

 **For the built-in analog input function, refer to Section 11.3.**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

**11.2** **Built-in variable analog potentiometer function**

**11.2.1** **Outline of functions**

The main unit has two built-in variable analog potentiometers function (shown in the figure below).

|automatically written to a special data register of the PLC.<br>Variable analog potentiometer<br>enlarged view<br>VR1<br>VR2<br>11.2.2 Applicable PLC<br>The following models have built-in variable analog potentiometers.<br>Applicable PLC<br>FX3S-10MR/ES FX3S-10MT/ES FX3S-10MT/ESS FX3S-10MR/DS FX3S-10MT/DS FX3S-10MT/DSS<br>FX3S-14MR/ES FX3S-14MT/ES FX3S-14MT/ESS FX3S-14MR/DS FX3S-14MT/DS FX3S-14MT/DSS|||||||
|---|---|---|---|---|---|---|
|<br>automatically written to a special data register of the PLC.<br>**11.2.2**<br>**Applicable PLC**<br>The following models have built-in variable analog potentiometers.<br>**Applicable PLC**<br>FX3S-10MR/ES<br>FX3S-10MT/ES<br>FX3S-10MT/ESS<br>FX3S-10MR/DS<br>FX3S-10MT/DS<br>FX3S-10MT/DSS<br>FX3S-14MR/ES<br>FX3S-14MT/ES<br>FX3S-14MT/ESS<br>FX3S-14MR/DS<br>FX3S-14MT/DS<br>FX3S-14MT/DSS<br>Variable analog potentiometer<br>enlargedview<br>VR2<br>VR1||||** PLC**|||
|<br>automatically written to a special data register of the PLC.<br>**11.2.2**<br>**Applicable PLC**<br>The following models have built-in variable analog potentiometers.<br>**Applicable PLC**<br>FX3S-10MR/ES<br>FX3S-10MT/ES<br>FX3S-10MT/ESS<br>FX3S-10MR/DS<br>FX3S-10MT/DS<br>FX3S-10MT/DSS<br>FX3S-14MR/ES<br>FX3S-14MT/ES<br>FX3S-14MT/ESS<br>FX3S-14MR/DS<br>FX3S-14MT/DS<br>FX3S-14MT/DSS<br>Variable analog potentiometer<br>enlargedview<br>VR2<br>VR1|FX3S-10MT|/ES<br>FX3S-10MT/ESS|F|X3S-10MR/DS|FX3S-10MT/DS|FX3S-10MT/DSS|
|<br>automatically written to a special data register of the PLC.<br>**11.2.2**<br>**Applicable PLC**<br>The following models have built-in variable analog potentiometers.<br>**Applicable PLC**<br>FX3S-10MR/ES<br>FX3S-10MT/ES<br>FX3S-10MT/ESS<br>FX3S-10MR/DS<br>FX3S-10MT/DS<br>FX3S-10MT/DSS<br>FX3S-14MR/ES<br>FX3S-14MT/ES<br>FX3S-14MT/ESS<br>FX3S-14MR/DS<br>FX3S-14MT/DS<br>FX3S-14MT/DSS<br>Variable analog potentiometer<br>enlargedview<br>VR2<br>VR1|FX3S-14MT|/ES<br>FX3S-14MT/ESS|FX3S-14MR/DS||FX3S-14MT/DS|FX3S-14MT/DSS|
|FX3S-20MR/ES<br>FX3S-30MR/ES|FX3S-20MT|/ES<br>FX3S-20MT/ESS|FX3S-20MR/DS||FX3S-20MT/DS|FX3S-20MT/DSS|
|FX3S-20MR/ES<br>FX3S-30MR/ES|FX3S-30MT|/ES<br>FX3S-30MT/ESS|FX3S-30MR/DS||FX3S-30MT/DS|FX3S-30MT/DSS|

**11.2.3** **Special data register**

The current value of each variable analog potentiometer is stored in special data registers shown below.

**101**

|Variable analog potentiometer|Data register to store current value|
|---|---|
|VR1 (Upper side): Variable analog potentiometer 1|D8030 (Integer from 0 to 255)|
|VR2 (Lower side): Variable analog potentiometer 2|D8031 (Integer from 0 to 255)|

<!-- page: 108 -->
FX3S Series Programmable Controllers 11 Use of Built-in Analog
User's Manual - Hardware Edition _11.2 Built-in variable analog potentiometer function_

**11.2.4** **Use example of variable analog potentiometer**

**1.** **Example 1**
The current value of VR1 is used as the set value of a timer (T0).

D8030 • • • The current value of VR1 is used as the set value of the timer T0.

The setting range in this example using T0 (100 ms timer) in from 0 to 25.5 sec.

**2.** **Example 2**
The current value of VR2 multiplied by "10" is used as the set value of a timer (T1).

The value of D8031 is multiplied by “10”, and stored in
D0 (D1).

set value of the timer T1.
The setting range in this example using T1 (100 ms timer)
is from 0 to 255 sec.

**102**

<!-- page: 109 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**11.3** **Built-in analog input function**

**11.3.1** **Outline of functions**

11 Use of Built-in Analog

_11.3 Built-in analog input function_

|A/D conversion data will be automatically written to sp<br>Analog input<br>enlarged vie||ecial data registers of the PLC.<br>w<br>V1+<br>V2+<br>V-||
|---|---|---|---|
|<br>A/D conversion data will be automatically written to sp<br>Analog input<br>enlarged vie||||
|<br>A/D conversion data will be automatically written to sp<br>Analog input<br>enlarged vie||||
|<br>A/D conversion data will be automatically written to sp<br>Analog input<br>enlarged vie||||
|<br>A/D conversion data will be automatically written to sp<br>Analog input<br>enlarged vie||||
|<br>A/D conversion data will be automatically written to sp<br>Analog input<br>enlarged vie||||
|<br>A/D conversion data will be automatically written to sp<br>Analog input<br>enlarged vie|FX3S-30MT/ES-2A|D|FX3S-30MT/ESS-2AD|

**11.3.3** **Analog input performance specifications**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|Item|Input specification|
|---|---|
|**Analog input range**|0-10 V DC (Input resistance: 115.7 kΩ)|
|**Absolute maximum input**|-0.5 V, +15 V|
|**Digital output**|10 bits, binary|
|**Device allocation**|D8270 (The digital value of CH1 is stored)<br>D8271 (The digital value of CH2 is stored)|
|**Resolution**|10 mV (10 V/1000)|
|**Total accuracy**|± 1.0 % (± 100 mV) for 10 V full scale<br>(when ambient temperature is 25 °C ± 5 °C)<br>± 2.0 % (± 200 mV) for 10 V full scale<br>(when ambient temperature is 0 °C to 55 °C)|
|**A/D conversion time**|180 μs<br>(The data will be updated at every scan time of the PLC.)|
|**Input characteristics**|Digital output<br>Analog input<br>0<br>10.2V<br>1020<br>1000<br>10V|
|**Insulation method**|No insulation between each channel or the PLC.|
|**Occupied points**|0 point<br>(This number is not related to the maximum number of input/output points of the<br>PLC.)|

**103**

<!-- page: 110 -->
FX3S Series Programmable Controllers 11 Use of Built-in Analog
User's Manual - Hardware Edition _11.3 Built-in analog input function_

**11.3.4** **Analog input terminal block**

The analog inputs use a European terminal block.
Use the following cables to connect with the counterpart equipment. Terminate the cable ends as shown
below.

**1.** **Wire size**

|No. of wire per terminal|Wire size|||
|---|---|---|---|
|**No. of wire per terminal**|**Solid wire**|**Stranded wire**|**Ferrules with plastic sleeve**|
|1|0.14 to 1.5 mm2 (AWG26 to 16)|0.14 to 1.0 mm2 (AWG26 to 16)|0.25 to 0.5 mm2 (AWG24 to 20)|
|2|0.14 to 0.5 mm2 (AWG26 to 20)|0.14 to 0.2 mm2 (AWG26 to 24)|-|

**2.** **Termination of cable end**
To terminate the cable, treat the stranded/single-wire directly or use a rod terminal with insulation sleeve.
Tighten the terminals to a torque of 0.22 to 0.25 N•m.
Do not tighten terminal screws with a torque outside the above-mentioned range. Failure to do so may cause
equipment failures
or malfunctions.

- To directly terminate the end of a stranded/single-wire cable:

  - Twist the end of the stranded cable so that the "barbed wires" cannot
protrude.

  - Do not solder-plate the end of the cable.

- To terminate cable end using a rod terminal with insulation sleeve:
If the cable cover is too thick, it may be difficult to insert the cable into the
insulation sleeve. For this reason, select an appropriate cable while
referring to the external view.

**<Reference>**

- Stranded wire/solid wire

- Bar terminal with insulating sleeve

Insulation sleeve

Contact area

|Manufacturer|Model|Caulking tool|
|---|---|---|
|Phoenix Contact Co., Ltd.|AI 0.25-6BU (AWG24)|CRIMPFOX 6*1<br>(or CRIMPFOX 6T-F*2)|
|Phoenix Contact Co., Ltd.|AI 0.34-6TQ (AWG22)||
|Phoenix Contact Co., Ltd.|AI 0.5-6WH (AWG20)||

*1. Old model name : CRIMPFOX ZA 3

*2. Old model name : CRIMPFOX UD 6

**3.** **Tool**
For tightening the terminal, use a commercially available small screwdriver
having a straight form that is not widened toward the end as shown right.

**Caution**

If the diameter of screwdriver grip is too small, tightening torque will not be
able to be achieved. To achieve the appropriate tightening torque shown in
the table above, use the following screwdriver or appropriate replacement
(grip diameter : approximately 25 mm (0.98")).

**<Reference>**

.4 mm (0.01”)

The head should be straight. 2.5 mm (0.09”)

|Manufacturer|Model name|
|---|---|
|Phoenix Contact Co., Ltd.|SZS 0.4×2.5|

**104**

<!-- page: 111 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**11.3.5** **Terminal layout**

Terminal layout is arranged as follows:

11 Use of Built-in Analog

_11.3 Built-in analog input function_

V1+
V2+

V

- • • channel 1 analog input

- • • channel 2 analog input

- • • COM terminal

**11.3.6** **Analog input line**

□ V + V- V□+ V-

Class-D grounding

V□ +, I□ +, ch□ : □ represents the channel number.

*1. Use the 2-core shielded twisted pair cable for the analog input lines, and separate the analog input
lines from other power lines or inductive lines.

*2. Make sure to short-circuit the "V+" and "V-" terminals when ch is not used.

**11.3.7** **Special data register**

The following is a list of associated special devices.

|Special data register|Description|Attribute|
|---|---|---|
|D8270|Channel-1 input data|R|
|D8271|Channel-2 input data|R|
|D8272|Unused (Do not use.)|-|
|D8273||-|
|D8274|Averaging time for channel-1 (Setting range: 1 to 4095)|R/W|
|D8275|Averaging time for channel-2 (Setting range: 1 to 4095)|R/W|
|D8276|Unused (Do not use.)|-|
|D8277||-|
|D8278|Error status|R|
|D8279|Model code|R|

**1.** **Input data**
The data converted by the PLC will be stored in special data registers.
The converted A/D immediate data or averaged data (data average conforming to the specified averaging
time) will be stored in the above data registers as the input data.
The special data registers that store the input data are shown in the following table:

|Special data register|Description|
|---|---|
|D8270|Channel-1 input data|
|D8271|Channel-2 input data|

**Caution regarding input data**

Input data is for reading only.
Do not change (rewrite) the input data using sequence program, indicator, or device monitor of the
programming tool.

**105**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 112 -->
FX3S Series Programmable Controllers 11 Use of Built-in Analog
User's Manual - Hardware Edition _11.3 Built-in analog input function_

**2.** **Averaging time**
If the averaging time is set in the PLC, the averaged data will be stored as the input data.
The averaging time can be set for each channel.
Set the averaging time in the following special data registers:

**Cautions regarding averaging time setting**

       - If the averaging time is set to "1", the immediate data is stored to the special data register.

       - If the averaging time is set in the range from 2 to 4095, the average value will be calculated to conform to
the set averaging time, and the average value obtained will be stored in the special data register.

       - After turning the PLC power on, the current data is stored to special data registers until the number of data
items reaches the set averaging time. After this, the average data will be stored.

       - Set the averaging time in the range from 1 to 4095. If the set value is outside the setting range, an error
signal will be output.

       - If the averaging time is set to "0" or smaller, the PLC will perform as if the averaging time is set to "1".
If the averaging time is set to "4096" or larger, the PLC will perform as if the averaging time is set to "4096".

 **For a detailed description of the error, refer to Subsection 11.3.10.**

**3.** **Error status**
If an error is detected in the PLC, the error status data will be stored in the corresponding special data
register.
The following table shows the special data registers that store the error status data:

|Special data register|Description|
|---|---|
|D8278|Error status|

Check the ON/OFF status of each bit of the error status data register to check the description of the error.
Errors are assigned to the bits as shown in the following table. Create a program to detect errors.

 **For a detailed description of the error status, refer to Subsection 11.3.10.**

|Bit|Description|
|---|---|
|b0|Channel-1 over-scale detection|
|b1|Channel-2 over-scale detection|
|b2|Unused|
|b3|Unused|
|b4|EEPROM error|
|b5|Averaging time setting error (common ch1 and ch2)|
|b6 to b15|Unused|

**4.** **Model code**
When the analog built-in main unit is connected, model code "5" is stored in the corresponding special data
register.
The following table shows the special data registers that store the model code:

**106**

|Special data register|Description|
|---|---|
|D8279|Model code|

<!-- page: 113 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**11.3.8** **Program example**

11 Use of Built-in Analog

_11.3 Built-in analog input function_

Create the following program to read out analog conversion (A/D conversion) data.
The following program will store the converted A/D value of channel-1 data into D100 and that of channel-2
data into D101.
Even if the input data is not stored into D100 or D101, the data registers D8270 or D8271 can be directly used
as timer/counter setting value or in a PID instruction.

Sets the averaging time for channel-1

Sets the averaging time for channel-2

Stores the A/D converted
channel-1 digital data into D100.

Stores the A/D converted
channel-2 digital data into D101.

**11.3.9** **Changing of input characteristics**

The input characteristics can be changed using a sequence program in the PLC.

**Example: Changing of input characteristics**
This section describes an example of a program that can change the digital output range of 100 to 500 (when
the voltage input is 1 to 5 V) to digital output range of 0 to 10000.

1) Input characteristics

Voltage input characteristics

Analog input

Digital output value to be changed

Digital value actually obtained
by A/D conversion

2) Example of program
For example, create the following program to change the digital input data:

|N||
|---|---|
|~~D110~~|~~K100~~|

|FNC237|||
|---|---|---|
|AND<=|~~D110~~|~~K500~~|

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

Sets the averaging scaling to "1" for
the channel-1 data.

Check to make sure the digital value
(D110) is in range.

Calculation for changing input
characteristics.
Stores the operation result in D100.

**107**

<!-- page: 114 -->
FX3S Series Programmable Controllers 11 Use of Built-in Analog
User's Manual - Hardware Edition _11.3 Built-in analog input function_

**11.3.10** **Troubleshooting when using built-in analog input**

This subsection describes troubleshooting methods and error statuses.
If the A/D conversion data is not input, or if the proper digital value is not input, check the following items:

       - Wiring

       - Special devices

       - Programs

**1.** **Wiring check**
Check the following items for wiring:

       - Use 2-core twisted shielded pair cable for the analog input line. In addition, be sure to separate the analog
input line from other power lines or inductive lines.

 **For a detailed description of wiring, refer to Subsection 11.3.6.**

**2.** **Special device check**
Check whether the special devices for the PLC are being used correctly:

       - Input data
Verify that the special device of the selected channel is correctly selected. This special device should be
selected depending on the channel.

       - Averaging time
Check that the set averaging time is within the specified range. The averaging time should be set in the
range from 1 to 4095. If the set averaging time is outside the specified range, an error occurs.

       - Error status
Check that no error is detected in the PLC. If an error is detected, check the details of the error, and then
check the wiring and programs.

 **For a detailed description of special devices, refer to Subsection 11.3.7.**

**3.** **Program check**
Check the following items for the program:

       - Check of storage devices
Verify that different values are not being stored in the same device by other parts of the program.

**4.** **Error status check**
If an error occurs in the PLC, the corresponding bit will turn on.
The bit which is turned ON due to the error status is held ON until overwritten to OFF by the program or the
power is cycled.

|Bit|Description|
|---|---|
|b0|Channel-1 over-scale detection|
|b1|Channel-2 over-scale detection|
|b2|Unused|
|b3|Unused|
|b4|EEPROM error|
|b5|Averaging time setting error (common ch1 and ch2)|
|b6 to b15|Unused|

To solve the problem, refer to the troubleshooting method described below:

1) Over-scale detection (b0, b1)
a) Description of error

The input analog value (voltage value) is outside the specified range.
The input voltage value is over the specified upper limit of 10.2 V.
b) Remedy

Check that the input analog value is within the specified range.
Also check the wiring.

**108**

<!-- page: 115 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

2) EEPROM error (b4)
a) Description of error

11 Use of Built-in Analog

_11.3 Built-in analog input function_

The adjustment data which was set in the EEPROM before delivery from our factory cannot be read
out properly or has been destroyed.
b) Remedy

Please contact your local Mitsubishi Electric representative.

3) Averaging time setting error (b5)
a) Description of error

The averaging time set for one of the channels (channels 1 to 2) is outside the specified range: 1 to
4095.
b) Remedy

Check that the averaging time is set correctly for each channel.

**109**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 116 -->
12 Output Wiring Procedures
110
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

12. Output Wiring Procedures
DESIGN PRECAUTIONS
•
Make sure to have the following safety circuits outside of the PLC to ensure safe system operation even during external power supply
problems or PLC failure.
Otherwise, malfunctions may cause serious accidents.
1) Most importantly, have the following: an emergency stop circuit, a protection circuit, an interlock circuit for opposite movements
(such as normal vs. reverse rotation), and an interlock circuit (to prevent damage to the equipment at the upper and lower
positioning limits).
2) Note that when the PLC CPU detects an error, such as a watchdog timer error, during self-diagnosis, all outputs are turned off.
Also, when an error that cannot be detected by the PLC CPU occurs in an input/output control block, output control may be
disabled.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
3) If an overload of the 24 V DC service power supply occurs, the voltage automatically drops, inputs in the PLC are disabled, and all
outputs are turned off.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
4) Note that when an error occurs in a relay or transistor output device, the output could be held either on or off.
For output signals that may lead to serious accidents, external circuits and mechanisms should be designed to ensure safe
machinery operation in such a case.
DESIGN PRECAUTIONS
•
Do not bundle the control line together with or lay it close to the main circuit or power line. As a guideline, lay the control line at least
100 mm (3.94") or more away from the main circuit or power line.
Noise may cause malfunctions.
•
Install module so that excessive force will not be applied to peripheral device connectors.
Failure to do so may result in wire damage/breakage or PLC failure.
SECURITY PRECAUTIONS
•
To maintain the security (confidentiality, integrity, and availability) of the programmable controller and the system against
unauthorized access, denial-of-service (DoS) attacks, computer viruses, and other cyberattacks from unreliable networks and devices
via network, take appropriate measures such as firewalls, virtual private networks (VPNs), and antivirus solutions.

<!-- page: 117 -->
12 Output Wiring Procedures
111
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
11
Built-in Analog
12
Output Wiring
13
Wiring for
Various Uses
14
Test Run,
Maintenance,
Troubleshooting
15
Other Extension
Units and
Options
16
Display Module
(FX3S-5DM)
17
Memory
Cassette
A
Special Devices
(M8000-, D8000-)
B
Instruction List
C
Discontinued
models

WIRING PRECAUTIONS
•
Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.
Failure to do so may cause electric shock or damage to the product.
•
Make sure to attach the terminal cover, offered as an accessory, before turning on the power or initiating operation after installation or
wiring work.
Failure to do so may cause electric shock.
•
The temperature rating of the cable should be 80°C or more.
WIRING PRECAUTIONS
•
Do not supply power to the [24V] terminal (24 V DC service power supply) on the main unit.
Doing so may cause damage to the product.
•
Perform class D grounding (grounding resistance: 100  or less) to the grounding terminal on the main unit with a wire 2 mm2 or
thicker.
Do not use common grounding with heavy electrical systems (refer to Section 8.3).
•
Connect the AC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Noise resistance may be lower when the L and N wires of an AC power supply are not wired correctly.
Please wire using the correct polarity.
•
Connect the DC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Do not wire vacant terminals externally.
Doing so may damage the product.
•
When drilling screw holes or wiring, make sure cutting or wire debris does not enter the ventilation slits.
Failure to do so may cause fire, equipment failures or malfunctions.
•
Make sure to properly wire to the main unit in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
Make sure to properly wire to the main unit in accordance with the rated voltage, current, and frequency of each terminal.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Tighten the screws using a Phillips-head screwdriver No.2 (shaft diameter 6mm (0.24”) or less). Make sure that the screwdriver
does not touch the partition part of the terminal block.
•
Make sure to properly wire to the terminal block (European type) in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Twist the end of strand wire and make sure that there are no loose wires.
-
Do not solder-plate the electric wire ends.
-
Do not connect more than the specified number of wires or electric wires of unspecified size.
-
Affix the electric wires so that neither the terminal block nor the connected parts are directly stressed.

<!-- page: 118 -->
FX3S Series Programmable Controllers 12 Output Wiring Procedures
User's Manual - Hardware Edition _12.1 External Wiring for Relay Output Type_

**12.1** **External Wiring for Relay Output Type**

This section explains "handling of relay output", "external wiring precautions" and "example of external
wiring".

 **For the relay output specifications, refer to Subsection 4.4.1.**

**12.1.1** **Product life of relay contacts**

 **For product life of relay contacts, refer to Subsection 14.4.2.**

**12.1.2** **Handling of relay output**

**1.** **Output terminal**
One common terminal is used for 1 or 4 relay output points.
The common terminal blocks can drive loads of different circuit
voltage systems (for example,100 V AC and 24 V DC).

**2.** **External power supply**

Main unit

Fuse

Load

|Y0|02|
|---|---|
|Y0|03|
|CO|M2|

Use an external power supply of 30 V DC or less or 240 V AC or less [*1] for loads.

**3.** **Circuit insulation**
The PLC internal circuit and external load circuits are electrically insulated between the output relay coil and
contact. The common terminal blocks are separated from one another.

**4.** **Display of operation**
When power is applied to the output relay coil, the LED is lit, and the output contact is turned on.

**5.** **Response time**
The response time of the output relay from when the power is applied to the coil until the output contact is
turned on and from when the coil is shut off until the output contact is turned off is approx. 10 ms.

**6.** **Output current**

At a circuit voltage of 240 V AC or less [*1], a resistance load of 2 A per point or an inductive load of 80 VA or
less (100 V AC or 200 V AC [*2] ) can be driven.

 **For the life of the contact for switching an inductive load, refer to Subsection 14.4.2.**
When an inductive load is switched, connect a diode (for commutation) or a surge absorber in parallel with
this load.

**7.** **Open circuit leakage current**
When the output contact is turned off, no current leaks.

*1. 250 V AC or less when the unit does not comply with CE, UL or cUL standards.

*2. UL and cUL standards approved at 120 and 240 V AC.

**112**

<!-- page: 119 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**12.1.3** **External wiring precautions**

**1.** **Protection circuit for load short-circuiting**
A short-circuit at a load connected to an output terminal
could cause burnout at the output element or the PCB. To
prevent this, a protection fuse should be inserted at the
output.

12 Output Wiring Procedures

_12.1 External Wiring for Relay Output Type_

Main unit

**2.** **Contact protection circuit for inductive loads**
An internal protection circuit for the relays is not provided for the relay output circuit in this product. It is
recommended to use inductive loads with built-in protection circuits. When using loads without built-in
protection circuits, insert an external contact protection circuit, etc. to reduce noise and extend the product
life.

1) DC circuit
Connect a diode in parallel with the load.
The diode (for commutation) must comply with the
following specifications.

|Item|Guide|
|---|---|
|Reverse voltage|5 to 10 times the load voltage|
|Forward current|Load current or more|

2) AC circuit
Connect the surge absorber (combined CR components
such as a surge killer and spark killer, etc.) parallel to
the load. Select the rated voltage of a surge absorber
that is suitable for the load being used. Refer to the
table below for other specifications.

|Item|Guide|
|---|---|
|Static electricity capacity|Approx. 0.1F|
|Resistance value|Approx. 100 to 200|

Reference

|Manufacturer|Model name|
|---|---|
|Okaya Electric Industries Co., Ltd.|CR-10201|

|Manufacturer|Model name|
|---|---|
|Rubycon Corporation|250MCRA104100M B0325|

**3.** **Interlock**
For loads such as forward/reverse contactors, etc., where a
hazardous condition could result if switched ON
simultaneously, an external interlock should be provided for
interlocking the PLC’s internal programs as shown to the
right.

**4.** **In-phase**
PLC output contacts (*) should be used in an "in-phase"
manner.

**Bad**

Normal
rotation

Reverse
rotation

**113**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 120 -->
FX3S Series Programmable Controllers 12 Output Wiring Procedures
User's Manual - Hardware Edition _12.1 External Wiring for Relay Output Type_

**12.1.4** **Example of external wiring**

100 to 240 V AC

Main unit
relay output

Power supply for load
connected to PLC output

For details on emergency stop
operation, refer to
"DESIGN PRECAUTIONS" at
"Safety Precautions" field.

|CO|M0|
|---|---|
|Y0|00|
|CO|M1|
|Y0<br>|01<br>|
|CO|M2|
|Y0<br>|02<br>|
|Y0|03|
|Y0|04|
|Y0|05|
||•|

*1. The output circuit of this PLC does not have a built-in fuse.
Provide a fuse suitable to each load to prevent blowout of the wires on the circuit board caused by
output element fracture due to load short-circuiting.
Example) 1 output point/common terminal: 1 A to 2 A

4 output points/common terminal: 5 A to 10 A

*2. "•" represents vacant terminals.

**114**

<!-- page: 121 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

12 Output Wiring Procedures

_12.2 External Wiring of Transistor Output (Sink/Source) Type_

**12.2** **External Wiring of Transistor Output (Sink/Source) Type**

This section explains "handling of transistor output", "external wiring precautions" and "example of external
wiring".

 **For the transistor output specifications, refer to Subsection 4.4.2.**

**12.2.1** **Transistor Output Sink and Source**

There is a product of a sink output and source output in the transistor output of the main units.

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

       - Sink output [-common]
Output to make load current flow into the output (Y) terminal is
called sink output.

       - Source output [+common]
Output to make load current flow out of the output (Y) terminal is
called source output.

**12.2.2** **Handling of transistor output**

**1.** **Output terminals**
One common terminal is used for 1 or 4 transistor output points.

|Load||Y<br>M|
|---|---|---|
|FuseDC power<br>CO|CO|M|

supply

|Load||Y<br>V|
|---|---|---|
|+<br>FuseDC power|+<br>|V|

supply

**Sink output**
Connect each COM  (number) terminal to the minus side of the load power supply.
The COM  terminals are not connected internally.

Sink output type

Fuse

**Source output**

|Load<br>Y0<br>DC power<br>supply<br>CO<br>Load<br>Y0||00<br>M0<br>02<br>03<br>M2<br>Main unit|
|---|---|---|
|Load<br>Load<br>DC power<br>supply<br>CO<br>Y0<br>Y0|Y0|02|
|DC power<br>supply|Y0|03|
|DC power<br>supply|||
|DC power<br>supply|CO|M2|

Connect each +V  (number) terminal to the plus side of the load power supply.
The +V  terminals are not connected internally.

Source output type

Fuse

|Y0|02|
|---|---|
|Y0|03|
|+|2|

**115**

<!-- page: 122 -->
FX3S Series Programmable Controllers 12 Output Wiring Procedures
User's Manual - Hardware Edition _12.2 External Wiring of Transistor Output (Sink/Source) Type_

**2.** **External power supply**
For driving the load, use a smoothing power supply of 5-30 V DC that can output current two or more times
the rated current of the fuse connected to the load circuit.

**3.** **Insulation of circuit**
The internal circuit of the PLC and the output transistor are insulated with a photocoupler.
The common blocks are separated from one another.

**4.** **Display of operation**
When power is applied to the photocoupler, the LED is lit, and the output transistor is turned on.

**5.** **Response time**
The time from when the PLC drives (or shuts down) the photocoupler until the transistor is turned on (or off) is
shown in the following table.

|Output number|Response time|Load current||
|---|---|---|---|
|Y000, Y001|5 s or less|5-24 V DC<br>10 mA or more|When using an instruction related to pulse train output or positioning,<br>make sure to set the load current to 10 to 100 mA (5-24 V DC).|
|Y002 to Y015|0.2 ms or less|24 V DC 200 mA or more*1||

*1. The transistor OFF time is longer under lighter loads. For example, under a load of 24 V DC 40 mA,
the response time is approx. 0.3 ms. When response performance is required under light loads,
provide a dummy resistor as shown below to increase the load current.

           - Sink output type            - Source output type

**6.** **Output current**
The maximum resistance loads for the main unit is shown in the following table.
The ON voltage of the output transistor is approx. 1.5 V.
When driving a semiconductor element, carefully check the input voltage characteristics of the applied
element.

|Output<br>current|Limitation|
|---|---|
|0.5 A/point|The total load current of resistance loads per common terminal should be the following value.<br>1 point/common: 0.5 A or less<br>4 points/common: 0.8 A or less|

**7.** **Open circuit leakage current**
0.1 mA or less.

**116**

<!-- page: 123 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**12.2.3** **External wiring precautions**

12 Output Wiring Procedures

_12.2 External Wiring of Transistor Output (Sink/Source) Type_

**1.** **Protection circuit for load short-circuits**
A short-circuit at a load connected to an output terminal could cause
burnout at the output element or the PCB. To prevent this, a protection
fuse should be inserted at the output.
Use a load power supply capacity that is at least 2 times larger than the
total rated fuse capacity.

**2.** **Contact protection circuit for inductive loads**
When an inductive load is connected, connect a diode
(for commutation) in parallel with the load as necessary.
The diode must comply with the following specifications.

Sink output type

Source output type

Sink output type

Source output type

**3.** **Interlock**
For loads such as forward/reverse contactors, etc., where
a hazardous condition could result if switched ON
simultaneously, an external interlock should be provided
for interlocking the PLC's internal programs, as shown to
the right.

Sink output type

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

Source output type

Normal
rotation

Reverse
rotation

Normal
rotation

Reverse
rotation

**117**

<!-- page: 124 -->
FX3S Series Programmable Controllers 12 Output Wiring Procedures
User's Manual - Hardware Edition _12.2 External Wiring of Transistor Output (Sink/Source) Type_

**12.2.4** **Example of external wiring**

**1.** **Transistor output (Sink)**

100 to 240 V AC

Main unit
transistor output (sink)

Power supply for load
connected to PLC output

For details on emergency
stop operation, refer to
"DESIGN PRECAUTIONS"
at "Safety Precautions" field.

||CO|M0|
|---|---|---|
||CO|M0|
|Y<br>Y0<br>CO<br>Load|||
|Y<br>Y0<br>CO<br>Load|CO|M1|
||Y0|01|
|Y0<br>CO<br>Fuse*1|||
|Y0<br>CO<br>Fuse*1|CO|M2|
||Y0|02|
||•••||
||Y0|05|
||•||

*1. The output circuit of this PLC does not have a built-in fuse.
Provide a fuse suitable to each load to prevent blowout of the wires on the circuit board caused by
output element fracture due to load short-circuiting.

*2. "•" represents vacant terminals.

**118**

<!-- page: 125 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**2.** **Transistor output (Source)**

100 to 240 V AC

12 Output Wiring Procedures

_12.2 External Wiring of Transistor Output (Sink/Source) Type_

Main unit
transistor output (source)

Power supply for load
connected to PLC output

For details on emergency
stop operation, refer to
"DESIGN PRECAUTIONS"
at "Safety Precautions" field.

||+|V0|
|---|---|---|
||+|V0|
|Y<br>Y0<br>+<br>Load|||
|Y<br>Y0<br>+<br>Load|+|V1|
||Y0|01|
|Y0<br>+<br>Fuse*1|||
|Y0<br>+<br>Fuse*1|+|V2|
||Y0|02|
||•••||
||Y0|05|
||•||

*1. The output circuit of this PLC does not have a built-in fuse.
Provide a fuse suitable to each load to prevent blowout of the wires on the circuit board caused by
output element fracture due to load short-circuiting.

*2. "•" represents vacant terminals.

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

**119**

<!-- page: 126 -->
13 Examples of Wiring for Various Uses
120
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

13. Examples of Wiring for Various Uses
DESIGN PRECAUTIONS
•
Make sure to have the following safety circuits outside of the PLC to ensure safe system operation even during external power supply
problems or PLC failure.
Otherwise, malfunctions may cause serious accidents.
1) Most importantly, have the following: an emergency stop circuit, a protection circuit, an interlock circuit for opposite movements
(such as normal vs. reverse rotation), and an interlock circuit (to prevent damage to the equipment at the upper and lower
positioning limits).
2) Note that when the PLC CPU detects an error, such as a watchdog timer error, during self-diagnosis, all outputs are turned off.
Also, when an error that cannot be detected by the PLC CPU occurs in an input/output control block, output control may be
disabled.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
3) If an overload of the 24 V DC service power supply occurs, the voltage automatically drops, inputs in the PLC are disabled, and all
outputs are turned off.
External circuits and mechanisms should be designed to ensure safe machinery operation in such a case.
4) Note that when an error occurs in a relay or transistor output device, the output could be held either on or off.
For output signals that may lead to serious accidents, external circuits and mechanisms should be designed to ensure safe
machinery operation in such a case.
DESIGN PRECAUTIONS
•
Do not bundle the control line together with or lay it close to the main circuit or power line. As a guideline, lay the control line at least
100 mm (3.94") or more away from the main circuit or power line.
Noise may cause malfunctions.
•
Install module so that excessive force will not be applied to peripheral device connectors.
Failure to do so may result in wire damage/breakage or PLC failure.
SECURITY PRECAUTIONS
•
To maintain the security (confidentiality, integrity, and availability) of the programmable controller and the system against
unauthorized access, denial-of-service (DoS) attacks, computer viruses, and other cyberattacks from unreliable networks and devices
via network, take appropriate measures such as firewalls, virtual private networks (VPNs), and antivirus solutions.

<!-- page: 127 -->
13 Examples of Wiring for Various Uses
121
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
11
Built-in Analog
12
Output Wiring
13
Wiring for
Various Uses
14
Test Run,
Maintenance,
Troubleshooting
15
Other Extension
Units and
Options
16
Display Module
(FX3S-5DM)
17
Memory
Cassette
A
Special Devices
(M8000-, D8000-)
B
Instruction List
C
Discontinued
models
13.1 Notes about Examples of Wiring
13.1
Notes about Examples of Wiring
The examples of wiring are given under the following conditions.
For the example of positioning wiring, refer to the Positioning Control Edition.
•
The input/output numbers are the actual numbers on the program.
(They may differ from the numbers shown on the product terminals.)
•
Product input/output specifications
Check the product input/output specifications when using any example of wiring.
-
Products for sink output and products for source output are available.
•
The examples of programming (applied instructions) are given based on the allocation of the input/output
numbers for wiring.
For the applied instructions, refer to the Programming Manual.
WIRING PRECAUTIONS
•
Make sure to cut off all phases of the power supply externally before attempting installation or wiring work.
Failure to do so may cause electric shock or damage to the product.
•
Make sure to attach the terminal cover, offered as an accessory, before turning on the power or initiating operation after installation or
wiring work.
Failure to do so may cause electric shock.
•
The temperature rating of the cable should be 80°C or more.
WIRING PRECAUTIONS
•
Do not supply power to the [24V] terminal (24 V DC service power supply) on the main unit.
Doing so may cause damage to the product.
•
Perform class D grounding (grounding resistance: 100  or less) to the grounding terminal on the main unit with a wire 2 mm2 or
thicker.
Do not use common grounding with heavy electrical systems (refer to Section 8.3).
•
Connect the AC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Noise resistance may be lower when the L and N wires of an AC power supply are not wired correctly.
Please wire using the correct polarity.
•
Connect the DC power supply wiring to the dedicated terminals described in this manual.
If an AC power supply is connected to a DC input/output terminal or DC power supply terminal, the PLC will burn out.
•
Do not wire vacant terminals externally.
Doing so may damage the product.
•
When drilling screw holes or wiring, make sure cutting or wire debris does not enter the ventilation slits.
Failure to do so may cause fire, equipment failures or malfunctions.
•
Make sure to properly wire to the main unit in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
Make sure to properly wire to the main unit in accordance with the rated voltage, current, and frequency of each terminal.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Tighten the screws using a Phillips-head screwdriver No.2 (shaft diameter 6mm (0.24”) or less). Make sure that the screwdriver
does not touch the partition part of the terminal block.
•
Make sure to properly wire to the terminal block (European type) in accordance with the following precautions.
Failure to do so may cause electric shock, equipment failures, a short-circuit, wire breakage, malfunctions, or damage to the product.
-
The disposal size of the cable end should follow the dimensions described in the manual.
-
Tightening torque should follow the specifications in the manual.
-
Twist the end of strand wire and make sure that there are no loose wires.
-
Do not solder-plate the electric wire ends.
-
Do not connect more than the specified number of wires or electric wires of unspecified size.
-
Affix the electric wires so that neither the terminal block nor the connected parts are directly stressed.

<!-- page: 128 -->
FX3S Series Programmable Controllers 13 Examples of Wiring for Various Uses
User's Manual - Hardware Edition _13.2 Digital Switch [DSW Instruction (FNC 72)/BIN Instruction (FNC 19)]_

**13.2** **Digital Switch [DSW Instruction (FNC 72)/BIN Instruction (FNC 19)]**

**13.2.1** **When DSW instruction (FNC 72) is used**

Examples of wiring for capturing values from a 4-digit digital switch to the data register D100 are given below.

**Example of program**

mple of wiring In the case of sink wiring 1 2 4 8 103 102 101 100 X010 X011 X012 X013 S/S 24V 0V Y012 Y013 Y014 Y015 COM4 103 102 101 100 Main unit (Example: FX3S-30MT/ES) Digital switch of BCD 0.1 A 50 V diode is necessary

0V 24V COM4 Y012 Y013 Y014 Y015

||1|2|4|8|
|---|---|---|---|---|
|S/S|X010|X011|X012|X013|

2) In the case of source wiring

||1|2|4|8|
|---|---|---|---|---|
|S/S|X010|X011|X012|X013|

0V 24V +V4 Y012 Y013 Y014 Y015

**122**

<!-- page: 129 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

13 Examples of Wiring for Various Uses

_13.2 Digital Switch [DSW Instruction (FNC 72)/BIN Instruction (FNC 19)]_

**13.2.2** **When BIN instruction (FNC 19) is used**

Examples of wiring for capturing values from a 2-digit digital switch to the data register D102 are given below.

**Example of program**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

**Example of wiring**

iring 100 1 2 4 1 2 4 8

||1|2|4|8|1|2|4|8|
|---|---|---|---|---|---|---|---|---|
|S/S|X010|X011|X012|X013|X014|X015|X016|X017|

||M|
|---|---|
|0V|24V|

e wiring 100 1 2 4 1 2 4 8

||1|2|4|8|1|2|4|8|
|---|---|---|---|---|---|---|---|---|
|S/S|X010|X011|X012|X013|X014|X015|X016|X017|

||M|
|---|---|
|0V|24V|

**123**

<!-- page: 130 -->
FX3S Series Programmable Controllers 13 Examples of Wiring for Various Uses
User's Manual - Hardware Edition _13.3 Input Matrix [MTR Instruction (FNC 52)]_

**13.3** **Input Matrix [MTR Instruction (FNC 52)]**

This section gives examples of wiring for capturing the ON/OFF status of 24 switches to M30 to M37, M40 to
M47 and M50 to M57 using MTR instruction (FNC 52).

**Example of program**

**Example of wiring**

1) In the case of sink wiring

S/S X000 X001 X002 X003 X004 X005 X006 X007

COM4 Y012 Y013 Y014

Connect pull-up resistors (33 kΩ/0.5 W) when using
inputs X000 to X017.

0V 24V

2) In the case of source wiring

S/S X000 X001 X002 X003 X004 X005 X006 X007

+V4 Y012 Y013 Y014

Connect pull-down resistors (3.3 kΩ/0.5 W) when
using inputs X000 to X017.

0V 24V

**124**

<!-- page: 131 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

13 Examples of Wiring for Various Uses

_13.4 Seven Segment with Latch [SEGL Instruction (FNC 74)/ BCD Instruction (FNC 18)]_

**13.4** **Seven Segment with Latch [SEGL Instruction (FNC 74)/**
**BCD Instruction (FNC 18)]**

**13.4.1** **When SEGL instruction (FNC 74) is used**

This subsection gives examples of wiring for displaying the current value of D100 on the 4-digit 7-segment
display.

**Example of program**

#### **11** **12**

**Example of wiring**

1) In the case of sink wiring

7-segment display to be used for sink wiring
(in the case of transistor output)

#### **13** **14** **15** **16** **17** **A** **B** **C**

|Main unit (Example: FX3S-30MT/ES)<br>Transistor output (sink)|||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|COM3|Y006||Y007|Y010|Y011|COM4|Y012|Y013|Y014|Y015|
|||1<br>2<br>4<br>8|||||||||

2) In the case of source wiring

7-segment display to be used for source
wiring (in the case of transistor output)

|Main unit (Example: FX3S-30MT/ESS)<br>Transistor output (source)|||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|+V3|Y006||Y007|Y010|Y011|+V4|Y012|Y013|Y014|Y015|
|||1<br>2<br>4<br>8|||||||||

*1. Use a 7-segment display with a latch and a built-in BCD decoder.

**125**

<!-- page: 132 -->
FX3S Series Programmable Controllers 13 Examples of Wiring for Various Uses
User's Manual - Hardware Edition _13.4 Seven Segment with Latch [SEGL Instruction (FNC 74)/ BCD Instruction (FNC 18)]_

**13.4.2** **When BCD instruction (FNC 18) is used**

This subsection gives examples of wiring for displaying the current value of D100 on the 2-digit 7-segment
display.

**Example of program**

**Example of wiring**

1) In the case of sink wiring

7-segment display to be used for sink wiring
(in the case of transistor output)

|Main unit (Example: FX3S-30MT/ES)<br>Transistor output (sink)|||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|COM3|Y006||Y007|Y010|Y011|COM4|Y012|Y013|Y014|Y015|
|||1<br>2<br>4<br>8|||||||||

2) In the case of source wiring

7-segment display to be used for source
wiring (in the case of transistor output)

|Main unit (Example: FX3S-30MT/ESS)<br>Transistor output (source)|||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|+V3|Y006||Y007|Y010|Y011|+V4|Y012|Y013|Y014|Y015|
|||1<br>2<br>4<br>8|||||||||

**126**

<!-- page: 133 -->
127
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
11
Built-in Analog
12
Output Wiring
13
Wiring for
Various Uses
14
Test Run,
Maintenance,
Troubleshooting
15
Other Extension
Units and
Options
16
Display Module
(FX3S-5DM)
17
Memory
Cassette
A
Special Devices
(M8000-, D8000-)
B
Instruction List
C
Discontinued
models
14 Test Operation, Adjustment, Maintenance and Troubleshooting

14. Test Operation, Adjustment, Maintenance and
Troubleshooting
STARTUP AND MAINTENANCE
PRECAUTIONS
•
Do not touch any terminal while the PLC's power is on.
Doing so may cause electric shock or malfunctions.
•
Before cleaning or retightening terminals, cut off all phases of the power supply externally.
Failure to do so may cause electric shock.
•
Before modifying or disrupting the program in operation or running the PLC, carefully read through this manual and the associated
manuals and ensure the safety of the operation.
An operation error may damage the machinery or cause accidents.
•
Do not change the program in the PLC from two or more peripheral equipment devices at the same time. (i.e. from a programming tool
and a GOT)
Doing so may cause destruction or malfunction of the PLC program.
STARTUP AND MAINTENANCE
PRECAUTIONS
•
Turn off the power to the PLC before attaching or detaching the memory cassette. If the memory cassette is attached or detached
while the PLC's power is on, the data in the memory may be destroyed, or the memory cassette may be damaged.
•
Do not disassemble or modify the PLC.
Doing so may cause fire, equipment failures, or malfunctions.
For repair, contact your local Mitsubishi Electric representative.
•
Turn off the power to the PLC before connecting or disconnecting any connection cable.
Failure to do so may cause equipment failures or malfunctions.
•
Turn off the power to the PLC before attaching or detaching the following devices.
Failure to do so may cause equipment failures or malfunctions.
-
Peripheral devices, display module, expansion boards, special adapters and memory cassette
•
Do not use the chemicals for cleaning.
•
If there is the possibility of touching the PLC inside a control panel in maintenance, make sure to discharge to avoid the influence of
static electricity.
DISPOSAL PRECAUTIONS
•
Please contact a certified electronic waste disposal company for the environmentally safe recycling and disposal of your device.
TRANSPORTATION AND
STORAGE PRECAUTIONS
•
The PLC is a precision instrument. During transportation, avoid impacts larger than those specified in the general specifications
(Section 4.1) using dedicated packaging boxes and shock-absorbing palettes. Failure to do so may cause failures in the PLC.
After transportation, verify operation of the product and check for damage of the mounting part, etc.

<!-- page: 134 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**14.1** **Preparation for Test Operation**

**14.1.1** **Preliminary inspection [power OFF]**

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.1 Preparation for Test Operation_

Incorrect connection of the power supply terminal, contact of the DC input wire and power supply wire, or
short-circuiting of output wires may result in serious damage.
Before applying power, check that the power supply and ground terminals are connected correctly and input/
output devices are wired properly.

**14.1.2** **Connection to peripheral device connecting connector (RS-422)**

cable

|l device<br>unication cable for the periphe<br>Programming<br>connector<br>(RS-422)||||
|---|---|---|---|
|**  l device**<br>  unication cable for the periphe<br>Programming<br>connector<br>(RS-422)|e|ra|l device.|

**2.** **For continuous use of a peripheral device (such as GOT)**
Cut off the area shown in the left figure below of the peripheral device connector cover (main unit) using a
nipper, etc., and connect the peripheral device as shown in the right figure below.

Peripheral device
connecting connector
cover

Cut off the dotted
line area

**128**

<!-- page: 135 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.1 Preparation for Test Operation_

|ripheral device connecting conn|ector (USB|
|---|---|
|ct the communication cable for the periphe<br>  the cable and connector shape.<br>Programming<br>connector<br>(USB)<br>USB Mini-B c|ral device (p|
|ct the communication cable for the periphe<br>  the cable and connector shape.<br>Programming<br>connector<br>(USB)<br>USB Mini-B c||

USB Mini-B

plug

**14.1.4** **Writing of program and program check [power ON and PLC stopped]**

# **1 Turn on the PLC power.**

Make sure that the RUN/STOP switch of the PLC is set to STOP, and turn the power on.
# **2 Check the program.**

Check for circuit errors and grammatical errors with the program check function of the
programming tool.
# **3 Transfer the sequence program.**

Write the program to the PLC with the programming tool.

**When the memory cassette is used**
Make sure to set the PROTECT switch of the memory cassette to OFF
(shown right).

 **For details on the memory cassette, refer to Chapter 17.**

# **4 Verify the sequence program.**

Verify that the program has been correctly written to the PLC.
# **5 Execute PLC diagnosis.**

PROTECT switch

Check for errors in the PLC main body with the PLC diagnostic function of the programming tool.

 **For details on the PLC diagnosis with GX Works2, refer to Section 14.6.**
 **For details on the PLC diagnosis with FX-30P, refer to FX-30P operation Manual.**

**129**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 136 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.2 Running and Stopping Procedures [Power ON]_

**14.2** **Running and Stopping Procedures [Power ON]**

**14.2.1** **Methods of running and stopping**

Two of the methods can be combined.

PLC (refer to the right figure).

**Operation with one switch (RUN)**

|by any of the following three methods.||
|---|---|
|the peripheral device connector cover.<br>**    switch**<br>      ront panel of the main unit to start and stop the<br>RUN/STOP switc||
|the peripheral device connector cover.<br>**    switch**<br>      ront panel of the main unit to start and stop the<br>RUN/STOP switc|ont panel of the main unit to start and stop the<br>|
|the peripheral device connector cover.<br>**    switch**<br>      ront panel of the main unit to start and stop the<br>RUN/STOP switc|ont panel of the main unit to start and stop the<br>|
|ill start. Turn it to STOP, and the PLC will stop.<br>**    al-purpose input (RUN terminal)**<br>       017*1 of the main unit can be used as a RUN input terminal b<br>      low).<br>      rned on, the PLC starts. When it is turned off, the PLC is started<br>       uilt-in RUN/STOP switch.<br> 00 to X007 in FX3S-14M, and X000 to X013 in FX3S-20M.<br>**   to "Kinds of Parameters and Settings" in Programming Man**||
|ill start. Turn it to STOP, and the PLC will stop.<br>**    al-purpose input (RUN terminal)**<br>       017*1 of the main unit can be used as a RUN input terminal b<br>      low).<br>      rned on, the PLC starts. When it is turned off, the PLC is started<br>       uilt-in RUN/STOP switch.<br> 00 to X007 in FX3S-14M, and X000 to X013 in FX3S-20M.<br>**   to "Kinds of Parameters and Settings" in Programming Man**||
|ill start. Turn it to STOP, and the PLC will stop.<br>**    al-purpose input (RUN terminal)**<br>       017*1 of the main unit can be used as a RUN input terminal b<br>      low).<br>      rned on, the PLC starts. When it is turned off, the PLC is started<br>       uilt-in RUN/STOP switch.<br> 00 to X007 in FX3S-14M, and X000 to X013 in FX3S-20M.<br>**   to "Kinds of Parameters and Settings" in Programming Man**||

General-purpose input terminal
specified as RUN input by parameter

RUN

General-purpose input terminal
specified as RUN input by parameter

RUN

S/S X000 X001 X002 • • •

S/S X000 X001 X002 • • •

Main unit (sink input)

24V 0V

Main unit (source input)

24V 0V

**Operation with two switches (RUN and STOP)**
The PLC can be started and stopped with individual RUN and STOP pushbutton switches.
For this operation, a sequence program using M8035 to M8037 is necessary.

 **For details, refer to "Operations of Special Devices" in Programming Manual.**

specified as RUN input by parameter

specified as RUN input by parameter

S/S X000 X001 X002 • • •

S/S X000 X001 X002 • • •

Main unit (source input)

|X000 X001 X002 • • • S/S||
|---|---|
|X000 X001 X002 • • •<br><br><br>S/S<br>Main unit (sink input)||
|24V|0V|

24V 0V

**3.** **Starting and stopping by remote control from programming tool**
The programming tool has a function to forcibly start and stop the PLC by remote control (remote RUN/STOP
function).
However, when power is reapplied, the remote RUN/STOP function is disabled. The RUN/STOP status is
then determined by the RUN/STOP switch or RUN terminal.
For details on the start and stop procedures with remote control from programming tool, refer to Paragraph 2
of Subsection 14.2.2.

**130**

<!-- page: 137 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.2 Running and Stopping Procedures [Power ON]_

**14.2.2** **Use of several running/stopping methods**

**1.** **When the built-in RUN/STOP switch and the general-purpose RUN terminal are used**
(without remote running/stopping operation from the programming tool)
The RUN/STOP status of the PLC is determined by the conditions shown in the following table.

Use either built-in RUN/STOP switch or the general input specified as RUN terminal.
(When specifying the general-purpose terminal as the RUN terminal, always set the built-in RUN/STOP
switch to STOP.)

**2.** **When the remote running/stopping operation from the programming software is performed**
For this operation, keep both the built-in RUN/STOP switch and the general-purpose input RUN terminal in
the STOP position.
If the stop command is given from the programming tool after the PLC is started by either the built-in RUN/
STOP switch or the general-purpose input RUN terminal, the PLC will be restored to the running status by
giving the RUN command from the programming tool. This can also be accomplished by setting the built-in
RUN/STOP switch or the general-purpose input RUN terminal to STOP and then to RUN.

**131**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 138 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.3 Operation and Test [Power ON and PLC Running]_

**14.3** **Operation and Test [Power ON and PLC Running]**

**14.3.1** **Self-diagnostic function**

When the PLC’s power is turned on, its self-diagnostic function starts automatically. If there are no problems
with the hardware, parameters or program, the PLC will start and the RUN command (refer to Section 14.2) is
given (RUN LED is lit). If any problems are found, the "ERR" LED flashes or lights.

**14.3.2** **Test functions**

Functions of the programming tool to turn on/off the PLC devices and change the current values/settings are
effective or ineffective depending on the PLC status as shown below.

: Effective : Conditionally effective  -: Ineffective

|Item||In<br>running<br>status|In<br>stopped<br>status|
|---|---|---|---|
|Forcible ON/OFF*1|Devices used in program|*1|*1|
|Forcible ON/OFF*1|Devices not in use|||
|Change of current values of timers, counters, data<br>registers and file registers*3|Devices used in program|*2||
|Change of current values of timers, counters, data<br>registers and file registers*3|Devices not in use|||
|Change of settings of timers and counters*4|When the program memory is the built-in EEPROM|||
|Change of settings of timers and counters*4|When the program memory is in the memory cassette<br>and the PROTECT switch is on|-||
|Change of settings of timers and counters*4|When the program memory is in the memory cassette<br>and the PROTECT switch is off|||

*1. Forcible ON/OFF

              - The forcible ON/OFF function is effective on the input relays (X), output relays (Y), auxiliary relays (M), state (S),
timers (T) and counters (C).

              - The forcible ON/OFF function can turn on or off the devices only for one scan.
While the PLC is running, the function is substantially effective in clearing the current values of the timers (T),
counters (C), data registers (D), index registers (Z and V) and in controlling the SET/RST circuit and self-retaining
circuit. (The operation to forcibly turn on timers is effective only when the timers are driven by the program.)

              - The results of forcible ON/OFF operation performed while the PLC in the stopped state or performed for devices not
used in the program are retained.
However, the results of the operation performed for the input relays (X) are not retained because the relays refresh
input even while the PLC is in the stopped state. (They are updated according to the input terminal conditions.)

*2. Since the current values may be changed according to MOV instruction in the program and the
operation results, the most recently obtained values are retained.

*3. The current values of the file registers stored in the program memory cannot be monitored or tested
on the display module.

*4. Change of timer and counter settings. The settings of the timers (T) and counters (C) can be changed
only when the timers are driven by the program.

**14.3.3** **Program modification function**

The sequence program can be transferred while the PLC is running or in the stopped state as shown below.

: Effective  -: Ineffective

|Item||In<br>running<br>status|In<br>stopped<br>status|
|---|---|---|---|
|Batch writing of file registers (D)||-||
|Writing of program to PLC|Partial modification of program|*1||
|Writing of program to PLC|Modification of whole program (batch writing)|-||
|Writing of parameters to PLC||-||
|Writing of comments to PLC||-||

*1. Since the writing function is used during running, the programming tool must support the write during
RUN function, such as GX Works2.

 **For the writing function during running, refer to Subsection 5.2.5.**

**132**

<!-- page: 139 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.4 Maintenance and Periodic Inspection_

**14.4** **Maintenance and Periodic Inspection**

This PLC does not incorporate consumable parts that are factors in the reduction of service life.
However, the output relays (points of contact) have a limited life expectancy.

**14.4.1** **Periodic inspection**

Check the following points.

       - Check that the temperature in the panel is not abnormally increased by other heat generating bodies or
direct sunlight.

       - Check that dust or conductive dust has not entered the panel.

       - Check for loosening of wiring and other abnormalities.

**14.4.2** **Maintenance - product life of relay contacts**

The product life of relay contacts varies considerably depending on the load type used. Take care that loads
generating reverse electromotive force or rush current may cause poor contact or deposition of contacts
which may lead to considerable reduction of the contact product life.

**1.** **Inductive load**
Inductive loads generate large reverse electromotive force between contacts at shutdown, which may cause
arcing. At a fixed current consumption, as the power factor (phase between current and voltage) gets smaller,
the arc energy gets larger.
The standard life of contacts used for Inductive loads, such as contactors and solenoid valves, is 500,000
operations at 20 VA.
The following table shows the approximate life of a relay based on the results of an operation life test.

**Test condition: 1 sec. ON / 1 sec. OFF**

|Load capacity||Contact life|
|---|---|---|
|20 VA|0.2 A/100 V AC|3,000,000 times|
|20 VA|0.1 A/200 V AC||
|35 VA|0.35 A/100 V AC|1,000,000 times|
|35 VA|0.17 A/200 V AC||
|80 VA|0.8 A/100 V AC|200,000 times|
|80 VA|0.4 A/200 V AC||

The product life of relay contacts becomes considerably shorter than the above conditions when the rush
overcurrent is shut down.
Please refer to the following measures regarding the inductive load.

 **Refer to Subsection 12.1.3-2.**
Some types of inductive loads generate rush current 5 to 15 times the stationary current at activation.
Make sure that the rush current does not exceed the current corresponding to the maximum specified
resistance load.

**2.** **Lamp load**
Lamp loads generally generate rush current 10 to 15 times the stationary current. Make sure that the rush
current does not exceed the current corresponding to the maximum specified resistance load.

**3.** **Capacitive load**
Capacitive loads can generate rush current 20 to 40 times the stationary current. Make sure that the rush
current does not exceed the current corresponding to the maximum specified resistance load. Capacitive
loads such as capacitors may be present in electronic circuit loads including inverters.

     - About the maximum load specifications of the resistance load, refer to the specification for each model.
 **Refer to Subsection 4.1.1.**

**133**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 140 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**14.5** **Troubleshooting with LEDs**

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.5 Troubleshooting with LEDs_

When trouble occurs, check the LEDs on the PLC to identify the problem with the PLC.

**14.5.1** **POW LED [on/flashing/off]**

|LED<br>Status|PLC Status|Remedies|
|---|---|---|
|On|Power of the specified voltage is being correctly<br>supplied to the power supply terminal.|The power supply is normal.|
|Flashing|One of the following problems may have occurred.<br>•<br>Power of the specified voltage and current is not<br>being supplied to the power supply terminal.<br>•<br>External wiring is incorrect.<br>•<br>Internal error of PLC|•<br>Check the supply voltage.<br>•<br>After disconnecting the cables other than the power cable, re-<br>apply power to the PLC, and check for changes in the state. If the<br>problem<br>persists,<br>consult<br>your<br>local<br>Mitsubishi<br>Electric<br>representative.|
|Off|One of the following problems may have occurred.<br>•<br>The power supply is off.<br>•<br>External wiring is incorrect.<br>•<br>Power of the specified voltage is not being<br>supplied to the power supply terminal.<br>•<br>The power cable is broken.|•<br>If the power is not off, check the power supply and the power<br>supply route.<br>•<br>If power is being supplied correctly, consult your local Mitsubishi<br>Electric representative.<br>•<br>After disconnecting the cables other than the power cable, re-<br>apply power to the PLC, and check for changes in the state. If the<br>problem<br>persists,<br>consult<br>your<br>local<br>Mitsubishi<br>Electric<br>representative.|

**14.5.2** **ERR LED [on/flashing/off]**

|LED<br>Status|PLC Status|Action|
|---|---|---|
|On|A watchdog timer error may have occurred,<br>or the hardware of the PLC may be<br>damaged.|1)<br>Stop the PLC, and re-apply power.<br>If ERR LED goes off, a watchdog timer error may have occurred. Take<br>any of the following measures.<br>-<br>Review the program.<br>The maximum value (D8012) of the scan time should not exceed the<br>setting (D8000) of the watchdog timer.<br>-<br>Check that the input used for input interruption or pulse catch is not<br>being abnormally turned on and off in one scan.<br>-<br>Check that the frequency of the pulse (duty of 50%) input to the high-<br>speed counter does not exceed the specified range.<br>-<br>Add the WDT instructions.<br>Add some WDT instructions to the program, and reset the watchdog<br>timer several times in one scan.<br>-<br>Change the setting of the watchdog timer.<br>Change the watchdog timer setting (D8000) in the program so that the<br>setting is larger than the maximum value of the scan time (D8012).<br>2)<br>Remove the PLC and supply power to it from another power supply on a<br>desk.<br>If the ERR LED goes off, noise may have affected the PLC.<br>Take the following measures.<br>-<br>Check the ground wiring, and reexamine the wiring route and<br>installation location.<br>-<br>Fit a noise filter onto the power supply line.<br>3)<br>If the ERR LED does not go off even after the measures stated in (1) and<br>(2) are taken, consult your local Mitsubishi Electric representative.|
|Flashing|One of the following errors has occurred in<br>the PLC.<br>•<br>Parameter error<br>•<br>Syntax error<br>•<br>Ladder error|Perform PLC diagnosis and program check with the programming tool.<br>For the remedies, refer to Section 14.6.|
|Off|No errors that stop the PLC have occurred.|If the operations of the PLC are abnormal, perform PLC diagnosis and<br>program check with the programming tool.<br>A Serial communication error or Operation error may have occurred.|

**134**

<!-- page: 141 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.6 Judgment by Error Codes and Representation of Error Codes_

**14.6** **Judgment by Error Codes and Representation of Error Codes**

Error codes can be checked with the programming tool.

**14.6.1** **Operation and check by GX Works2**

# **1 Connect the personal computer and the PLC.** **2 Execute the PLC diagnosis.**

_14.1:Execute the PLC diagnosis._

Click [Diagnostics]  [PLC Diagnostics...] on the menu bar, and the diagnosis of PLC will start.

# **3 Check the results of diagnosis.**

Display the following window to check the errors.

Example: one error occurs

Open the help window of
GX Works2 to check the
error details.

The error in PLC
is displayed.

The LED status
of PLC is displayed.

**135**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 142 -->
136
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
14 Test Operation, Adjustment, Maintenance and Troubleshooting
14.6 Judgment by Error Codes and Representation of Error Codes
14.6.2
Representation of errors
Errors are represented in this manual and GX Works2 as shown in the following table.
This manual
GX Works2
PLC hardware error
PLC Hardware Error
PLC/PP communication error
PLC/PP Communication Error
Serial communication error 1 [ch1]
Link Error
Parameter error
Parameter Error
Syntax error
Syntax Error
Circuit error
Ladder Error
Operation error
Operation Error
USB communication error
USB communication error
Special parameter error
Special Parameter Error

<!-- page: 143 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**14.6.3** **Error Code List and Action**

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.6 Judgment by Error Codes and Representation of Error Codes_

When a program error occurs in the PLC, the error code is stored in special data registers D8061 to D8067,
D8487 and D8489. Take action based on the following information.

**PLC hardware error [M8061 (D8061)]**

|0000|-|No error||
|---|---|---|---|
|6101|Stops<br>operation|Memory access error|When the memory cassette is used, check whether it is<br>mounted correctly.<br>If the problem persists or if the memory cassette is not used,<br>something may be malfunctioning inside the PLC. Consult<br>your local Mitsubishi Electric representative.|
|6105||Watchdog timer error|Check user program.<br>The scan time exceeds the value stored in D8000.|

**PLC/PP communication error [M8062 (D8062)]**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|0000|-|No error||
|---|---|---|---|
|6201|Continues<br>operation|Parity, overrun or framing error|Check the cable connection between the programming panel<br>(PP) / programming device and the PLC. This error may occur<br>when a cable is disconnected and reconnected during PLC<br>monitoring.|
|6202||Communication character error||
|6203||Communication data sum check error||
|6204||Data format error||
|6205||Command error||
|6230||Memory access error|When the memory cassette is used, check whether it is<br>mounted correctly.<br>If the problem persists or if the memory cassette is not used,<br>something may be malfunctioning inside the PLC. Consult<br>your local Mitsubishi Electric representative.|

**Serial communication error 1 [M8063 (D8063)]**

|0000|-|No error||
|---|---|---|---|
|6301|Continues<br>operation|Parity, overrun or framing error|•<br>Ethernet communication, Inverter communication,<br>computer link and programming:<br>Ensure that the parameters are correctly set according to<br>their applications.<br>•<br>N:N network, parallel link, MODBUS communication, etc.:<br>Check programs according to applications.<br>•<br>Remote maintenance:<br>Ensure modem power is ON and check the settings of the<br>AT commands.<br>•<br>Wiring:<br>Check the communication cables for correct wiring.|
|6302||Communication character error||
|6303||Communication data sum check error||
|6304||Communication data format error||
|6305||Command error||
|6306||Communication time-out detected||
|6307||Modem initialization error||
|6308||N:N network parameter error||
|6309||N:N Network setting error||
|6312||Parallel link character error||
|6313||Parallel link sum error||
|6314||Parallel link format error||
|6320||Inverter communication error||
|6321||MODBUS communication error||
|6330||Memory access error|When the memory cassette is used, check whether it is<br>mounted correctly.<br>If the problem persists or if the memory cassette is not used,<br>something may be malfunctioning inside the PLC. Consult<br>your local Mitsubishi Electric representative.|
|6340||Special adapter connection error|Check connection of the special adapter.|

**137**

<!-- page: 144 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.6 Judgment by Error Codes and Representation of Error Codes_

**Parameter error [M8064 (D8064)]**

|0000|-|No error||
|---|---|---|---|
|6401|Stops<br>operation|Program sum check error|STOP the PLC, and correctly set the parameters.|
|6402||Memory capacity setting error||
|6404||Comment area setting error||
|6405||File register area setting error||
|6420||Special parameter sum check error|•<br>STOP the PLC, and correctly set the special parameters.<br>•<br>Set special parameters correctly, turn OFF the power, and<br>then turn ON the power.|
|6421||Special parameters setting error|•<br>Check the contents of the special parameter error code<br>(D8489), confirm troubleshooting for special adapters/<br>special blocks, and set special parameters correctly.<br>•<br>Set special parameters correctly, turn OFF the power, and<br>then turn ON the power.|

**Syntax error [M8065 (D8065)]**

|0000|-|No error||
|---|---|---|---|
|6501|Stops<br>operation|Incorrect combination of instruction, device symbol and device<br>number|During programming, each instruction is checked. If a syntax<br>error is detected, modify the instruction correctly.|
|6503||•<br>No setting value after OUT T or OUT C.<br>•<br>Insufficient number of operands for an applied instruction.||
|6504||•<br>Same label number is used more than once.<br>•<br>Same interrupt input or high-speed counter input is used<br>more than once.||
|6505||Device number is out of allowed range.||
|6506||Invalid instruction||
|6507||Invalid label number [P]||
|6508||Invalid interrupt input [I]||
|6510||MC nesting number error||

**Circuit error [M8066 (D8066)]**

|0000|-|No error||
|---|---|---|---|
|6610|Stops<br>operation|LD, LDI is continuously used 9 times or more.|This error occurs when a combination of instructions is<br>incorrect in the entire circuit block or when the relationship<br>between a pair of instructions is incorrect.<br>Modify the instructions in the program mode so that their<br>mutual relationship becomes correct.|
|6611||More ANB/ORB instructions than LD/LDI instructions||
|6612||Less ANB/ORB instructions than LD/LDI instructions||
|6613||MPS is continuously used 12 times or more.||
|6614||No MPS instruction||
|6615||No MPP instruction||
|6616||No coil between MPS, MRD and MPP, or incorrect<br>combination||
|6617||Instruction below is not connected to bus line:<br>STL, RET, MCR, P, I, DI, EI, FOR, NEXT, SRET, IRET, FEND<br>or END||
|6618||STL, MC or MCR can be used only in main program, but it is<br>used elsewhere (e.g. in interrupt routine or subroutine).||
|6619||Invalid instruction is used in FOR-NEXT loop:<br>STL, RET, MC, MCR, I (interrupt pointer) or IRET.||

**138**

<!-- page: 145 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.6 Judgment by Error Codes and Representation of Error Codes_

**Circuit error [M8066 (D8066)]**

|6620|Stops<br>operation|FOR-NEXT instruction nesting level exceeded|This error occurs when a combination of instructions is<br>incorrect in the entire circuit block or when the relationship<br>between a pair of instructions is incorrect.<br>Modify the instructions in the program mode so that their<br>mutual relationship becomes correct.|
|---|---|---|---|
|6621||Numbers of FOR and NEXT instructions do not match.||
|6622||No NEXT instruction||
|6623||No MC instruction||
|6624||No MCR instruction||
|6625||STL instruction is continuously used 9 times or more.||
|6626||Invalid instruction is programmed within STL-RET loop:<br>MC, MCR, I (interrupt pointer), SRET or IRET.||
|6627||No STL instruction||
|6628||Invalid instruction is used in main program:<br>I (interrupt pointer), SRET or IRET||
|6629||No P or I (interrupt pointer)||
|6630||No SRET or IRET instruction<br>STL-RET or MC-MCR instructions in subroutine||
|6631||SRET programmed in invalid location||
|6632||FEND programmed in invalid location||

**Operation error [M8067 (D8067)]**

|0000|-|No error||
|---|---|---|---|
|6701|Continues<br>operation|•<br>No jump destination (pointer) for CJ or CALL instruction<br>•<br>Label is undefined or out of P0 to P255 due to indexing.<br>•<br>Label P63 is executed in CALL instruction; cannot be used<br>in CALL instruction as P63 is for jumping to END<br>instruction.|This error occurs in the execution of operation. Review the<br>program and check the contents of the operands used in<br>applied instructions.<br>Even if the syntax or circuit design is correct, an operation<br>error may still occur.<br>For example:<br>"T100Z" itself is not an error. But if Z had a value of 100, the<br>timer T200 would attempt to be accessed. This would cause<br>an operation error since there is no T200 device available.|
|6702||CALL instruction nesting level is 6 or more||
|6704||FOR-NEXT instruction nesting level is 6 or more.||
|6705||Operand of applied instruction is inapplicable device.||
|6706||Device number range or data value for operand of applied<br>instruction exceeds limit.||
|6709||Other (e.g. improper branching)||
|6710||Mismatch among parameters|This error occurs when the same device is used within the<br>source and destination in a shift instruction, etc.|
|6730||Incorrect sampling time (TS) (TS  0)|<PID instruction is stopped.><br>This error occurs in the parameter setting value or operation<br>data executing PID instruction.<br>Check the contents of the parameters.|
|6732||Incompatible input filter constant ()<br>( < 0 or 100 )||
|6733||Incompatible proportional gain (KP) (KP < 0)||
|6734||Incompatible integral time (TI) (TI < 0)||
|6735||Incompatible derivative gain (KD)<br>(KD < 0 or 201 KD)||
|6736||Incompatible derivative time (TD) (TD < 0)||

**139**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 146 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.6 Judgment by Error Codes and Representation of Error Codes_

**Operation error [M8067 (D8067)]**

|6740|Continues<br>operation|Sampling time (TS)  Scan time|<Auto tuning is continued.><br>The operation is continued in the condition "sampling time<br>(TS) = cyclic time (scan time)".|
|---|---|---|---|
|6742||Variation of measured value exceeds limit.<br>(PV < -32768 or +32767 <PV)|<PID operation is continued.><br>The operation is continued with each parameter set to the<br>maximum or minimum value.|
|6743||Deviation exceeds limit.<br>(EV < -32768 or +32767 < EV)||
|6744||Integral result exceeds limit.<br>(Outside range from -32768 to +32767)||
|6745||Derivative value exceeds limit due to derivative gain (KD).||
|6746||Derivative result exceeds limit.<br>(Outside range from -32768 to +32767)||
|6747||PID operation result exceeds limit.<br>(Outside range from -32768 to +32767)||
|6748||PID output upper limit set value < PID output lower limit set<br>value.|<Transpose of output upper limit value and output lower limit<br>value. PID operation is continued.><br>Check whether the target setting contents are correct.|
|6749||Abnormal PID input variation alarm set value or output<br>variation alarm set value (Set value < 0)|<Alarm output is not given. PID operation is continued.><br>Check whether the target setting contents are correct.|
|6750||<Step response method><br>Improper auto tuning result|<Auto tuning is finished. PID operation is started.><br>•<br>The deviation at start of auto tuning is 150 or less.<br>•<br>The deviation at end of auto tuning is 1/3 or more of the<br>deviation at start of auto tuning.<br>Check the measured value and target value, and then execute<br>auto tuning again.|
|6751||<Step response method><br>Auto tuning operation direction mismatch|<Auto tuning is forcibly finished. PID operation is not<br>started.><br>The operation direction estimated from the measured value at<br>the start of auto tuning was different from the actual operation<br>direction of the output during auto tuning.<br>Correct the relationship among the target value, output value<br>for auto tuning, and the measured value, and then execute<br>auto tuning again.|
|6752||<Step response method><br>Improper auto tuning result|<Auto tuning is finished. PID operation is not started.><br>Because the set value was fluctuated during auto tuning, auto<br>tuning was not executed correctly.<br>Set the sampling time to a value larger than the output change<br>cycle, or set a larger value for the input filter constant.<br>After changing the setting, execute auto tuning again.|
|6753||<Limit cycle method><br>Auto tuning operation direction mismatch|<Auto tuning is forcibly finished. PID operation is not<br>started.><br>Check whether the target setting contents are correct.|
|6754||<Limit cycle method><br>Abnormal PV threshold (hysteresis) set value for auto tuning<br>(SHPV < 0)||
|6755||<Limit cycle method><br>Abnormal auto tuning transfer status<br>(Data of device controlling transfer status is abnormally<br>overwritten.)|<Auto tuning is forcibly finished. PID operation is not<br>started.><br>Ensure that devices occupied by PID instruction are not<br>overwritten in the program.|
|6756||<Limit cycle method><br>Abnormal result due to excessive auto tuning measurement<br>time (on >, on < 0, < 0)|<Auto tuning is forcibly finished. PID operation is not<br>started.><br>The auto tuning time is longer than necessary.<br>Increase the difference (ULV - LLV) between the upper limit<br>and lower limit of the output value for auto tuning, set a<br>smaller value to the input filter constant (), or set a smaller<br>value to the PV threshold (SHPV) for auto tuning, and then<br>check the result for improvement.|

**140**

<!-- page: 147 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.6 Judgment by Error Codes and Representation of Error Codes_

**Operation error [M8067 (D8067)]**

|6757|Continues<br>operation|<Limit cycle method><br>Auto tuning result exceeds proportional gain. (KP = outside<br>range from 0 to 32767)|<Auto tuning is finished (KP = 32767).  PID operation is<br>started.><br>The variation of the measured value (PV) is small compared<br>with the output value. Multiply the measured value (PV) by<br>"10" so that the variation of the measured value will increase<br>during auto tuning.|
|---|---|---|---|
|6758||<Limit cycle method><br>Auto tuning result exceeds integral time.<br>(TI = outside range from 0 to 32767)|<Auto tuning is finished (KP = 32767). PID operation is<br>started.><br>The auto tuning time is longer than necessary.<br>Increase the difference (ULV - LLV) between the upper limit<br>and lower limit of the output value for auto tuning, set a<br>smaller value to the input filter constant (), or set a smaller<br>value to the PV threshold (SHPV) for auto tuning, and then<br>check the result for improvement.|
|6759||<Limit cycle method><br>Auto tuning result exceeds derivative time.<br>(TD = outside range from 0 to 32767)||
|6760||ABS data read from servo sum check error|Check servo wiring and parameter setting. Also check ABS<br>instruction.|
|6762||Port specified by inverter communication instruction is already<br>used in another communication.|Check to make sure the port is not specified by another<br>instruction.|
|6763||Input (X) specified by DSZR or ZRN instruction is already<br>used in another instruction.|Check to make sure the input (X), as specified by DSZR or<br>ZRN instruction, is not being used for the following purposes:<br>-<br>Input interrupt<br>-<br>High-speed counter C235 to C255<br>-<br>Pulse catch M8170 to M8175<br>-<br>SPD instruction|
|6764||Pulse output number is already used in a positioning<br>instruction or pulse output instruction (PLSY, PWM, etc.).|Check to make sure the pulse output destination is not being<br>driven by another positioning instruction.|
|6770||Memory access error|When the memory cassette is used, check whether it is<br>mounted correctly.<br>If the problem persists or if the memory cassette is not used,<br>something may be malfunctioning inside the PLC. Consult<br>your local Mitsubishi Electric representative.|
|6772||EEPROM memory cassette is protected against writing.|The write-protect switch of the EEPROM memory cassette<br>was set to ON when data was transferred to the EEPROM<br>memory.|

**USB communication error [M8487 (D8487)]**

|8702|Continues<br>operation|Communication character error|Confirm the cable connection between programming device<br>and the PLC. This error may occur when a cable is<br>disconnected and reconnected during PLC monitoring.|
|---|---|---|---|
|8703||Communication data sum check error||
|8704||Data format error||
|8705||Command error||
|8730||Memory access error|When the memory cassette is used, check whether it is<br>mounted correctly.<br>If the problem persists or if the memory cassette is not used,<br>something may be malfunctioning inside the PLC. Consult<br>your local Mitsubishi Electric representative.|

**Special parameter error [M8489 (D8489)]**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|8101|Continues<br>operation|Special parameter setting time-out error|Turn OFF the power, and check the power supply and<br>connection of special adapters.|
|---|---|---|---|
|8102||Special parameter setting error|Special parameters are set improperly.<br>•<br>Confirm troubleshooting for special adapters and set<br>special parameters correctly.<br>•<br>Set special parameters correctly, turn OFF the power, and<br>then turn ON the power.|
|8103||Special parameter transfer target unconnected error|Special parameters are set, but special adapters/special<br>blocks are not connected.<br>Check whether special adapters is connected.|
|8104||Special parameter unsupported function|Check that special parameters with unsupported settings are<br>not set for connected special adapters.|

**141**

<!-- page: 148 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**14.7** **Troubleshooting**

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.7 Troubleshooting_

 **For the procedures on running and stopping the PLC, refer to Section 14.2.**
 **For the procedures on operating peripheral devices, refer to the manuals for the peripheral devices.**

**14.7.1** **Output does not operate**

**1.** **Output does not turn on.**
Stop the PLC, and forcibly turn the inoperable output on then off with a peripheral device to check its
operation.
Check for troubles with external wiring.

       - When the output operates.
The output may be turned off unintentionally in the program.
Reexamine the program. (Duplicate coil or RST instructions)

       - When the output does not operate.
Check the configuration of the connected devices. If the configuration of the external wiring and connected
devices are acceptable, the output circuit may be damaged.
Consult your local Mitsubishi Electric representative.

**2.** **Output does not turn off.**
Stop the PLC, and check that the output turns off.
Check for trouble with external wiring.

       - When the output turns off
The output may be turned on unintentionally in the program.
Check that there are no duplicate coils in the program.

       - When the output does not turn off
The output circuit may be damaged.
Consult your local Mitsubishi Electric representative.

**14.7.2** **24 V DC input does not operate**

**1.** **Input does not turn on.**
Disconnect the external wiring and connect the [S/S] terminal and the [0V] terminal or the [24V] terminal.
Short-circuit the [0V] terminal or [24V] terminal not connected to the [S/S] terminal and the input terminal, then
check the input display LED or a peripheral device to confirm that the input turns on.

||Action|
|---|---|
|When input turns on|Check that the input device does not have a built-in diode or parallel resistance.<br>If so, refer to Subsection 9.2.2.|
|When input does not turn on|Measure the voltage between the [0V] terminal (or [24V] terminal) not connected to the [S/S] terminal and<br>the input terminal with a tester to confirm that the voltage is 24 V DC.<br>•<br>Check the configuration of the external wiring and connected devices.|

**2.** **Input does not turn off.**
Check for leakage current from input devices.
If the leakage current is larger than 1.5 mA, it is necessary to connect a bleeder resistance.

 **For details on the measures, refer to Subsection 9.2.2.**

**142**

<!-- page: 149 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**14.7.3** **Cautions in registering keyword**

14 Test Operation, Adjustment, Maintenance and Troubleshooting

_14.7 Troubleshooting_

**1.** **Cautions in registering keyword**
The keyword limits access to the program prepared by the user from peripheral devices.
Keep the keyword carefully.
If you forget the keyword, you cannot operate the PLC online from the programming tool depending on the
type of the programming tool and the registered keyword.

**2.** **Caution on using a peripheral device which does not support the second keyword and**
**customer keyword**
Sequence programs in which the second keyword and customer keyword are registered cannot be all-cleared
using a peripheral device that does not support the second keyword and customer keyword.

**3.** **Non-resettable protect function**
When the non-resettable protect function is set, the protect function cannot be reset.

**143**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 150 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.1 Special Adapters_

#### **15. Other Extension Devices and Optional Units** **(External Dimensions and Terminal Arrangement)**

**15.1** **Special Adapters**

**15.1.1** **FX3U-4AD-ADP**

**External Dimensions, Terminal Layout**

- MASS (Weight): Approx. 0.1 kg (0.22 lbs)

- Installation: DIN rail of 35 mm (1.38") in
width or screws

- Accessories: Manual supplied with
product

- Terminal block: European type

- MASS (Weight): Approx. 0.1 kg (0.22 lbs)

- Installation: DIN rail of 35 mm (1.38") in
width or screws

- Accessories: Manual supplied with
product

- Terminal block: European type

2- φ 4.5 mounting holes Unit: mm (inches)

24+
24

V1+

I1+
COM1

V2+

I2+
COM2

V3+

I3+
COM3

V4+

I4+
COM4

24+
24

V1+

I1+
COM1

V2+

I2+
COM2

V3+

I3+
COM3

V4+

I4+
COM4

7 (0.28˝)

15.5
74 (2.92˝) (0.62˝)

15.1 (0.6˝)

17.6 (0.7˝)

**15.1.2** **FX3U-4DA-ADP**

**External Dimensions, Terminal Layout**

2- φ 4.5 mounting holes Unit: mm (inches)

10
poles

5
poles

10
poles

5
poles

7 (0.28˝)
15.1 (0.6˝)

15.5
74 (2.92˝) (0.62˝)

17.6 (0.7˝)

**144**

<!-- page: 151 -->
FX3S Series Programmable Controllers 15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)
User's Manual - Hardware Edition _15.1 Special Adapters_
#### **11**

**15.1.3** **FX3U-3A-ADP**

**External Dimensions, Terminal Layout**

                                                    - MASS (Weight): Approx. 0.1 kg (0.22 lbs)

2- φ 4.5 mounting holes Unit: mm (inches) 24+
#### 24- • Installation: DIN rail of 35 mm (1.38") in 12

width or screws

                                                    - Accessories: Manual supplied with

10 V1+ product
poles I1+

                                                    - Terminal block: European type

COM1
#### V2+I2+ 13

COM2

V0

7 (0.28˝) 15.5 15.1 (0.6˝) 5 COMI0

74 (2.92˝) (0.62˝) 17.6 (0.7˝) poles
#### **14**

**15.1.4** **FX3U-4AD-PT(W)-ADP**

**External Dimensions, Terminal Layout**
#### • MASS (Weight): Approx. 0.1 kg (0.22 lbs) 15

2- φ 4.5 mounting holes Unit: mm (inches) 24+

24-                                       - Installation: DIN rail of 35 mm (1.38") in

width or screws

L1+

                                                    - Accessories: Manual supplied with

10 L1
product

poles I1#### L2+ • Terminal block: European type 16

L2
I2L3+

L3
I3
7 (0.28˝) 15.5 15.1 (0.6˝) 5 L4+
#### 74 (2.92˝) (0.62˝) 17.6 (0.7˝) poles L4- 17

I4

**15.1.5** **FX3U-4AD-PNK-ADP**
#### **A**

**External Dimensions, Terminal Layout**

                                                    - MASS (Weight): Approx. 0.1 kg (0.22 lbs)

2- φ 4.5 mounting holes Unit: mm (inches) 24+

24-                                     - Installation: DIN rail of 35 mm (1.38") in

width or screws

L1+

                                                    - Accessories: Manual supplied with

10 L1#### product B
poles I1
L2+                                - Terminal block: European type

L2
I2L3+
#### L3- C

I3
7 (0.28˝) 15.5 15.1 (0.6˝) 5 L4+

74 (2.92˝) (0.62˝) 17.6 (0.7˝) poles L4
I4

**145**

<!-- page: 152 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**15.1.6** **FX3U-4AD-TC-ADP**

**External Dimensions, Terminal Layout**

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.1 Special Adapters_

- MASS (Weight): Approx. 0.1 kg (0.22 lbs)

- Installation: DIN rail of 35 mm (1.38") in
width or screws

- Accessories: Manual supplied with
product

- Terminal block: European type

- MASS (Weight): Approx. 80 g (0.18 lbs)

- Installation: DIN rail of 35 mm (1.38") in
width or screws

- Accessories: Manual supplied with
product

- Connector: RS-232C (D-SUB 9-pin,
male)

2- φ 4.5 mounting holes Unit: mm (inches)

24+
24

J-type
J-type

L1+

L1L2+

L2L3+

L3L4+

L4

7 (0.28˝)
15.1 (0.6˝)

15.5
74 (2.92˝) (0.62˝)

17.6 (0.7˝)

10
poles

5
poles

**15.1.7** **FX3U-232ADP(-MB)**

**External Dimensions**

2- φ 4.5 mounting holes Unit: mm (inches)

7 (0.28˝)
15.1 (0.6˝)

7.5
74 (2.92˝) (0.13˝)

17.6 (0.7˝)

**Pin configuration**

5
4
3
2
1

9
8
7
6

1 CD (DCD)
2 RD (RXD)
3 SD (TXD)
4 ER (DTR)
5 SG (GND)
6 DR (DSR)
7 Not used
8 Not used
9 Not used

**146**

<!-- page: 153 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**15.1.8** **FX3U-485ADP(-MB)**

**External Dimensions**

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.1 Special Adapters_

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|pitch)<br>(3.55˝) (3.86˝) hole (4.18˝)<br>90 98 (mounting 106<br>)<br>15.5 15.1 (0.6˝)<br>(2.92˝) (0.62˝) 17.6 (0.7˝)||
|---|---|
|)<br> (2.92˝)<br>15.5<br>(0.62˝)||
|)<br> (2.92˝)<br>15.5<br>(0.62˝)|15.1 (0.6˝)<br>17.6 (0.7˝)|

Terminal resistance

setting switch

330 Ω
OPEN

110 Ω

Unit: mm (inches)

- MASS (Weight): Approx. 80 g (0.18 lbs)

- Installation: DIN rail of 35 mm (1.38") in
width or screws

- Accessories: Label for indication of link
station number,
Manual supplied with
product

- Terminal block: European type

- Terminal resistance: 330 /110, built-in

- MASS (Weight): Approx. 0.1 kg (0.22 lbs)

- Installation: DIN rail of 35 mm (1.38") in
width or screws

- Accessories: Manual supplied with
product

- Connector: 10BASE-T/100BASE-TX
(RJ45)

- Terminal block: External ground terminal
(M2.5 terminal block screw)

**147**

**Terminal Layout**

5
poles

**15.1.9** **FX3U-ENET-ADP**

**External Dimensions**

**Pin configuration**

1 TD+
2 TD3 RD+
4 Not used
5 Not used
6 RD7 Not used
8 Not used

<!-- page: 154 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**15.2** **Expansion Board**

**15.2.1** **FX3G-4EX-BD**

**External Dimensions**

Unit:mm (inches)

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.2 Expansion Board_

            - MASS(Weight): Approx. 20g (0.05lbs)

            - Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover,
Manual supplied with
product

            - Connector: European type

||(2.02”)<br>51.2<br>8”)|
|---|---|
|35 (1.3||

**Terminal Layout** **LEDs correspond to each input terminal**

5 poles

**15.2.2** **FX3G-2EYT-BD**

**External Dimensions**

BX0 BX1 BX2 BX3

Unit:mm (inches)

- MASS(Weight): Approx. 20g (0.05lbs)

- Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover,
Manual supplied with
product

- Connector: European type

||(2.02”)<br>51.2<br>8”)|
|---|---|
|35 (1.3||

**Terminal Layout** **LEDs correspond to each output terminal**

BY0 BY1

5 poles

**148**

<!-- page: 155 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**15.2.3** **FX3G-232-BD**

**External Dimensions**

Unit: mm (inches)

**Pin configuration**

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.2 Expansion Board_

            - MASS (Weight): Approx. 20 g (0.05 lbs)

            - Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover,
Manual supplied with
product

            - Connector: RS-232C (D-SUB 9-pin,
male)

            - MASS (Weight): Approx. 20 g (0.05 lbs)

            - Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover,
Manual supplied with
product

            - Connector: RS-422 (MINI DIN 8-pin,
female)

**149**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

1 2 3 4 5

6 7 8 9

**15.2.4** **FX3G-422-BD**

1 CD (DCD)
2 RD (RXD)
3 SD (TXD)
4 ER (DTR)
5 SG (GND)
6 DR (DSR)
7 Not used
8 Not used
9 Not used

**External Dimensions**

Unit: mm (inches)

||(2.02˝)<br>51.2<br>2.9 (0.12˝)|12<br>(0.48˝)|
|---|---|---|
|35 (1.38˝)|||

<!-- page: 156 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**15.2.5** **FX3G-485-BD**

**External Dimensions**

Unit: mm (inches)

**Terminal Layout**

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.2 Expansion Board_

            - MASS (Weight): Approx. 20 g (0.05 lbs)

            - Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover, Label for
indication of link station
number,
Manual supplied with
product

            - Terminal block: European type

            - Terminal resistance: 330 /110, built-in

Terminal resistance

setting switch

5 poles

**15.2.6** **FX3G-485-BD-RJ**

**External Dimensions**

Unit:mm (inches)

- MASS(Weight): Approx. 20g (0.05lbs)

- Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover, Label for
indication of link station
number (2 types),
Manual supplied with
product

- Terminal block: European type
(for grounding)

- Connector: RJ45

- Terminal resistance: 330/110, built-in

**Terminal Layout** **Pin configuration** **Wiring setting**

**Terminal resistance**

**setting switch**

110Ω
OPEN
330Ω

**switch**

2PAIR
1PAIR

2 poles

8 1

1 SG
2 Not used
3 SDA
4 RDB
5 RDA
6 SDB
7 Not used
8 Not used

**150**

<!-- page: 157 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**15.2.7** **FX3G-2AD-BD**

**External Dimensions**

Unit: mm (inches)

||51.2 (2.02˝)|
|---|---|
|5 (1.38˝)||

**Terminal Layout**

5 poles

**15.2.8** **FX3G-1DA-BD**

**External Dimensions**

Unit: mm (inches)

||51.2 (2.02˝)|
|---|---|
|5 (1.38˝)||

**Terminal Layout**

5 poles

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.2 Expansion Board_

            - MASS (Weight): Approx. 20 g (0.05 lbs)

            - Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover,
Manual supplied with
product

            - Terminal block: European type

            - MASS (Weight): Approx. 20 g (0.05 lbs)

            - Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover,
Manual supplied with
product

            - Terminal block: European type

**151**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

15.1 14.1 (0.6˝) (0.56˝)

<!-- page: 158 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**15.2.9** **FX3G-8AV-BD**

**External Dimensions**

Unit: mm (inches)

**Trimmer Layout**

**152**

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.2 Expansion Board_

            - MASS (Weight): Approx. 20 g (0.05 lbs)

            - Accessories: Two M3×8 tapping screws
(for installation of board),
Side cover, Trimmer layout
label,
Manual supplied with
product

|R0|VR1|VR|2 VR3|
|---|---|---|---|
|R4|VR5|VR|VR7<br>6|

<!-- page: 159 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

15 Other Extension Devices and Optional Units (External Dimensions and Terminal Arrangement)

_15.3 Connector Conversion Adapter_

**15.3** **Connector Conversion Adapter**

**15.3.1** **FX3S-CNV-ADP**

**External Dimensions**

**[Connector conversion adapter (main body)]**

Unit: mm (inches)

(0.58˝)

**[Connector conversion adapter (board)]**

**15.4** **Interface Module**

**15.4.1** **FX-232AWC-H**

**External Dimensions**

Unit: mm (inches)

- MASS (Weight): Approx. 0.1 kg (0.22 lbs)

- Accessories: Four M3×8 tapping screws
(for installation of adapter),
Manual supplied with
product

- MASS (Weight): Approx. 0.1 kg (0.22 lbs)

- Accessories: Manual supplied with
product

- Connector: RS-232C (D-SUB 25-pin,
female)
RS-422 (D-SUB 25-pin,
female)
Screw for securing
connector: M2.6 screw

**153**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|(2.37˝)<br>60<br>80 (3.15˝)||
|---|---|
|80 (3.15˝)<br>60 (2.37˝)||
|80 (3.15˝)<br>60 (2.37˝)|80 (3.15˝)|
|80 (3.15˝)<br>60 (2.37˝)||

<!-- page: 160 -->
16 Display Module (FX3S-5DM)
154
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
16.1 Specifications
16. Display Module (FX3S-5DM)
16.1
Specifications
16.1.1
Applicable PLC
16.1.2
Display Specifications
STARTUP AND MAINTENANCE
PRECAUTIONS
•
Before modifying or disrupting the program in operation or running the PLC, carefully read through this manual and the associated
manuals and ensure the safety of the operation.
An operation error may damage the machinery or cause accidents.
STARTUP AND MAINTENANCE
PRECAUTIONS
•
Do not disassemble or modify the PLC.
Doing so may cause fire, equipment failures, or malfunctions.
For repair, contact your local Mitsubishi Electric representative.
•
Turn off the power to the PLC before attaching or detaching the following devices.
Failure to do so may cause equipment failures or malfunctions.
-
Peripheral devices, display module, expansion boards, and special adapters
-
Battery and memory cassette
Model name
Applicability
FX3S Series
Ver.1.20 or later
Item
Specifications
Display device
TN monochrome liquid crystal display
Display character
Seven-segment display + icon display
Backlight
Green LED backlight
Button
4 operation buttons (ESC, -, +, and OK)

<!-- page: 161 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**16.1.3** **External Dimensions and Part Names**

[5]

16 Display Module (FX3S-5DM)

_16.2 Installation and Removal_

Unit: mm (inches)

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|(1.36")<br>(2.02")<br>34.4<br>51.2<br>35 (1.38")|||
|---|---|---|
|34.4 (1.36")<br>51.2 (2.02")<br>35 (1.38")<br><br><br><br>||34.4 (1.36")|
||35 (1.38")||

[6] [7] Cut usin at th 9.6 (0.38") 12 (0.48")

[1] [OK] button [5] Display

[2] [+] button [6] Connector for PLC

[3] [-] button [7] Display module fixing hook

[4] [ESC] button (When used together with an expansion board)

**16.2** **Installation and Removal**

Be sure that the power is OFF when installing the display module.

**16.2.1** **Installation and Removal**
**(when the expansion board/connector conversion adapter is not used together)**

The FX3S-30MT/ES is used as the main unit in this example.
# **1 Remove the top cover.**

Remove the top cover (A in the figure on the right) as
shown in the right figure.

# **2 Install/remove the display module.**

Make sure the display module is in parallel with the main
unit. Attach the display module to the main unit as shown in
the right figure (arrow 2).

Remove the display module as shown in the right figure
(arrow 2').

**155**

<!-- page: 162 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.2 Installation and Removal_

**16.2.2** **Installation and Removal**
**(when the expansion board/connector conversion adapter is used together)**

The FX3S-30MT/ES is used as the main unit and the expansion board is used together in this example.
# **1 Attach the expansion board/connector conversion adapter to the main unit.**

 **For the attachment method, refer to Chapter 7.**

**Caution**

Make sure to attach the expansion board/connector conversion adapter before the display module.

**right figure).**

# **3 Remove part B shown in the right figure using**

**a nipper, etc.**

**Caution**

When part B is cut off, the display module can not be installed to
the main unit directly.

# **4 Attach the display module to the option**

**connector of the expansion board/connector**
**conversion adapter.**

Make sure the display module is in parallel with the main
unit. Attach the display module to the option connector (C in
the figure on the right) of the expansion board/connector
conversion adapter as shown in the right figure (arrow 4).

Remove the display module as shown in the right figure
(arrow 4').

**156**

B

<!-- page: 163 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**16.3** **Summary of Functions**

16 Display Module (FX3S-5DM)

_16.3 Summary of Functions_

The display module functions are summarized below.
The function to control the display module from programs are called "5DM control functions".

**5DM control functions**

Operation button ON/OFF
information

|Input (X), output (Y), auxiliary relay (M), state (S), counter (C),<br>timer (T) and data register (D) monitor/test function.|Button operation|
|---|---|
|Display and setting of the current time.|Button operation|

Decimal/hexadecimal current
value display setting

**Caution**

|Specifies devices displayed on the display module from the PLC.|Requires program|
|---|---|
|Sets automatic backlight OFF time.|Requires program|
|Allows restriction of the operator functions regarding display and<br>setting.|Requires program|
|Allows the selection whether the error display for operation errors,<br>etc. is valid or invalid.|Requires program|
|Allows monitoring of operation button ON/OFF status.|Requires program|
|Allows the display format for monitored values to switch between<br>"decimal" and "hexadecimal".|Requires program|

- When a keyword is registered in the PLC, only "Time display and setting" and "Error display valid/invalid"
are displayed, and other items cannot be displayed.
If the [OK] button is pressed when a keyword is registered, the error display blinks for 5 seconds.

- A sequence program is required to enable a hexadecimal display of the timer (T), counter (C), and data
register (D) [16-bit/32-bit] current values.

- When the scan time is long, the display in the display module is updated at low speed.
Setting the constant scan mode (M8039 and D8039) can improve the display update timing.

 **For details on constant scan mode, refer to the Programming Manual.**

**157**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 164 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.4 Flowing of the Screen Display_

**16.4** **Flowing of the Screen Display**

Time display

Time setting

→ **Refer to Section 16.5.**

**158**

<!-- page: 165 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**16.5** **Monitor/Test**

**16.5.1** **Relevant devices**

16 Display Module (FX3S-5DM)

_16.5 Monitor/Test_

Monitoring and testing can be performed from the "Monitor/Test" menu for the devices listed below.

: Possible : Not possible -: Item not supported by this device

|Device|Monitored Items||||Test Items|||
|---|---|---|---|---|---|---|---|
|**Device**|**Contact**|**Reset**|**Current**<br>**Value**|**Setting**<br>**Value**|**Forced**<br>**ON/OFF**|**Current Value**<br>**Change**|**Setting**<br>**Change**|
|Input (X)||-||||||
|Output (Y)||-|||*1|-||
|Auxiliary relay (M)||-|||*1|-||
|State (S)||-|||*1|-||
|Timer (T)||||||||
|Counter (C)||||||||
|Data register (D, DD)|-|||-|||-|
|File register (D, DD)|-|||-|||-|
|Index register (V, Z)|-|||-|||-|

*1. The forced ON/OFF processing for devices (Y, M and S) is executed once by the END instruction
executed after the button is pressed.
However, if there are devices (Y, M and S) driven by the OUT instruction in the program, the
instruction execution result is reflected.

**16.5.2** **Selecting a device**

A device to be monitored and tested can be selected.

**1.** **Description of display**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

[1] [2]

||Display Content|
|---|---|
|[1]|Displayed device|
|[2]|32-bit display*1|

*1. Displayed when a data register (D) is selected.

**2.** **Device selection operation**

1) Select device using the [+] and [-] buttons.

**When the [+] button is pressed, selected device is changed in the**
**following order:**
Data register (D)  Data register (DD)  Input (X)  Output (Y) 
Auxiliary relay (M)  State (S)  Timer (T)  Counter (C)

2) Select the desired device and press the [OK] button.
The monitor/test screen appears.
Press the [ESC] button before pressing the [OK] button to return to
the time display screen.

**159**

<!-- page: 166 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.5 Monitor/Test_

**16.5.3** **When "Input (X)", "Output (Y)", "Auxiliary relay (M)" or "State (S)" is selected**

"Input (X)", "Output (Y)", "Auxiliary relay (M)" and "State (S)" can be monitored.
"Output (Y)", "Auxiliary relay (M)" and "State (S)" can be tested also.

**1.** **Description of display**

[1] [2] [3]

*1. From the displayed device No., the ON/OFF
status of 8 points (in the case of X or Y) or 10
points (in the case of M or S) is indicated.

"Y000" is specified as the device to be displayed, only Y000 and Y003 are
in the ON status.

**2.** **Monitor mode operation**
Every time the [+] or [-] button is pressed, the displayed device number is
increased or decreased by "10", and the ON/OFF status is displayed for the
corresponding devices.
To return to the device selection screen, press [ESC] button.

Y000 Y003

Y004 Y007

**160**

<!-- page: 167 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**3.** **Test mode operation**

1) Press the [OK] button in the monitor mode to select the forced set/reset
mode.
However, the forced set/reset mode does not support "Input (X)".

2) Select a device using the [+] and [-] buttons.
The selected device is indicated by flashing underline.

3) When the [OK] button is pressed, the current ON/OFF status is reversed.

4) To return to the device selection screen, press [ESC] button.

16 Display Module (FX3S-5DM)

_16.5 Monitor/Test_

**161**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 168 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.5 Monitor/Test_

**16.5.4** **When "Timer (T)" is selected**

Monitoring and testing can be performed for the timer (T).

**1.** **Description of display**

[1] [2] [3] [4] [5]

*1. Displayed when a hexadecimal is specified.

*2. Displayed while timer (T) is ON.

*3. Displayed while timer (T) is reset.

**2.** **Monitor mode operation**
Press the [+] or [-] buttons to change the device to monitor.
Timer (T) that is not used in the program is not displayed.
To return to the device selection screen, press [ESC] button.

A horizontal line "-" is displayed if there is no timer (T) in the program.

Example when "Timer (T)"

is not used in the program

[6]

[7]

Example when T0 and T10

are used in the program

[+]

[-]

**162**

<!-- page: 169 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**3.** **Test mode operation**

1) Press the [OK] button once in the monitor mode to change the current
value.
Press the [OK] button twice in the monitor mode to change the set
value.

16 Display Module (FX3S-5DM)

_16.5 Monitor/Test_

Changing the current value

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

2) Use the [+] / [-] buttons to change the value as desired.
Press and hold the [+] or [-] button for 1 second or more to increase or decrease the value at high speed.

3) Press the [OK] button to determine the input. At this time, the input data is written to the PLC.

**Case of resetting the current value**
When the [OK] button is pressed and held for 2 seconds or more while the
current value is being changed, the current value is reset to "0", and the
character "R" and current value "0" start to blink.
Press the [OK] button while "R" and the current value are blinking to write
the current value "0" to the PLC, turn OFF the contact, and return to the
monitor mode.

Resetting the current value

**163**

<!-- page: 170 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.5 Monitor/Test_

**16.5.5** **When "Counter (C)" is selected**

Monitoring and testing can be performed for the counter (C).

**1.** **Description of display**

Counter (C) 16-bit Counter (C) 32-bitCounter (C) 32-bit

[1] [2] [3]

[4] [5]

[6]

[7]

[8][8]

*1. Displayed when hexadecimal is specified.

*2. Displayed while counter (C) is ON.

*3. Displayed while counter (C) is reset.

*4. "S" is displayed when a setting value is displayed.

*5. In the case of 32-bit counter (C), upper 5 digits are displayed in
upper row and the lower 5 digits are displayed in lower row.

**2.** **Monitor mode operation**
Press the [+] or [-] buttons to change the device to monitor.
Counter (C) that is not used in the program is not displayed.
To return to the device selection screen, press [ESC] button.

**Example when C10, C20, C235 and C240 are used in the program**

Current value/Setting value of C10 Current value/Setting value of C20 Current value of C235

Upper

Lower

[+]

[-]

[+]

[-]

Setting value of C240 Current value of C240 Setting value of C235

[-]

[+]

[-]

[+]

A horizontal line "-" is displayed if there is no counter (C) in the program.

Example when "Counter (C)"

is not used

**164**

<!-- page: 171 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**3.** **Test mode operation**

16 Display Module (FX3S-5DM)

_16.5 Monitor/Test_

**Counter (C) 16-bit**
The operation is same as the test mode operation of timer (T).

 **Refer to Subsection 16.5.4 for test mode operation of timer (T).**

**Counter (C) 32-bit**

1) Press the [OK] button on the displayed screen to change the current
value or set value.
The current value or set value blinks while it is being changed.

Changing the current value

2) Use the [+] / [-] buttons to change the value as desired.
Press and hold the [+] or [-] button for 1 second or more to increase or decrease the value at high speed.

3) Press the [OK] button to determine the input. At this time, the input data is written to the PLC.

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

**Case of resetting the current value**
When the [OK] button is pressed and held for 2 seconds or more while the
current value is being changed, the current value is reset to "0", and the
character "R" and current value "0" start to blink.
Press the [OK] button while "R" and the current value are blinking to write
the current value "0" to the PLC, turn OFF the contact, and return to the
monitor mode.

Resetting the current value

**165**

<!-- page: 172 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.5 Monitor/Test_

**16.5.6** **When "Data register (D)" is selected**

Monitoring and testing can be performed for the data register (D).

**1.** **Description of display**

[1] [2] [3] [4] [5]

*1. Displayed when hexadecimal is specified.

*2. In the case of 16-bit data register (D), current
value is displayed in upper row.
In the case of 32-bit data register (D), upper 5 digits are displayed in upper row and the lower 5 digits
are displayed in lower row.

**2.** **Monitor mode operation**
Press the [+] or [-] buttons to change the device to monitor.
Return to the selecting a device screen, press [ESC] button.

**Example when data register (D) 16-bit is monitored**
Press the [+] button to increase the device number by "1". Press the [-] button to decrease the device number
by "1".
Press and hold the [+] or [-] button for 1 second or more to increase or decrease the value at high speed.
In the case of the list shown below, the screen display is as follows.

|Device Curre|nt value|
|---|---|
|D0|50|
|D1<br>|100|
|D2<br>|150|

[+]

[-]

[+]

[-]

**166**

<!-- page: 173 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

16 Display Module (FX3S-5DM)

_16.5 Monitor/Test_

**Example when data register (D) 32-bit is monitored**
Press the [+] button to increase the device number by "2". Press the [-] button to decrease the device number
by "1".
Press and hold the [+] or [-] button for 1 second or more to increase or decrease the value at high speed.
In the case of the list shown below, the screen display is as follows.

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

[+]

**3.** **Test mode operation**

1) Press the [OK] button in the monitor mode to change the current value.
The current value blinks while it is being changed.

2) Use the [+] / [-] buttons to change the value as desired.
Press and hold the [+] or [-] button for 1 second or more to increase or
decrease the value at high speed.

3) Press the [OK] button to determine the input. At this time, the input
data is written to the PLC.

Changing the current value

**167**

<!-- page: 174 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.6 Time Display and Setting_

**16.6** **Time Display and Setting**

Display and setting can be performed for the current time.

**1.** **Time display**
Year, month, day, hour and minute are displayed when the power is
turned ON.

**2.** **Time setting**

1) Press and hold the [OK] button for 2 seconds or more to make data
blink.

2) Use the [+] / [-] buttons to change the blinking data as desired.

3) Press the [OK] button to determine the input.
Set "year, month, day, hour and minute" in this order.
When the [OK] button is pressed at "minute" set up, the setting operation will be completed.
Press the [ESC] button to return to the previous set item.
While the "year" data is blinking, however, pressing the [ESC] button cancels the previous time setting
and returns to the time display screen.

**16.7** **Error Display**

PLC errors and keyword error are displayed.

**1.** **Error display**
When an error occurs in the PLC, the error step No. and error code are displayed.
One of the following errors is displayed when it occurs:
PLC hardware error, Parameter error, Syntax Error, Circuit error
Whether or not operation errors, etc. are to be displayed can be selected from the program.

 **Refer to Subsection 14.6.3 for error code.**
 **Refer to Section 16.12 for error display valid/invalid.**
Press an operation button on the display module while an error is displayed to return to the screen displayed
before the error display screen.

[1] [2]

||Display Content|
|---|---|
|[1]|Error step No.|
|[2]|Error code|

**2.** **Keyword error display**
When the keyword is registered in the PLC, only "Time display and
setting" and "Error display valid/invalid" are displayed, and other items
cannot be displayed.
If the [OK] button is pressed when the keyword is registered, the error
display blinks for 5 seconds.
Release the keyword by using a peripheral unit.

**168**

<!-- page: 175 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

16 Display Module (FX3S-5DM)

_16.8 5DM Control Functions (Restrictions From PLC)_

**16.8** **5DM Control Functions (Restrictions From PLC)**

Some of the display module functions require system information settings in order to enable program control
of these functions. Functions which require the use of system information are listed below.

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

- Specified device monitor function

 **Refer to Section 16.9 details.**

- Back light off function

 **Refer to Section 16.10 details.**

- Display screen protect function

 **Refer to Section 16.11 details.**

- Error display valid/invalid

 **Refer to Section 16.12 details.**

- Operation button ON/OFF information

 **Refer to Section 16.13 details.**

- Decimal/hexadecimal current value display
setting

  - For hexadecimal display of value

 **Refer to Section 16.14 for the setting**

**procedure.**

**16.8.1** **System information list**

Devices with head number specified in special data register D8158 and D8159 are assigned as system
information devices (data register, auxiliary relay). Data register (excluding special data register) should be
specified for the system information's "system signal 1", and auxiliary relay (excluding special auxiliary relay)
should be specified for the system information's "system signal 2". Both D8158 and D8159 have default
settings of "-1" (Disables 5DM control functions).

 **Refer to Section 16.9 to Section 16.14 for explanations of each system signal.**

**1.** **System signal 1**

|Special data<br>register|System<br>Information|Description||Reference|
|---|---|---|---|---|
|D8158=K<br>Occupies<br>5 points|D|Device type to be displayed|For specified device monitor function|Section 16.9|
|D8158=K<br>Occupies<br>5 points|D<br>+1|Device No. to be displayed|||
|D8158=K<br>Occupies<br>5 points|D<br>+2|Back light off time (minutes)||Section 16.10|
|D8158=K<br>Occupies<br>5 points|D<br>+3|Device for display screen protect function||Section 16.11|
|D8158=K<br>Occupies<br>5 points|D<br>+4|Not used||-|

**2.** **System signal 2**

|Special data<br>register|System<br>Information|Description||Reference|
|---|---|---|---|---|
|D8159=K<br>Occupies<br>15 points|M|Request Edit of displayed device data||Section 16.9|
|D8159=K<br>Occupies<br>15 points|M<br>+1|Edit completion response|||
|D8159=K<br>Occupies<br>15 points|M<br>+2|Back light off function invalid (Turns on backlight forcedly.)<br>ON: Disable  OFF: Enable||Section 16.10|
|D8159=K<br>Occupies<br>15 points|M<br>+3|Error display valid/invalid||Section 16.12|
|D8159=K<br>Occupies<br>15 points|M<br>+4|[ESC] button status|Operation button ON/OFF information|Section 16.13|
|D8159=K<br>Occupies<br>15 points|M<br>+5|[-] button status|||
|D8159=K<br>Occupies<br>15 points|M<br>+6|[+] button status|||
|D8159=K<br>Occupies<br>15 points|M<br>+7|[OK] button status|||
|D8159=K<br>Occupies<br>15 points|M<br>+8|Decimal/hexadecimal value display setting<br>ON: Hexadecimal  OFF: Decimal||Section 16.14|
|D8159=K<br>Occupies<br>15 points|M<br>+9|Specified device monitor screen display status<br>ON: The specified device monitor screen is displayed.<br>OFF: Any screen other than the specified device monitor screen is displayed.||Section 16.9|
|D8159=K<br>Occupies<br>15 points|M<br>+10 to 14|Not used||-|

**169**

<!-- page: 176 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.9 Specified Device Monitor Function_

**16.8.2** **System information setting program example**

The following is a program example in which the system information has been assigned to D130 to D134 and
M400 to M414.

System information (system No.1)
is set at D130 to D134.

|FNC 12<br>MOV|K400|D8159|
|---|---|---|
|FNC 12<br>MOV|K400|D8159|

**16.9** **Specified Device Monitor Function**

The specified device monitor function can change the top screen to the monitor/test screen for a device
specified by the user.
For the specified device monitor function, specify the device type to be displayed in "D " of the system
information (system signal 1), and specify the device number to be displayed in "D +1" of the system
information (system signal 1).
It is necessary to turn ON M to enable the test operation on the specified device monitor screen.

**16.9.1** **System information - specified device monitor function**

**1.** **System signal 1**

|Special data register|System Information|Description|
|---|---|---|
|D8158=K|D|Device type to be displayed|
|D8158=K|D<br>+1|Device No. to be displayed*1|

*1. Maximum or minimum value of the corresponding device if the device number is set outside the
allowable range

The table below shows the device type to be displayed in accordance with the numeric value written in D .
If any numeric value outside the range from 1 to 10 is written in D, the specified device monitor function
is disabled.

|Value stored in D|Device type|
|---|---|
|1|Input (X)|
|2|Output (X)|
|3|Auxiliary relay (M)|
|4|State (S)|
|5|Timer (T)|
|6|Counter (C) 16-bit (current value/setting value), Counter (C) 32-bit (setting value)|
|7|Data register (D) 16-bit|
|8|Data register (D) 32-bit|
|9|Time display|
|10|Counter (C) 16-bit (current value/setting value), Counter (C) 32-bit (current value)|

**2.** **System signal 2**

|Special data register|System Information|Description|
|---|---|---|
|D8159=K|M<br>+9|Specified device monitor display status<br>ON: The specified device monitor screen is displayed.<br>(When specified device monitor function or specified device editing function is used.)<br>OFF: Any screen other than the specified device monitor screen is displayed.|

**170**

<!-- page: 177 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**Rule in the special device monitor**

16 Display Module (FX3S-5DM)

_16.9 Specified Device Monitor Function_

- When a device number not existing in the program is specified while a timer (T) or counter (C) is monitored
in the specified device monitor function, the following operations occur.
In the example below, T0, T10 and T30 are specified in the OUT instruction.

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|Operation|Description|
|---|---|
|Operation 1: Displays T10 if T1 to T9 is specified.|Displays the next device number larger than the specified device<br>number.|
|Operation 2: Displays T30 if T11 to T29 is specified.||
|Operation 3: Displays T30 if T31 or more is specified.|Displays T30 if the device range is exceeded.|

       - When the OUT instruction for any timer (T) or counter (C) does not exist in the program while a timer (T) or
counter (C) is monitored in the specified device monitor function, a horizontal dotted line is displayed.
A horizontal dotted line is displayed also for timers and counters used as operands of applied instructions.

A horizontal dotted line
is displayed.

**16.9.2** **Program example1**

In this program example, the device type to be displayed on the specified device monitor screen is set to
"timer (T)". Sets the device No. to "T20".
System information is assigned from D130 to D134.

System information (system No.1)
is set at D130 to D134.

Sets the device type to "Timer".

**171**

<!-- page: 178 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.9 Specified Device Monitor Function_

**16.9.3** **Program example2 (when monitoring consecutive timers using operation button)**

In this program example, the device type to be displayed on the specified device monitor screen is set to
"timer (T)". The operation buttons [+] and [-] in the display module are available to scroll device numbers T0 to
T10 during monitoring.
System information is assigned from D130 to D134 and from M400 to M414.

Timers T0 to T10 are used
in the program.
T0 to T10 are monitored.

System information (system No.1)
is set at D130 to D134.

System information (system No.2)
is set at M400 to M414.

Sets the device type to "Timer".

Resets the device number D131.

When the [+] button is pressed, M406
storing the system information turns ON.
The INC instruction increases
the current value of D131 by "1".

When the [-] button is pressed, M405
storing the system information turns ON.
The DEC instruction decreases
the current value of D131 by "1".

The device number display range
is set to "from T0 to T10".

*1. If device numbers are not consecutive, refer to program example 3 on the next page.

*2. When a non-keep type data register is used for D8158, the current value of the data register becomes
"0" when the PLC is stopped. As a result, the device type displayed as "D" becomes invalid, and
the operator functions become valid.
Use a keep type data register as shown above for making invalid the operator functions.

*3. When a keep type auxiliary relay is used for D8159, initialize it using the FNC 40 (ZRST) instruction,
etc.

**172**

<!-- page: 179 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

16 Display Module (FX3S-5DM)

_16.9 Specified Device Monitor Function_

**16.9.4** **Program example3 (when monitoring non-consecutive timers using operation**
**buttons)**

In this program example, the device type to be displayed on the specified device monitor screen is set to
"timer (T)". The operation buttons [+] and [-] in the display module are available to scroll device numbers T1,
T5, T10 and T20 during monitoring.
System information is assigned from D130 to D134 and from M400 to M414.

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

Timers having nonconsecutive
device numbers are used as
shown in this program.

System information (system No.1)
is set at D130 to D134.

System information (system No.2)
is set at M400 to M414.

Sets the device type to "Timer".

Resets the index register (Z0).

Transfers the timer device
numbers to D140 to D143.

When the [+] button is pressed, M406
storing the system information turns ON.
The INC instruction increases
the current value of Z0 by "1".

When the [-] button is pressed, M405
storing the system information turns ON.
The DEC instruction decreases
the current value of Z0 by "1".

The device number to be
displayed is specified.

The device number is specified
within the allowable range.

**173**

FNC224 LD= K-1 Z0 FNC 12 MOV K3

<!-- page: 180 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.9 Specified Device Monitor Function_

**16.9.5** **Specified device editing function**

Devices displayed in the specified device monitor function can be edited.

**1.** **System signal 1**

*1. Maximum or minimum value of the corresponding device if the device number is set outside the
allowable range

 **Refer to Subsection 16.9.1 for system signal 1.**

**2.** **System signal 2**

1) Operation of [M ]
ON : Enables the device editing function
OFF : Disables the device editing function

When the edition request turns ON, bit devices (Y, M and S) can be forcibly turned ON or OFF, and the
current value/set value of word devices (D, T and C) can be edited.
The operation is same as the test mode operation of monitor/test.

 **Refer to Subsection 16.9.1 to 16.5.6 for operation of monitor/test.**

2) Operation of [M +1]
Turns ON after completion of a test operation for a specified device monitor (or when the [OK] or [ESC]
button operated).
To turn OFF, the request edit of a specified device monitor is turned off or it is turned off in the user’s
program.

**174**

<!-- page: 181 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

16 Display Module (FX3S-5DM)

_16.9 Specified Device Monitor Function_

**Program example**
In this program example, the counter C10 is displayed, and current value/set value edit (data change) is
enabled when the [OK] button is pressed.
System information is assigned from D130 to D134 and from M400 to M414.

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

System information (system No.1)
is set at D130 to D134.

System information (system No.2)
is set at M400 to M414.

Sets the device number to "C10".

information are reset.

When the [OK] button (M + 7 = M407) is pressed,
the edit request (M = M400) turns ON.
The SET instruction is used so that the edit request
remains ON even if the [OK] button is released.

When the [OK] button for edit completion or [ESC]
button is pressed, the PLC turns ON the edit
completion response (M + 1 = M401).
M400 is reset, and the edit is completed.

**Cautions on using the edit function**

It is necessary to make valid the specified device monitor function before using the specified device editor
function.
When the [+] and [-] buttons are used for scrolling the device number, the device number scroll program is
activated if the current value or set value is increased or decreased during editing.
In such a combination, it is necessary to set the following interlock:

Editing program

Device number scroll program

(Write the same device as M used for edit request.)

**175**

<!-- page: 182 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.10 Back light off function_

**16.10** **Back light off function**

Use this function to turn OFF the backlight after the specified time.
The initial value is "10 minutes". The backlight will turn OFF 10 minutes later if the backlight off time is not
set.
Once the backlight turns OFF, it will turn ON again when any button is pressed.
This button will act as a trigger, not an effective button.
The contents displayed before the backlight OFF will be shown.

**16.10.1** **System Information - Back light off function**

**1.** **System signal 1**

|Special data register|System Information|Description|
|---|---|---|
|D8158=K|D<br>+2<br>|Back light off time (minute)|

Operation of [D +2]
Back light off time can be set in the following range.

0 : 10 minutes
1 to 240 : 1 to 240 minutes
240 or more : 240 minutes
Negative value : Forced OFF

**Caution**

Setting a Negative value in [D +2] will force the backlight OFF, setting [M +2] the backlight can be
forced ON.

**2.** **System signal 2**

|Special data register|System Information|Description|
|---|---|---|
|D8159=K|M<br>+2<br> <br>|Disable automatic backlight OFF (Forced ON)<br>ON: Disable  OFF: Enable|

**3.** **Program example**
In this program example, the backlight forced turning ON/OFF is set.
System information is assigned from D130 to D134 and from M400 to M414.

System information (system No.1)
is set at D130 to D134.

Back light forced OFF

Back light forced ON

**176**

<!-- page: 183 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**16.11** **Display Screen Protect Function**

16 Display Module (FX3S-5DM)

_16.11 Display Screen Protect Function_

The display screen protect function prevents accidental operation by restricting the display module functions.
The display screen protect function is enabled when no keyword is registered.
The display screen protect function's protection level is specified in the system information (system signal 1)
"D +3".

 **Refer to Section 16.3 for display module function.**
 **Refer to Section 16.8 for system information setting.**

**16.11.1** **System information - display screen protect function**

**1.** **System signal 1**

|Special data register|System<br>Information|Setting Content<br>(Level)|Description|
|---|---|---|---|
|D8158=K|D<br>+3|0|All operator functions are valid, no protection|
|D8158=K|D<br>+3|1|Only time display is valid, current time cannot be changed|
|D8158=K|D<br>+3|2|Only device monitor display is valid, settings cannot be changed|
|D8158=K|D<br>+3|Other values|All operator functions are valid, no protection|

**2.** **System signal 2**
System signal 2 is unrelated to this function.

**16.11.2** **Program example (screen protect function setting)**

In this program example, the display screen protect function is set to "level 2".

The system information for the screen
protect function is set to D133.

|FNC 12<br>MOV|K2|D133|
|---|---|---|
|FNC 12<br>MOV|K2|D133|

**16.12** **Error display enable/disable**

It is selectable whether or not operation errors, etc. will be displayed.

|Special data register|System Information|Description|
|---|---|---|
|D8159=K|M<br>+3|Enable / Disable operation errors etc.<br>ON: Enables the display of operation errors and serial communication error 1.<br>OFF: Disables the display of operation errors and serial communication error 1.|

**Caution**

- The following errors are unconditionally displayed when they occur.
PLC hardware error, Parameter error, Syntax error, Circuit error

- If two or more errors have occurred, the priority is given to errors to be unconditionally displayed.
Additionally the error with the smallest error number has overall priority.

 **Refer to Section 16.7 for error display screen.**

**177**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 184 -->
FX3S Series Programmable Controllers 16 Display Module (FX3S-5DM)
User's Manual - Hardware Edition _16.13 Operation Button ON/OFF Information_

**16.13** **Operation Button ON/OFF Information**

Operation button ON/OFF information can be monitored at the system information (system signal 2)
"M +4 to M +7" while the PLC is running.

 **Refer to Section 16.8 for system information setting.**

**16.13.1** **Various applications**

**1.** **Operation button function checks**
The programming tool can be used to monitor the system information's (system signal 2) "operation button
ON/OFF information", to verify that operation buttons are functioning properly.

**2.** **Specified device monitor function device changes**
Devices handled in the specified device monitor function can be changed by using both the "specified device
monitor display status" and "operation button ON/OFF information" in the system information (system signal
2).
 **Refer to Subsection 16.13.1 for the specified device monitor function setting procedure.**

**16.13.2** **System information - operation button ON/OFF information**

**1.** **System signal 1**
System signal 1 has no system information related to this function.

**2.** **System signal 2**

|Special data register|System Information|Status|Description|
|---|---|---|---|
|D8159=K|M<br>+4|ON|[ESC] button is pressed.|
|D8159=K|M<br>+4|OFF|[ESC] button is not pressed.|
|D8159=K|M<br>+5|ON|[-] button is pressed.|
|D8159=K|M<br>+5|OFF|[-] button is not pressed.|
|D8159=K|M<br>+6|ON|[+] button is pressed.|
|D8159=K|M<br>+6|OFF|[+] button is not pressed.|
|D8159=K|M<br>+7|ON|[OK] button is pressed.|
|D8159=K|M<br>+7|OFF|[OK] button is not pressed.|

**16.14** **Specifying a Decimal/Hexadecimal Current Value Display Format**

The display format for monitored values can be changed between "decimal" and "hexadecimal".

|Special data register|System Information|Description|
|---|---|---|
|D8159=K|M<br>+8|Specifying decimal/hexadecimal display format<br>ON: Hexadecimal  OFF: Decimal|

The display format can be changed for the following devices:

       - Timer (T) [current value/setting value]

       - Counter (C) [current value/setting value]

       - Data register (D) [16-bit/32-bit],

**178**

<!-- page: 185 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

#### **17. Memory Cassette**

17 Memory Cassette

_17.1 Outline_

**17.1** **Outline**

The memory cassette can be installed at the main unit, and when installed, the memory cassette's internal
program is used in place of the internal EEPROM memory. The loader function transfers (reads and writes)
programs between the memory cassette and the internal EEPROM.

**17.2** **Specifications**

**17.2.1** **Electrical specifications**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|Model Name|Max. Memory Capacity|Memory Type|Max. Allowable<br>Write|PROTECT<br>Switch|Loader<br>Function|
|---|---|---|---|---|---|
|FX3G-EEPROM-32L|32,000 steps<br>The FX3S Series PLC can hold 16,000 steps of<br>memory, but user program capacity is limited to<br>4,000 steps.|EEPROM<br>memory|10,000 times|Provided||

**17.2.2** **Part names and external dimensions**

Unit: mm (inches)

[4]

[3]

[2]

[1]

[5]

[6]

||51.2 (2.02˝)|
|---|---|
|35 (1.38˝)||

[1] RD key
(Reading: PLC  memory cassette)

[5] Memory cassette fixing holes(2-φ3.2 Mounting holes)

[6] PROTECT switch

[2] RD LED [7] Detachment lever

[3] WR key [8] Main unit connector

(writing: memory cassette  PLC)

[4]

WR LED

**179**

<!-- page: 186 -->
FX3S Series Programmable Controllers 17 Memory Cassette
User's Manual - Hardware Edition _17.3 Installation_

**17.3** **Installation**

Be sure that the power is OFF when installing the memory cassette.

**17.3.1** **Installation**
**(when the expansion board/connector conversion adapter is not used together)**

**Installation procedure**
# **1 Remove the top cover (A in the right figure).** **2 Raise the memory cassette detachment lever**

**(B in the right figure).**

# **3 Install the memory cassette to the main unit.** **4 The memory cassette (D in the right figure) can**

**be fixed with provided M3 tapping screws (C in**
**the right figure) to the main unit. This work is**
**not required when fixation is not necessary.**

       - Tightening torque: 0.3 to 0.6 N•m

**Caution**

Two types of M3 tapping screws are provided.
Use M3×8 (shorter) screws.
Do not use M3×16 (longer) screws because they may damage the
main unit.

**180**

B

<!-- page: 187 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

17 Memory Cassette

_17.3 Installation_

**17.3.2** **Installation**
**(when the expansion board/connector conversion adapter is used together)**

**Installation procedure**
# **1 Attach the expansion board/connector conversion adapter to the main unit.**

 **For the attachment method, refer to Chapter 7.**

**Caution**

Make sure to attach the expansion board/connector conversion adapter before the memory cassette.
Tightening with tapping screws (M3×8) is not necessary.

**right figure).**

# **3 Remove the part B shown in the right figure**

**using a nipper, etc.**

**Caution**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

Removal of the part B is not necessary when the connector
conversion adapter is used together.
# **4 Raise the memory cassette detachment lever**

**(C in the right figure).**

# **5 Attach the memory cassette to the option**

**connector (D in the right figure) of the**
**expansion board or connector conversion**
**adapter.**

C

B

4

D

**181**

<!-- page: 188 -->
FX3S Series Programmable Controllers 17 Memory Cassette
User's Manual - Hardware Edition _17.3 Installation_

# **6 Fix the memory cassette (F in the right figure)**

**with provided M3 tapping screws (E in the right**
**figure) to the expansion board or connector**
**conversion adapter.**

       - Tightening torque: 0.3 to 0.6 N•m

**Caution**

       - Two types of M3 tapping screws are provided.
Use M3×16 (longer) screws.

       - Fixation is not necessary when using only the loader function
and not always connecting the memory cassette.

**182**

F

<!-- page: 189 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**17.4** **Removal**

Be sure that the power is OFF when removing the memory cassette.

17 Memory Cassette

_17.4 Removal_

**17.4.1** **Removal**
**(when the expansion board/connector conversion adapter are not used together)**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

**Removal procedure**
# **1 Raise the memory cassette detachment lever**

**(A in the right figure).**
# **2 Remove the tapping screws (B in the right**

**figure) which fix the memory cassette.**

Proceed to the step 3 when the memory cassette is not
fixed with tapping screws.
# **3 Grasp the detachment lever (C in the right**

**figure) and pull it vertically to remove the**
**memory cassette.**

# **4 Attach the top cover (D in the right figure).**

B

D

**183**

<!-- page: 190 -->
FX3S Series Programmable Controllers 17 Memory Cassette
User's Manual - Hardware Edition _17.4 Removal_

**17.4.2** **Removal**
**(when the expansion board/connector conversion adapter are used together)**

**Removal procedure**
# **1 Raise the memory cassette detachment lever**

**(A in the right figure).**
# **2 Remove the tapping screws (B in the right**

**figure) which fix the memory cassette.**

Proceed to the step 3 when the memory cassette is not fixed
with tapping screws.

# **3 Grasp the detachment lever (D in the right**

**figure) and pull it vertically to remove the**
**memory cassette.**

# **4 Attach the upper connector cover (E in the**

**right figure).**
# **5 Fix the expansion board with the tapping**

**screws (F in the right figure) provided for fixing**
**the memory cassette.**

     - Tightening torque: 0.3 to 0.6 N•m

**Caution**

A
B

D

Two types of M3 tapping screws are provided.
Use M3×8 (shorter) screws.
Do not use M3 × 16 (longer) screws removed in the step 2 because they may damage the main unit.

**184**

<!-- page: 191 -->
17 Memory Cassette
185
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
11
Built-in Analog
12
Output Wiring
13
Wiring for
Various Uses
14
Test Run,
Maintenance,
Troubleshooting
15
Other Extension
Units and
Options
16
Display Module
(FX3S-5DM)
17
Memory
Cassette
A
Special Devices
(M8000-, D8000-)
B
Instruction List
C
Discontinued
models
17.5 Saved Data Content
17.5
Saved Data Content
The following data is saved on the memory cassette.
Item
Description
Parameters
•
Memory capacity setting
-
Memory capacity
2 k/4 k/16 k steps
-
Comment capacity
-
File register capacity
•
Modem initializing settings, RUN terminal settings
•
RS/RS2 instructions/computer link/inverter communication function communication settings
•
Special parameters
Sequence programs
User-created sequence programs
Max. 4,000 steps
Comments and file registers can be created in the
memory by setting them in the parameter memory
capacity.
Comments
Max. 1,200 points
(0 to 24 blocks, 1 block = 50 points/500 steps)
File registers
Max. 2,000 points
(0 to 4 blocks, 1 block = 500 points/500 steps)

<!-- page: 192 -->
FX3S Series Programmable Controllers 17 Memory Cassette
User's Manual - Hardware Edition _17.6 PROTECT Switch_

**17.6** **PROTECT Switch**

**17.6.1** **PROTECT switch setting**

Reading from and writing to memory cassette operations can be performed by
using the programming tool.
Because sequence programs are written by an electronic format, a special
ROM writer and ultraviolet eraser are not required.
The PROTECT switch must be turned OFF to enable writing.

PROTECT
switch

**17.6.2** **PROTECT switch operation**

**1.** **Preparing the operation tools**
Set the PROTECT switch knob by using the tip of a pair of tweezers, a
precision screwdriver, or a tool with a tip width of approx. 0.8 mm (0.04").
Do not use objects with round tips, as the round tip can easily slip off the
switch knob, possibly resulting in an incorrect setting.

Tool tip

**2.** **Switch operation procedure**
As shown in the figure below, the switch knob can be "pushed" or "pulled". When setting the switch, do not
set it in an intermediate position.

Push

OFFON OFFON

**17.6.3** **Precautions when setting and using the switch**

Leaving the switch knob at an intermediate position for an extended period can cause an equipment failure.

**186**

<!-- page: 193 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

17 Memory Cassette

_17.7 Memory Cassette <-> PLC (EEPROM Memory) Transfers by Loader Function_

**17.7** **Memory Cassette <-> PLC (EEPROM Memory) Transfers by Loader**
**Function**

The FX3G-EEPROM-32L loader function ([WR] and [RD] key operation) is explained in this section.

       - Program transfers (reading/writing) are possible between the memory cassette and the PLC's internal
EEPROM memory.

       - The loader function is enabled while the PLC is stopped.

**17.7.1** **Writing (WR: FX3G-EEPROM-32L -> PLC)**

A memory cassette program is written to the PLC's internal EEPROM memory.

**Required condition: The PLC must be stopped.**
# **1 Install the memory cassette on the main unit.**

Setting the PROTECT switch to ON (on memory cassette's rear face) prevents accidental
overwriting of memory cassette program.

 **Refer to Section 17.3 for the installation procedure.**

       - Verify that the PLC power is OFF, then install the memory cassette on the PLC.

       - Turn the PLC power ON.

     - Raise the memory cassette's eject lever.
# **2 Press the [WR] key 1 time.**

The [WR] LED lights, and a preparation status is established.

     - To cancel, press the [RD] key.
# **3 Press the [WR] key again.**

Writing is executed, and the [WR] LED blinks.

WR LED

WR key

     - It takes several seconds to write data to the built-in EEPROM. The [WR] LED flickers while data is written.
# **4 Remove the memory cassette from the main unit.**

Writing is completed when the [WR] LED goes off.
After turning the PLC power OFF, remove the memory cassette from the PLC.

 **Refer to Section 17.4 for the removal procedure.**

**187**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

<!-- page: 194 -->
FX3S Series Programmable Controllers 17 Memory Cassette
User's Manual - Hardware Edition _17.8 Memory cassette precautions for use_

**17.7.2** **Reading (RD: FX3G-EEPROM-32L <- PLC)**

Programs are read from the PLC's internal RAM memory to the memory cassette.

**Required condition: The PLC must be stopped, and the PROTECT switch must be OFF.**
# **1 Install the memory cassette on the main unit.**

Set the PROTECT switch to OFF.

 **Refer to Section 17.3 for the installation procedure.**

       - Verify that the PLC power is OFF, then install the memory cassette on the PLC.

       - Turn the PLC power ON.

       - Raise the memory cassette's eject lever.
# **2 Press the [RD] key 1 time.**

The [RD] LED lights, and a preparation status is established.

     - To cancel, press the [WR] key.
# **3 Press the [RD] key again.**

Reading is executed, and the [RD] LED blinks.

RD LED

RD key

       - It takes several seconds to read data from the built-in EEPROM. The [RD] LED flickers while data is read.
# **4 Remove the memory cassette from the main unit.**

Reading is completed when the [RD] LED goes off. After turning the PLC power OFF, remove the
memory cassette from the PLC, then turn the PROTECT switch ON.

 **Refer to Section 17.4 for the removal procedure.**

**17.8** **Memory cassette precautions for use**

**1.** **Tapping screws provided for fixing the memory cassette**
Two types of (longer and shorter) M3 tapping screws are packed together with the memory cassette.
Read carefully the installation method described in Section 17.3, and use the proper type.

**2.** **Number of available units**
Only one memory cassette may be connected to a FX3S main units.

**3.** **EEPROM memory writing count**
10,000 writing operations are permitted at the EEPROM memory.

**4.** **Precaution for file register (D) usage**
Writing to the flash memory occurs at each PLC operation cycle if BMOV instructions are used in a
continuous execution format with regard to a file register.
To prevent this, be sure to use "pulse execution format" (BMOVP) instructions.
Writing data to the flash memory is executed also by writing data to file registers from peripheral equipment
(programming software, handy programming panels, and display units).

**188**

<!-- page: 195 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

#### **Appendix A: Special Device List**

Appendix A: Special Device List

_Appendix A-1 Special Auxiliary Relay (M8000 to M8511)_

The device numbers and functions of the special auxiliary relays (indicated as "special M" in tables) and
special data registers (indicated as "special D" in tables) are shown below.
Note that functions of certain devices vary depending on the series of the PLC.
Do not use the undefined/blank special auxiliary relays and special data registers in the sequence program
since they are occupied by the CPU.
In addition, do not activate or write to the devices with brackets on the first letter such as [M]8000 or [D]8001
in the program.

 **For detailed explanation, refer to the Programming Manual.**

#### **11** **12**

#### **13** **14**

**Appendix A-1** **Special Auxiliary Relay (M8000 to M8511)**

|[M]8020<br>Zero|ON when the result of addition/<br>subtraction is 0.|-|
|---|---|---|
|[M]8021<br>Borrow|ON when the result of subtraction is<br>less than the min. negative number.|-|
|M 8022<br>Carry|ON when 'carry' occurs as a result<br>of addition or when an overflow<br>occurs as a result of shift operation.|-|
|[M]8023|Not used|-|
|M 8024*1|BMOV instruction (FNC 15)<br>direction specification|-|
|[M]8025 to [M]8027|Not used|-|
|M 8028<br>|100 ms/10 ms timer changeover|-|
|[M]8029<br>Instruction<br>execution complete|ON when operation such as DSW<br>instruction (FNC 72) is completed.|-|

**PLC mode**

|PLC status|||
|---|---|---|
|[M]8000<br>RUN monitor<br>NO contact|1 scan time<br>RUN<br>input<br>M8000<br>M8001<br>M8002<br>M8003<br>M8061<br>Error occurrence|-|
|[M]8001<br>RUN monitor<br>NC contact||-|
|[M]8002<br>Initial pulse<br>NO contact||-|
|[M]8003<br>Initial pulse<br>NC contact||-|
|[M]8004<br>Error occurrence|ON when either M8061, M8062,<br>M8064, M8065, M8066, or M8067 is<br>ON.|D8004|
|[M]8005 to [M]8009|Not used|-|

**Clock**

#### **15** **16** **17** **A** **B** **C**

|[M]8010|Not used|-|
|---|---|---|
|[M]8011<br>10 ms clock pulse|ON and OFF in 10 ms cycle<br>(ON: 5 ms, OFF: 5 ms)|-|
|[M]8012<br>100 ms clock pulse|ON and OFF in 100 ms cycle<br>(ON: 50 ms, OFF: 50 ms)|-|
|[M]8013<br>1 sec clock pulse|ON and OFF in 1 sec cycle<br>(ON: 500 ms, OFF: 500 ms)|-|
|[M]8014<br>1 min clock pulse|ON and OFF in 1 min cycle<br>(ON: 30 sec, OFF: 30 sec)|-|
|M 8015|Clock stop and preset<br>For real time clock|-|
|M 8016|Time read display is stopped<br>For real time clock|-|
|M 8017|±30 seconds correction<br>For real time clock|-|
|[M]8018|Installation detection (Always ON)<br>For real time clock|-|
|M 8019|Real time clock (RTC) error<br>For real time clock|-|

|M 8030|Not used|-|
|---|---|---|
|M 8031*2<br>Non-latch memory<br>all clear|If this special auxiliary relay is<br>activated, the ON/OFF image<br>memory of Y, M, S, T, and C, and<br>present values of T, C, D and<br>special data registers are cleared to<br>zero.<br>However, file registers (D) in<br>program memory.|-|
|M 8032*2<br>Latch memory all<br>clear||-|
|M 8033<br>Memory hold STOP|When PLC is switched from RUN to<br>STOP, image memory and data<br>memory are retained.|-|
|M 8034*2<br>All outputs disable|All external output contacts of PLC<br>are turned OFF.|-|
|M 8035<br>Forced RUN mode|Refer to Programming Manual for<br>details.|-|
|M 8036<br>Forced RUN signal||-|
|M 8037<br>Forced STOP<br>signal||-|
|[M]8038<br>Parameter setting|Communication parameter setting<br>flag (for N:N network setting)|D8176 to<br>D8180|
|M 8039<br>Constant scan<br>mode|When M8039 is ON, PLC waits until<br>scan time specified in D8039 and<br>then executes cyclic operation.|D8039|

*1. Cleared when PLC switches from RUN to STOP.
*2. Executed at END instruction.

**189**

<!-- page: 196 -->
FX3S Series Programmable Controllers Appendix A: Special Device List
User's Manual - Hardware Edition _Appendix A-1 Special Auxiliary Relay (M8000 to M8511)_

**Error detection**

**Step ladder**

|M 8040<br>Transfer disable|While M8040 is turned ON, transfer<br>between states is disabled.|-|
|---|---|---|
|[M]8041*1<br>Transfer start|Transfer from initial state is<br>enabled in automatic operation<br>mode.|-|
|[M]8042<br>Start pulse|Pulse output is given in response to<br>a start input.|-|
|M 8043*1<br>Zero return<br>complete|Set this in the last state of zero<br>return mode.|-|
|M 8044*1<br>Zero point condition|Set this when machine zero return<br>is detected.|-|
|M 8045<br>All output reset<br>disable|Disables<br>the<br>'all<br>output<br>reset'<br>function when the operation mode is<br>changed.|-|
|[M]8046*2<br>STL state ON|ON when M8047 is ON and either of<br>S0 to S255 is active.|M8047|
|M 8047*2<br>STL monitoring<br>enable|D8040 to D8047 are enabled when<br>M8047 is ON.|D8040 to<br>D8047|
|[M]8048 to [M]8049|Not used|-|

**Interrupt disable**

|[M]8060|Not used|-|
|---|---|---|
|[M]8061|PLC hardware error|D8061|
|[M]8062|PLC/PP communication error|D8062|
|[M]8063*3|Serial communication error 1|D8063|
|[M]8064|Parameter error|D8064|
|[M]8065|Syntax error|D8065<br>D8069<br>D8314<br>D8315<br>|
|[M]8066|Circuit error|D8066<br>D8069<br>D8314<br>D8315|
|[M]8067*4|Operation error|D8067<br>D8069<br>D8314<br>D8315|
|M 8068<br>|Operation error latch<br>|D8068<br>D8312<br>D8313<br>|
|M 8069<br>|Not used|-|

|Parallel link|||
|---|---|---|
|M 8070*4|Parallel link<br>Set M8070 when using master<br>station.|-|
|M 8071*4|Parallel link<br>Set M8071 when using slave<br>station.|-|
|[M]8072|Parallel link<br>ON when operating|-|
|[M]8073|Parallel link<br>ON when M8070 or M8071<br>setting is incorrect|-|

|[M]8101 to [M]8104|Not used|-|
|---|---|---|
|[M]8105|ON during writing in RUN mode|-|
|[M]8106 to [M]8108<br>|Not used|-|

|[M]8112*5|BX0 input|-|
|---|---|---|
|[M]8113*5|BX1 input|-|
|[M]8114*5|BX2 input|-|
|[M]8115*5|BX3 input|-|

|M 8116*5|BY0 output|-|
|---|---|---|
|M 8117*5|BY1 output|-|

|M 8050*1<br>(Input interrupt)<br>I00 disable|• If an input interrupt or timer<br>interrupt occurs while a special<br>auxiliary relay for that interrupt<br>(M8050 to M8058) is ON, the<br>interrupt will not operate.<br>For example, turning M8050 ON<br>disables the I00 interrupt;<br>hence, the interrupt routine is<br>not processed even in an<br>allowable program area.<br>• If an input interrupt or timer<br>interrupt occurs while a special<br>auxiliary relay for that interrupt<br>(M8050 to M8058) is OFF,<br>a) The interrupt will be<br>accepted.<br>b) The interrupt routine will be<br>processed promptly if it is<br>permitted by the EI (FNC<br>04) instruction. However, if<br>the DI (FNC 05) instruction<br>disables interrupts, the<br>interrupt program will not<br>be processed until EI (FNC<br>04) permits the interrupts.|-|
|---|---|---|
|M 8051*1<br>(Input interrupt)<br>I10 disable||-|
|M 8052*1<br>(Input interrupt)<br>I20 disable||-|
|M 8053*1<br>(Input interrupt)<br>I30 disable||-|
|M 8054*1<br>(Input interrupt)<br>I40 disable||-|
|M 8055*1<br>(Input interrupt)<br>I50 disable||-|
|M 8056*1<br>(Timer interrupt)<br>I6 disable||-|
|M 8057*1<br>(Timer interrupt)<br>I7 disable||-|
|M 8058*1<br>(Timer interrupt)<br>I8 disable||-|
|M 8059|Not used|-|

*1. Cleared when PLC switches from RUN to STOP.

*2. Executed at END instruction.

**190**

**Memory information**

**FX3G-2EYT-BD**

*3. Cleared when PLC power supply from OFF to ON.

*4. Cleared when PLC switches from STOP to RUN.

*5. Supported in Ver. 1.10 or later.

<!-- page: 197 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

Appendix A: Special Device List

_Appendix A-1 Special Auxiliary Relay (M8000 to M8511)_

#### **11** **12**

**RS instruction (FNC 80) and Computer link [ch1]**

#### **13** **14**

|M 8170*5|Input X000 pulse catch|-|
|---|---|---|
|M 8171*5|Input X001 pulse catch|-|
|M 8172*5|Input X002 pulse catch|-|
|M 8173*5|Input X003 pulse catch|-|
|M 8174*5|Input X004 pulse catch|-|
|M 8175*5|Input X005 pulse catch|-|
|[M]8176 to [M]8177|Not used|-|

|[M]8120|Not used|-|
|---|---|---|
|[M]8121*1|RS instruction (FNC 80) instruction:<br>Send wait flag|-|
|M 8122*1|RS instruction (FNC 80) instruction:<br>Send request|D8122|
|M 8123*1|RS instruction (FNC 80) instruction:<br>Receive complete flag|D8123|
|[M]8124|RS instruction (FNC 80) instruction:<br>Carrier detection flag|-|
|[M]8125|Not used|-|
|[M]8126|Computer link [ch1]: Global ON<br>|D8127<br>D8128<br>D8129|
|[M]8127|Computer link [ch1]:<br>On-demand send processing||
|M 8128|Computer link [ch1]:<br>On-demand error flag<br>||
|M 8129|Computer link [ch1]:<br>On-demand Word/Byte changeover<br>RS instruction (FNC 80) instruction:<br>Time-out check flag||

**Positioning [PLSY, PLSR instruction]**

|M 8145|[Y000] Pulse output stop command|-|
|---|---|---|
|M 8146|[Y001] Pulse output stop command|-|
|[M]8147|[Y000] Pulse output monitor<br>(BUSY/READY)|-|
|[M]8148|[Y001] Pulse output monitor<br>(BUSY/READY)|-|

**Inverter communication function**

|[M]8150|Not used|-|
|---|---|---|
|[M]8151|Inverter communication in execution<br>[ch1]|D8151|
|[M]8152*2|Inverter communication error [ch1]<br>|D8152|
|[M]8153*2<br>|Inverter communication error latch<br>[ch1]<br>|D8153<br>|
|[M]8154 to [M]8159|Not used|-|

*1. Cleared when PLC switches from RUN to STOP or
RS instruction is OFF.

*2. Cleared when PLC switches from STOP to RUN.

**N:N Network**

|[M]8180 to [M]8182|Not used|-|
|---|---|---|
|[M]8183|Data communication error<br>(Master station)|D8201 to<br>D8218|
|[M]8184|Data communication error<br>(Slave station No. 1)||
|[M]8185|Data communication error<br>(Slave station No. 2)<br>||
|[M]8186|Data communication error<br>(Slave station No. 3)||
|[M]8187|Data communication error<br>(Slave station No. 4)||
|[M]8188|Data communication error<br>(Slave station No. 5)||
|[M]8189|Data communication error<br>(Slave station No. 6)||
|[M]8190|Data communication error<br>(Slave station No. 7)||
|[M]8191|Data communication in execution||
|[M]8192 to [M]8199|Not used|-|

*3. Cleared when PLC switches from STOP to RUN.

*4. Applicable to RS instruction (FNC 80), ASCI
instruction (FNC 82), HEX instruction (FNC 83), and
CCD instruction (FNC 84).

*5. Cleared when PLC switches from STOP to RUN.

**191**

#### **15** **16**

#### **17** **A** **B** **C**

<!-- page: 198 -->
FX3S Series Programmable Controllers Appendix A: Special Device List
User's Manual - Hardware Edition _Appendix A-1 Special Auxiliary Relay (M8000 to M8511)_

**High-speed counter up/down counter monitoring**

**Counter up/down counter counting direction**

|M 8200|C200|When M8 is ON, the<br>corresponding C is<br>changed to down mode.<br>• ON:<br>Down count operation<br>• OFF:<br>Up count operation|-|
|---|---|---|---|
|M 8201|C201||-|
|M 8202|C202||-|
|M 8203|C203||-|
|M 8204|C204||-|
|M 8205|C205||-|
|M 8206|C206||-|
|M 8207|C207||-|
|M 8208|C208||-|
|M 8209|C209||-|
|M 8210|C210||-|
|M 8211|C211||-|
|M 8212|C212||-|
|M 8213|C213||-|
|M 8214|C214||-|
|M 8215|C215||-|
|M 8216|C216||-|
|M 8217|C217||-|
|M 8218|C218||-|
|M 8219|C219||-|
|M 8220|C220||-|
|M 8221|C221||-|
|M 8222|C222||-|
|M 8223|C223||-|
|M 8224|C224||-|
|M 8225|C225||-|
|M 8226|C226||-|
|M 8227|C227||-|
|M 8228|C228||-|
|M 8229|C229||-|
|M 8230|C230||-|
|M 8231|C231||-|
|M 8232|C232||-|
|M 8233|C233||-|
|M 8234|C234||-|

**High-speed counter up/down counter counting direction**

|C246|When C of 1-phase 2-<br>input counter or 2-phase 2-<br>input counter is in down<br>mode, the corresponding<br>M8 turns ON.<br>• OFF:<br>Down count operation<br>• ON:<br>Up count operation|
|---|---|
|C247||
|C248||
|C249||
|C250||
|C251||
|C252||
|C253||
|C254||
|C255||
|Not used||

**Analog special adapter (Refer to Appendix A-4 for details)**

|M8280 to M8289|Special adapter|-|
|---|---|---|
|[M]8290 to [M]8299|Not used|-|

**Flag**

|[M]8300 to [M]8303|Not used|-|
|---|---|---|
|[M]8304 Zero|Turns ON when the multiplication or<br>division result is 0.|-|
|[M]8305|Not used|-|
|[M]8306 Carry|Turns ON when the division result<br>overflows.|-|
|[M]8307 to [M]8311|Not used|-|
|[M]8312*1|Real time clock data lost error|-|
|[M]8313 to [M]8328|Not used|-|
|[M]8329|Instruction execution abnormal end|-|

*1. Backed up against power interruption, and
automatically cleared when M8312 itself is cleared or
when the clock data is set again.

|M 8235|C235|When M8 is ON, the<br>corresponding C is<br>changed to down mode.<br>• ON:<br>Down count operation<br>• OFF:<br>Up count operation|-|
|---|---|---|---|
|M 8236|C236||-|
|M 8237|C237||-|
|M 8238|C238||-|
|M 8239|C239||-|
|M 8240|C240||-|
|M 8241|C241||-|
|M 8242|C242||-|
|M 8243|C243||-|
|M 8244|C244||-|
|M 8245|C245||-|

**192**

<!-- page: 199 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

Appendix A: Special Device List

_Appendix A-1 Special Auxiliary Relay (M8000 to M8511)_

**RS2 instruction (FNC 87) [ch1]**

#### **11** **12**

**Positioning**

|[M]8330 to [M]8337|Not used|-|
|---|---|---|
|M 8338*1|PLSV instruction (FNC157):<br>Acceleration/deceleration operation|-|
|[M]8339|Not used|-|
|[M]8340|[Y000] Pulse output monitor<br>(ON: BUSY/ OFF: READY)|-|
|M 8341*1|[Y000] Clear signal output function<br>enable|-|
|M 8342*1|[Y000] Zero return direction<br>specification|-|
|M 8343|[Y000] Forward limit|-|
|M 8344|[Y000] Reverse limit|-|
|M 8345*1|[Y000] DOG signal logic reverse|-|
|M 8346*1|[Y000] Zero point signal logic<br>reverse|-|
|M 8347|Not used|-|
|[M]8348|[Y000] Positioning instruction<br>activation|-|
|M 8349*1|[Y000] Pulse output stop command|-|
|[M]8350|[Y001] Pulse output monitor<br>(ON: BUSY/ OFF: READY)|-|
|M 8351*1|[Y001] Clear signal output function<br>enable|-|
|M 8352*1<br>|[Y001] Zero return direction<br>specification<br>|-<br>|
|M 8353<br>|[Y001] Forward limit<br>|-<br>|
|M 8354|[Y001] Reverse limit|-|
|M 8355*1|[Y001] DOG signal logic reverse|-|
|M 8356*1|[Y001] Zero point signal logic<br>reverse|-|
|M 8357|Not used|-|
|[M]8358|[Y001] Positioning instruction<br>activation|-|
|M 8359*1|[Y001] Pulse output stop command|-|
|[M]8360 to [M]8369|Not used|-|

**High-speed counter function**

|[M]8380 to [M]8387|Not used|-|
|---|---|---|
|[M]8388|Contact for high-speed counter<br>function change|-|
|[M]8389 to [M]8391|Not used|-|
|M 8392|Function changeover device for<br>C248 and C253|-|
|[M]8393 to [M]8397|Not used|-|

**Ring counter**

|[M]8400|Not used|-|
|---|---|---|
|[M]8401*3|RS2 instruction (FNC 87) [ch1]<br>Send wait flag|-|
|M 8402*3|RS2 instruction (FNC 87) [ch1]<br>Send request|D8402|
|M 8403*3|RS2 instruction (FNC 87) [ch1]<br>Receive complete flag|D8403|
|[M]8404|RS2 instruction (FNC 87) [ch1]<br>Carrier detection flag|-|
|[M]8405|RS2 instruction (FNC 87) [ch1]<br>Data set ready (DSR) flag|-|
|[M]8406 to [M]8408|Not used|-|
|M 8409|RS2 instruction (FNC 87) [ch1]<br>Time-out check flag|-|
|[M]8410 to [M]8420|Not used|-|

**MODBUS communication [ch1]**

|[M]8401|MODBUS request in process|-|
|---|---|---|
|[M]8402|MODBUS communication error|D8402|
|[M]8403|MODBUS<br>communication<br>error<br>(latched)|D8403|
|[M]8404 to [M]8407|Not used|-|
|[M]8408|Retry|-|
|[M]8409|Timeout|-|
|[M]8410|Not used|-|
|M 8411|MODBUS configuration request flag|-|

**FX3U-ENET-ADP [ch1]**

|[M]8404|FX3U-ENET-ADP unit ready|-|
|---|---|---|
|[M]8405|Not used|-|
|[M]8406*4|Time setting execution|-|
|[M]8407 to [M]8410|Not used|-|
|M 8411*4|Execute time setting|-|

**Positioning**

#### **13** **14** **15**

#### **16** **17** **A**

|[M]8460 to [M]8463|Not used|-|
|---|---|---|
|M 8464|DSZR instruction (FNC150),<br>ZRN instruction (FNC156)<br>[Y000] Clear signal device<br>specification function enabled|D8464|
|M 8465|DSZR instruction (FNC150),<br>ZRN instruction (FNC156)<br>[Y001] Clear signal device<br>specification function enabled|D8465|
|[M]8466 to [M]8467|Not used|-|

|M 8398|Ring counter operation<br>(in units of 1 ms, 32 bits)*2|D8398<br>D8399|
|---|---|---|
|[M]8399|Not used|-|

*1. Cleared when PLC switches from RUN to STOP.

*2. 1 ms ring counter (D8399, D8398) will operate after
M8398 turns ON.

**Error detection**

|[M]8468 to [M]8486|Not used|-|
|---|---|---|
|[M]8487|USB communication error|D8487|
|[M]8488<br>|Not used<br>|-<br>|
|[M]8489|Special parameter error|D8489|

*3. Cleared when PLC switches from RUN to STOP or
when RS2 instruction [ch1] is OFF.

*4. Used when the SNTP function setting is set to "Use"
in the time setting parameters.

**193**

#### **B** **C**

<!-- page: 200 -->
Appendix A: Special Device List
194
FX3S Series Programmable Controllers
User's Manual - Hardware Edition
Appendix A-1 Special Auxiliary Relay (M8000 to M8511)
Number and name
Operation and function
Correspond-
ing special
device
FX3U-ENET-ADP [ch1]
[M]8490 to [M]8491
Not used
-
M 8492
IP address storage area write
request
-
[M]8493
IP address storage area write
completion
-
[M]8494
IP address storage area write error
-
M 8495
IP address storage area clear
request
-
[M]8496
IP address storage area clear
completion
-
[M]8497
IP address storage area clear error
-
[M]8498
IP address change function enable
flag
-
[M]8499 to [M]8511
Not used
-

<!-- page: 201 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

Appendix A: Special Device List

_Appendix A-2 Special Data Register (D8000 to D8511)_

**Appendix A-2** **Special Data Register (D8000 to D8511)**

**PLC status**

|[D]8028|Value of Z0 (Z) register*4|-|
|---|---|---|
|[D]8029<br>|Value of V0 (V) register*4<br>|-|

**Index register Z0 and V0**

|[D]8030*5|Value of analog volume<br>VR1 (Integer from 0 to 255)|-|
|---|---|---|
|[D]8031*5|Value of analog volume<br>VR2 (Integer from 0 to 255)|-|
|[D]8032 to [D]8038|Not used|-|
|D 8039<br>Constant scan<br>duration|Default: 0 ms (in 1 ms steps)<br>(Writes from system ROM at power<br>ON)<br>Can be overwritten by program|M8039|

|D 8000<br>Watchdog timer|Default value is 200 ms<br>(in 1 ms steps)<br>(Writes from system ROM at power<br>ON)<br>Value overwritten by program is<br>valid after END or WDT instruction<br>execution.|-|
|---|---|---|
|[D]8001<br>PLC type and<br>system version|2 8 1 0 0<br>FX3S Series<br>Version 1.00|D8101|
|[D]8002<br>Memory capacity|•<br>2...2 K steps<br>•<br>4...4 K steps*1|D8102|
|[D]8003<br>Memory type|Stores the memory type (built-in<br>EEPROM or memory cassette) and<br>the PROTECT switch ON/OFF<br>status of the memory cassette.*2|-|
|[D]8004<br>Error number M|8 0 6 1<br>8061 to 8068 (When M8004 is ON)|M8004|
|[D]8005 to [D]8009|Not used|-|

**Clock**

**Stepladder**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|[D]8040*6<br>ON state number 1|The smallest number out of active<br>state ranging from S0 to S255 is<br>stored in D8040 and the second-<br>smallest state number is stored in<br>D8041.<br>Active state numbers are then<br>sequentially stored in registers up to<br>D8047 (Max. 8 points).|M8047|
|---|---|---|
|[D]8041*6<br>ON state number 2|||
|[D]8042*6<br>ON state number 3|||
|[D]8043*6<br>ON state number 4|||
|[D]8044*6<br>ON state number 5|||
|[D]8045*6<br>ON state number 6|||
|[D]8046*6<br>ON state number 7|||
|[D]8047*6<br>ON state number 8|||
|[D]8048 to [D]8059|Not used|-|

|[D]8010<br>Present scan time*3|Accumulated instruction-execution<br>time from 0 step<br>(in units of 0.1 ms)|-|
|---|---|---|
|[D]8011<br>Minimum scan time*3|Minimum value of scan time<br>(in units of 0.1 ms)|-|
|[D]8012<br>Maximum scan time*3|Maximum value of scan time<br>(in units of 0.1 ms)|-|
|D 8013<br>Second data|0 to 59 seconds<br>(for real time clock)|-|
|D 8014<br>Minute data|0 to 59 minutes<br>(for real time clock)|-|
|D 8015<br>Hour data|0 to 23 hours<br>(for real time clock)|-|
|D 8016<br>Day data|1 to 31 days<br>(for real time clock)|-|
|D 8017<br>Month data|1 to 12 months<br>(for real time clock)|-|
|D 8018<br>Year data|2 digits of year data (0 to 99)<br>(for real time clock)|-|
|D 8019<br>Day-of-the-week<br>data|0 (Sunday) to 6 (Saturday)<br>(for real time clock)|-|

*1. “4” is displayed even when the memory capacity is
set to 16 K steps in the parameter setting.

*2. D8003 becomes the undermentioned content.

|Present<br>value|Type of memory|Protect switch|
|---|---|---|
|02H|EEPROM memory cassette|OFF|
|0AH|EEPROM memory cassette|ON|
|10H|Built-in memory in PLC|-|

*3. Indicated value includes waiting time of constant
scan operation (when M8039 is activated).

*4. The values of Z1 to Z7 and V1 to V7 are stored in
D8182 to D8195.

*5. FX3S-30M/E-2AD is not supported.

*6. Executed at END instruction.

**195**

<!-- page: 202 -->
FX3S Series Programmable Controllers Appendix A: Special Device List
User's Manual - Hardware Edition _Appendix A-2 Special Data Register (D8000 to D8511)_

**Positioning**

**Error detection (Refer to Subsection 14.6.3 for details)**

|[D]8060|Not used|-|
|---|---|---|
|[D]8061|Error code for PLC hardware error|M8061|
|[D]8062*1|Error code for PC/PP<br>communication error|M8062|
|[D]8063*1|Error code for serial communication<br>error [ch1]|M8063|
|[D]8064|Error code for parameter error|M8064|
|[D]8065|Error code for syntax error|M8065|
|[D]8066|Error code for circuit error|M8066|
|[D]8067*2|Error code for operation error|M8067|
|D 8068|Operation error step number latched|M8068|
|[D]8069*2|Error step number of M8065 to<br>M8067|M8065 to<br>M8067|

**Parallel link**

|[D]8070|Parallel link error time-out check<br>time: 500 ms|-|
|---|---|---|
|[D]8071 to [D]8073|Not used|-|

**Memory information**

|[D]8130 to [D]8135|Not used||-|
|---|---|---|---|
|D 8136|Lower|PLSY instruction (FNC 57),<br>PLSR instruction (FNC 59):<br>Accumulated total number<br>of pulses output to Y000<br>and Y001|-|
|D 8137|Upper|||
|[D]8138 to [D]8139|Not used||-|
|D 8140|Lower|Accumulated<br>number<br>of<br>pulses output to Y000 for<br>PLSY instruction (FNC 57)<br>and PLSR instruction (FNC<br>59)|-|
|D 8141|Upper|||
|D 8142|Lower|Accumulated<br>number<br>of<br>pulses output to Y001 for<br>PLSY instruction (FNC 57)<br>and PLSR instruction (FNC<br>59)|-|
|D 8143|Upper|||
|[D]8144 to [D]8149|Not used||-|

**Inverter communication function**

|D 8150*5|Response wait time of inverter<br>communication [ch1]|-|
|---|---|---|
|[D]8151|Step number of instruction during<br>inverter communication [ch1]<br>Default: -1|M8151|
|[D]8152*6|Error code for inverter<br>communication [ch1]|M8152|
|[D]8153*6|Inverter communication error step<br>number latched [ch1]<br>Default: -1|M8153|
|[D]8154 to [D]8157|Not used|-|

**Display module (FX3S-5DM) function**

|[D]8100|Not used|-|
|---|---|---|
|[D]8101<br>PLC type and<br>system version|2 8 1 0 0<br>FX3S Series<br>Version 1.00|-|
|[D]8102<br>Memory capacity<br>|2......2 K steps<br>4......4 K steps*3<br>|-<br>|
|[D]8103 to [D]8109<br>|Not used<br>|-|

|D 8158*7|Control device (D) for display<br>module<br>Default: -1|-|
|---|---|---|
|D 8159*7|Control device (M) for display<br>module<br>Default: -1|-|

**Advanced function**

|[D]8160 to [D]8168|Not used|-|
|---|---|---|
|[D]8169|Access restriction status*8|-|

*5. Cleared when PLC power supply from OFF to ON.
*6. Cleared when PLC switches from STOP to RUN.
*7. Supported in Ver. 1.20 or later.
*8. Details of each access restriction

|D 8120*4|RS instruction (FNC 80) and<br>computer link [ch1]<br>Communication format setting|-|
|---|---|---|
|D 8121*4|Computer link [ch1]<br>Station number setting|-|
|[D]8122*2|RS instruction (FNC 80):<br>Remaining points of transmit data<br>|M8122|
|[D]8123*2|RS instruction (FNC 80):<br>Monitoring receive data points|M8123|
|D 8124|RS instruction (FNC 80):<br>Header <Default: STX>|-|
|D 8125|RS instruction (FNC 80):<br>Terminator <Default: ETX>|-|
|[D]8126|Not used|-|
|D 8127|Computer link [ch1]<br>Specification of on-demand head<br>device register|M8126 to<br>M8129|
|D 8128|Computer link [ch1]<br>Specification of on-demand data<br>length register||
|D 8129*4|RS instruction (FNC 80), computer<br>link [ch1]<br>Time-out time setting||

*1. Cleared when PLC power supply from OFF to ON.

*2. Cleared when PLC switches from STOP to RUN.

*3. “4” is displayed even when the memory capacity is
set to 16 K steps in the parameter setting.

*4. Latch device.

**196**

|Present<br>value|Access restriction<br>status|Program||Monitor-<br>ing|Present<br>value<br>change|
|---|---|---|---|---|---|
|**Present**<br>**value**|**Access restriction**<br>**status**|**Read**|**Write**|||
|H**00*10 <br>|2nd keyword is not<br>set<br>|*9||||
|H**10*10|Write protection||-|||
|H**11*10|Read/write<br>protection|-||||
|H**12*10 <br>|All online operation<br>protection<br>|-||||
|H**20*10|Keyword cancel|||||

*9. Accesses are restricted by the keyword setting
status.
*10. "**" indicates areas used by the system.

<!-- page: 203 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

Appendix A: Special Device List

_Appendix A-2 Special Data Register (D8000 to D8511)_

**N:N Network (monitoring)**

#### **11** **12** **13** **14**

**Index register Z1 to Z7 and V1 to V7**

|[D]8182|Value of Z1 register|-|
|---|---|---|
|[D]8183|Value of V1 register|-|
|[D]8184|Value of Z2 register|-|
|[D]8185<br>|Value of V2 register<br>|-<br>|
|[D]8186|Value of Z3 register|-|
|[D]8187|Value of V3 register|-|
|[D]8188|Value of Z4 register|-|
|[D]8189|Value of V4 register|-|
|[D]8190|Value of Z5 register|-|
|[D]8191|Value of V5 register|-|
|[D]8192<br>|Value of Z6 register<br>|-<br>|
|[D]8193|Value of V6 register|-|
|[D]8194|Value of Z7 register|-|
|[D]8195|Value of V7 register|-|
|[D]8196 to [D]8199|Not used|-|

|[D]8200|Not used|-|
|---|---|---|
|[D]8201|Current link scan time|-|
|[D]8202|Maximum link scan time|-|
|[D]8203|Number of communication error at<br>master station|M8183 to<br>M8191|
|[D]8204|Number of communication error at<br>slave station No.1||
|[D]8205|Number of communication error at<br>slave station No.2||
|[D]8206|Number of communication error at<br>slave station No.3||
|[D]8207|Number of communication error at<br>slave station No.4||
|[D]8208|Number of communication error at<br>slave station No.5||
|[D]8209|Number of communication error at<br>slave station No.6||
|[D]8210|Number of communication error at<br>slave station No.7||
|[D]8211|Code of communication error at<br>master station||
|[D]8212|Code of communication error at<br>slave station No.1||
|[D]8213|Code of communication error at<br>slave station No.2||
|[D]8214|Code of communication error at<br>slave station No.3||
|[D]8215|Code of communication error at<br>slave station No.4||
|[D]8216|Code of communication error at<br>slave station No.5||
|[D]8217|Code of communication error at<br>slave station No.6||
|[D]8218|Code of communication error at<br>slave station No.7||
|[D]8219 to [D]8259|Not used|-|

**Analog expansion board (Refer to Appendix A-3 for details)**

**Built-in analog input** **[*1]** **(Refer to Chapter 11 for details)**

|[D]8270|Channel-1 input data|-|
|---|---|---|
|[D]8271|Channel-2 input data|-|
|[D]8272 to [D]8273|Not used|-|
|D 8274|Averaging time for channel-1|-|
|D 8275|Averaging time for channel-2|-|
|[D]8276 to [D]8277|Not used|-|
|[D]8278|Error status|-|
|[D]8279|Model code|-|

**Analog special adapter (Refer to Appendix A-4 for details)**

|D8280 to D8289|Special adapter|-|
|---|---|---|
|[D]8290 to [D]8299|Not used|-|

*1. Available only for FX3S-30M/E-2AD.

**197**

#### **15** **16** **17**

#### **A** **B** **C**

<!-- page: 204 -->
FX3S Series Programmable Controllers Appendix A: Special Device List
User's Manual - Hardware Edition _Appendix A-2 Special Data Register (D8000 to D8511)_

**RS2 instruction (FNC 87) [ch1]**

**Positioning**

|D 8400|RS2 instruction (FNC 87) [ch1]<br>Communication format setting|-|
|---|---|---|
|[D]8401|Not used|-|
|[D]8402*2|RS2 instruction (FNC 87) [ch1]<br>Remaining points of transmit data|M8402|
|[D]8403*2|RS2 instruction (FNC 87) [ch1]<br>Monitoring receive data points|M8403|
|[D]8404|Not used|-|
|[D]8405|Communication parameter display<br>[ch1]|-|
|[D]8406 to [D]8408|Not used|-|
|D 8409|RS2 instruction (FNC 87) [ch1]<br>Time-out time setting|-|
|D 8410|RS2 instruction (FNC 87) [ch1]<br>Header 1 and 2 <Default: STX>|-|
|D 8411|RS2 instruction (FNC 87) [ch1]<br>Header 3 and 4|-|
|D 8412|RS2 instruction (FNC 87) [ch1]<br>Terminator 1 and 2 <Default: ETX>|-|
|D 8413|RS2 instruction (FNC 87) [ch1]<br>Terminator 3 and 4|-|
|[D]8414|RS2 instruction (FNC 87) [ch1]<br>Receive sum (received data)|-|
|[D]8415|RS2 instruction (FNC 87) [ch1]<br>Receive sum (calculated result)|-|
|[D]8416|RS2 instruction (FNC 87) [ch1]<br>Send sum|-|
|[D]8417|Not used|-|
|[D]8418||-|
|[D]8419|Operation mode display [ch1]|-|

|D 8340|Lower|[Y000] Current value<br>register<br>Default: 0|-|
|---|---|---|---|
|D 8341|Upper|||
|D 8342|[Y000] Bias speed<br>Default: 0||-|
|D 8343|Lower|[Y000] Maximum speed<br>Default: 100000|-|
|D 8344|Upper|||
|D 8345|[Y000] Creep speed<br>Default: 1000||-|
|D 8346|Lower|[Y000] Zero return speed<br>Default: 50000|-|
|D 8347|Upper|||
|D 8348|[Y000] Acceleration time<br>Default: 100||-|
|D 8349|[Y000] Deceleration time<br>Default: 100||-|
|D 8350|Lower|[Y001] Current value<br>register<br>Default: 0|-|
|D 8351|Upper|||
|D 8352|[Y001] Bias speed<br>Default: 0||-|
|D 8353|Lower|[Y001] Maximum speed<br>Default: 100000|-|
|D 8354|Upper|||
|D 8355|[Y001] Creep speed<br>Default: 1000||-|
|D 8356|Lower|[Y001] Zero return speed<br>Default: 50000|-|
|D 8357|Upper|||
|D 8358|[Y001] Acceleration time<br>Default: 100||-|
|D 8359|[Y001] Deceleration time<br>Default: 100||-|
|D 8360 to  D 8369|Not used||-|

|Ring counter||||
|---|---|---|---|
|D 8398|Lower|Up-operation ring counter<br>of 0 to 2,147,483,647<br>(in units of 1 ms, 32 bit)*1|M8398|
|D 8399|Upper|||

*1. 1 ms ring counter (D8399, D8398) will operate after
M8398 turns ON.

**198**

**MODBUS communication [ch1]**

|D 8400|Communication format|-|
|---|---|---|
|D 8401|Protocol|-|
|D 8402|Communication error code|M8402|
|D 8403|Error details|M8403|
|D 8404|Error step number|-|
|[D]8405|Communication format display|-|
|[D]8406|Not used|-|
|[D]8407|Step number being executed|-|
|[D]8408|Current retry value|-|
|D 8409|Slave response timeout|-|
|D 8410|Turn around delay|-|
|D 8411|Message to message delay|-|
|D 8412|Number of retries|-|
|[D]8413|Not used|-|
|D 8414|Slave node address|-|
|[D]8415 to [D]8418|Not used|-|
|[D]8419|Communication mode|-|

*2. Cleared when PLC switches from RUN to STOP.

<!-- page: 205 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

Appendix A: Special Device List

_Appendix A-2 Special Data Register (D8000 to D8511)_

**199**

#### **11** **12**

**FX3U-ENET-ADP [ch1]**

|[D]8400|IP Address (Low-order)|-|
|---|---|---|
|[D]8401|IP Address (High-order)|-|
|[D]8402|Subnet mask (Low-order)|-|
|[D]8403|Subnet mask (High-order)|-|
|[D]8404|Default router IP address<br>(Low-order)|-|
|[D]8405|Default router IP address<br>(High-order)|-|
|[D]8406|Status information|-|
|[D]8407|Connection<br>condition<br>of<br>the<br>Ethernet port|-|
|[D]8408|FX3U-ENET-ADP version|-|
|D 8409|Communication timeout time|-|
|D 8410|Connection forcible nullification|-|
|[D]8411|Time setting functional operation<br>result|-|
|[D]8412 to [D]8414|Host MAC address|-|
|[D]8415|Not used|-|
|[D]8416|Model code|-|
|[D]8417|Error code of the Ethernet adapter|-|
|[D]8418|Not used|-|
|[D]8419|Operation mode|-|

**Positioning**

#### **13** **14**

#### **15** **16** **17** **A** **B** **C**

|[D]8460 to [D]8463|Not used|-|
|---|---|---|
|D 8464|DSZR instruction (FNC150) and<br>ZRN instruction (FNC156):<br>[Y000] Clear signal device<br>specification|M8464|
|D 8465|DSZR instruction (FNC150) and<br>ZRN instruction (FNC156):<br>[Y001] Clear signal device<br>specification|M8465|
|[D]8466 to [D]8467|Not used|-|

**Error detection**

|[D]8468 to [D]8486|Not used|-|
|---|---|---|
|[D]8487|USB communication error|M8487|
|[D]8488|Not used|-|
|[D]8489|Error code for special parameter<br>error|M8489|

**FX3U-ENET-ADP [ch1]**

|D 8492|IP address setting (Low-order)|-|
|---|---|---|
|D 8493|IP address setting (High-order)|-|
|D 8494|Subnet mask setting (Low-order)|-|
|D 8495|Subnet mask setting (High-order)|-|
|D 8496|Default router IP address setting<br>(Low-order)|-|
|D 8497|Default router IP address setting<br>(High-order)|-|
|[D]8498|Error code for IP address storage<br>area write|-|
|[D]8499|Error code for IP address storage<br>area clear|-|
|[D]8500 to [D]8511|Not used|-|

<!-- page: 206 -->
FX3S Series Programmable Controllers Appendix A: Special Device List
User's Manual - Hardware Edition _Appendix A-3 Analog expansion boards [M8260 to M8269 and D8260 to D8269]_

**Appendix A-3** **Analog expansion boards [M8260 to M8269 and D8260 to D8269]**

When analog expansion boards are connected, operations and functions are assigned to the devices shown
in the tables.
Devices which cannot be written are shaded in "Operation and function" column.

 **For details, refer to the Analog Control Edition.**

**Appendix A-3-1** **Special auxiliary relays (M8260 to M8269)**

|Number|Operation and function||
|---|---|---|
|**Number**|**FX3G-2AD-BD**|**FX3G-1DA-BD**|
|M 8260|Input mode switching Ch1|Output mode switching|
|M 8261|Input mode switching Ch2|Not used|
|M 8262|Not used||
|M 8263|Not used||
|M 8264|Not used|Output hold mode|
|M 8265|Not used||
|M 8266|Not used||
|M 8267|Not used||
|M 8268|Not used||
|M 8269|Not used||

**Appendix A-3-2** **Special data registers (D8260 to D8269)**

|Number|Operation and function||
|---|---|---|
|**Number**|**FX3G-2AD-BD**|**FX3G-1DA-BD**|
|D 8260|Input data Ch1|Output data|
|D 8261|Input data Ch2|Not used|
|D 8262|Not used||
|D 8263|Not used||
|D 8264|Averaging time for Ch1<br>(1 to 4095)|Not used|
|D 8265|Averaging time for Ch2<br>(1 to 4095)|Not used|
|D 8266|Not used||
|D 8267|Not used||
|D 8268|Error status||
|D 8269|Model code: K3|Model code: K4|

**200**

<!-- page: 207 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

Appendix A: Special Device List

_Appendix A-4 Analog special adapters [M8280 to M8289 and D8280 to D8289]_

**Appendix A-4** **Analog special adapters [M8280 to M8289 and D8280 to D8289]**

When analog special adapters are connected, operations and functions are assigned to the devices shown in
the tables below.
Devices which cannot be written are shaded in "Operation and function" column.

 **For details, refer to the Analog Control Edition.**

**Appendix A-4-1** **Special auxiliary relays (M8280 to M8289)**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|Number|Operation and function|||
|---|---|---|---|
|**Number**|**FX3U-4AD-ADP**|**FX3U-4DA-ADP**|**FX3U-3A-ADP**|
|M 8280|Input mode switching Ch1|Output mode switching Ch1|Input mode switching Ch1|
|M 8281|Input mode switching Ch2|Output mode switching Ch2|Input mode switching Ch2|
|M 8282|Input mode switching Ch3|Output mode switching Ch3|Output mode switching|
|M 8283|Input mode switching Ch4|Output mode switching Ch4|Not used|
|M 8284|Not used|Output hold mode cancel Ch1|Not used|
|M 8285|Not used|Output hold mode cancel Ch2|Not used|
|M 8286|Not used|Output hold mode cancel Ch3|Output hold mode cancel|
|M 8287|Not used|Output hold mode cancel Ch4|Sets whether or not input<br>channel 1 is used.|
|M 8288|Not used||Sets whether or not input<br>channel 2 is used.|
|M 8289|Not used||Sets whether or not output<br>channel is used.|

|Number|Operation and function|||
|---|---|---|---|
|**Number**|**FX3U-4AD-PT(W)-ADP**|**FX3U-4AD-TC-ADP**|**FX3U-4AD-PNK-ADP**|
|M 8280|Temperature unit selection|||
|M 8281|Not used|Type-K/-J switching|Input sensor selection|
|M 8282|Not used|||
|M 8283|Not used|||
|M 8284|Not used|||
|M 8285|Not used|||
|M 8286|Not used|||
|M 8287|Not used|||
|M 8288|Not used|||
|M 8289|Not used|||

**201**

<!-- page: 208 -->
FX3S Series Programmable Controllers Appendix A: Special Device List
User's Manual - Hardware Edition _Appendix A-4 Analog special adapters [M8280 to M8289 and D8280 to D8289]_

**Appendix A-4-2** **Special data registers (D8280 to D8289)**

||Operation and function|
|---|---|
|**FX3U-4AD-ADP**|**FX3U-4DA-ADP**|
|Input data Ch1|Output data Ch1|
|Input data Ch2|Output data Ch2|
|Input data Ch3|Output data Ch3|
|Input data Ch4|Output data Ch4|
|Averaging time for Ch1<br>(1 to 4095)|Not used|
|Averaging time for Ch2<br>(1 to 4095)|Not used|
|Averaging time for Ch3<br>(1 to 4095)|Not used|
|Averaging time for Ch4<br>(1 to 4095)|Not used|
|Error status||
|Model code: K1|Model code: K2|

|Number|Operation and function|||
|---|---|---|---|
|**Number**|**FX3U-4AD-PT(W)-ADP**|**FX3U-4AD-TC-ADP**|**FX3U-4AD-PNK-ADP**|
|D 8280|Ch1 temperature<br>measurement data|||
|D 8281|Ch2 temperature<br>measurement data|||
|D 8282|Ch3 temperature<br>measurement data|||
|D 8283|Ch4 temperature<br>measurement data|||
|D 8284|Averaging time for Ch1<br>(1 to 4095)|||
|D 8285|Averaging time for Ch2<br>(1 to 4095)|||
|D 8286|Averaging time for Ch3<br>(1 to 4095)|||
|D 8287|Averaging time for Ch4<br>(1 to 4095)|||
|D 8288|Error status|||
|D 8289|Model code:<br>PT: K20<br>PTW: K21|Model code: K10|Model code: K11|

**202**

<!-- page: 209 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

#### **Appendix B: Instruction List**

**Appendix B-1** **Basic Instructions**

**Contact Instruction**

|LD|Initial logical operation contact type NO (normally open)|
|---|---|
|LDI|Initial logical operation contact type NC (normally closed)|
|LDP|Initial logical operation of Rising edge pulse|
|LDF|Initial logical operation of Falling/trailing edge pulse|
|AND|Serial connection of NO (normally open) contacts|
|ANI|Serial connection of NC (normally closed) contacts|
|ANDP|Serial connection of Rising edge pulse|
|ANDF|Serial connection of Falling/trailing edge pulse|
|OR|Parallel connection of NO (normally open) contacts|
|ORI|Parallel connection of NC (normally closed) contacts|
|ORP|Parallel connection of Rising edge pulse|
|ORF|Parallel connection of Falling/trailing edge pulse|

**Connection Instruction**

|ANB|Serial connection of multiple parallel circuits|
|---|---|
|ORB|Parallel connection of multiple contact circuits|
|MPS|Stores the current result of the internal PLC operations|
|MRD|Reads the current result of the internal PLC operations|
|MPP|Pops (recalls and removes) the currently stored result|
|INV|Invert the current result of the internal PLC operations|
|MEP|Conversion of operation result to leading edge pulse|
|MEF|Conversion of operation result to trailing edge pulse|

**Appendix B-2** **Step Ladder Instructions**

Appendix B: Instruction List

_Appendix B-1 Basic Instructions_

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

|Mnemonic|Function|
|---|---|
|STL|Starts step ladder|
|RET|Completes step ladder|

**203**

<!-- page: 210 -->
FX3S Series Programmable Controllers Appendix B: Instruction List
User's Manual - Hardware Edition _Appendix B-3 Applied Instructions ... in Ascending Order of FNC Number_

**Appendix B-3** **Applied Instructions ... in Ascending Order of FNC Number**

**Program Flow**

|00|CJ|Conditional Jump|
|---|---|---|
|01|CALL|Call Subroutine|
|02|SRET|Subroutine Return|
|03|IRET|Interrupt Return|
|04|EI|Enable Interrupt|
|05|DI|Disable Interrupt|
|06|FEND|Main Routine Program End|
|07|WDT|Watchdog Timer Refresh|
|08|FOR|Start a FOR/NEXT Loop|
|09|NEXT|End a FOR/NEXT Loop|

**Move and Compare**

|10|CMP|Compare|
|---|---|---|
|11|ZCP|Zone Compare|
|12|MOV|Move|
|13|SMOV|Shift Move|
|14|CML|Complement|
|15|BMOV|Block Move|
|16|FMOV|Fill Move|
|17|-||
|18|BCD|Conversion to Binary Coded Decimal|
|19|BIN|Conversion to Binary|

**Arithmetic and Logical Operation**

|20|ADD|Addition|
|---|---|---|
|21|SUB|Subtraction|
|22|MUL|Multiplication|
|23|DIV|Division|
|24|INC|Increment|
|25|DEC|Decrement|
|26|WAND|Logical Word AND|
|27|WOR|Logical Word OR|
|28|WXOR|Logical Exclusive OR|
|29|-||

**Rotation and Shift Operation**

|30|ROR|Rotation Right|
|---|---|---|
|31|ROL|Rotation Left|
|32|-||
|33|-||
|34|SFTR|Bit Shift Right|
|35|SFTL|Bit Shift Left|
|36|WSFR|Word Shift Right|
|37|WSFL|Word Shift Left|
|38|SFWR|Shift Write [FIFO/FILO Control]|
|39|SFRD|Shift Read [FIFO Control]|

**204**

**Data Operation**

|40|ZRST|Zone Reset|
|---|---|---|
|41|DECO|Decode|
|42|ENCO|Encode|
|43|SUM|Sum of Active Bits|
|44|BON|Check Specified Bit Status|
|45|MEAN|Mean|
|46|-||
|47|-||
|48|-||
|49|FLT|Conversion to Floating Point|

**High Speed Processing**

|50|REF|Refresh|
|---|---|---|
|51|-||
|52|MTR|Input Matrix|
|53|HSCS|High Speed Counter Set|
|54|HSCR|High Speed Counter Reset|
|55|HSZ|High Speed Counter Zone Compare|
|56|SPD|Speed Detection|
|57|PLSY|Pulse Y Output|
|58|PWM|Pulse Width Modulation|
|59|PLSR|Acceleration/Deceleration Setup|

**Handy Instruction**

|60|IST|Initial State|
|---|---|---|
|61|SER|Search a Data Stack|
|62|ABSD|Absolute Drum Sequencer|
|63|INCD|Incremental Drum Sequencer|
|64|-||
|65|-||
|66|ALT|Alternate State|
|67|RAMP|Ramp Variable Value|
|68|-||
|69|-||

**External FX I/O Device**

|70|-||
|---|---|---|
|71|-||
|72|DSW|Digital Switch (Thumbwheel Input)|
|73|-||
|74|SEGL|Seven Segment With Latch|
|75|-||
|76|-||
|77|-||
|78|-||
|79|-||

<!-- page: 211 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

**External FX Device**

|80|RS|Serial Communication|
|---|---|---|
|81|PRUN|Parallel Run (Octal Mode)|
|82|ASCI|Hexadecimal to ASCII Conversion|
|83|HEX|ASCII to Hexadecimal Conversion|
|84|CCD|Check Code|
|85|VRRD|Volume read|
|86|VRSC|Volume scale|
|87|RS2|Serial Communication 2|
|88|PID|PID Control Loop|
|89|-||

**Floating Point**

|110|ECMP|Floating Point Compare|
|---|---|---|
|111|-||
|112|EMOV|Floating Point Move|
|113 to 119|-||
|120|EADD|Floating Point Addition|
|121|ESUB|Floating Point Subtraction|
|122|EMUL|Floating Point Multiplication|
|123|EDIV|Floating Point Division|
|124|-||
|125|-||
|126|-||
|127|ESQR|Floating Point Square Root|
|128|-||
|129|INT|Floating Point to Integer Conversion|

**Positioning Control**

|150|DSZR|DOG Search Zero Return|
|---|---|---|
|151|-||
|152|-||
|153|-||
|154|-||
|155|ABS|Absolute Current Value Read|
|156|ZRN|Zero Return|
|157|PLSV|Variable Speed Pulse Output|
|158|DRVI|Drive to Increment|
|159|DRVA|Drive to Absolute|

**Real Time Clock Control**

|170|GRY|Decimal to Gray Code Conversion|
|---|---|---|
|171|GBIN|Gray Code to Decimal Conversion|
|172|-||
|173|-||
|174|-||
|175|-||
|176|-||
|177|-||
|178|-||
|179|-||

|220 to 223|-||
|---|---|---|
|224|LD=|Load Compare<br>=<br>S1<br>S2|
|225|LD>|Load Compare<br>><br>S1<br>S2|
|226|LD<|Load Compare<br><<br>S1<br>S2|
|227|-||
|228|LD<>|Load Compare<br>≠<br>S1<br>S2|
|229|LD<=|Load Compare<br>S1<br>S2|
|230|LD>=|Load Compare<br>S1<br>S2|
|231|-||
|232|AND=|AND Compare<br>=<br>S1<br>S2|
|233|AND>|AND Compare<br>><br>S1<br>S2|
|234|AND<|AND Compare<br><<br>S1<br>S2|
|235|-||
|236|AND<>|AND Compare<br>≠<br>S1<br>S2|
|237|AND<=|AND Compare<br>S1<br>S2|
|238|AND>=|AND Compare<br>S1<br>S2|
|239|-||
|240|OR=|OR Compare<br>=<br>S1<br>S2|
|241|OR>|OR Compare<br>><br>S1<br>S2|
|242|OR<|OR Compare<br><<br>S1<br>S2|
|243|-||
|244|OR<>|OR Compare<br>≠<br>S1<br>S2|
|245|OR<=|OR Compare<br>S1<br>S2|
|246|OR>=|OR Compare<br>S1<br>S2|
|247 to 249|-||

Appendix B: Instruction List

_Appendix B-3 Applied Instructions ... in Ascending Order of FNC Number_

**External Device**

**Data Comparison**

#### **11** **12** **13** **14** **15** **16** **17** **A** **B** **C**

**External Device Communication**

|160|TCMP|RTC Data Compare|
|---|---|---|
|161|TZCP|RTC Data Zone Compare|
|162|TADD|RTC Data Addition|
|163|TSUB|RTC Data Subtraction|
|164<br>|-<br>||
|165<br>|-<br>||
|166|TRD|Read RTC data|
|167|TWR|Set RTC data|
|168|-||
|169|HOUR|Hour Meter|

|270|IVCK|Inverter Status Check|
|---|---|---|
|271|IVDR|Inverter Drive|
|272|IVRD|Inverter Parameter Read|
|273|IVWR|Inverter Parameter Write|
|274|-||
|275|IVMC|Inverter Multi Command|
|276|ADPRW|MODBUS Read/Write|

**205**

<!-- page: 212 -->
FX3S Series Programmable Controllers Appendix B: Instruction List
User's Manual - Hardware Edition _Appendix B-3 Applied Instructions ... in Ascending Order of FNC Number_

**MEMO**

**206**

<!-- page: 213 -->
207
11
Built-in Analog
12
Output Wiring
13
Wiring for
Various Uses
14
Test Run,
Maintenance,
Troubleshooting
15
Other Extension
Units and
Options
16
Display Module
(FX3S-5DM)
17
Memory
Cassette
A
Special Devices
(M8000-, D8000-)
B
Instruction List
C
Discontinued
models
Appendix C: Discontinued models
FX3S Series Programmable Controllers
User's Manual - Hardware Edition

Appendix C: Discontinued models
The table below lists the discontinued MELSEC-F Series PLC models and programming tools described in
this manual.
Discontinued model
Production stop date
Repair acceptance period
FX3U-232ADP
September 30, 2013
Until September 30, 2020
FX3U-485ADP
FX-10P(-E)
June 30, 2008
Until June 30, 2015

<!-- page: 214 -->
FX3S Series Programmable Controllers Appendix C: Discontinued models
User's Manual - Hardware Edition

**MEMO**

**208**

<!-- page: 215 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Warranty_

#### **Warranty**

Please confirm the following product warranty details before using this product.
**1. Gratis Warranty Term and Gratis Warranty Range** **2.**
If any faults or defects (hereinafter "Failure") found to be the
responsibility of Mitsubishi occurs during use of the product (1)
within the gratis warranty term, the product shall be repaired
at no cost via the sales representative or Mitsubishi Service
Company. However, if repairs are required onsite at
domestic or overseas location, expenses to send an
engineer will be solely at the customer's discretion.

(2)

Mitsubishi shall not be held responsible for any
re-commissioning, maintenance, or testing on-site that
involves replacement of the failed module. **3.**

**2.** **Onerous repair term after discontinuation of**
**production**

(1)

Mitsubishi shall accept onerous product repairs for
seven (7) years after production of the product is
discontinued.
Discontinuation of production shall be notified with
Mitsubishi Technical Bulletins, etc.

(2) Product supply (including repair parts) is not available
after production is discontinued.

**3.** **Overseas service**

**[Gratis Warranty Term]**
The gratis warranty term of the product shall be for one year
after the date of purchase or delivery to a designated place.
Note that after manufacture and shipment from Mitsubishi,
the maximum distribution period shall be six (6) months, and
the longest gratis warranty term after manufacturing shall be
eighteen (18) months. The gratis warranty term of repair
parts shall not exceed the gratis warranty term before
repairs.

**[Gratis Warranty Range]**
(1) The range shall be limited to normal use within the usage

state, usage methods and usage environment, etc.,
which follow the conditions and precautions, etc., given
in the instruction manual, user's manual and caution
labels on the product.
(2) Even within the gratis warranty term, repairs shall be
charged for in the following cases.

Overseas, repairs shall be accepted by Mitsubishi's local
overseas FA Center. Note that the repair conditions at each
FA Center may differ.

**4.** **Exclusion of loss in opportunity and secondary**
**loss from warranty liability**

Regardless of the gratis warranty term, Mitsubishi shall not
be liable for compensation to:

(1) Damages caused by any cause found not to be the
responsibility of Mitsubishi.

(2) Loss in opportunity, lost profits incurred to the user by
Failures of Mitsubishi products.

(3)

Special damages and secondary damages whether
foreseeable or not, compensation for accidents, and
compensation for damages to products other than
Mitsubishi products.

1.

Failure occurring from inappropriate storage or
handling, carelessness or negligence by the user.
Failure caused by the user's hardware or software
design.

(4) Replacement by the user, maintenance of on-site
equipment, start-up test run and other tasks.

**5.** **Changes in product specifications**

The specifications given in the catalogs, manuals or technical
documents are subject to change without prior notice.

**6.** **Product application**

2. Failure caused by unapproved modifications, etc., to
the product by the user.

In using the Mitsubishi MELSEC programmable logic
controller, the usage conditions shall be that the
application will not lead to a major accident even if any
problem or fault should occur in the programmable logic
controller device, and that backup and fail-safe functions
are systematically provided outside of the device for any
problem or fault.

The Mitsubishi programmable logic controller has been
designed and manufactured for applications in general
industries, etc. Thus, applications in which the public could
be affected such as in nuclear power plants and other
power plants operated by respective power companies,
and applications in which a special quality assurance
system is required, such as for Railway companies or
Public service purposes shall be excluded from the
programmable logic controller applications.
In addition, applications in which human life or property
that could be greatly affected, such as in aircraft, medical
applications, incineration and fuel devices, manned
transportation, equipment for recreation and amusement,
and safety devices, shall also be excluded from the
programmable logic controller range of applications.
However, in certain cases, some applications may be
possible, providing the user consults their local Mitsubishi
representative outlining the special requirements of the
project, and providing that all parties concerned agree to
the special circumstances, solely at the users discretion.

Mitsubishi shall have no responsibility or liability for any
problems involving programmable controller trouble and
system trouble caused by DoS attacks, unauthorized
access, computer viruses, and other cyberattacks.

**209**

3.

4.

When the Mitsubishi product is assembled into a
user's device, Failure that could have been avoided
if functions or structures, judged as necessary in the
legal safety measures the user's device is subject to
or as necessary by industry standards, had been
provided.

Failure that could have been avoided if consumable
parts (battery, backlight, fuse, etc.) designated in the
instruction manual had been correctly serviced or
replaced.

5. Relay failure or output contact failure caused by
usage beyond the specified Life of contact (cycles).

6.

7.

Failure caused by external irresistible forces such as
fires or abnormal voltages, and failure caused by
force majeure such as earthquakes, lightning, wind
and water damage.

Failure caused by reasons unpredictable by
scientific technology standards at time of shipment
from Mitsubishi.

(1)

(2)

(3)

8. Any other failure found not to be the responsibility of
Mitsubishi or that admitted not to be so by the user.

<!-- page: 216 -->
FX3S Series Programmable Controllers
User's Manual - Hardware Edition _Revised History_

#### **Revised History**

|Date|Revision|Description|
|---|---|---|
|5/2013|A|First Edition|
|9/2013|B|•<br>The following products are added:<br>-<br>Main unit of the built-in analog input<br>FX3S-30MR/ES-2AD, FX3S-30MT/ES-2AD, FX3S-30MT/ESS-2AD<br>-<br>Main unit of DC power supply type<br>FX3S-10MR/DS, FX3S-14MR/DS, FX3S-20MR/DS, FX3S-30MR/DS,<br>FX3S-10MT/DS, FX3S-14MT/DS, FX3S-20MT/DS, FX3S-30MT/DS,<br>FX3S-10MT/DSS, FX3S-14MT/DSS, FX3S-20MT/DSS, FX3S-30MT/DSS<br>-<br>Expansion board<br>FX3G-4EX-BD, FX3G-2EYT-BD, FX3G-485-BD-RJ<br>•<br>Ver. 1.10 is supported.<br>-<br>Supports FX3G-4EX-BD<br>-<br>Supports FX3G-2EYT-BD<br>•<br>Errors are corrected.|
|10/2014|C|•<br>The following products are added:<br>-<br>Display module<br>FX3S-5DM<br>•<br>Ver. 1.20 is supported.<br>-<br>Supports the display module function.<br>-<br>Special data register of display module is added. (Appendix A)<br>•<br>Errors are corrected.|
|4/2015|D|•<br>A part of the cover design is changed.|
|2/2018|E|•<br>The contents of standards are changed.|
|4/2021|F|•<br>Precautions for product security are added.<br>•<br>Precaution for file register (D) usage. (Section 17.8)|
|12/2021|G|•<br>Compliance with UKCA marking is added.|

Japanese manual number: JY997D48501G

**210**

JY997D48601G

<!-- page: 217 -->


<!-- page: 218 -->
###### **FX3S SERIES PROGRAMMABLE CONTROLLERS** **USER'S MANUAL** **Hardware Edition**

HEAD OFFICE: TOKYO BUILDING, 2-7-3 MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310, JAPAN

|MODEL|FX3S-HW-E|
|---|---|
|MODEL CODE|09R535|

JY997D48601G
(MEE)

Effective December 2021
Specifications are subject to change without notice.
