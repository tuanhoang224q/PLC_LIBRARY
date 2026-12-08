---
doc_id: ca75ee5fff0d
source: 00_raw/09_PANASONIC/mn_fp0r_hardware_pid_en_2e33ef7f2724.pdf
pages: 348
---

<!-- page: 1 -->


<!-- page: 2 -->
# **Safety Precautions**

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

# **Copyright / Trademarks**

-This manual and its contents are copyrighted.
-You may not copy this manual, in whole or part, without written consent of Panasonic
Industrial Devices SUNX Co., Ltd.
-Windows is a registered trademark of Microsoft Corporation in the United States and other
countries.
-All other company names and product names are trademarks or registered trademarks of
their respective owners.

PLC_ORG

<!-- page: 3 -->
**Table of Contents**

Before You Start
Programming Tool Restrictions
When Using FP0 Programs
#### **1. Functions and Restrictions of the Unit ................................ 1-1**

1.1 Unit Types .................................................................................................. 1-2
1.2 Restrictions on Unit Combination .............................................................. 1-7
1.3 Programming Tools ................................................................................... 1-8
#### **2. Specifications and Functions of Control Unit .................... 2-1**

2.1 Part Names and Functions ........................................................................ 2-2
2.2 Input and Output Specifications ................................................................. 2-4
2.3 Terminal layout diagrams .......................................................................... 2-7
2.4 Functions of T32 Control Unit .................................................................. 2-10
#### **3. Expansion ............................................................................... 3-1**

3.1 Expansion Method ..................................................................................... 3-2
3.2 Part Names and Functions ........................................................................ 3-3
3.3 Input and Output Specifications ................................................................. 3-4
3.4 Terminal layout diagram ............................................................................ 3-7
#### **4. I/O Allocation .......................................................................... 4-1**

4.1 I/O Allocation ............................................................................................. 4-2
4.2 I/O Allocation for FP0R Control Unit .......................................................... 4-3
4.3 I/O Numbers of FP0/FP0R Expansion Unit ............................................... 4-4
#### **5. Installation and Wiring ........................................................... 5-1**

5.1 Installation .................................................................................................. 5-2
5.2 Wiring of Power Supply ............................................................................. 5-6
5.3 Wiring of Input and Output ......................................................................... 5-8
5.4 Wiring of MIL Connector Type ................................................................. 5-11
5.5 Wiring of Terminal Block Type ................................................................. 5-13
5.6 Wiring of Molex Connector Type ............................................................. 5-15
5.7 Wiring of COM Port .................................................................................. 5-16
5.8 Safety Measures ...................................................................................... 5-20
#### **6. Preparation of USB Port ........................................................ 6-1**

6.1 USB Connection ........................................................................................ 6-2
#### **7. Communication ...................................................................... 7-1**

7.1 Functions and Types ................................................................................. 7-2
7.2 Communicaton Port Type .......................................................................... 7-4
7.3 Communication Specifications ................................................................... 7-5
7.4 Computer Link ........................................................................................... 7-7
7.5 General-purpose Serial Communication .................................................. 7-18
7.6 PC(PLC) link Function ............................................................................. 7-34
7.7 MODBUS RTU Communication ............................................................... 7-49

i

<!-- page: 4 -->
#### **8. High-speed Counter, Pulse Output and PWM Output** **Functions ................................................................................... 8-1**

8.1 Overview of Each Functions ...................................................................... 8-3
8.2 Function Specifications and Restricted Items ........................................... 8-5
8.3 High-speed Counter Function ................................................................. 8-10
8.4 Pulse Output Function ............................................................................. 8-20
8.5 PWM Output Function ............................................................................. 8-58
#### **9. Security Functions ................................................................ 9-1**

9.1 Password Protect Function ....................................................................... 9-2
9.2 Upload Protection ...................................................................................... 9-8
9.3 Setting Function for FP Memory Loader ................................................... 9-9
9.4 Table of Security Settings/Cancel ........................................................... 9-12
#### **10. Other Functions ................................................................. 10-1**

10.1 P13 (PICWT) Instruction ....................................................................... 10-2
10.2 Sampling Trance Function .................................................................... 10-3
10.3 Time Constant Processing .................................................................... 10-6
#### **11. Self-Diagnostic and Troubleshooting .............................. 11-1**

11.1 Self-Diagnostic function ......................................................................... 11-2
11.2 Troubleshooting ..................................................................................... 11-3
11.3 Operation Errors .................................................................................... 11-9
#### **12. Precautions During Programming .................................... 12-1**

12.1 Use of Duplicated Output ...................................................................... 12-2
12.2 Handling Index Registers ...................................................................... 12-4
12.3 Instructions of Leading Edge Detection Method .................................... 12-6
12.4 Precautions for Programming ................................................................ 12-9
12.5 Rewrite Function During RUN ............................................................. 12-10
12.6 Processing During Forced Input and Output ....................................... 12-15
#### **13. Specifications ..................................................................... 13-1**

13.1 Table of Specifications .......................................................................... 13-2
13.2 I/O Number Allocation ........................................................................... 13-8
13.3 Relays, Memory Areas and Constants ................................................ 13-10
13.4 Power Supply Unit and I/O Link Unit Specifications ............................ 13-11
#### **14. Dimensions and Others ..................................................... 14-1**

14.1 Dimensions ............................................................................................ 14-2
14.2 Cable/Adapter Specifications ................................................................ 14-7

ii

<!-- page: 5 -->
#### **15. Appendix ............................................................................. 15-1**

15.1 System Registers/Special Internal Relays/Special Data Registers ...... 15-2
15.2 Table of Basic Instructions .................................................................. 15-39
15.3 Table of High-level Instructions .......................................................... 15-47
15.4 Table of Error codes ........................................................................... 15-67
15.5 MEWTOCOL-COM Communication Commands ................................ 15-80
15.6 Hexadecimal/Binary/BCD ................................................................... 15-81
15.7 ASCII Codes ....................................................................................... 15-82

iii

<!-- page: 6 -->
iv

<!-- page: 7 -->
## **Before You Start**

**Operating environment (Use the unit within the range of the general specifications when**
**installing)**

- Ambient temperature: 0 to +55°C

- Ambient humidity: 10 to 95 % RH (at 25 °C, non-condensing)

- For use in pollution Degree 2 environment.

- Do not use the unit in the following environments.

- Direct sunlight

- Sudden temperature changes causing condensation.

- Inflammable or corrosive gas.

- Excessive airborne dust, metal particles or saline matter.

- Benzine, paint thinner, alcohol or other organic solvents or strong alkaline solutions such as ammonia

or caustic soda.

- Direct vibration, shock or direct drop of water.

- Influence from power transmission lines, high voltage equipment, power cables, power equipment,

radio transmitters, or any other equipment that would generate high switching surges.(100 mm or more)
**Static electricity**

- Do not touch connector pins directly to prevent static electricity from causing damage.

- Always rid yourself of any static electricity before handling this product.
**Power supply**

- Use a power supply wire that is twisted.

- The unit has sufficient noise immunity against the noise generated on the power line. However, it is

recommended to take measures for reducing noise such as using an isolating transformer before
supplying the power.

- Allocate an independent wiring for each power supplying line, input/output device and operating device.

- If using a power supply without a protective circuit, power should be supplied through a protective

element such as fuse. If an incorrect voltage is directly applied, the internal circuit may be damaged or
destroyed.

- Be sure to supply power to a control and an expansion unit from a single power supply. Turning on/off

of the power of all the units must be conducted simultaneously.
**Power supply sequence**

- Have the power supply sequence such that the power supply of the control unit turns off before the

power supply for input and output. If the input/output power supply is turned off before the control unit,
or if the control unit is not shut off momentarily, the controller detects change of input level, and might
conduct an unexpected operation.
**Before turning on the power**
When turning on the power for the first time, be sure to take the precautions given below.

- When performing installation, check to make sure that there are no scraps of wiring, particularly

conductive fragments, adhering to the unit.

- Verify that the power supply wiring, I/O wiring, and power supply voltage are all correct.

- Sufficiently tighten the installation screws and terminal screws.

- Set the mode selector to PROG. mode.
**Before entering a program**
Be sure to perform a program clear operation before entering a program. Refer to the respective tool
software manuals for the details of the operation procedure. (Tool software: FPWIN Pro, FPWIN GR)
**Request concerning program storage**
To prevent the accidental loss of programs, the user should consider the following measures.

**- Drafting of documents**
To avoid accidentally losing programs, destroying files, or overwriting the contents of files, documents
should be printed out and then saved.

**- Specifying the password carefully.**
The password setting is designed to avoid programs being accidentally overwritten. If the password is
forgotten, however, it will be impossible to overwrite the program even if you want to. Also, if a password
is forcibly bypassed, the program is deleted. When specifying the password, note it in the specifications
manual or in another safe location in case it is forgotten at some point.

v

<!-- page: 8 -->
## **Programming Tool Restrictions**

**Restrictions on usable programming tools depending on the units.**

|Type of programming tool||Type of unit|
|---|---|---|
|<br>Windows software|FPWIN GR Ver.2|<br>Used<br>(Ver.2.80 or later)|
|<br>Windows software|FPWIN GR Ver.1|Not used|
|Windows software<br>Conforms to IEC61131-3|FPWIN Pro Ver.6|Used<br>(Ver.6.10 or later)|
|<br>Handy programming unit<br>(Discontinued product)|AFP1113V2<br>AFP1114V2|<br>Not used|
|<br>Handy programming unit<br>(Discontinued product)|<br>AFP1113<br>AFP1114|Not used|
|<br>Handy programming unit<br>(Discontinued product)|<br>AFP1111A<br>AFP1112A<br>AFP1111<br>AFP1112|Not used|
|FP memory loader|<br>AFP8670<br>AFP8671|Used<br>(Ver.2.0 or later)|

**Note:**

- In case of using FPWIN GR Ver.1, please purchase upgrade model FPWIN GR Ver.2.

- FPWIN GR Ver.2 can be upgraded free of charge at our web site.

- FPWIN Pro Ver.6 can be upgraded free of charge at our web site.

- The handy programming unit cannot be used.

Do not download any programs for other units such as FP1 to the FP0R using the handy programming
unit.

[http://industrial.panasonic.com/ac/e/dl_center/software/](http://industrial.panasonic.com/ac/e/dl_center/software/)

vi

<!-- page: 9 -->
## **When Using FP0 Programs**

The programs used on the existing FP0 can be used on the FP0R in the following 2 cases.

**1. Using the programs in the FP0R specifications.**
It enables to make maximum use of the performance and functions of the FP0R.

**2. Using the programs in the same specifications as the FP0.**
It enables to execute the programs in the same specifications as the FP0 (FP0 compatibility mode).

The points to take care when using the FP0 programs on the FP0R are described below in the above 2
cases.

- When using the programs in the FP0R specifications

- When using the programs in the same specifications as the FP0

**When using the programs in the FP0R specifications.**
As the FP0 programs cannot be used as they are, it is required to change the following 3 items for the
FP0 programs before downloading the programs into the FP0R.

**1. Change in the model setting**
Change the model for the FP0 programs to the one for the FP0R with a tool software.

**2. Resetting of system registers**
As the system registers will be initialized once the model setting is changed, reset the system registers if
necessary.

**3. Modification of the programs**
Depending on programs, they should be changed according to the specifications of FP0R.

vii

<!-- page: 10 -->
|Change in<br>data areas|As the size of the data area and the settings of hold and non-hold areas changes,<br>check if the address of the used data memory is correct. The area that has been used<br>as a hold area might be a non-hold area.|
|---|---|
|<br>**Change in**<br>**supported**<br>**instructions**<br>|<br>The following instructions that are supported on the FP0 cannot be used. Replace<br>them with the instructions for the FP0R based on the following description.<br> <br>[FP0]<br>F144(TRNS) instruction<br>F168(SPD1) instruction<br>F169(PLS) instruction<br>F170(PWM) instruction<br>       [FP0R]<br>→    F159(MTRN) instruction<br>→    F171(SPDH), F177(HOME) instructions<br>→    F172 (PLSH) instruction<br>→    F173(PWMH) instruction<br> <br>As for the following instructions, the specifications change. Modify the programs in<br>accordance with the specifications after the change.<br> <br>[FP0]<br>F12(ICRD) instruction<br>   Unit of read: 64 words<br>P13(PICWT) instruction<br>   Unit of write: 64 words<br> <br>[FP0R]<br> <br>→    Unit of read: 2048 words<br> <br>→    Unit of write: 2048 words|
|**Change in**<br>**special**<br>**internal**<br>**relays**<br>|<br> <br>The addresses of the following special internal relays are changed.<br> <br>High-speed counter control flag<br>[FP0]<br>R903A: For CH0<br>R903B: For CH1<br>R903C: For CH2<br>R903D: For CH3<br> <br>    [FP0R]<br>→ R9110 : For CH0<br>→ R9111 : For CH1<br>→ R9112 : For CH2<br>→ R9113 : For CH3|
|**Change in**<br>**special data**<br>**registers**<br>|<br> <br>The contents of the following special data registers are changed.<br> <br>[FP0]<br>DT9052(DT90052):<br>High-speed counter control flag<br>As each 4 bits of the control code for all<br>4 channels are allocated, write the<br>control code in the area of the<br>corresponding channel.<br>[FP0R]<br>DT90052:<br>High-speed counter control flag<br>As the areas to write the channel numbers<br>to be changed and the control codes are<br>separated, write the corresponding channel<br>numbers and control codes.<br> <br>The addresses of the following special data registers are changed.<br>Elapsed value of high-speed counter CH0 to CH3<br> [FP0]<br>DT9044(DT90044)-DT9045(DT90045)<br>DT9048(DT90048)-DT9049(DT90049)<br>DT9104(DT90104)-DT9105(DT90105)<br>DT9108(DT90108)-DT9109(DT90109)<br> [FP0R]<br>→DT90300-DT90301<br>→DT90304-DT90305<br>→DT90308-DT90309<br>→ DT90312-DT90313<br>Target value of high-speed counter CH0 to CH3<br> [FP0]<br>DT9046(DT90046)-DT9047(DT90047)<br>DT9050(DT90050)-DT9051(DT90051)<br>DT9106(DT90106)-DT9107(DT90107)<br>DT9110(DT90110)-DT9111(DT90111)<br>[FP0R]<br>→ DT90302-DT90303<br>→ DT90306-DT90307<br>→ DT90310-DT90311<br>→ DT90314-DT90315<br> <br>Note) The numbers in parentheses are for FP0-T32.|

viii

<!-- page: 11 -->
**When using the FP0R in the same specifications as FP0**
The FP0R supports an operation mode "FP0 compatibility mode". Using this mode enables to use the
programs of the FP0 as they are.
In the FP0 compatibility mode, the programs except some programs can operate with the same
specifications as the FP0.

**Note:**
The FP0 compatibility mode is not available for the F32 type.
The speed of arithmetic processing in the FP0 compatibility mode is the same as the FP0R, so the
timing for processing the program may differ from the original timing for the FP0 program.
If you want to execute the program in the condition close to the original timing, set a constant scan or
insert a program that does not affect the external operation to adjust the timing.

**How to use FP0 compatibility mode**
Download the programs uploaded from the FP0 or the programs that the model code is created as the
FP0, using an applicable programming tool for the FP0R A confirmation message will be shown on the
tool, and the mode will be automatically changed to the FP0 compatibility mode.

**Tools supporting FP0 compatibility mode**
FPWIN GR Ver. 2.80 or later/FPWIN Pro Ver.6.10 or later

**Restrictions on switching to FP0 compatibility mode**
For downloading the FP0 programs to the FP0R in the FP0 compatibility mode, the model setting for the
FP0 programs should match the model type of the FP0R as the table below.

|Model setting for FP0 program|Applicable FP0R model|
|---|---|
|<br>C10|<br>C10RM, C10RS, C10CRM, C10CRS|
|<br>C14|<br>C14RM, C14RS, C14CRM, C14CRS|
|<br>C16|<br>C16T, C16P, C16CT, C16CP|
|<br>C32|<br>C32T, C32P, C32CT, C32CP|
|<br>T32|<br>T32T, T32P, T32CT, T32CP|

ix

<!-- page: 12 -->
**Differences between the specifications of FP0 compatibility mode and FP0**
Basically, the FP0 programs do not need to be modified to activate the FP0 programs in the FP0
compatibility mode, however, as for the following items, the specifications are different. Check the
contents, and change the programs if necessary.

**1. P13(PICWT) instruction specifications - EEPROM(FROM) write instruction**
The execution time of this instruction differs. Depending on the number of write blocks, the execution
time may be longer or shorter.

|No. of write blocks (No. of words)|FP0|FP0 compatibility mode|
|---|---|---|
|<br>1 block (64 words)|<br>Approx. 5ms|<br>Approx. 100ms|
|<br>2 blocks (128 words)|<br>Approx. 10ms|<br>Approx. 100ms|
|<br>4 blocks (256 words)|<br>Approx. 20ms|<br>Approx. 100ms|
|<br>8 blocks (512 words)|<br>Approx. 40ms|<br>Approx. 100ms|
|<br>16 blocks (1024 words)|<br>Approx. 80ms|<br>Approx. 100ms|
|<br>32 blocks (2048 words)|<br>Approx. 160ms|<br>Approx. 100ms|
|<br>33 blocks (2112 words)|<br>Approx. 165ms|<br>Approx. 200ms|
|<br>41 blocks (2624 words)|<br>Approx. 205ms|<br>Approx. 200ms|
|<br>64 blocks (4096 words)|<br>Approx. 320ms|<br>Approx. 200ms|
|<br>96 blocks (6144 words)|<br>Approx. 480ms|<br>Approx. 300ms|
|<br>256 blocks (16320 words)|<br>Approx. 800ms||

**2. F170(PWM) instruction specifications - PWM output instruction**
The settable frequencies differ. Especially, the setting for the low frequency band cannot be specified.

|Setting|FP0||FP0 compatibility mode||
|---|---|---|---|---|
|<br>**Setting**|<br>**Frequency (Hz)**|<br>**Cycle (ms)**|<br>**Frequency (Hz)**|<br>**Cycle (ms)**|
|H11|<br>1000|<br>1.0|<br>1000|<br>1|
|<br>H12|<br>714|<br>1.4|<br>750|<br>1.3|
|<br>H13|<br>500|<br>2.0|<br>500|<br>2|
|<br>H14|<br>400|<br>2.5|<br>400|<br>2.5|
|<br>H15|<br>200|<br>5.0|<br>200|<br>5|
|<br>H16|<br>100|<br>10.0|<br>100|<br>10|
|<br>H0|<br>38|<br>26.3|<br>40|<br>25|
|<br>H1|<br>19|<br>52.6|<br>20|<br>50|
|<br>H2|<br>9.5|<br>105.3|<br>10|<br>100|
|<br>H3|<br>4.8|<br>208.3|<br>6|<br>166.7|
|<br>H4|<br>2.4|<br>416.7|<br> <br>Cannot specify<br>(Error occurs)||
|<br>H5|<br>1.2|<br>833.3|||
|<br>H6|<br>0.6|<br>1666.7|||
|<br>H7|<br>0.3|<br>3333.3|||
|<br>H8<br>|<br>0.15|<br>6666.7|||

x

<!-- page: 13 -->
**3. Data size of elapsed value and target value of pulse output and high-speed counter**
The data size is changed.
FP0: 24 bits
FP0 compatibility mode: 32 bits

**4. F144(TRNS) instruction specifications - Serial data communication**
The following 2 items in the specifications for sending data are changed.
1)Processing of starting data of send buffer
FP0: Stores the number of unsent bytes every one-byte transmission.
FP0 compatibility mode: Stores 0 after the completion of all data transmission.

2)Restriction on the number of sent bytes
FP0: No restriction
FP0 compatibility mode: 2048 bytes

**5. F169(PLS) instruction specifications - Pulse output (JOG operation)**
The following 2 items in the specifications are changed.
1)"Operation mode and direction output" setting process
FP0: "00: No counting mode" is selectable.
FP0 compatibility mode: "00: No counting mode" is not selectable.
Performs the same operation as the one when specifying "10: Incremental counting mode with not
direction output".

2)Pulse width specification
FP0: It is possible to set the fixed pulse width (80μs) or duty ratio.
FP0 compatibility mode: The settings are invalid and the duty ratio of pulse width is fixed at 25%.

**6. F168(SPD1) instruction specifications - Positioning control (Home return)**
The specifications during pulse output are changed.
FP0 : The elapsed value during home return is not fixed. It becomes zero when home return is done.
FP0 compatibility mode: The elapsed value is counted even during the home return operation. It
becomes zero when home return is done.

**7. Real number calculation process**
As the accuracy of real number calculation has been improved, the calculation result in the FP0
compatibility mode may differ from the result in the existing FP0 program.

**8. Process when a secondary battery is out of charge (T32 type only)**
If the secondary battery installed in the T32 type is out of charge, the next power-on process will be
different.
FP0: The value in the hold area of data memory will be unstable.
FP0 compatibility mode: The value in the hold area of data memory will be cleared to 0.

xi

<!-- page: 14 -->
xii

<!-- page: 15 -->
# **Chapter 1** **Functions and Restrictions of the Unit**

<!-- page: 16 -->
### **1.1 Unit Types**

**1.1.1 FP0R Control Units**

|Type|Progra<br>m<br>capacity|Specifications|||||COM<br>port|Product No.|
|---|---|---|---|---|---|---|---|---|
|**Type**|**Progra**<br>**m **<br>**capacity**|**No. of I/O**<br>**points**|<br>**Power**<br>**supply**<br>**voltage**|<br>**Input**|<br>**Output**|**Connecti**<br>**on type**<br>|||
|C10|16k<br>steps|10 points<br>(Input: 6 points/<br>Output: 4 points)|<br>24V<br>DC|24V DC<br>±common|Relay output:<br>2A|Terminal<br>block<br>|―|AFP0RC10RS|
|C10|16k<br>steps|10 points<br>(Input: 6 points/<br>Output: 4 points)|<br>24V<br>DC|24V DC<br>±common|Relay output:<br>2A|<br>Molex<br>connector|― <br>|AFP0RC10RM<br>|
|C10|16k<br>steps|10 points<br>(Input: 6 points/<br>Output: 4 points)|24V<br>DC|24V DC<br>±common|Relay output:<br>2A|<br>Terminal<br>block<br>|RS232C<br>|AFP0RC10CRS<br>|
|C10|16k<br>steps|10 points<br>(Input: 6 points/<br>Output: 4 points)|24V<br>DC|24V DC<br>±common|Relay output:<br>2A|<br>Terminal<br>block<br>|<br>RS485|<br>AFP0RC10MRS|
|C10|16k<br>steps|10 points<br>(Input: 6 points/<br>Output: 4 points)|24V<br>DC|24V DC<br>±common|Relay output:<br>2A|<br>Molex<br>connector<br>|<br>RS232C|<br>AFP0RC10CRM|
|C14|16k<br>steps|14 points<br>(Input: 8 points/<br>Output: 6 points)|24V<br>DC|24V DC<br>±common|Relay output:<br>2A|<br>Terminal<br>block<br>|―|AFP0RC14RS|
|C14|16k<br>steps|14 points<br>(Input: 8 points/<br>Output: 6 points)|24V<br>DC|24V DC<br>±common|Relay output:<br>2A|<br>Molex<br>connector|― <br>|AFP0RC14RM<br>|
|C14|16k<br>steps|14 points<br>(Input: 8 points/<br>Output: 6 points)|24V<br>DC|24V DC<br>±common|Relay output:<br>2A<br>|<br>Terminal<br>block<br>|RS232C<br>|AFP0RC14CRS<br>|
|C14|16k<br>steps|14 points<br>(Input: 8 points/<br>Output: 6 points)|24V<br>DC|24V DC<br>±common|Relay output:<br>2A<br>|<br>Terminal<br>block<br>|<br>RS485|<br>AFP0RC14MRS|
|C14|16k<br>steps|14 points<br>(Input: 8 points/<br>Output: 6 points)|24V<br>DC|24V DC<br>±common|Relay output:<br>2A<br>|<br>Molex<br>connector|<br>RS232C|<br>AFP0RC14CRM|
|C16|16k<br>steps|16 points (<br>(Input: 8 points/<br>Output: 8 points)|24V<br>DC|24V DC<br>±common|Transistor<br>output: (NPN)<br>0.2A<br>|<br>MIL<br>connector|―|AFP0RC16T|
|C16|16k<br>steps|16 points (<br>(Input: 8 points/<br>Output: 8 points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A<br>||―|AFP0RC16P|
|C16|16k<br>steps|16 points<br>(Input: 8 points/<br>Output: 8 points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.2A<br>|MIL<br>connector|RS232C|AFP0RC16CT|
|C16|16k<br>steps|16 points<br>(Input: 8 points/<br>Output: 8 points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A<br>||RS232C|AFP0RC16CP|
|C16|16k<br>steps|16 points<br>(Input: 8 points/<br>Output: 8 points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.2A<br>|MIL<br>connector|RS485|AFP0RC16MT|
|C16|16k<br>steps|16 points<br>(Input: 8 points/<br>Output: 8 points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A<br>||RS485|AFP0RC16MP|
|C32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.2A<br>|MIL<br>connector|―|AFP0RC32T|
|C32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A<br>||―|AFP0RC32P|
|C32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16 point)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.2A<br>|MIL<br>connector|RS232C|AFP0RC32CT|
|C32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16 point)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A<br>||RS232C|AFP0RC32CP|
|C32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16 point)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.2A<br>|MIL<br>connector|RS485|AFP0RC32MT|
|C32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16 point)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A||RS485|AFP0RC32MP|

1-2

<!-- page: 17 -->
|T32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|Transistor<br>output: (NPN)<br>0.2A|MIL<br>connector|RS232C|AFP0RT32CT|
|---|---|---|---|---|---|---|---|---|
|<br>T32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A<br>||RS232C|AFP0RT32CP|
|<br>T32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.2A<br>|MIL<br>connector|RS485|AFP0RT32MT|
|<br>T32|32k<br>steps|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A<br>||RS485|AFP0RT32MP|
|F32|32k<br>steps<br>|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.2A<br>|MIL<br>connector|RS232C|AFP0RF32CT|
|F32|32k<br>steps<br>|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A<br>||RS232C|AFP0RF32CP|
|F32|32k<br>steps<br>|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.2A<br>|MIL<br>connector|RS485|AFP0RF32MT|
|F32|32k<br>steps<br>|32 points<br>(Input: 16 points/<br>Output: 16<br>points)|24V<br>DC|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.2A||RS485|AFP0RF32MP|

1-3

<!-- page: 18 -->
|Product<br>name|Specifications|||||Product No.|
|---|---|---|---|---|---|---|
|<br>**Product**<br>**name**|**No. of I/O points**|**Power**<br>**supply**<br>**voltage**|<br>**Input**|<br>**Output**|**Connection**<br>**type**||
|FP0R-E8<br>Expansion<br>Unit|8 points<br>(Input: 8 points)|<br>-|24V DC<br>±common|-|MIL<br>connector|AFP0RE8X|
|FP0R-E8<br>Expansion<br>Unit|<br>8 points<br>(Input: 4 points,<br>Output: 4 points)|24V<br>DC|<br>24V DC<br>±common|Relay output:<br>2A|<br>Terminal<br>block|AFP0RE8RS|
|FP0R-E8<br>Expansion<br>Unit|<br>8 points<br>(Input: 4 points,<br>Output: 4 points)|24V<br>DC|<br>24V DC<br>±common|Relay output:<br>2A|<br>Molex<br>connector|AFP0RE8RM|
|FP0R-E8<br>Expansion<br>Unit|8 points<br>(Output: 8 points)|24V<br>DC|-|Relay output:<br>2A|<br>Terminal<br>block|AFP0RE8YRS|
|FP0R-E8<br>Expansion<br>Unit|<br>8 points<br>(Output: 8 points)|<br>-|-|<br>Transistor<br>output: (NPN)<br>0.3A|<br>MIL<br>connector|AFP0RE8YT|
|FP0R-E8<br>Expansion<br>Unit|8 points<br>(Output: 8 points)|-||<br>Transistor<br>output: (PNP)<br>0.3A|MIL<br>connector|AFP0RE8YP|
|FP0R-E16<br>Expansion<br>unit|16 points<br>(Input: 16 points)|-|24V DC<br>±common|<br>-|MIL<br>connector|AFP0RE16X|
|FP0R-E16<br>Expansion<br>unit|<br>16 points<br>(Input: 8 points,<br>Output: 8 points)|24V<br>DC|<br>24V DC<br>±common|Relay output:<br>2A|<br>Terminal<br>block|AFP0RE16RS|
|FP0R-E16<br>Expansion<br>unit|<br>16 points<br>(Input: 8 points,<br>Output: 8 points)|24V<br>DC|<br>24V DC<br>±common|Relay output:<br>2A|<br>Molex<br>connector|AFP0RE16RM|
|FP0R-E16<br>Expansion<br>unit|16 points<br>(Input: 8 points,<br>Output: 8 points)|-|24V DC<br>±common|Transistor<br>output: (NPN)<br>0.3A|<br>MIL<br>connector|AFP0RE16T|
|FP0R-E16<br>Expansion<br>unit|<br>16 points<br>(Input: 8 points,<br>Output: 8 points)|-|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.3A|MIL<br>connector|AFP0RE16P|
|FP0R-E16<br>Expansion<br>unit|<br>16 points<br>(Output: 16 points)|-||<br>Transistor<br>output: (NPN)<br>0.3A|MIL<br>connector|AFP0RE16YT|
|FP0R-E16<br>Expansion<br>unit|16 points<br>(Output: 16 points)|-||<br>Transistor<br>output: (PNP)<br>0.3A|MIL<br>connector|AFP0RE16YP|
|FP0R-E32<br>Expansion<br>unit<br>|32 points<br>(Input: 16 points,<br>Output: 16 points)|-|24V DC<br>±common|<br>Transistor<br>output: (NPN)<br>0.3A|MIL<br>connector|AFP0RE32T|
|FP0R-E32<br>Expansion<br>unit<br>|<br>32 points<br>(Input: 16 points,<br>Output: 16 points)|-|24V DC<br>±common|<br>Transistor<br>output: (PNP)<br>0.3A|MIL<br>connector|AFP0RE32P|

1-4

<!-- page: 19 -->
**1.1.2 Intelligent Units**

|Product name|Specifications|Part No.|Product<br>No.|Exclusive<br>manual|
|---|---|---|---|---|
|FP0 Analog I/O unit|<Input specifications><br>No. of channels: 2 channels<br>Input range: Voltage: 0 to 5 V,<br>-10~+10V (Resolution: 1/4000)<br>Current: 0 to 20 mA (Resolution: 1/4000)|FP0-A21|<br>AFP0480|<br>ARCT1F390|
|FP0 Analog I/O unit|<br><Output specifications><br>No. of channels: 1 channel<br>Output range: Voltage: -10 to +10 V (Resolution: 1/4000)<br>Current: 0 to 20 mA (Resolution: 1/4000)||||
|FP0 A/D Converter<br>unit|<br><Input specifications><br>No. of channels: 8 channels<br>Input range: Voltage: 0 to 5 V, -10 to +10V, -100 to 100 mV<br>(Resolution: 1/4000)<br>Current: 0 to 20 mA (Resolution: 1/4000)|FP0-A80|AFP0401|ARCT1F321|
|FP0 Thermocouple<br>unit|<br>K, J, T, R thermocouples, resolution: 0.1°C|FP0-TC4|AFP0420|ARCT1F366|
|FP0 Thermocouple<br>unit|<br>K, J, T, R thermocouples, resolution: 0.1°C|<br>FP0-TC8|<br>AFP0421||
|FP0 RTD<br>(Resistance-<br>temperature detector)<br>unit|<br>Pt100, Pt1000,Ni1000<br>Resolution: 0.1°C /0.01°C (Switch type)|<br>FP0-RTD6|<br>AFP0430|ARCT1F445|
|FP0 D/A Converter<br>unit|<Output specifications><br>No. of channels: 4 channels<br>Output range: (Voltage output type): -10 to +10 V<br>(Resolution: 1/4000)<br>(Current output type): 4 to 20 mA (Resolution: 1/4000)|FP0-A04V|AFP04121|ARCT1F382|
|FP0 D/A Converter<br>unit|<Output specifications><br>No. of channels: 4 channels<br>Output range: (Voltage output type): -10 to +10 V<br>(Resolution: 1/4000)<br>(Current output type): 4 to 20 mA (Resolution: 1/4000)|FP0-A04I|AFP04123||

**1.1.3 Link Units**

|Product name|Specifications|Power<br>supply<br>voltage|Part No.|Product<br>No.|Exclusive<br>manual|
|---|---|---|---|---|---|
|FP0 I/O Link Unit|This is a link unit designed to make the FP0R<br>function as a slave unit to MEWNET-F (remote<br>I/O system).|<br>24V DC|FP0-IOL|AFP0732|This manual|
|FP0 CC-Link<br>Slave unit|<br>This unit is for making the FP0R function as a<br>slave unit of the CC-Link.<br>Only one unit can be connected to the furthest<br>right edge of the FP0 expansion bus.<br>Note) Accuracy will change if an FP0<br>thermocouple unit is used at the same time.|24V DC|FP0-<br>CCLS|AFP07943|ARCT1F380|
|C-NET Adapter<br>S2 type<br>(for PLC side)|<br>This is an RS485 adapter designed to allow use<br>of the computer link function for connecting to a<br>host computer via C-NET. With PLC tool port<br>cable (30 cm). A power supply is not required.|-||AFP15402|ARCT1F96|
|C-NET Adapter<br>(for computer side)|<br>This is an RS485 adapter designed to allow use<br>of the computer link function for connecting to a<br>network-connected PLC via C-NET from a host<br>computer.|100 to<br>240V AC|-|AFP8536||
|C-NET Adapter<br>(for computer side)|<br>This is an RS485 adapter designed to allow use<br>of the computer link function for connecting to a<br>network-connected PLC via C-NET from a host<br>computer.|<br>24V DC|-|AFP8532||
|FP Web-Server2<br>unit|<br>Connected with FP series PLCs, it conducts Ethernet<br>communication, sends e-mail, and displays the PLC data on<br>HTML pages.||FP-<br>WEB2|AFP0611|ARCT1F446|

1-5

<!-- page: 20 -->
**1.1.4 Power Supply Unit**

|Product name|Specifications|Part No.|Product No.|
|---|---|---|---|
|<br>FP0 Power supply unit<br>|<br>Input voltage: 100 to 240 V AC Free input<br>Output capacity: 0.7A, 24 V DC|<br>FP0-PSA4|<br>AFP0634|

**1.1.5 Options**

|Product name||Specifications|||Product No.|
|---|---|---|---|---|---|
|<br>FP Memory loader||<br>Programming tool for copying programs written to<br>control unit|Data clear type||<br>AFP8670|
|<br>FP Memory loader||<br>Programming tool for copying programs written to<br>control unit|<br>Data hold type||<br>AFP8671|
|FP0<br>Mounting<br>plate|Slim type|<br>Mounting plate for mounting control unit or expansion unit on a panel<br>vertically.|||<br>AFP0803 (10-pack)|
|FP0<br>Mounting<br>plate|Flat type|<br>Mounting plate for mounting Control unit on a panel horizontally.|||AFP0804 (10-pack)|
|Wiring tools|<br>Terminal<br>screwdriver|<br>Required for connecting the terminal block (made by Phoenix Contact<br>Co.) supplied with the relay output terminal type.|||<br>AFP0806|
|Wiring tools|<br>Molex<br>connector<br>pressure<br>contact tool|<br>Required for connecting the connector supplied with the relay output type<br>Molex connector.  Equivalent to Molex Product No.: 57189-500.|||AFP0805|
|Wiring tools|<br>Multi-wire<br>connector<br>pressure<br>contact tool|Required for connecting the connector supplied with the transistor output<br>type.|||AXY52000FP|
|Options for<br>wiring<br>|<br>Relay<br>output<br>Molex type<br>I/O cable|Loose-wiring cable, with Molex socket attached at one<br>end. 9P.<br>AWG20 (0.5mm<br>2), 2 pcs (blue and white) /set.||Length: 1 m|AFP0551 (2 cable set)|
|Options for<br>wiring<br>|<br>Relay<br>output<br>Molex type<br>I/O cable|Loose-wiring cable, with Molex socket attached at one<br>end. 9P.<br>AWG20 (0.5mm<br>2), 2 pcs (blue and white) /set.||<br>Length: 3 m|<br>AFP0553 (2 cable set)|
|Options for<br>wiring<br>|<br>Transistor<br>output type<br>I/O cable|Loose-wiring cable, with connector attached at one end.<br>10P.<br>AWG22 (0.3mm<br>2), 2 pcs (blue and white) /set.||Length: 1 m|AFP0521 (2 cable set)|
|Options for<br>wiring<br>|<br>Transistor<br>output type<br>I/O cable|Loose-wiring cable, with connector attached at one end.<br>10P.<br>AWG22 (0.3mm<br>2), 2 pcs (blue and white) /set.||<br>Length: 3 m|<br>AFP0523 (2 cable set)|
|Options for<br>wiring<br>|<br>Flat cable<br>connector<br>for transistor<br>output type.|<br> <br>Required for wiring with flat cables. 10P.|||AFP0808 (4-pack )|

**1.1.6 Repair Parts**

|Product name|Specifications||Product No.|
|---|---|---|---|
|<br>Terminal socket|<br>Attaches to relay output and terminal block type. Maintenance parts||<br>AFP0802(2 cable set)|
|Molex socket|Attaches to relay output and Molex connector type. Maintenance parts||AFP0801(2 cable set)|
|Wire-press socket|Attaches to transistor output type. Maintenance parts||AFP0807(2 cable set)|
|Wire-press contact|For transistor output type unit.|Suitable wire: AWG #22 / AWG<br>#24|AXW7221FP<br>(5 pins in line)|
|Wire-press contact|For transistor output type unit.|Suitable wire: AWG #26 / AWG<br>#28|AXW7231FP<br>(5 pins in line)|
|FP0R/FPΣ Power supply<br>cable|Attaches to FP0R control unit. Maintenance parts. Length: 1m||AFPG805 (1-pack)|
|FP0 Power supply cable|Attaches to FP0 various units. Maintenance parts Length: 1m||AFP0581(1-pack)|

Note) Order wire-press contacts in units of 200 pins in 40 rows.

1-6

<!-- page: 21 -->
### **1.2 Restrictions on Unit Combination**

Up to three expansion units can be added on the right of the FP0R, these expansion units being either
expansion units or intelligent units.
A combination of relay output and transistor output types is also possible.

|Type of<br>control unit||No. of I/O points when<br>using control unit|When the expansion unit<br>is the same output type|When the expansion unit<br>is a transistor output type|
|---|---|---|---|---|
|<br>C10||<br>10 points|<br>Max. 58 points|<br>Max. 106 points|
|<br>C14||<br>14 points|<br>Max. 62 points|<br>Max. 110 points|
|<br>C16||<br>16 points|<br>Max. 112 points||
|<br>C32<br>T32<br>F32||<br>32 points|<br>Max. 128 points||
||<br>||||

**Note:**

- Install the FP0 thermocouple unit on the right side of all other expansion units.

- If it is installed on the left side, the total precision will deteriorate.

- Install the FP0 CC-Link slave unit on the right side of all other expansion units. There is no expansion

connector on the right side.

- Install the FP0 RTD unit on the right side of all other expansion units.

1-7

<!-- page: 22 -->
### **1.3 Programming Tools**

**1.3.1 Required Tools for Programming**

**1.Programming tool software**

- The tool software can also be used with the FP

series.

- "FPWIN GR Ver.2" or "FPWIN Pro Ver.6" Windows

software is used with FP0R.
FP Programmer cannot be used.

**2.PC connection cable**

- A commercial USB cable (A: mini B type) is used for

the connection.

- A cable for connecting a PC (Mini-DIN 5-pin, D-sub 9
pin) can be also used for the connection.

**1.3.2 Software Environment and Suitable Cable**

|Type of software||OS<br>(Operating system)|Hard disk capacity|Product No.|
|---|---|---|---|---|
|FPWIN GR Ver.2<br>English-language<br>menu|Full type|<br>Windows98<br>WindowsME<br>Windows2000<br>WindowsXP<br>Windows Vista|40MB or more|AFPS10520|
|FPWIN GR Ver.2<br>English-language<br>menu|Small type|||AFPS11520|
|FPWIN GR Ver.2<br>English-language<br>menu|<br>Upgrade version|||<br>AFPS10520R|

Note1) Ver.1.1 must be installed to install the upgrade version.
Note2) Ver.2.0 can be upgraded to Ver.2.1 or later free of charge at our web site

[http://industrial.panasonic.com/ac/e/dl_center/software/](http://industrial.panasonic.com/ac/e/dl_center/software/)
Use the latest version.
Note3) The small type can be used only for each series of FP-e, FPΣ, FP0 and FP-X.

|Type of software|OS (Operating system)|Hard disk capacity|Product No.|
|---|---|---|---|
|<br>FPWIN Pro Ver.6 English-<br>language menu|<br>Windows2000<br>WindowsXP<br>Windows Vista|<br>100MB or more|<br>AFPS50560|

Note1) The small type and upgrade version is not available for Ver.6.
Note2) Ver.6.0 can be upgraded to Ver.6.1 or later free of charge at our web site

[(http://industrial.panasonic.com/ac/e/dl_center/software/).](http://industrial.panasonic.com/ac/e/dl_center/software/)
Use the latest version.

1-8

<!-- page: 23 -->
**Type of computer and suitable cable**

**For the connection between a personal computer (RS232C) and the control unit (RS232C)**

|PLC side<br>connector|PLC side connector|Specifications|Product No.|
|---|---|---|---|
|D-sub 9-pin|Female-Mini DIN round 5-pin|L type (3 m)|AFC8503|
|D-sub 9-pin|<br>Female-Mini DIN round 5-pin|<br>Straight type (3 m)|<br>AFC8503S|

Note) A USB/RS232C conversion cable is necessary to connect with a personal computer without a

serial port using a PC connection cable.

**For the connection between a personal computer (USB) and the control unit (USB)**

**USB cable**

|Cable type|Length|
|---|---|
|<br>USB 2.0 cable (A: miniB)|<br>Max. 5 m|

Note) Windows2000 or later OS is required for the communication with a USB.

1-9

<!-- page: 24 -->
1-10

<!-- page: 25 -->
# **Chapter 2** **Specifications and Functions of** **Control Unit**

<!-- page: 26 -->
### **2.1 Part Names and Functions**

**2.1.1 Part Names and Functions**

**Operation monitor LEDs**

|LED|LED and operation status|
|---|---|
|<br>RUN (Green)|<br>Lights:<br>In the RUN mode - The program is being executed.|
|<br>RUN (Green)|<br> <br>Flashes: The forced input/output is being executed in the RUN mode. (The RUN and<br>PROG. LEDs flash alternately.)|
|PROG. (Green)|<br>Lights:<br>In the PROG. mode - The operation has stopped.<br>The forced input/output is being executed in the PROG. mode.|
|PROG. (Green)|<br>Flashes: The forced input/output is being executed in the RUN mode. (The RUN and<br>PROG. LEDs flash alternately.)|
|ERROR/ALARM<br>(Red)|<br>Flashes An error is detected during the self-diagnostic function. (ERROR)|
|ERROR/ALARM<br>(Red)|<br>Lights<br>A hardware error occurs, or operation slows because of the program, and<br>the watchdog timer is activated. (ALARM)|

2-2

<!-- page: 27 -->
**RUN/PROG. mode switch**

|Switch|Operation mode|
|---|---|
|<br>RUN (Position: Up)|<br>RUN mode<br>:The program is executed and the operation begins.|
|<br>PROG. (Position: Down)|<br> <br>PROG. mode<br>:The operation stops. In this mode, programming can be<br>done using a tool software.|

- Switching between RUN and STOP can be also performed by the remote operation from a

programming tool.

- When performing remote switching from the programming tool, the setting of the mode switch and the

actual mode of operation may differ. Verify the mode with the status indicator LED.

- Restart the power supply to operate in the mode set with the RUN/PROG. mode switch.

**USB connector (Mini-USB B type (5-pin))**
This connector is used to connect a programming tool.
A commercial USB cable (USB2.0 cable (A: miniB)) can be used.

**Tool port (RS232C)**
This connector is used to connect a programming tool.

|Pin No.|Signal name|Abbreviation|Signal direction|
|---|---|---|---|
|<br>1|<br> Signal Ground|<br>SG|<br>-|
|<br>2|<br> Send Data|<br>SD|<br>Unit→ External device|
|<br>3|<br> Receive Data|<br>RD|<br>Unit← External device|
|<br>4|<br> (Not used)|<br>-||
|<br>5|<br> +5 V|<br>+5 V|<br>Unit→ External device|

- The followings are the default settings when the unit is shipped from the factory. The system register

should be used to change these.
Baud rate 9600bps
Char. Bit 8 bits
Parity check Odd parity
Stop bit 1 bit
Note) The unit number of the tool port should be set by the system register.

**Input connector**

**Input status LEDs**

**Output connector**

**Output indicator LEDs**

**Power supply connector (24 V DC)**
Supply 24 V DC. It is connected using the power supply cable (AFPG805) supplied with the unit.

**COM port (RS232C or RS485)**
Communication interface for connection with an external device such as a programmable display.

**expansion hook**
This hook is used to secure expansion units. The hook on the right side is also used for installation on
the flat-type mounting plate (AFP0804).

**Right-side connector for FP0 expansion**
This is used to connect the FP0-cum-FPΣ expansion unit installed on the right side of control unit to the
internal circuit. (The connector is located under the seal.)

**DIN hook**
This hook enables the unit to attach to a rail at a touch. It is also used to install the unit on the slim type
mounting plate (AFP0803).

2-3

<!-- page: 28 -->
### **2.2 Input and Output Specifications**

**2.2.1 Input Specifications**

|Item||Description|
|---|---|---|
|<br>Insulation method||<br>Optical coupler|
|<br>Rated input voltage||<br>24 V DC|
|<br>operating voltage range||<br>21.6 V DC to 26.4 V DC|
|<br>Rated input current||<br>Approx. 2.6 mA|
|<br>Output points per common||<br>For C10: 6 points/common<br>For C14, C16: 8 points/common<br>For C32, T32, F32: 16 points/common<br>(Either the positive or negative of the input power supply can be<br>connected to common terminal.)|
|Min. on voltage/Min. on current||<br>19.2 V DC/2 mA|
|<br>Max. off voltage/Max. off current||<br>2.4 V DC/1.2 mA|
|<br>Input impedance||<br>9.1 kΩ|
|<br>Response time|OFF→ON|<br>20µs or less<br>Note) The input time constant can be set using system registers.<br>(0.1 ms to 64 ms)|
|<br>Response time|ON→OFF|<br>Same as above|
|<br>Operating mode indicator||<br>LED display|

Note) This specification is applied when the rated input a voltage is 24 V DC and the temperature is
25°C.

**Limitations on number of simultaneous input on points**
Keep the number of input points per common which are simultaneously on within the following range as

**Circuit diagram**

R1=9.1 kΩ  R2=1 kΩ

2-4

<!-- page: 29 -->
**2.2.2 Output Specifications**

|Item||Description||
|---|---|---|---|
|<br>**Item**||<br>**NPN**|<br>**PNP**|
|Insulation method||<br> <br>Optical coupler||
|<br>Output type||<br>Open collector||
|<br>Rated load voltage||<br>5 V DC to 24 V DC|24 V DC|
|<br>Operating load voltage range||<br>4.75 V DC to 26.4 V DC|<br>21.6 V DC to 26.4 V DC|
|<br>Max. load current||<br> <br>0.2A||
|<br>Output points per common||<br>For C16: 8 points/common <br>For C32, T32, F32: 16 points/common||
|Off state leakage current||<br>1 µA or less||
|<br>On state voltage drop||<br>0.2 V DC or less||
|<br>Response time|<br>OFF→ON|<br>20µs or less  (Load current: 5 mA or more)<br>0.1 ms or less (Load current: 0.5 mA or more)||
|<br>Response time|ON→OFF|<br>40µs or less (Load current: 5 mA or more)<br>0.2 ms or less (Load current: 0.5 mA or more)||
|External power<br>supply <br>(+ and - terminals)|Voltage|<br>21.6V DC to 26.4V DC||
|External power<br>supply <br>(+ and - terminals)|<br>Current|<br>C16: 30 mA or less<br>C32, T32, F32: 60 mA or less|C16:35 mA or less<br>C32, T32, F32: 70 mA or less|
|Surge absorber||<br> <br>Zener diode||
|<br>Operating mode indicator||<br>LED display||

**Limitations on number of simultaneous output on points**
Keep the number of output points per common which are simultaneously on within the following range as

**Circuit diagram**
**[NPN]** **[PNP]**

2-5

<!-- page: 30 -->
|Item||Description|
|---|---|---|
|<br>Output type||<br>1a output<br>|
|<br>Rated control capacity||<br>2 A 250 V AC, 2 A 30 V DC (4.5 A or less/common)Note)|
|<br>Output points per common||<br>C10:2 points/common+1 point/common+1 point/common<br>C14:4 points/common+1 point/common+1 point/common|
|Response<br>time|OFF→ ON|<br>Approx. 10 ms|
|Response<br>time|<br>ON→ OFF|<br>Approx. 8 ms|
|Lifetime|<br>Mechanical|<br>Min. 20,000,000 operations (Switching rate: 180 times/min.)|
|Lifetime|<br>Electrical|<br>Min. 100,000 operations (Switching rate: 20 times/min. at rated control<br>capacity)|
|Surge absorber||<br>None|
|<br>Operating mode indicator||<br>LED display|

Note) Resistance load

**Circuit diagram**

2-6

<!-- page: 31 -->
### **2.3 Terminal layout diagrams**

|Model No.|Terminal layout diagrams|
|---|---|
|<br>C10RS<br>C10CRS<br>C10RM<br>C10CRM|<br> <br> <br> (The above illustration is the terminal block type.)<br> <br>|
|C14RS<br>C14CRS<br>C14RM<br>C14CRM|<br> <br> <br> (The above illustration is the terminal block type.)<br>|

2-7

<!-- page: 32 -->
|Model No.|Terminal layout diagrams|
|---|---|
|<br>C16T<br>C16CT<br>C16MT|<br> <br> <br> <br>** Note:** Two COM terminals of the input circuit are connected internally. <br>|
|C16P<br>C16CP<br>C16MP|<br> <br> <br> <br>** Note:**Two COM terminals of the input circuit are connected internally. <br>|

2-8

<!-- page: 33 -->
|Model<br>No.|Terminal layout diagrams|
|---|---|
|<br>C32T<br>C32CT<br>C32MT<br>T32CT<br>T32MT<br>F32CT<br>F32MT|<br> <br> <br>** Note:**Four COM terminals of the input circuit are connected internally.<br>Two (+) terminals of the output circuit are connected internally.<br>Two (-) terminals of the output circuit are connected internally. <br>|
|C32P<br>C32CP<br>C32MP<br>T32CP<br>T32MP<br>F32CP<br>F32MP|<br> <br> <br> <br>** Note:**Four COM terminals of the input circuit are connected internally.<br>Two (+) terminals of the output circuit are connected internally.<br>Two (-) terminals of the output circuit are connected internally. <br>|

2-9

<!-- page: 34 -->
### **2.4 Functions of T32 Control Unit**

**2.4.1 Memory Backup Function**

The FP0R-T32 control unit has a secondary battery (Charging type).
The backup function for the operation memory and clock/calendar function can be used.

Backup of operation memory
(1) Timer/Counter (T/C)
(2) Internal relays (R)
(3) Data Registers (DT)
(4) Step ladders

The range specified with a programming tool is the hold area to be backed up.
If the range is not specified, it will be the area of the default.
Note) If the battery is out of charge and the hold area becomes indefinite, the value in the hold area will
be cleared to 0 when the power supply is turned on again.

**Key Point:**
Programs and system registers will be held in the internal ROM regardless of the built-in back up battery.

2-10

<!-- page: 35 -->
**2.4.2 Built-in Backup Battery**

**Time the built-in backup battery can be used (Backup time)**
The built-in backup battery is not charged when the unit is shipped.
Charge the battery sufficiently before use. (Full charge (Ambient temperature: 25°C): 72 hours)
It will be charged automatically if the DC power is supplied to the control unit.

**Relation between charging time and backup time**
The number of days in the backup time varies according to the rate of charging time.

**If it is charged on a full charge (72 hours) at the ambient temperature of 25** ° **C, the backup time**
**will be approx. 50 days.**

|Ambient temperature when charged|Number of days in backup time|
|---|---|
|<br>70°C|<br>Approx. 14 days|
|<br>-20°C|<br>Approx. 25 days|

**Predicted life of built-in backup battery**
The life of the built-in backup battery varies according to the ambient temperature while the control unit is
on (energized).
Note) The temperature when the control unit is off (not powered) has little influence on the battery life.

|Ambient temperature|Lifetime of built-in backup battery|
|---|---|
|<br>55°C|<br>Approx. 430 days <Approx. 1 year>|
|<br>45°C|<br>Approx. 1200 days <Approx. 3 years>|
|<br>40°C|<br>Approx. 2100 days <Approx. 6 years>|
|<br>35°C|<br>Approx. 3300 days <Approx. 9 years>|
|<br>34°C or lower<br>|<br>Approx. 10 years|

**Note:** The built-in backup battery cannot be replaced.

2-11

<!-- page: 36 -->
**2.4.3 Clock/Calendar**

The clock/calendar function is available for the FP0R-T32.
Note) As the value is unstable in the initial state, write the value using a programming tool.

**Area of clock/calendar**
With the clock/calendar function, data indicating the hour, minute, second, day, year and other
information stored in the special data registers DT90053 to DT90057 can be read using the transmission

|Special data<br>register No.|Higher bytes|Lower bytes|Reading|Writing|
|---|---|---|---|---|
|<br>DT90053|Hour data<br>H00 to H23|Minute data<br>H00 to H59|Available|Not available|
|DT90054|<br>Minute data<br>H00 to H59|<br>Second data<br>H00 to H59|Available||
|DT90055|<br>Day data<br>H01 to H31|<br>Hour data<br>H00 to H23|Available||
|DT90056|<br>Year data<br>H00 to H99|<br>Month data<br>H01 to H12|Available||
|DT90057|<br>-|<br>Day-of-the-week data<br>H00 to H06|Available||

**Setting of Clock/Calendar Function**
**Setting using a programming tool**
**Using FPWIN GR**
1.Select [Online Edit Mode] under the [Online] on the menu bar, or press the [CTRL] and [F2] keys at the
same time, to switch to the [Online] screen.
2.Select "Set PLC Data and Time" under "Tool" on the menu bar.

The above steps display the "Set PLC Date and Time dialog
box" shown at the left. Input the date and time, and click on the
"OK" button.

**Using FPWIN Pro**
1. Select [Online Mode] under the [Online] on the menu bar, or press the [Shift] and [Esc] keys at the
same time, to switch to the [Online Mode] screen.
2. Select "Special Relay/Special Data Register" under "Monitor" on the menu bar.
3. The screen will appear to set various parameters.

2-12

<!-- page: 37 -->
**Setting and changing using program**
(1) The values written to the special data registers DT90054 to DT90057, which are allocated as the

clock/calendar setting area, are sent.
(2) A value of H8000 is written to DT90058.
Note) The value can be sent using the differential instruction "DF", or by changing H8000 to H0000.

**Example showing the date and time being written**
Set the time to 12:00:00 on the 5th day when the X0 turns on.

**Note:** As the value is unstable in the initial state, write the value using a programming tool.

As a day of the week is not automatically set on programming tools, fix what day is set to
00, and set the value for 00.

**Example showing the clock/calendar being used**
**Sample program for fixed schedule and automatic start**
In the example shown here, the clock/calendar function is used to output (Y0) signal for one second, at
8:30 a.m. every day.
Here, the "Hour/minute" data stored in the special data register DT90053 is used to output the signal at
the appointed time.

- The hour data is stored in the upper 8 bits of DT90053 and the minute data in the lower 8 bits, in the

BCD format.

- This hour and minute data is compared with the appointed time (BCD), and the R900B (=flag) special

internal relay is used to detect whether or not it matches the appointed time.

2-13

<!-- page: 38 -->
2-14

<!-- page: 39 -->
# **Chapter 3**

# **Expansion**

<!-- page: 40 -->
### **3.1 Expansion Method**

The FP0/FP0R expansion units (expansion I/O unit, high-performance unit) are connected to the right
side of the control Unit.
Unit expansion is done using the right-side connector for FP0/FP0R expansion and the expansion hooks
on the side of the unit.

**(1) Peel the seal on the right side of the unit to expose the internal right-side connector for the**
**FP0/FP0R expansion.**

**(2) Using a screwdriver or similar tool, pull out the top and bottom expansion hooks.**

**(3) Align the pins and holes in the four corners of the control unit and expansion unit, and insert**
**the pins into the holes so that there is no gap between the units.**

**(4) Press down the expansion hooks raised in Step (2) to secure the unit.**

3-2

<!-- page: 41 -->
### **3.2 Part Names and Functions**

**Power supply connector**
Supply 24 V DC. It is connected using the cable (AFP0581) supplied with the unit.

**Input connector**
**Input indicator LED**
**Output connector**
**Output indicator LEDs**
**Expansion hook**
This hook is used to secure expansion units.

**Expansion connector**
This connector is used to connect an expansion unit and internal circuit.

**DIN hook**
This hook enables the unit to attach to a rail at a touch. It is also used to install the unit on the slim type mounting
plate (AFP0803).

3-3

<!-- page: 42 -->
### **3.3 Input and Output Specifications**

|Item||Specifications|
|---|---|---|
|<br>Insulation method||<br>Optical coupler|
|<br>Rated input voltage||<br>24 V DC|
|<br>Rated input current||<br>Approx. 4.7 mA (at 24 V DC)|
|<br>Input impedance||<br>Approx. 5.1 kΩ|
|<br>Operating voltage range||<br>21.6 V DC to 26.4 V DC|
|<br>Input point per common<br>(Either the positive or negative<br>of the input power supply can<br>be connected to common<br>terminal.)|E8X/E16P/E16T|<br>8 points/common|
|<br>Input point per common<br>(Either the positive or negative<br>of the input power supply can<br>be connected to common<br>terminal.)|<br>E32T/E16X|<br>16 points/common|
|<br>Input point per common<br>(Either the positive or negative<br>of the input power supply can<br>be connected to common<br>terminal.)|<br>E8R|<br>4 points/common|
|<br>Min. on voltage/Min. on current||19.2 V DC/3 mA|
|<br>Max. off voltage/Max. off current||<br>2.4 V DC/1 mA|
|<br>Response time|OFF→ ON|<br>2 ms or less|
|<br>Response time|<br>ON→ OFF|<br>2 ms or less|
|<br>Operating mode indicator||<br>LED display|

Note) The above table shows the specifications of FP0R Expansion Unit. For FP0 Expansion Unit, the
rated input voltage is approx. 4.3 mA, and the input impedance is approx. 5.6 kΩ.

**Limitations on number of simultaneous input on points**

Keep the number of input points per common which are simultaneously on within the following range as determined

by the ambient temperature.

**Internal circuit diagram**

R1=5.1 kΩ, R2=910Ω

3-4

<!-- page: 43 -->
**(2) Output specifications**
**Relay type output specifications**

|Item||Description|
|---|---|---|
|<br>Output type||<br>1a relay output<br>|
|<br>Rated control capacity||<br>2 A 250 V AC, 2 A 30 V DC (Max. 4.5 A or less/common)Note)|
|<br>Output points per<br>common|<br>E8R|<br>4 points/common|
|<br>Output points per<br>common|<br>E16R, E8YR|<br>8 points/common|
|Response time|<br>OFF→ ON|<br>Approx. 10 ms|
|Response time|<br>ON→ OFF|<br>Approx. 8 ms|
|Lifetime|<br>Mechanical|<br>Min. 20,000,000 operations|
|Lifetime|<br>Electrical|<br>Min. 100,000 operations|
|<br>Surge absorber||<br>None|
|<br>Operating mode indicator||<br>LED display|

Note) Resistance load

**Transistor type output specifications**
**(NPN output type: E8YT/E16YT/E16T/E32T)**

|Item||Description||
|---|---|---|---|
|<br>**Item**||<br>**NPN**|**PNP**|
|Insulation method||<br> <br>Optical coupler||
|<br>Output type||<br>Open collector||
|<br>Rated load voltage||<br>5 V DC to 24 V DC|24 V DC|
|<br>Operating load voltage range||<br>4.75 V DC to 26.4 V DC|<br>21.6 V DC to 26.4 V DC|
|<br>Max. load current||<br> <br>0.3A/point (Max. 1 A per common)||
|<br>Output points per<br>common|E16T, E8Y|<br>8 points/common||
|<br>Output points per<br>common|<br>E32, E16Y|<br>16 points/common||
|<br>Off state leakage current||<br>100µA or less||
|<br>On state voltage drop||<br>1.5V or less||
|<br>External power<br>supply (for driving<br>internal circuit)|<br>Voltage|<br>21.6 V DC to 26.4 V DC||
|<br>External power<br>supply (for driving<br>internal circuit)|<br>Current|<br>3 mA/1 point||
|<br>Response time|OFF→ON|1 ms or less||
|<br>Response time|<br>ON→OFF|<br>1 ms or less||
|<br>Surge absorber||<br>Zener diode||
|<br>Operating mode indicator||<br>LED display||

Note) The above table shows the specifications of FP0R expansion unit. For FP0 Expansion Unit, the
maximum load current is 0.1 A.

3-5

<!-- page: 44 -->
**Limitations on number of simultaneous input on points**
Keep the number of input points per common which are simultaneously on within the following range as

**Internal circuit diagram**

3-6

<!-- page: 45 -->
### **3.4 Terminal layout diagram**

|Model No.|Terminal layout diagrams|
|---|---|
|<br>**E8RS**<br>**E8RM**|<br> <br> <br> <br>|
|**E16RS**<br>**E16RM**<br>**E8YRS**|<br> <br> <br>|

3-7

<!-- page: 46 -->
|Model<br>No.|Terminal layout diagrams|
|---|---|
|<br>**E8X**<br>**E16T**<br>**E8YT**|<br> <br> <br> **Note:**Two COM terminals of the input circuit are connected internally.<br>|
|**E16X**<br>**E32T**<br>**E16YT**|<br> <br> <br> <br> **Note:**Two COM terminals of the input circuit are connected internally.<br>Two (+) terminals of the output circuit are connected internally.<br>Two (-) terminals of the output circuit are connected internally.<br>|

3-8

<!-- page: 47 -->
|Model<br>No.|Terminal layout diagrams|
|---|---|
|<br>**E16P**<br>**E8YP**|<br> <br> <br> **Note:**Two COM terminals of the input circuit are connected internally.<br>|
|**E32P**<br>**E16YP**|<br> <br> <br> <br> **Note:**Two COM terminals of the input circuit are connected internally.<br>Two (+) terminals of the output circuit are connected internally.<br>Two (-) terminals of the output circuit are connected internally.<br>|

3-9

<!-- page: 48 -->
3-10

<!-- page: 49 -->
# **Chapter 4**

# **I/O Allocation**

<!-- page: 50 -->
### **4.1 I/O Allocation**

Note) The usable I/O numbers are different depending on the units.

**Regarding I/O number**
**Specifying X and Y numbers**
On the FP0R, the same numbers are used for input and output.

**Expression of numbers for input/output relays**
Since input relay "X" and output relay "Y" are handled in units of 16 points, they are expressed as a
combination of decimal and hexadecimal numbers as shown below.

4-2

<!-- page: 51 -->
### **4.2 I/O Allocation for FP0R Control Unit**

**4.2.1 I/O Numbers of FP0R Control Unit**

The I/O allocation of FP0R control unit is fixed.

|Type of control unit|Number of allocation|I/O number|
|---|---|---|
|<br>C10|<br>Input (6 point)|<br>X0 to X5|
|<br>C10|<br>Output (4 points)|<br>Y0 to Y3|
|C14|<br>Input (8 points)|<br>X0 to X7|
|C14|<br>Output (6 points)|<br>Y0 to Y5|
|C16|<br>Input (8 points)|<br>X0 to X7|
|C16|<br>Output (8 points)|<br>Y0 to Y7|
|C32/T32/F32|<br>Input (16 points)|<br>X0 to XF|
|C32/T32/F32|<br>Output (16 points)|<br>Y0 to YF|

4-3

<!-- page: 52 -->
### **4.3 I/O Numbers of FP0/FP0R Expansion Unit**

- I/O numbers do not need to be set as I/O allocation is automatically performed when an expansion unit
is added.

- The I/O allocation of expansion unit is determined by the installation location.

|Type of unit||Number of<br>allocation|Expansion<br>unit 1|Expansion<br>unit 2|Expansion<br>unit 3|
|---|---|---|---|---|---|
|FP0/FP0R<br>Expansion unit|E8X|<br>Input (8 points)|<br>X20 to X27|<br>X40 to X47|<br>X60 to X67|
|FP0/FP0R<br>Expansion unit|<br>E8R|<br>Input (4 points)<br>Output (4 points)|<br>X20 to X23<br>Y20 to Y23|<br>X40 to X43<br>Y40 to Y43|<br>X60 to X63<br>Y60 to Y63|
|FP0/FP0R<br>Expansion unit|E8YT/P<br>E8YR|<br>Output (8 points)|<br>Y20 to Y27|<br>Y40 to Y47|<br>Y60 to Y67|
|FP0/FP0R<br>Expansion unit|<br>E16X|Input (16 points)|X20 to X2F|X40 to X4F|X60 to X6F|
|FP0/FP0R<br>Expansion unit|<br>E16R<br>E16T/P|<br>Input (8 points)<br>Output (8 points)|<br>X20 to X27<br>Y20 to Y27|<br>X40 to X47<br>Y40 to Y47|<br>X60 to X67<br>Y60 to Y67|
|FP0/FP0R<br>Expansion unit|E16YT/P|<br>Output (16 points)|<br>Y20 to Y2F|<br>Y40 to Y4F|<br>Y60 to Y6F|
|FP0/FP0R<br>Expansion unit|<br>E32T/P|<br>Input (16 points)<br>Output (16 points)|<br>X20 to X2F<br>Y20 to Y2F|<br>X40 to X4F<br>Y40 to Y4F|<br>X60 to X6F<br>Y60 to Y6F|
|FP0 Analog I/O<br>unit|FP0-A21|<br>Input (16 points)<br>CH0<br>Input (16 points)<br>CH1<br>Output (16 points)|<br>WX2<br>(X20 to X2F)<br>WX3<br>(X30 to X3F)<br>WY2<br>(Y20 to Y2F)|<br>WX4<br>(X40 to X4F)<br>WX5<br>(X50 to X5F)<br>WY4<br>(Y40 to Y4F)|<br>WX6<br>(X60 to X6F)<br>WX7<br>(X70 to X7F)<br>WY6<br>(Y60 to Y6F)|
|FP0 A/D<br>conversion unit<br>FP0 Thermocouple<br>unit|FP0-A80<br>FP0-TC4<br>FP0-TC8|Input (16 points)<br>CH0, 2, 4, 6<br>Input (16 points)<br>CH1, 3, 5, 7|<br>WX2<br> (X20 to X2F)<br>WX3<br> (X30 to X3F)|<br>WX4<br>(X40 to X4F)<br>WX5<br>(X50 to X5F)|<br>WX6<br>(X60 to X6F)<br>WX7<br> (X70 to X7F)|
|FP0 RTD unit|FP0-RTD|<br>Input (16 points)<br>CH0, 2, 4<br>Input (16 points)<br>CH1, 3, 5<br>Output (16 points)|<br>WX2<br> (X20 to X2F)<br>WX3<br> (X30 to X3F)<br>WY2<br> (Y20 to Y2F)|<br>WX4<br>(X40 to X4F)<br>WX5<br>(X50 to X5F)<br>WY4<br>(Y40 to Y4F)|<br>WX6<br>(X60 to X6F)<br>WX7<br> (X70 to X7F)<br>WY6<br>(Y60 to Y6F)|
|FP0 D/A<br>conversion unit|FP0-A04V<br>FP0-A04I|Input (16 points)<br>Output (16 points)<br>CH0, 2<br>Output (16 points)<br>CH1, 3|<br>WX2<br> (X20 to X2F)<br>WY2<br> (Y20 to Y2F)<br>WY3<br> (Y30 to Y3F)|<br>WX4<br>(X40 to X4F)<br>WY4<br>(Y40 to Y4F)<br>WY5<br>(Y50 to Y5F)|<br>WX6<br>(X60 to X6F)<br>WY6<br>(Y60 to Y6F)<br>WY7<br> (Y70 to Y7F)|
|FP0 I/O link unit|FP0-IOL|<br>Input (32 points)<br>Output (32 points)|<br>X20 to X3F<br>Y20 to Y3F|<br>X40 to X5F<br>Y40 to Y5F|<br>X60 to X7F<br>Y60 to Y7F|

- The data for the each channels of FP0 A/D conversion unit (FP0-A80), FP0 thermocouple unit (FP0
TC4/FP0-TC8) and FP0 D/A conversion unit (FP0-A04V/FP0-A04I) is converted and loaded with a user
program that includes a switching flag to convert the data.

- Regarding FP0 CC-Link slave unit, please refer to the exclusive manual.

4-4

<!-- page: 53 -->
# **Chapter 5**

# **Installation and Wiring**

<!-- page: 54 -->
### **5.1 Installation**

**5.1.1 Installation Environment and Space**

**Operating environment**
(Use the unit within the range of the general specifications when installing)

- Ambient temperature: 0 to +55 °C

- Ambient humidity: 10 to 95 % RH (at 25 °C, non-condensing)

- For use in pollution Degree 2 environment.

- Do not use the unit in the following environments.

 - Direct sunlight
 - Sudden temperature changes causing condensation.
 - Inflammable or corrosive gas.
 - Excessive airborne dust, metal particles or saline matter.
 - Benzine, paint thinner, alcohol or other organic solvents or strong alkaline solutions such as ammonia

or caustic soda.
 - Direct vibration, shock or direct drop of water.
 - Influence from power transmission lines, high voltage equipment, power cables, power equipment,

radio transmitters, or any other equipment that would generate high switching surges.(100 mm or
more)

**Static electricity**

- Do not touch connector pins directly to prevent static electricity from causing damage.

- Always rid yourself of any static electricity before handling this product.

**Measures regarding heat discharge**
Always install the unit oriented with the tool port facing outward on the bottom in order to prevent the

- Do not install the unit as shown below.

- Do not install the unit above devices which generate heat such heaters, transformers or large scale

resistors.

5-2

<!-- page: 55 -->
**Installation space**

- Leave at least 50 mm of space between the wiring ducts of the unit and other devices to allow heat

- Maintain at least 100 mm of space between devices to avoid adverse affects from noise and heat when

- Leave at least 100 mm of space from the front surface of the control unit in order to allow room for

programming tool connections and wiring.

**5.1.2 Installation and Removal**

**Attachment to DIN rail and removal from DIN rail**
The unit can be simply attached to DIN rail.

**Procedure of installation**

**(1) Fit the upper hook of the unit onto the DIN rail.**

**(2) Without moving the upper hook, press on the lower hook to fit**
**the unit into position.**

**Procedure of removal**

**(1) Insert a slotted screwdriver into the DIN rail attachment lever.**

**(2) Pull the attachment lever downwards.**

**(3) Lift up the unit and remove it from the rail.**

5-3

<!-- page: 56 -->
**5.1.3 Installation Using the Optional Mounting Plate**

**When using the slim type FP0 mounting plate (AFP0803)**
Use M4 size pan-head screws for attachment of the mounting plate and install according to the
dimensions shown below.

The rest of the procedure is the same as that for attaching the unit to the DIN rails.

**Note:**
When using an expansion unit, tighten the screws after joining all of the mounting plate to be connected.
Tighten the screws at each of the four corners.

**[Example]** When using the maximum numbers of the expansion units (with AFP0803)

5-4

<!-- page: 57 -->
**When using the flat type mounting plate (AFP0804)**
Use M4 size pan-head screws for attachment of the mounting plate and install according to the

Raise the expansion hooks of the unit. Align the expansion hooks with the mounting plate and press the
hooks.

An unit with an attached mounting plate can also be installed sideways on a DIN rail.

**Note:**
The flat type mounting plate (AFP0804) should be used only with the control unit as a stand-alone unit.
It should not be used when the unit is being used in combination with an FP0/FP0R expansion unit.

5-5

<!-- page: 58 -->
### **5.2 Wiring of Power Supply**

**5.2.1 Wiring of Power Supply**

**Power supply wiring for the unit**
Use the power supply cable (Part number: AFPG805) that comes with the unit to connect the power
supply.
Brown: 24 V DC
Blue: 0 V
Green: Function earth
**Power supply wire**
To minimize adverse effects from noise, twist the brown and blue wires of the power supply cable.
**Power supply type**

- To protect the system against erroneous voltage from the power supply line, use an insulated power

supply with an internal protective circuit.

- The regulator on the unit is a non-insulated type.

- If using a power supply device without an internal protective circuit, always make sure power is

|supplied to the unit through a protective Power supply voltage|element such as a fuse.|
|---|---|
|<br>Rated voltage|24V DC|
|<br>Operating voltage range|<br>21.6V DC to 26.4V DC|

**Wiring system**

**Measures regarding power supply sequence**

- The power supply sequence should be set up so that power to the control unit is turned off before the

input/output power supplies.

- If the input/output power supplies are turned off before the power to the control unit, the unit will detect

the input fluctuations and may begin an unscheduled operation.

- Be sure to supply power to the control unit and an expansion unit from the same power supply, and turn

the power on and off simultaneously for both.

5-6

<!-- page: 59 -->
**5.2.2 Grounding**

**In situations of excess noise**
Under normal conditions, the inherent noise resistance is sufficient. However, in situations of excess
noise, ground the instrument to increase noise suppression.

**Exclusive grounding**

- The grounding connection should have a resistance of less than 100Ω.

- The point of grounding should be as close to the PLC as possible. The ground wire should be as short

as possible.

- If two devices share a single ground point, it may produce an adverse effect. Always use an exclusive

**Note:**
**Depending on the surroundings in which the equipment is used, grounding may cause problems.**

Since the power supply line of the FP0/FP0R expansion unit is connected to the function earth through a
varistor, if there is an irregular potential between the power supply line and earth, the varistor may be
shorted.
As for the FP0R control unit, since its power supply line is connected to the function earth through a

**Do not ground the function earth terminal when grounding a plus (+) terminal of the power.**
Do not ground the FP0R function earth terminal when grounding a plus (+) terminal of the power.
In some computers, the SG terminal of RS232C port and connector shielding are connected.
In addition, an FP0R tool port shielding and function earth terminal are connected.
Therefore, the GND terminal of FP0R and the function earth terminal are connected if the computer is
connected.
Especially when the FP0R is connected to a computer with a plus (+) terminal grounded, the GND
terminal is in the state that the voltage of -24 V is applied. As a result, short circuit occurs which may
lead to the breakage of FP0R and its neighboring parts if the GND terminal is connected to the earth

5-7

<!-- page: 60 -->
### **5.3 Wiring of Input and Output**

**5.3.1 Input Wiring**

**Connection of photoelectric sensor and proximity sensor**
Relay output type NPN open collector output type

Voltage output type Two-wire output type

**Precaution when using LED-equipped reed switch**
When a LED is connected in series to an input
contact such as LED-equipped reed switch,
make sure that the voltage applied to the PLC
input terminal is greater than the ON voltage. In
particular, take care when connecting a number
of switches in series.

**Precaution when using two-wire type sensor**
If the input of PLC does not turn off because of
leakage current from the two-wire type sensor
"photoelectric sensor or proximity sensor", the
use of a bleeder resistor is recommended, as
shown on the left.
The formula is based on an input impedance of
9.1 kΩ. The input impedance varies depending
on the input terminal number.

5-8

<!-- page: 61 -->
**Precaution when using LED-equipped limit switch**
If the input of PLC does not turn off because of

leakage current from the LED-equipped limit
switch, the use of a bleeder resistor is
recommended, as shown on the left.

5-9

<!-- page: 62 -->
**5.3.2 Output Wiring**

**Protective circuit for inductive loads**

- With an inductive load, a protective circuit should be installed in parallel with the load.

- When switching DC inductive loads with relay output, be sure to connect a diode across the ends of the

load.

**When using an AC inductive load (Relay output type)**

**When using an DC inductive load**

**Precautions when using capacitive loads**
When connecting loads with large in-rush currents, to minimize their effect, connect a protection circuit
as shown below.

**Use an external fuse as overload protection**
A fuse is not built in the output circuit. It is recommended to install external fuses on every circuit, in
order to prevent the output circuit to be burned out when the output is shorted. However, in some cases
such as shortcircuit, the element of the unit may not be protected.

**5.3.3 Precautions Regarding Input and Output Wirings**

**Separate the input, output, and power lines**

- Be sure to select the thickness (dia.) of the input and output wires while taking into consideration the

required current capacity.

- Arrange the wiring so that the input and output wiring are separated, and these wirings are separated

from the power wiring, as much as possible. Do not route them through the same duct or wrap them
up together.

- Separate the input/output wires from the power and high voltage wires by at least 100 mm.

5-10

<!-- page: 63 -->
### **5.4 Wiring of MIL Connector Type**

**Supplied connector and suitable wires**
The connector listed below is supplied with the unit. Use the suitable wires given below. Also, use the
required pressure connection tools for connecting the wires.

|Size|Nominal cross-sectional<br>area|Insulation thickness|Remark|Rated current|
|---|---|---|---|---|
|AWG#22|<br>0.3mm2 <br>|Dia. 1.5 to dia. 1.1|Twisted wire of<br>12 pcs/0.18|3A|
|AWG#24|0.2mm2||<br>Twisted wire||

Note) The contact suitable for AWG#22 or AWG#24 is supplied with the product. For purchasing a
contact suitable for AWG#26 or AWG#28, specify AXW7231FP.

|Manufacturer|Type and product No.|Unit type and required quantity|||
|---|---|---|---|---|
|<br>**Manufacturer**|<br>**Type and product No.**|<br>**E8**|<br>**C16/E16**|<br>**C32/T32/F32/E32**|
|Manufactured by us|Housing(10P)|<br>1 pc|<br>2 pcs x 1 set|<br>2 pcs x 2 sets|
|Manufactured by us|<br>Semi-cover(10P)|<br>2 pcs|<br>4 pcs x 1 set|<br>4 pcs x 2 sets|
|Manufactured by us|<br>Contact (for AW22 and 24)<br>5 pins|<br>2 pcs x 1 set|<br>4 pcs x 1 set|<br>4 pcs x 2 sets|

Note) The parts of the number of the connectors are supplied with the product. If you need more
connectors, purchase AFP0807 (2 sets/pack).

|Manufacturer|Product No.|
|---|---|
|<br>Manufactured by us|<br>AXY52000FP|

**Key Point:**
When using a MIL connector for flat cables, purchase the product number AFP0808 (4 pcs, 10-pin
strain-relief with key). In this case, the suitable wire is AWG#28 and the rated current is 1A.

5-11

<!-- page: 64 -->
**Wiring method**
The wire end can be directly crimped without removing the wire's insulation, saving labor.

**(1) Bend the welder (contact) back from the carrier, and set it in the pressure connection tool.**

**(2) Insert the wire without removing its insulation until it stops, and lightly grip the tool.**

**(3) After press-fitting the wire, insert it into the housing.**

**(4) When all wires has been inserted, fit the semi-cover into place.**

If there is a wiring mistake or the cable is incorrectly pressure-connected, the contact puller pin provided
with the fitting can be used to remove the contact.

5-12

<!-- page: 65 -->
### **5.5 Wiring of Terminal Block Type**

**Attached terminal block/Suitable wires**

**Terminal block socket**

|No. of pins|Model No. of Phoenix Contact||
|---|---|---|
|<br>**No. of pins**|<br>**Model No.**|<br>**Product No.**|
|9 pins|<br>MC1,5/9-ST-3,5|<br>1840434|

|Size|Nominal cross-sectional area|
|---|---|
|<br>AWG#24 to 16|<br>0.2mm2 to 1.25mm2|

**Pole terminal**
If a pole terminal is being used, the following models manufactured by Phoenix Contact Co. should be

|Manufacturer|Cross-sectional<br>area (mm2)|Size|Part No.||
|---|---|---|---|---|
|<br>**Manufacturer**|**Cross-sectional**<br>**area (mm2) **|**Size**|<br>**With insulating**<br>**sleeve**|**Without insulating**<br>**sleeve**|
|Phoenix<br>Contact Co.<br>|0.25|AWG #24|<br>AI 0,25 – 6 BU|<br>A 0,25 – 7|
|Phoenix<br>Contact Co.<br>|<br>0.34|<br>AWG #22|<br>AI 0.34 – 6 TQ|<br>A 0,34 – 7|
|Phoenix<br>Contact Co.<br>|<br>0.50|<br>AWG #20|<br>AI 0,5 – 6 WH|<br>A 0,5 – 6|
|Phoenix<br>Contact Co.<br>|<br>0.75|<br>AWG #18|<br>AI 0,75 – 6 GY|<br>A 0,75 – 6|
|Phoenix<br>Contact Co.<br>|<br>1.00|<br>AWG #18|<br>–|<br>A 1 – 60|
|Phoenix<br>Contact Co.<br>|<br>0.5×2|<br>AWG #20 (for 2<br>pcs)|<br>AI – TWIN 2× <br>0.5 – 8 WH|<br>–|

|Manufacturer|Model No. of Phoenix Contact||
|---|---|---|
|<br>**Manufacturer**|<br>**Model No.**|<br>**Product No.**|
|Phoenix Contact Co.|<br>CRIMPFOX 6|<br>1212034|

**For tightening the terminal block**
When tightening the terminals of the terminal block, use a screwdriver (Product No. 1205037) with a
blade size of 0.4 x 2.5 (Part No. SZS 0,4x2,5).
The tightening torque should be 0.22 to 0.25 N m (2.3 to 2.5 kgf-cm) or less.

5-13

<!-- page: 66 -->
**Wiring method**

**(1) Remove a potion of the wire's insulation.**

**(2)Insert the wire into the terminal block until it contacts the back of the block socket, and then**
**tighten the screw clockwise to fix the wire in place. (The tightening torque: 0.22 to 0.25 N m (2.3**
**to 2.5 kgf-cm))**

**Notes for wiring**

- When removing the wire's insulation, be careful not to scratch the core wire.

- Do not twist the wires to connect them.

- Do not solder the wires to connect them. The solder may break due to vibration.

- After wiring, make sure stress is not applied to the wire.

- In the terminal block socket construction, if the wire is fastened upon counter-clockwise rotation of the

screw, the connection is faulty. Disconnect the wire, check the terminal hole, and then re-connect the
wire.

5-14

<!-- page: 67 -->
### **5.6 Wiring of Molex Connector Type**

**Supplied connector and suitable wires**
The connector listed below is supplied with the unit. Use the suitable wires given below. Also, use the

|Manufacturer|Molex Japan model No.|||
|---|---|---|---|
|<br>Japan Molex Co., Ltd.|<br>Housing|<br>51067-0900|2 pcs|
|<br>Japan Molex Co., Ltd.|<br>Contact|<br>50217-8100|<br>20 pcs|

|Size|Cross-sectional area|Insulation thickness|
|---|---|---|
|<br>AWG#24~18|<br>0.2mm2~0.75mm2|<br>Dia. 1.4 to dia. 3.0|

|Manufacturer|Molex Japan model No.|
|---|---|
|<br>Japan Molex Co., Ltd.|<br>57189-5000|

**Wiring method**

(4) When removing the wire, use a flat-head screwdriver, or other similar tool, to pull up the hold-down

5-15

<!-- page: 68 -->
### **5.7 Wiring of COM Port**

**5.7.1 Suitable Wires and Wiring Method**

**Terminal block/Suitable wires**

**Terminal block**

|No. of pins|Phoenix Contact model No.||
|---|---|---|
|<br>**No. of pins**|<br>**Model No.**|<br>**Product No.**|
|3 pins|<br>MKDS1/3-3.5|<br>1751400|

|Size|Cross-sectional area|
|---|---|
|<br>AWG#28 to 16|<br>0.08mm2 to 1.25mm2|

Use the above wires shielded. it is recommended to ground the shielded part. Also, if using a pole
terminal, refer to "5.5 Wiring of Terminal Block Type".

5-16

<!-- page: 69 -->
**Wiring method**
(1) Remove a potion of the wire's insulation.

(2) Insert the wire into the COM port until it contacts the back side.

(3) Tighten the screw.

**For tightening the terminal block**
When tightening the COM port, use a screwdriver (Phoenix Contact Co., Product No. 1205037) with a
blade size of 0.4 x 2.5 (Part No. SZS 0,4x2,5). The tightening torque should be 0.22 to 0.25 N•m (2.3 to
2.5 kgf-cm) or less.

**Notes for wiring**
1. When removing the wire's insulation, be careful not to scratch the core wire.
2. Do not twist the wires to connect them.
3. Do not solder the wires to connect them. The solder may break due to vibration.
4. After wiring, make sure stress is not applied to the wire.
5. In the terminal block socket construction, if the wire is fastened upon counter-clockwise rotation of the
screw, the connection is faulty. Disconnect the wire, check the terminal hole, and then re-connect the
wire.

5-17

<!-- page: 70 -->
**5.7.2 Connection of COM Port (RS485 Type)**

- Wiring should extend from one unit to the next, between "+" terminals, and "-" terminals as below.

Never run two wires from a single unit to two other units.

- In the unit that serves as the terminal station, connect the "E" terminal and "-" terminal.

**5.7.3 Selection of Transmission Cables (RS485 Type)**

Please use the following cables as transmission cables.

|Type|Cross-sectional<br>view|Conductor||Insulator||Cable<br>diam.|Sample<br>appropriate<br>cable|
|---|---|---|---|---|---|---|---|
|<br>**Type**|<br>**Cross-sectional**<br>**view**|<br>**Size**|<br>**Resist-**<br>**ance**<br>**(at 20**°**C)**|<br>**Material**|<br>**Thick-**<br>**ness**|||
|**Shielded**<br>**twisted**<br>**pair**|<br>|0.5 mm<br>2 <br>(AWG20)<br>or greater|<br>Max. <br>33.4<br>Ω/km|Polye-<br>thylene|Max.<br>0.5 mm|Approx.<br>7.8 mm|Belden 9207<br>Hitachi Cable,<br>Ltd. KPEV-<br>S0.5 mm<br>2 x<br>1P|
|**VCTF**|<br> <br>|0.5 mm<br>2 <br>(AWG20)<br>or greater|Max. <br>37.8<br>Ω/km|Polychlo-<br>rinated<br>biphenyl|Max.<br>0.6 mm|Approx.<br>6.2 mm|VCTF-0.5<br>mm<br>2 x 2C(JIS)|

**Note:**

- Use shielded twisted pair cables.

- Use only one type of transmission cable. Do not mix more than 1 type.

- Twisted pair cables are recommended in noisy environments.

- When using shielded cable with crossover wiring for the RS485 transmission line, grounded one end.

- If two wires are connected to the plus terminal and minus terminal of RS485, use the wires of the same

cross-sectional area which is 0.5 mm [2] .

5-18

<!-- page: 71 -->
**5.7.4 Baud Rate Setting (RS485 Type)**

- Set the baud rate before installation when using the COM port.

**System register settings**
For using the FP0R (RS485 type), set the baud rate of the COM port to 115200 bps or 19200 bps. The
default setting of the system register is 9600 bps.

**Setting using FPWIN GR**

**Setting of baud rate switches**
As for the FP0R (RS485 type), the baud rate switches are built in the control unit. Set the baud rate
switches to 115200 bps or 19200 bps. The initial setting (factory default) is 115200 bps.

**Note:**
The factory settings of the system register and baud rate switches are different.Set the system register
the same as the baud rate switches.

5-19

<!-- page: 72 -->
### **5.8 Safety Measures**

**5.8.1 Safety Measures**

**Precautions regarding system design**
On the system using PLC, malfunction may occur for the following reasons:

- Power on timing differences between the PLC and input/output or mechanical power apparatus.

- Response time lag when a momentary power drop occurs.

- Abnormality in the PLC unit, external power supply, or other devices.

In order to prevent a malfunction resulting in system shutdown, choose the adequate safety measures
listed in the following:

**Interlock circuit**
When a motor clockwise/counter-clockwise operation is controlled, provide an interlock circuit externally.

**Emergency stop circuit**
Provide an emergency stop circuit to the PLC externally to turn off the power supply of the output device.

**Start up sequence**
The PLC should be started after booting the I/O device and mechanical power apparatus. To keep this
sequence, the following measures are recommended.

- Turn on the PLC with the mode selector set to the PROG. mode, and then switch to the RUN mode.

- Program the PLC so as to disregard the inputs and outputs until the outside devices are energized.
Note) In case of stopping the operation of the PLC also, have the input/output devices turned off after the

PLC has stopped operating.

**Grounding**
When installing the controller next to devices that generate high voltages from switching, such as
inverters, do not ground them together. Use an exclusive ground for each device.

**5.8.2 Momentary Power Failures**

**Operation of momentary power failures**
If the duration of the power failure is less than 5 ms, the FP0R continues to operate. If the power is off for
5 ms or longer, operation changes depending on the combination of units, the power supply voltage, and
other factors.
(In some cases, operation may be the same as that for a power supply reset.)

**5.8.3 Protection of Power Supply and Output Sections**

**Power supply**
An insulated power supply with an internal protective circuit should be used. The power supply for the
control unit operation is a non-insulated circuit, so if an incorrect voltage is directly applied, the internal
circuit may be damaged or destroyed.
If using a power supply without a protective circuit, power should be supplied through a protective
element such as fuse.

**Protection of output**
If current exceeding the rated control capacity is being supplied in the form of a motor lock current or a
coil shorting in an electromagnetic device, a protective element such as a fuse should be attached
externally.

5-20

<!-- page: 73 -->
# **Chapter 6**

# **Preparation of USB Port**

<!-- page: 74 -->
### **6.1 USB Connection**

**6.1.1 Precautions when connecting PLC with USB port**

|PLC type|Applicable OS|FPWIN GR version|
|---|---|---|
|<br>FP-X|<br>Windows® 98<br>Windows® Me<br>Windows® 2000<br>Windows® XP<br>Windows Vista®|<br>2.5 or later|
|FP0R|<br>Windows® 2000<br>Windows® XP<br>Windows Vista®|2.8 or later|
|FP-X, FP0R|<br>Windows® 7|2.9 or later|

**Do not connect a computer to PLC with USB before installing FPWIN GR.**
When connecting a personal computer to PLC with USB, the dialog boxes as below may be displayed.
If the FPWIN GR has not been installed, click [Cancel] to close these dialog boxes.

Windows® XP Windows® 98SE

For Windows® 7, although the following window appears, it will automatically disappear after a short

6-2

<!-- page: 75 -->
**Restrictions on USB Communication**

- The FP0R connected to the USB is recognized by the PC as that is connected through the COM port.
When multiple FP0R units are connected to one PC with the USB, they cannot communicate with the
PC simultaneously.

- The PC can communicate with the FP0R that was connected first only, and it cannot communicate with
the other FP0R.

- A USB HUB cannot be used for the connection.

**6.1.2 Installation of USB Driver**

USB drivers must be installed to connect the unit with the USB.
The installation procedures differ depending on the OS in the PC to be used.

**Note:**
For the PC with more than one connector, it may be requested to reinstall these two drivers if the
positions of the USB connectors are changed. In that case, reinstall the drivers.

**Procedure of installing the driver (e.g.: Windows® XP)**

1. Once the FP0R is connected, the following screen is displayed. Select “No, not this time”, and click

6-3

<!-- page: 76 -->
3. Select “Search for the best driver in these locations”, and check “Include this location in the search”.
Then, click the “Browse” button to specify the folder that the USB driver of FP0R has been stored, and

6-4

<!-- page: 77 -->
6-5
5. Click “Finish” on the following screen to be displayed.

<!-- page: 78 -->
**Procedure of installing the driver (e.g.: Windows® 7)**

1. Once the FP0R is connected, the following screen is displayed.

2. Click the start menu and move the mouse pointer to "Computer", and right-click on it to select

6-6

<!-- page: 79 -->
6-7
4. Double-click on "FP0R".

5. Click "Update Driver...".

<!-- page: 80 -->
7. Click the "Browse..." button to specify the folder that the USB driver of FP0R has been stored, and
click "Next".
If the location was not changed when installing FPWIN GR, the USB driver of FP0R has been stored in

6-8

<!-- page: 81 -->
9. The installation of the driver software begins. Once the installation completes successfully, the

In this case, the USB port has been assigned to "COM4". However, it may differ depending on the
environment of the PC you use.

6-9

<!-- page: 82 -->
**6.1.3 Confirming COM Ports**

The USB connected to the FP0R is recognized as a COM port by a PC. The COM port number assigned
to the USB differs according to the PC environment.

**How to confirm COM port**

**1. Connect the PLC and a PC with a USB cable.**

**2. Display "Device Manager".**

For Windows Vista or Windows 7
Select "Windows Start Menu" > "Computer" > "System Properties" > "Device Manager".

For Windows XP
Select "My computer" > "View System information" > "Hardware" tab > "Device Manager".

**3. Double-click "Ports (COM & LPT)". As the table of allocation of COM ports is shown, confirm**
**the COM port number.**

**"Panasonic Electric Works PLC Virtual UART(COMn)" is the allocated COM port.**

6-10

<!-- page: 83 -->
**6.1.4 Communication with Programming Tool**

**The following communication setting should be specified to perform the communication with a**
**programming tool (FPWIN GR/FPWIN Pro) using the USB.**

**1. Display the "Communication Setting" window from the programming tool.**
**<Using FPWIN GR>**
Select "Communication Setting" under "Option" from the menu bar.
**<Using FPWIN Pro>**
Select "Communication Setting" under "Online" from the menu bar.

**2. Specify the communication setting as the table below. Once the setting has been completed,**
**the communication with the USB becomes available.**

|Network type|C-NET(RS232C)|
|---|---|
|<br>Port No.|<br>COM port number allocated for the USB|
|<br>Baud rate|<br>The baud rate cannot be specified. Even if any rate is selected, the setting will be<br>invalid.<br>(USB2.0 FullSpeed)|
|Data length|<br>8 bits|
|<br>Stop bit|<br>1 bit|
|<br>Parity<br>|<br>Odd|

6-11

<!-- page: 84 -->
6-12

<!-- page: 85 -->
# **Chapter 7**

# **Communication**

<!-- page: 86 -->
### **7.1 Functions and Types**

**7.1.1 Communication Modes and Communication Ports**

On the FP0R, four different communication modes are available.

|Communication mode|Usable communication port|
|---|---|
|<br>Computer link|<br>Tool port|
|<br>Computer link|<br>USB port|
|<br>Computer link|<br>COM port|
|General-purpose serial<br>communication|<br>Tool port|
|General-purpose serial<br>communication|<br>COM port|
|<br>PC(PLC) link|<br>COM port|
|<br>MODBUS RTU|<br>COM port|

**7.1.2 Computer Link**

- Computer link is used for communication with a computer connected to the PLC. Instructions

(command messages) are transmitted to the PLC, and the PLC responds (sends response messages)
based on the instructions received.

- A proprietary MEWNET protocol called MEWTOCOL-COM is used to exchange data between the

computer and the PLC.

- The PLC answers automatically to the commands received from the computer, so no program is

**7.1.3 General-purpose Serial Communication**

- With general-purpose serial communication, data can be sent back and forth between an external

device connected such as an image processing device and a bar code reader.

- Reading and writing of data is done using a ladder program in the FP0R, while reading and writing of

7-2

<!-- page: 87 -->
**7.1.4 PC(PLC) Link**

Using a commercial R232C/RS485 converter enables to configure a PC(PLC) link (MEWNET-W0) with
the FP0R.

- Exclusive internal relays "link relays (L)" and data registers "link registers (LD)" are shared between the

connected PLCs.

**7.1.5 MODBUS RTU**

**Function overview**

- The MODBUS RTU protocol enables the communication between the FP0R and other devices

(including our FP-e, Programmable display GT series and KT temperature control unit).

- Communication is performed when the master unit sends instructions (command messages) to slave

units and the slave unit returns responses (response messages) according to the instructions.

7-3

<!-- page: 88 -->
### **7.2 Communicaton Port Type**

**7.2.1 Tool Port**

This connector is used to connect a programming tool.

|Pin No.|Signal name|Abbreviation|Signal direction|
|---|---|---|---|
|<br>1|<br>Signal Ground|<br>SG|<br>-|
|<br>2|<br>Send Data|<br>SD|<br>Unit→ External device|
|<br>３|<br>Receive Data|<br>RD|<br>Unit← External device|
|<br>４|<br>(Not used)|<br>-||
|<br>５|<br>+5 V||<br>Unit→ External device|

**7.2.2 USB Port**

This connector is used to connect a programming tool.

|Standard|USB2.0|
|---|---|
|<br>connector shape|<br>USB miniB type|

Note) The USB driver should be installed. It is assigned to a
virtual COM port on the PC Select "RS232C(C-NET)" in a
programming tool.

**7.2.3 COM Port**

7-4

<!-- page: 89 -->
### **7.3 Communication Specifications**

||Description|
|---|---|
|<br>Interface|<br>RS232C|
|<br>Transmission distance|<br>15 m|
|<br>Baud rate|<br>2400,4800,9600,19200,38400,57600,115200 bit/s|
|<br>Communication method|<br>Half-duplex communication|
|<br>Synchronous method|<br>Start stop synchronous system|
|<br>Communication format|<br>Data length: 7 bits/8bits<br>Parity: None/Even/Odd<br>Start code: STX/No STX<br>End code: CR/CR+LF/None/ETX<br>Stop bit: 1 bit/2 bits|
|Data transmission order|<br>Transmits from bit 0 character by character.|
|<br>Communication mode|<br>Computer link (slave)<br>Modem initialization<br>General-purpose communication (only in RUN mode)|

||Description|
|---|---|
|<br>Standard (Baud rate)|<br>USB2.0 Fullspeed|
|<br>Communication mode|<br>Computer link (slave)|

||Description|
|---|---|
|<br>Interface|<br>RS232C|
|<br>Transmission distance|<br>15 m|
|<br>Baud rate|<br>2400,4800,9600,19200,38400,57600,115200 bit/s|
|<br>Communication method|<br>Half-duplex communication|
|<br>Synchronous method|<br>Start stop synchronous system|
|<br>Communication format|<br>Data length: 7 bits/8bits<br>Parity: None/Even/Odd<br>Start code: STX/No STX<br>End code: CR/CR+LF/None/ETX<br>Stop bit: 1 bit/2 bits|
|Data transmission order|<br>Transmits from bit 0 character by character.|
|<br>Communication mode|<br>Computer link (master/slave)<br>Modem initialization<br>General-purpose communication<br>MODBUS RTU (master/slave)<br>PC(PLC) link|

||Baud rate|Data length|Parity|Stop bit|
|---|---|---|---|---|
|<br>Tool port|<br>9600 bit/s|<br>8 bits|<br>Odd|<br>1 bit|
|<br>COM port (RS232C port)|<br>9600 bit/s|<br>8 bits|<br>Odd|<br>1 bit|

7-5

<!-- page: 90 -->
|Item||Description|
|---|---|---|
|<br>**Interface**||<br>RS485|
|<br>**Communication mode**||<br>1:N communication<br>|
|<br>**Transmission distance**||<br>Max. 1200 m~~Note1) 2)~~ <br>|
|<br>**Baud rate**||<br>19200, 115200 bps~~ Note2) 3)~~|
|<br>**Communication method**||<br>Two-wire, half-duplex transmission|
|<br>**Synchronous method**||<br>Start stop synchronous system|
|<br>**Transmission line**||<br>Shielded twisted-pair cable or VCTF|
|<br>**Transmission**<br>**code**|<br>**Computer link**|<br>ASCII|
|<br>**Transmission**<br>**code**|<br>**General-purpose**<br>**serial communication**|<br>ASCII, Binary|
|<br>**Transmission**<br>**code**|<br>**MODBUS RTU**|Binary|
|**Communicati**<br>**on format (to**<br>**be set by**<br>**system**<br>**register)Note4) **|<br>**Data length**|<br>7bit / 8bit|
|**Communicati**<br>**on format (to**<br>**be set by**<br>**system**<br>**register)Note4) **|<br>**Parity**|<br>None/Even/Odd|
|**Communicati**<br>**on format (to**<br>**be set by**<br>**system**<br>**register)Note4) **|<br>**Stop bit**|<br>1bit / 2bit|
|**Communicati**<br>**on format (to**<br>**be set by**<br>**system**<br>**register)Note4) **|<br>**Start code**|<br>STX/No STX|
|**Communicati**<br>**on format (to**<br>**be set by**<br>**system**<br>**register)Note4) **|<br>**End code**|<br>CR/CR+LF/None/ETX|
|<br>**No. of connected unitsNote2) 5) **||<br>Max. 99 units<br>(Max. 32 units when our C-ENT adapter is connected.)|
|**Communication function**||<br>Computer link (master/slave)<br>Modem initialization<br>General-purpose serial communication<br>Modbus RTU (Master/Slave)<br>PC(PLC) link|

Note1) When connecting a commercially available device that has an RS485 interface, please confirm
operation using the actual device. In some cases, the number of units, transmission distance, and baud
rate vary depending on the connected device.
Note2) The values for the transmission distance, baud rate and number of units should be within the

should be the same. Only 19200 bps can be specified when the C-NET adapter is connected with the
RS485 interface.
Note4) The start code and end code can be used only in the general-purpose serial communication
mode.
Note5) Unit numbers should be registered by the system register.

|Port type|Baud rate|Data length|Parity|Stop bit|
|---|---|---|---|---|
|<br>Tool port|<br>9600 bit/s|<br>8 bits|<br>Odd|<br>1 bit|
|<br>COM port (RS485)<br>|<br>115200 bit/s|<br>8 bits|<br>Odd|<br>1 bit|

**Note:**
If the potential difference between the power supplies of RS485 devices exceeds 4 V, the unit may not
communicate as it is the non-isolated type. The large potential difference leads to the damage to the
devices.

7-6

<!-- page: 91 -->
### **7.4 Computer Link**

**7.4.1 Overview**

- Computer link is used for communication with a computer connected to the PLC. Instructions

(command messages) are transmitted to the PLC, and the PLC responds (sends response messages)
based on the instructions received.

- A proprietary MEWNET protocol called MEWTOCOL-COM is used to exchange data between the

computer and the PLC.

- The PLC answers automatically to the commands received from the computer, so no program is

necessary on the PLC side in order to carry out communication.

- There are a MEWTOCOL master function and a MEWTOCOL slave function for the computer link.

The side that issues commands is called master, and the side that receives the commands, executes
the process and sends back responses is called slave.

**MEWTOCOL master function**

- This function is to carry out the communication on the master side (side that issues commands) of the

computer link. It is executed with the PLC's instruction F145(SEND) or F146(RECV). It is not necessary
to write the response process as a ladder, so the program is easier than the general-purpose
communication function.

The 1:1 or 1:N communication is available between our devices equipped with the computer link function
and the MEWTOCOL-COM. **[Our devices (e.g.)]** : PLC, temperature control unit, eco-power meter,
machine vision

**MEWTOCOL slave function**

- This function is to receive commands from the computer link, execute the process and send back the

results. Any special ladder program is not necessary to use this function. (Set the communication
conditions in the system registers.) It enables the 1:1 or 1:N communication with a master computer or
PLC.

- The program for the computer side must be written in BASIC or C language according to the

MEWTOCOL-COM. MEWTOCOL-COM contains the commands used to monitor and control PLC
operation.

**Note:**
It is necessary to set the system register of the communication port to the computer link for using this
function. Both the master and slave functions are available for the FP0R, however, only the slave
function is available for the tool and USB ports.

7-7

<!-- page: 92 -->
**7.4.2 MEWTOCOL Slave Function**

**Outline of operation**

**Command and response**

- Instructions issued by the computer to the PLC are called commands.

- Messages sent back to the computer from the PLC are called responses. When the PLC receives a

command, it processes the command regardless of the sequence program, and sends a response
back to the computer. On the computer side, the execution result of the command can be confirmed by
the transmitted response.

**MEWTOCOL-COM sketch**

- Communication is carried out in a conversational format, based on the MEWTOCOL-COM

communication procedures.

- Data is sent in ASCII format.

- The computer has the first right of transmission.

- The right of transmission shifts back and forth between the computer and the PLC each time a

7-8

<!-- page: 93 -->
**Format of command and response**
**Command message**
All command-related items should be noted in the text segment. The unit number must be specified

**1. Header (Start code)**
Commands must always have a "%" (ASCII code: H25) or a "<" (ASCII code: H3C) at the beginning of a
message.
**2. Unit number**
The unit number of the PLC to which you want to send the command must be specified. In 1:1
communication, the unit number "01" (ASCII code: H3031) should be specified. The unit number of the
PLC is specified by the system register.
**3. Text**
The content differs depending on the command. The content should be noted in all upper-case

**4. Check code**
BCC (block check code) for error detection using horizontal parity. The BCC should be created so that it
targets all of the text data from the header to the last text character.
The BCC starts from the header and checks each character in sequence, using the exclusive OR
operation, and replaces the final result with character text. It is normally part of the calculation program
and is created automatically.
The parity check can be skipped by entering "* *" (ASCII code: H2A2A) instead of the BCC.
**5. Terminator (End code)**
Messages must always end with a " [C] R" (ASCII code: H0D).

**Note: When writing**

- The method for writing text segments in the message varies depending on the type of command.

- If there is a large number of characters to be written, they may be divided and sent as several

commands, if there is a large number of characters in the value that was loaded, they may be divided
and several responses sent.

**Key Point:**

- With the FP0R, an expansion header "<" is supported to send single frame of up to 2048 characters as

|Type of header|No. of characters that can be sent in 1 frame|
|---|---|
|<br>% <br>|<br>Max. 118 characters<br>|
|<br><|<br>Max. 2048 characters|

7-9

<!-- page: 94 -->
**Response message**

**1. Header (Start code)**
A "%" (ASCII code: H25) or a "<" (ASCII code: H3C) must be at the beginning of a message.
The response must start with the same header that was at the beginning of the command.
**2. Unit number**
The unit number of the PLC that processed the command is stored here.
**3. Text**
The content of this varies depending on the type of command. If the processing is not completed

**4. Check code**
BCC (block check code) for error detection using horizontal parity. The BCC starts from the header and
checks each character in sequence, using the exclusive OR operation, and replaces the final result with
character text.
**5. Terminator (End code)**
There is always a " [C] R" (ASCII code: H0D) at the end of the message.

**Note: When reading**

- If no response is returned, the communication format may not be correct, or the command may not

have arrived at the PLC, or the PLC may not be functioning.
Check to make sure all of the communication specifications (e.g. baud rate, data length, and parity)
match between the computer and the PLC.

- If the response contains an "!" instead of a "$", the command was not processed successfully. The

response will contain a communication error code. Check the meaning of the error code.

- Unit number and command name are always identical in a command and its corresponding response

7-10

<!-- page: 95 -->
|Command name|Code|Description|
|---|---|---|
|<br>Read contact area|<br>RC<br>(RCS)<br>(RCP)<br>(RCC)|<br>Reads the on and off status of contacts.<br>-Specifies only one point.<br>-Specifies multiple contacts.<br>-Specifies a range in word units.|
|Write contact area|<br>WC<br>(WCS)<br>(WCP)<br>(WCC)|<br>Turns contacts on or off.<br>-Specifies only one point.<br>-Specifies multiple contacts.<br>-Specifies a range in word units.|
|Read data area|<br>RD|<br>Reads the contents of a data area.|
|Write data area|WD|Writes data to a data area.|
|Read timer/counter set<br>value area|RS|Reads the timer/counter setting value.|
|Write timer/counter set<br>value area|WS|Writes the timer/counter setting value.|
|Read timer/counter<br>elapsed value area|RK|Reads the timer/counter elapsed value.|
|Write timer/counter<br>elapsed value area|WK|Writes the timer/counter elapsed value.|
|Register or Reset<br>contacts monitored|MC|Registers the contact to be monitored.|
|Register or Reset data<br>monitored|MD|Registers the data to be monitored.|
|Monitoring start|MG|Monitors a registered contact or data using MD and MC.|
|Preset contact area (fill<br>command)|SC|Embeds the area of a specified range in a 16-point on and off<br>pattern.|
|Preset data area (fill<br>command)|SD|Writes the same contents to the data area of a specified<br>range.|
|Read system register|RR|Reads the contents of a system register.|
|Write system register|WR|Specifies the contents of a system register.|
|Read the status of PLC|RT|Reads the specifications of the programmable controller and<br>error codes if an error occurs.|
|Remote control|RM|<br>Switches the operation mode of the programmable controller.<br>(RUN mode <=> PROG. mode)|
|Abort|AB|Aborts communication.|

7-11

<!-- page: 96 -->
**7.4.3 Setting Communication Parameters**

**Tool port/COM port**
The settings for baud rate and communication format are entered using a programming tool.

**Note:** When the MEWTOCOL master is used, also select "Computer Link". (COM port only)

**Setting with FPWIN GR**
Select "Options" in the menu bar, and then select "PLC Configuration". Click **"Tool Port"** or **"COM Port"**
from the left list.

**No. 410 Unit number**
The unit number can be set within a range of 1 to 99.

**No. 412 Communication mode**
Select the operation mode of communication port operation mode. Click "Computer Link".

**No. 413 Communication Format setting**
The default setting of communication format is as below.
Set the communication format to match the external device connected to the communication port.
**(The terminator and header cannot be changed.)**
**Char. Bit: 8 bits**
**Parity: Odd**
**Stop Bit: 1 bit**
**Terminator: Setting disable**
**Header: Setting disable**

**No. 415 Baud rate setting**
The default setting for the baud rate is "9600 bps". Set the value to match the external device connected
to the communication port. For using the RS485 type, make the same setting as that of the baud rate
switches (19200 or 115200 bps).

**USB port**
The setting for the USB port is fixed. The setting for the communication parameter is not available.

7-12

<!-- page: 97 -->
**7.4.4 1:1 Communication (MEWTOCOL Slave Function)**

**Overview**
For a 1:1 computer link between the FP0R and a computer, and RS232C cable is needed.

|No.|Name|Set value|
|---|---|---|
|<br>No.410<br>|<br>Unit No.<br>|<br>1 <br>|
|<br>No.412<br>|<br>Communication mode<br>|<br>Computer link<br> <br>|
|<br>No.413<br>|<br>Communication format<br>|<br>Char. bit: ……<br>Parity: …..<br>Stop bit: …………<br>Terminator: ……..<br>Header: …………<br>7 bits/8 bits<br>None/Odd/Even<br>1 bit/2 bit<br>CR<br>No STX<br>|
|No.415|Baud rate|<br> <br>2400 to 115200 bps|

Note) The communication format and baud rate should be set to match the connected computer.
**Programming of computer link**

- For a computer link, a program should be created that allows command messages to be sent and

response messages to be received on the computer side. No communication program is required on
the PLC side. (Specify the communication format only by the system register.)

- The program for the computer side must be written in BASIC or C language according to the

MEWTOCOL-COM. MEWTOCOL-COM contains the commands used to monitor and control PLC
operation.
**Example of connection to the computer <1:1 communication>**

7-13

<!-- page: 98 -->
**7.4.5 1:N Communication (MEWTOCOL Slave Function)**

A computer and PLCs are connected through a commercially available RS232C-RS485 converter, and
the respective computer and PLCs are wired using an RS485 cable with crossover wiring.
The computer and the PLC communicate via commands and responses: The computer sends a
command specifying the unit number, and the PLC with that unit number sends a response back to the

**Note) LINEEYE CO., LTD SI-35 is recommended to be used as a converter. For the RS232C-type**
**COM port, a RS232C-RS485 conversion adapter is also required on the PLC side.**

**Setting of unit numbers**
By default, the unit number for each communication port is set to 1 in the system register settings.
There is no need to change this for 1:1 communication, but if 1:N communication is used to connect
multiple PLCs to the transmission line (e.g. in a C-NET), the unit number must be specified so that the
destination of the command can be identified.
The unit number is specified by using the system register.

|No.|Name|Set Value|
|---|---|---|
|<br>No. 410|<br>Unit number|<br>1 to 99 (Set the desired unit number)<br>(With a C-NET adapter, a maximum of 32 units<br>(stations) can be specified.)|
|No. 412|Communication mode|<br>Computer link|
|<br>No. 413|<br>Communication format<br>|<br>Char. bit: ……<br>Parity: …..<br>Stop bit: …………<br>Terminator: ……..<br>Header: …………<br>7 bits/8 bits<br>None/Odd/Even<br>1 bit/2 bit<br>CR<br>STX not exist|
|No. 415|Baud rate Note2)|<br> <br>2400 to 115200 bps|

Note1) The communication format and baud rate should be set to match the connected computer.
Note2) The baud rates of 300, 600 and 1200 bps can be specified by the SYS1 instruction.
For using the RS485 type, make the same setting as that of the baud rate switches (19200 or 115200
bps).

7-14

<!-- page: 99 -->
**7.4.6 MEWTOCOL Master**

Use the F145 (SEND) "Data send" or F146 (RECV) "Data receive" instruction to use the MEWTOCOL
master function.

**Communication port**
The MEWTOCOL master is not available for the tool port. It is available for the COM port only.

7-15

<!-- page: 100 -->
**Flowchart**

**With the above program, the procedures 1 to 3 are executed repeatedly.**
1. Updates the write data if the write data (DT50 and DT51) and the read data (DT60 and DT61) are
matched.
2. Writes the DT50 and DT51 of the local unit into the data DT0 and DT1 in the unit number 1 from the
COM port.
3. Reads the DT0 and DT1 in the unit number 1 into the data DT60 and DT61 of the local unit from the
COM port.

7-16

<!-- page: 101 -->
**7.4.7 Setting in Compatiblity Mode with FP0 (FP0 Compatibility Mode)**

**Setting Communication Parameters**
**Confirm that the model of the programming tool is FP0.**
Note) Only the salve function is available in the FP0 compatibility mode.
**Usable communication ports on FP0R (FP0 compatibility mode)**
Tool port
USB port (No communication parameter)
COM port (RS232C port)
**Tool port settings**

The unit number can be set within a range of 1 to 32.
**No. 411 Communication format**
Modem connection: Connect/Not Connect
Char. bit: 7 bits/8 bits

- Change the value to match the connected external device.
**No. 414 Baud rate setting**
The baud rate of 9600 or 19200 bps can be selected. Specify the value to match the connected external
device.

Select the computer link.
**No. 413 Communication Format**
**Char. Bit: 7 bits/8 bits**
**Parity: None/Odd/Even**
**Stop bit: 1 bit/2 bits**
**Terminator: CR**
**Header: STX not exist**

- Change the value to match the connected external device.
**No. 414 Baud rate**
Select one of the values from "300, 600, 1200, 2400, 4800, 9600 and 19200 bps".
**No. 415 Unit number**
The unit number can be set within a range of 1 to 32.
**No. 416 Modem enabled**
Check the box to connect a modem.

7-17

<!-- page: 102 -->
### **7.5 General-purpose Serial Communication**

**7.5.1 Overview**

- In general-purpose serial communication, data is sent and received over the communication port to and

from an external device such as an image processing device or a bar code reader.

- Data is read from and written to an external device connected to the communication port by means of

To send data to and receive it from an external device using the general-purpose serial communication
function, the data transmission and data reception functions described below are used. The F159
(MTRN) instruction and the "reception done" flag are used in these operations, to transfer data between
the PLC and an external device.
**Sending data** **Receiving data**
Data to be transmitted from the PLC is stored Data received from the communication port is stored
in the data register used as the send buffer in the receive buffer specified in the system register,
(DT). When F159(MTRN) is executed, the data and the "reception done" flag goes on. Data can be
is output from the communication port. received whenever the "reception done" flag is off.

- The terminator specified in the system register

is automatically added to the data that has
been sent.

- The maximum volume of data that can be

sent is 2048 bytes.

- When data is being received, the "reception done"

flag is controlled by the F159(MTRN) instruction.

- No terminator is included in the stored data.

- The maximum volume of data that can be received

is 4094 bytes.

**Key Point: In the compatibility mode with the FP0 (FP0 compatibility mode),**

**the F159(MTRN) instruction is changed to the F144(TRNS) instruction.**

**Communication Port**
Tool port
COM port

7-18

<!-- page: 103 -->
**7.5.2 Programming Example of General-purpose Serial Communication**

The F159(MTRN) instruction is used to send and receive data via the specified communication port.

**F159 (MTRN) instruction**
Data is sent and received via the specified COM port .

**Devices that can be specified for S:** Only data registers (DT) can be specified as the send buffer.
**Devices that can be specified for n:** WX, WY, WR, WL, SV, EV, DT, LD, I (I0 to ID), K, H
**Devices that can be specified for D:** Only the K constants (K0 and K1 only)

**Sending data**
The amount of data specified by n is sent to the external device from among the data stored in the data
table, starting with the area specified by S, through the communication port specified by D. Data can be
sent with the header and terminator automatically attached. A maximum of 2048 bytes can be sent.
When the above program is run, the eight bytes of data contained in DT101 to DT104 and stored in the
send buffer starting from DT100 are sent from the communication port.

**Receiving data**
Data can be received when the “reception done” flag is off. The received data is stored in the receive
buffer specified by the system register. When the reception of the data is completed (the terminator is
received), the “reception done” flag turns on, and subsequently, receiving data is prohibited. To receive
the next data, execute the F159 (MTRN) instruction and turn the “reception done” flag off to clear the
number of received bytes to 0. To receive data continuously without sending data, clear the number of
transmitted bytes to 0 (set “n” to “K0”), and then execute the F159 (MTRN) instruction.

**Binary communication**
Selecting “STX not exist” for the header and “None” for the terminator in the general-purpose serial
communication enables the binary communication.
Sending data: Sends the data of bytes to be specified.
Receiving data: Check the No. of bytes received before the process. At that time, the reception done flag
does not work.

7-19

<!-- page: 104 -->
**Data to be sent/received with FP0R**
Remember the following when accessing data in the FP0R send and receive buffers:

- If a header has been chosen in the communication format settings, the code STX (H02) will

automatically be added at the beginning of the data begin sent.

- The data without the code STX at the reception is stored in the receive buffer, and the “reception done”

flag turns on when the terminator (end code) is received. When the terminator has been set to “None”,
the “reception done” flag does not work.
However, if the code STX is added in the middle of the data, the number of received byte is cleared to
0, and the data is stored from the beginning of the receive buffer again.

- A terminator is automatically added to the end of the data being sent.

- There is no terminator on the data stored in the receive buffer.

**Sending data:**
Data written to the send buffer will be sent just as it is.

**Example:**
**The data “12345” is transmitted as an ASCII code to an external device.**

2. If DT100 is being used as the start address of send buffer, data will be stored in sequential order in
the data registers starting from the next register (DT101), in two-byte units consisting of the upper and

**Receiving data:**
The data of the receive area being read is ASCII code data.

**Example:**
**The data “12345** **[C]** **R” is transmitted from a device with RS232C port.**
If DT200 is being used as the receive buffer, received data will be stored in the registers starting from

7-20

<!-- page: 105 -->
**7.5.3 Sending Data**

Communication with external devices is handled through the data registers.
Data to be output is stored in the data register used as the send buffer (DT), and when the F159 (MTRN)
instruction is executed, the data is output from the communication port.

**Sample program for sending data**
The following program transmits the characters “ABCDEFGH (Hex)” to an external device using the
communication port.

The program described above is executed in the following sequence.
1) “ABCDEFGH” is converted to an ASCII code and stored in a data register.
2) The data is sent from the communication port using the F159 (MTRN) instruction.
**Explanatory diagram**

7-21

<!-- page: 106 -->
**Explanation of data table**

- Use an F0 (MV) or F95 (ASC) instruction to write the data to be transmitted to the transmission data

storage area specified in S.

**Transmission process**
When the execution condition of the F159 (MTRN) instruction turns on and the “transmission done” flag
R9039 is on, operation is as follows:
1. The number of transmission data [N] is preset in the start address of send buffer [S]. The “reception
done” flag R9038 is turned off, and the reception data number is cleared to 0.
2. The set data is transmitted in order from the lower-order byte in S+1 of the table.

- During transmission, the “transmission done” flag R9039 turns off.

- If system register 413 is set to header (start code) with STX, the header is automatically added to the

beginning of the data.

3. When all of the specified quantity of data has been transmitted, the S value is cleared to 0 and the
“transmission done” flag R9039 turns on.

**When you do not wish to add the terminator (end code) during transmissions:**

- Specify the number of bytes to be transmitted using a negative number.

- If you also do not wish to add a terminator to received data, set system register 413 to “Terminator
None”.
**Programming example:**

**Key Point:**

- Do not include the terminator (end code) in the transmission data. The terminator is added

automatically.

- When “STX exist” is specified for the header (start code) in system register 413, do not add the header

to the transmission data. The header is added automatically.

7-22

<!-- page: 107 -->
**7.5.4 Receiving Data**

**Data table for reception (receive buffer)**

Data input from the communication port is
stored in the receive buffer specified by the
system register, and the “reception done” flag
goes on. If the “reception done” flag is off, data
can be received at any time.

DT200 to DT204 are used as the receive buffer.
System register settings are as follows:

- System register 416: K200

- System register 417: K5

**Sample program for receiving data**

1) The data sent from external devices is stored in the receive buffer.
2) The “reception done” contact R9038 is turned on.
3) The received data is sent from the receive buffer to the area starting with data register DT0.
4) The F159 (MTRN) instruction is executed with no data to clear the number of received bytes and to
turn off the reception done” contact R9038. The system is now ready to receive the next data.
(The data in the receive buffer is not cleared.)

**Note:**
Be aware that the “reception done” flag R9038 changes even while a scan is in progress (e.g., if the
“reception done” flag is used multiple times as an input condition, there is a possibility of different
statuses existing within the same scan.) To prevent multiple read access to the special internal relay you
should generate a copy of it at the beginning of the program.

7-23

<!-- page: 108 -->
**Explanation of data table**
Data sent from an external device connected to the communication port is stored in the data registers
that have been set as the receive buffer.

                          - Specify the data registers in system register 416 to

419.

                          - The number of bytes of data received is stored in the

starting address of the receive buffer. The initial value
is 0.

                         - Received data is stored in the received data storage

area in order from the lower -order byte.

**Reception process**
When the “reception done” flag R9038 is off, operation takes place as follows when data is sent from an
external device. (The R9038 flag is off during the first scan after RUN).
1. Incoming data is stored in order from the lower-order byte of the 2nd-word area of the receive buffer.

2. When the terminator (end code) is received, the “reception done” flag R9038 turns on. Reception of
any further data is prohibited. When the terminator has been set to “None”, the “reception done” flag
does not turn on. Check the number of received bytes to judge whether the reception has completed
or not.
3. When an F159 (MTRN) instruction is executed, the “reception done” flag R9038 turns off (except the
case when the terminator has been set to “None”), the number of received bytes is cleared, and
subsequent data is stored in order from the lower-order byte.

**For repeated reception of data, perform the following steps:**
1. Receive data
2. Reception done (R9038: on, reception prohibited)
3. Process received data
4. Execute F159 (MTRN) (R9038: off, reception possible)
5. Receive subsequent data

                       - The “reception done” flag R9038 turns on when data

reception from the external device is completed.
Reception of any further data is prohibited.

                      - To receive subsequent data, you must execute the F159

(MTRN) instruction to turn off the “reception done” flag
R9038.

7-24

<!-- page: 109 -->
**7.5.5 Flag Operation in Serial Communication**

**Header: No-STX, Terminator: CR**
**Receiving data:**
**The “reception done” flag, the “transmission done” flag, and the F159 (MTRN) instruction are**

- For general-purpose serial communication, half-duplex transmission must be used.

- Reception is disabled when the “reception done” flag R9038 is on.

- When F159 (MTRN) is executed, the number of bytes received is cleared, and the address (write

pointer) in the receive buffer is reset to the initial address.

- Also, when F159 (MTRN) is executed, the error flag R9037, the “reception done” flag R9038 and the

“transmission done” flag R9039 goes off.

- Duplex transmission is disabled while F159 (MTRN) is being executed. The “transmission done” flag

R9039 must be observed.

- Reception stops if the error flag R9037 goes on. To resume reception, execute the F159 (MTRN)

instruction, which turns off the error flag.

**Note:**
Be aware that the “reception done” flag R9038 changes even while a scan is in progress (e.g., if the
“reception done” flag is used multiple times as an input condition, there is a possibility of different
statuses existing within the same scan.) To prevent multiple read access to the special internal relay you
should generate a copy of it at the beginning of the program.

7-25

<!-- page: 110 -->
**Header: STX, Terminator: ETX**
**Receiving data:**
**The “reception done” flag, the “transmission done” flag, and the F159 (MTRN) instruction are**

- The data is stored in the receive buffer in sequential order. When the header is received, the number of

bytes received is cleared, and the address (write pointer) in the receive buffer is reset to the initial
address.

- Reception is disabled while the “reception done” flag R9038 is on.

- Also, When F159 (MTRN) is executed, the number of bytes received is cleared, and the address (write

pointer) in the receive buffer is reset to the initial address.

- If there are two headers, data following the second header overwrites the data in the receive buffer.

- The “reception done” flag R9038 is turned off by the F159 (MTRN) instruction. Therefore, if F159

(MTRN) is executed at the same time the terminator is received, the “reception done” flag will not be
detected.

7-26

<!-- page: 111 -->
**Sending data:**
**The “reception done” flag, the “transmission done” flag, and the F159 (MTRN) instruction are**

- Header (STX) and terminator (ETX) are automatically added to the data being transmitted. The data is

transmitted to an external device.

- When the F159 (MTRN) instruction is executed, the “transmission done” flag R9039 goes off.

- Duplex transmission is disabled while F159 (MTRN) is being executed. The “transmission done” flag

R9039 must be observed.

7-27

<!-- page: 112 -->
**7.5.6 Changing Communication Mode Using F159(MTRN) Instruction**

An F159 (MTRN) instruction can be executed to change between general-purpose serial communication
mode and computer link mode. To do so, specify H8000 for n (the number of transmission bytes) and
execute the instruction.

**Changing from “general-purpose” to “computer link”**

**Changing from “computer link” to “general-purpose”**

R9032: The COM port mode flag turns on when general-purpose serial communication mode is selected.

**Note:**
When the power is turned on, the operating mode selected in system register 412 takes effect.
It is not possible to change to the MODBUS RTU mode.

7-28

<!-- page: 113 -->
**7.5.7 Setting Communication Parameters**

**Tool port/COM port**
The settings for baud rate and communication format of the tool port are entered using a programming
tool.
**Setting with FPWIN GR**
Select "Options" in the menu bar, and then select "PLC Configuration". Click **"Tool Port"** or **"COM Port"**
from the left list.

**No. 410 Unit number**
The unit number can be set within a range of 1 to 99.
**No. 412 Communication mode**
Select the operation mode of communication port operation mode. Click "General communication".
**No. 413 Communication Format setting**
The default setting of communication format is as below.
Set the communication format to match the external device connected to the communication port.
**(The terminator and header cannot be changed.)**
**Char. Bit: 8 bits**
**Parity: Odd**
**Stop Bit: 1 bit**
**Terminator: CR**
**Header: STX not exist**
**No. 415 Baud rate setting**
The default setting for the baud rate is "9600 bps". Set the value to match the external device connected
to the communication port. For using the RS485 type, make the same setting as that of the baud rate
switches (19200 or 115200 bps).
**No. 416 Starting address for data received (For the tool port: No. 420)**
**No. 417 Buffer capacity setting for data received (For the tool port: No. 421)**
For the general-purpose serial communication, setting "Receive buffer" is required.
To change this area, specify the starting address using system register No. 416 or 420 and the volume
(number of words) using No. 417or 421. The receive buffer layout is shown below. When setting for the
tool port and the COM port both, do not specify the same buffer number.

7-29

<!-- page: 114 -->
**7.5.8 Connection with 1:1 Communication (General-purpose Serial**
**Communication)**

|No.|Name|Set Value|
|---|---|---|
|<br>No. 412|<br>Selection of communication mode|<br>General-purpose serial communication|
|<br>No. 413|<br>Communication format<br>|<br>Char. bit: ……<br>Parity: …..<br>Stop bit: …………<br>Terminator: ……..<br>Header: …………<br>7 bits/8 bits<br>None/Odd/Even<br>1 bit/2 bits<br>CR/CR+LF/None/ETX<br>STX not exist|
|No. 415|Baud rateNote1)|<br> <br>2400 to 115200 bps|
|<br>No. 416<br>No. 420|<br>Starting address for receive buffer<br>Note2) <br>|<br>C10, 14, 16: DT0 to DT12314<br>C32, T32, F32: DT0 to DT32764<br>(Default setting: Tool port: DT4096,<br>COM port: DT0|
|No. 417<br>No. 421|Receive buffer capacityNote1)|<br>0 to 2048 words (Default setting: 2048 words)|

Note1) The baud rates of 300, 600 and 1200 bps can be specified by the SYS1 instruction. However, the

setting value of the system register cannot be changed. For using the RS485 type, make the
same setting as that of the baud rate switches (19200 or 115200 bps).
Note2) No. 416 and 417 is the COM port. No. 420 and 421 is the tool port.

7-30

<!-- page: 115 -->
**7.5.9 1:N Communication (General-purpose Serial Communication)**

The FP0R and the external units are connected using an RS485 cable. Using the protocol that matches
the external units, the F159 (MTRN) instruction is used to send and receive data.

|No.|Name|Set Value|
|---|---|---|
|<br>No. 412|<br>Selection of communication mode|<br>General-purpose serial communication|
|<br>No. 413|<br>Communication format<br>|<br>Char. bit: ……<br>Parity: …..<br>Stop bit: …………<br>Terminator: ……..<br>Header: …………<br>7 bits/8 bits<br>None/Odd/Even<br>1 bit/2 bits<br>CR/CR+LF/None/ETX<br>STX not exist|
|No. 415|Baud rateNote２)|<br> <br>2400 to 115200 bps|
|<br>No. 416<br>No. 420|<br>Starting address for receive buffer<br>Note3) <br>|<br>C10, 14, 16: DT0 to DT12314<br>C32, T32, F32: DT0 to DT32764<br>(Default setting: Tool port: DT4096,<br>COM port: DT0)|
|No. 417<br>No. 421|Receive buffer capacityNote3)|<br>0 to 2048 words|

Note1) The communication format and baud rate should be set to match the connected devices.
Note2) The baud rates of 300, 600 and 1200 bps can be specified by the SYS1 instruction. However, the

setting value of the system register cannot be changed. For using the RS485 type, make the
same setting as that of the baud rate switches (19200 or 115200 bps).
Note3) No. 416 and 417 is the COM port. No. 420 and 421 is the tool port.

7-31

<!-- page: 116 -->
**7.5.10 Settings in Compatibility Mode with FP0 (FP0 Compatibility Mode)**

**Programming Example of General-purpose Serial Communication in FP0 compatibility mode**
The high-level instruction F144(TRNS) is used to send and receive data via the COM port (RS232C port).
(The F159(MTRN) instruction is used in the normal FP0R mode.)

**Key Point: In the FP0 compatibility mode, the F144(TRNS) instruction is used instead of**

**F159(MTRN) instruction.**

**F144(TRNS) instruction**
Data is sent and received between the FP0R and an external device via the COM port (RS232C port).

**Devices that can be specified for S:** Only data registers (DT) can be specified as the send buffer.
**Devices that can be specified for n:** WX, WY, WR, WL, SV, EV, DT, LD, I (I0 to ID), K, H

**Sending data**
The amount of data specified by n is sent to the external device from among the data stored in the data
table, starting with the area specified by S, through the COM port specified by D. Data can be sent with
the header and terminator automatically attached. A maximum of 2048 bytes can be sent. When the
above program is run, the eight bytes of data contained in DT101 to DT104 and stored in the send buffer
starting from DT100 are sent from the COM port.

**Receiving data**
Data can be received when the “reception done” flag is off. The received data is stored in the receive
buffer specified by the system register. When the reception of the data is completed (the terminator is
received), the “reception done” flag (R9038) turns on, and subsequently, receiving data is prohibited. To
receive the next data, execute the F144(TRNS) instruction and turn the “reception done” flag (R9038) off
to clear the number of received bytes to 0. To receive data continuously without sending data, clear the
number of transmitted bytes to 0 (set “n” to “K0”), and then execute the F144 (TRNS) instruction.

7-32

<!-- page: 117 -->
**Setting Communication Parameters**
**Confirm that the model of the programming tool is FP0.**
**Usable communication port**
COM port (RS232C port)
**COM port (RS232C port) settings**

Select "General communication".
**No. 413 Communication Format setting**
Char. Bit: 7 bits/8 bits
Parity: None/Odd/Even
Stop bit: 1 bit/2 bits
Terminator: End code: CR/CR+LF/None/ETX
Header: STX not exist/STX

- Specify the value to match the connected external device.
**No. 414 Baud rate setting**
Select one of the values from "300, 600, 1200, 2400, 4800, 9600 and 19200 bps".
**No. 415 Unit number**
The unit number can be set within a range of 1 to 99.
**No. 417 Starting address for data received**
**No. 417 Buffer capacity setting for data received**
For the general-purpose serial communication, setting "Receive buffer" is required.
To change this area, specify the starting address using system register No.417 and the volume (number
of words) using No.418. The receive buffer layout is shown below.

**Starting address for data received** C10,C14,C16: DT0 to DT1659
C32    : DT0 to DT6143
T32    : DT0 to DT16383
(Default: Tool port: DT4096 COM(RS232C) port: DT0)
**Buffer capacity setting for data received** C10, C14, C16: 0 to 1660 words (Default: 1660 words)
C32: 0 to 6144 words (Default: 6144 words)
T32: 0 to 16384 words (Default: 16384 words)

7-33

<!-- page: 118 -->
### **7.6 PC(PLC) link Function**

**7.6.1 Overview**

A system can be configured for the PC(PLC) link (MEWNET-W0) with the FP0R.

- Exclusive internal relays "link relays (L)" and data registers "link registers (LD)" are shared between the

connected PLCs.

- Turning on a link relay contact in one PLC turns on the same link relay in all other PLCs on the same

network.

- Likewise, if the contents of a link register in one PLC are changed, the values of the same link register

are changed in all PLCs on the same network.

- The status of the link relays and link registers in any one PLC is fed back to all of the other PLCs

connected to the network, so control of data that needs to be consistent throughout the network, such
as target production values and type codes, can easily be implemented to coordinate the data, and the
data of all units are updated at the same time.

**PLCs connectable to the PC link via MEWNET-W0**

- FP2 Multi Communication Unit (Using Communication cassette RS485 type)

- FP-X (Using Communication cassette RS485 type)

- FPΣ (Using Communication cassette RS485 type)

- FP0R (RS485 type)

7-34

<!-- page: 119 -->
**Operation of PLC link**
Turning on a link relay contact in one PLC turns on the same link relay in all other PLCs on the same
network.
Likewise, if the contents of a link register in one PLC are changed, the values of the same link register
are changed in all PLCs on the same network.

**Link relay**
Link relay L0 for unit no.1 is turned on. The status change is fed back to the programs of the other units,
and Y0 of the other units is set to TRUE.

**Link register**
A constant of 100 is written to link register LD0 of unit no.1.
The contents of LD0 in the other units are also changed to a constant of 100.

**Communication port**
It is available for the COM port only.

7-35

<!-- page: 120 -->
**7.6.2 Setting of Unit Numbers**

By default, the unit number for the communication port is set to 1 in the system registers.
In a PC(PLC) link that connects multiple PLCs on the same transmission line, the unit number must be
set in order to identify the different PLCs.

The unit number is specified either by using **the SYS1 instruction** or **the system register** .

Note1) The priority order for unit number settings is as follows:

1. SYS1 instruction
2. System registers
Note2) Unit numbers should be set sequentially and consecutively, starting from 1, with no breaks

between them. If there is a missing unit number, the transmission time will be longer.
Note3) If fewer than 16 units are linked, the transmission time can be shortened by setting the largest

unit number in system register no. 47.

Unit numbers are the numbers to identify the different PLCs on the same network. The same number
must not be used for more than one PLC on the same network.

**Note:**
**When using the PC(PLC) link with the RS232C, the number of units is 2.**

7-36

<!-- page: 121 -->
**7.6.3 Setting Communication Parameters: PC(PLC) Link**

**Settings for baud rate and communication format**
The settings for baud rate and communication format of the COM port are entered using a programming
tool.

**Setting with FPWIN GR**
Select "Options" in the menu bar, and then select "PLC Configuration". Click the "COM Port" tab.

**No. 410 Unit number**
The unit number can be set within a range of 1 to 16.

**No. 412 Communication Mode**
Click on, and select “PC Link”.

**Key Point:**
When using a PC(PLC) link, the communication format and baud rate are fixed:

|No.|Name|Set Value|
|---|---|---|
|<br>No. 413|<br>Communication format|<br>Char. bit: ……<br>Parity: …..<br>Stop bit: …………<br>Terminator: ……..<br>Header: …………<br>8 bits<br>Odd<br>1 bit<br>CR<br>STX not exist|
|No. 415|Baud rate setting for COM1 port|<br> <br>115200 bps|

7-37

<!-- page: 122 -->
**7.6.4 Link Area Allocation**

The link relays and link registers to be used in the PC(PLC) link are allocated in the link area of the CPU
unit. Link area allocations are specified by setting the system registers of the CPU unit.

|No.||Name|Default<br>value|Set value|
|---|---|---|---|---|
|For<br>PC<br>(PLC)<br>link 0|40|Range of link relays used for PC(PLC) link|<br>0|0 to 64 words|
|For<br>PC<br>(PLC)<br>link 0|<br>41|<br>Range of link data registers used for PC(PLC) link|<br>0|<br>0 to 128 words|
|For<br>PC<br>(PLC)<br>link 0|<br>42|<br>Starting number for link relay transmission|<br>0|<br>0 to 63|
|For<br>PC<br>(PLC)<br>link 0|<br>43|<br>Link relay transmission size|<br>0|<br>0 to 64 words|
|For<br>PC<br>(PLC)<br>link 0|<br>44|<br>Starting number for link data register transmission|<br>0|<br>0 to 127|
|For<br>PC<br>(PLC)<br>link 0|<br>45|<br>Link data register transmission size|<br>0|<br>0 to 127 words|
|For<br>PC<br>(PLC)<br>link 0|<br>46|<br>PC(PLC) link switch flag|<br>Normal|<br>Normal: 1st half<br>Reverse: 2nd half<br>|
|For<br>PC<br>(PLC)<br>link 0|47|Maximum unit number setting for MEWNET-W0<br>PC(PLC) link|16|<br>1 to 16~~Note)~~|
|For<br>PC<br>(PLC)<br>link 1|46|<br>PC(PLC) link switch flag|Normal|Normal: 1st half<br>Reverse: 2nd half|
|For<br>PC<br>(PLC)<br>link 1|50|Range of link relays used for PC(PLC) link|0|<br>0 to 64 words|
|For<br>PC<br>(PLC)<br>link 1|<br>51|<br>Range of link data registers used for PC(PLC) link|<br>0|<br>0 to 128 words|
|For<br>PC<br>(PLC)<br>link 1|<br>52|<br>Starting number for link relay transmission|<br>64|<br>64 to 127|
|For<br>PC<br>(PLC)<br>link 1|<br>53|<br>Link relay transmission size|<br>0|<br>0 to 64 words|
|For<br>PC<br>(PLC)<br>link 1|<br>54|<br>Starting number for link data register transmission|<br>128|<br>128 to 255|
|For<br>PC<br>(PLC)<br>link 1|<br>55|<br>Link data register transmission size|<br>0|<br>0 to 127 words<br>|
|For<br>PC<br>(PLC)<br>link 1|<br>57|<br>Maximum unit number setting for MEWNET-W0<br>PC(PLC) link|<br>16|<br>1 to 16~~Note)~~|

Note) The same maximum unit number should be specified for all the PLCs connected in the PC(PLC)

link.

- Link areas consist of link relays and link registers, and are divided into areas for PC(PLC) link 0 and

PC(PLC) link 1 and used with those units.

- The link relay which can be used in an area for either PC(PLC) link 0 or PC(PLC) link 1 is maximum

1024 points (64 words), and the link register is maximum 128 words.

**Note:**
The PC link 1 can be used to connect with the second PC link W0 of the FP2 Multi Communication Unit
(MCU). At that time, the link relay number and link register number for the PC link can be the same
values as the FP2 (from WL64, from LD128).

7-38

<!-- page: 123 -->
**Example of allocation**
The areas for PC(PLC) link are divided into send areas and receive areas. The link relays and link
registers are sent from the send area to the receive area of a different PLC. Link relays and link registers
with the same numbers as those on the transmission side must exist in the receive area on the receiving
side.

**For PC(PLC) link 0**

|No.|Name|Setting for various units||||
|---|---|---|---|---|---|
|<br>**No.**|<br>**Name**|<br>**No. 1**|<br>**No. 2**|<br>**No. 3**|<br>**No. 4**|
|40|Range of link relays used|<br>64||||
|<br>42|<br>Starting No. of word for link relay transmission|<br>0|<br>20|<br>40|<br>0|
|<br>43|<br>Link relay transmission size|<br>20||<br>24|<br>0|

Note) No.40 (range of link relays used) must be set to the same range for all the units.

|No.|Name|Setting for various units||||
|---|---|---|---|---|---|
|<br>**No.**|<br>**Name**|<br>**No. 1**|<br>**No. 2**|<br>**No. 3**|<br>**No. 4**|
|41|Range of link registers used|<br>128||||
|<br>44|<br>Starting No. for link register transmission|<br>0|<br>40|<br>80|<br>0|
|<br>45|<br>Link register transmission size|<br>40||<br>48|<br>0|

Note) No.41 (range of link registers used) must be set to the same range for all the units.

When link areas are allocated as shown above, the No.1 send area can be sent to the No.2, No.3 and
No.4 receive areas. Also, the No.1 receive area can receive data from the No.2 and No.3 send areas.
No.4 is allocated as a receive area only, and can receive data from No.1, No.2 and No.3, but cannot
transmit it to other stations.

7-39

<!-- page: 124 -->
**For PC(PLC) link 1**

|No.|Name|Setting for various units||||
|---|---|---|---|---|---|
|<br>**No.**|<br>**Name**|<br>**No. 1**|<br>**No. 2**|<br>**No. 3**|<br>**No. 4**|
|50|Range of link relays used|<br>64||||
|<br>52|<br>Starting No. of word for link relay transmission|<br>64|<br>84|<br>104|<br>64|
|<br>53|<br>Link relay transmission size|<br>20||<br>24|<br>0|

Note) No.50 (range of link relays used) must be set to the same range for all the units.

|No.|Name|Setting for various units||||
|---|---|---|---|---|---|
|<br>**No.**|<br>**Name**|<br>**No. 1**|<br>**No. 2**|<br>**No. 3**|**No. 4**|
|51|Range of link registers used|<br>128||||
|<br>54|<br>Starting No. for link register transmission|<br>128||<br>208|<br>128|
|<br>55|<br>Link register transmission size|<br>40||<br>48|<br>0|

Note) No.51 (range of link registers used) must be set to the same range for all the units.

When link areas are allocated as shown above, the No.1 send area can be sent to the No.2, No.3 and
No.4 receive areas. Also, the No.1 receive area can receive data from the No.2 and No.3 send areas.
No.4 is allocated as a receive area only, and can receive data from No.1, No.2 and No.3, but cannot
transmit it to other stations.

**Note:**
The PC link 1 can be used to connect with the second PC link W0 of the FP2 Multi Communication Unit
(MCU). At that time, the link relay number and link register number for the PC link can be the same
values as the FP2 (from WL64, from LD128).

7-40

<!-- page: 125 -->
**Partial use of link areas**
In the link areas available for PC(PLC) link, link relays with a total of 1024 points (64 words) and link
registers with a total of 128 words can be used. This does not mean, however, that it is necessary to
reserve the entire area. Parts of the area which have not been reserved can be used as internal relays
and internal registers.

|No.|Name|No.|
|---|---|---|
|<br>No.40|<br>Range of link relays used|<br>50|
|<br>No.42|<br>Starting No. of word for link relay transmission|<br>20|
|<br>No.43|<br>Link relay transmission size|<br>20|

With the above settings, the 14 words (224 points) consisting of
WL50 to WL63 can be used as internal relays.

|No.|Name|No.|
|---|---|---|
|<br>No.41|<br>Range of link registers used|<br>100|
|<br>No.44|<br>Starting No. for link register transmission|<br>40|
|<br>No.45|<br>Link register transmission size|<br>40|

With the above settings, the 28 words consisting of LD100 to
LD127 can be used as internal registers.

7-41

<!-- page: 126 -->
**Note: Precautions When Allocating Link Areas**
If a mistake is made when allocating a link area, be aware that an error will result, and communication
will be disabled.

**Avoid overlapping send areas**
When sending data from a send area to the receive area of another PLC, there must be a link relay and
link register with the same number in the receive area on the receiving side. In the example shown below,
there is an area between No.2 and No.3 which is overlapped, and this will cause an error, so that
communication cannot be carried out.

|No.|Name|Set value of various control units|||
|---|---|---|---|---|
|<br>**No.**|<br>**Name**|<br>**No. 1**|<br>**No. 2**|<br>**No. 3**|
|No.40|Range of link relays used|<br>64|||
|<br>No.42|<br>Starting No. of word for link relay transmission|<br>0|<br>20|<br>30|
|<br>No.43|<br>Link relay transmission size|<br>20||<br>34|

**Invalid allocations**
The allocations shown below are not possible, neither for link relays nor for link registers:

**- Send area is split**

**- Send and receive areas are split into multiple segments**

7-42

<!-- page: 127 -->
**7.6.5 Setting the Largest Unit Number for PC(PLC) Link**

The largest unit number can be set using system register no.47 (using system register no.57 for
PC(PLC) link 1).

|No. of units linked|Setting contents|
|---|---|
|<br>2|<br>1st unit: Unit no. 1 is set<br>2nd unit: Unit no. 2 is set<br>A largest unit no. of 2 is set for each.|
|4|<br>1st unit: Unit no. 1 is set<br>2nd unit: Unit no. 2 is set<br>3rd unit: Unit no. 3 is set<br>4th unit: Unit no. 4 is set<br>A largest unit no. of 4 is set for each.|
|n|<br>Nth unit: Unit no. n is set<br>A largest unit no. of n is set for each.|

**Note:**

- Unit numbers should be set sequentially and consecutively, starting from 1, with no breaks between

them. If there is a missing unit number, the transmission time will be longer.

- If fewer than 16 units are linked, the transmission time can be shortened by setting the largest unit

number in system register no.47 (in system register no.57 for PC(PLC) link 1).

- For all PLCs which are linked, the same value should be set for the largest unit number.

- If there are fewer than 16 units linked and the largest unit number has not been set (default=16), or the

largest unit number has been set but the unit number settings are not consecutive, or the unit number
settings are consecutive but there is a unit for which the power supply has not been turned on, the
response time for the PC(PLC) link (the link transmission cycle) will be longer.

**Reference:** <7.6.7 PC(PLC) Link Response Time>

**Setting PC(PLC) link switching flag**
PC(PLC) link switching flag can be set using system register no. 46.
If it is set to 0 (default value), the first half of the link relays and registers are used. If it is set to 1, the

7-43

<!-- page: 128 -->
**7.6.6 Monitoring**

When using a PC(PLC) link, the operation status of the links can be monitored using the following relays.

**Transmission assurance relays**
**For PC(PLC) link 0: R9060 to R906F (correspond to unit no. 1 to 16)**
**For PC(PLC) link 1: R9080 to R908F (correspond to unit no. 1 to 16)**
If the transmission data from a different unit is being used with the various PLCs, check to make sure the
transmission assurance relay for the target unit is on before using the data.
Exclusive internal relays "link relays (L)" and data registers "link registers (LD)" are shared between the

**Operation mode relays**
**For PC(PLC) link 0: R9070 to R907F (correspond to unit no. 1 to 16)**
**For PC(PLC) link 1: R9090 to R909F (correspond to unit no. 1 to 16)**
The operation modes (RUN/PROG.) can be checked for any given PLC.

**PLC link transmission error relay R9050**
This relay goes on if a problem is detected during transmission.

**Key Point: Monitoring the PC(PLC) link status**
Using a programming tool, the PC(PLC) link status items, such as the transmission cycle time and the
number of times that errors have occurred, can be monitored.

Using FPWIN GR: Select [Status Display] under [Online] in the menu. Click the [PC link] button after the

[Status Display] screen is shown.

Using FPWIN Pro: Select [PLC Link Status] under [Online] in the menu.

**Note:** Remote programming of the linked PLCs is not possible from the programming tool.

7-44

<!-- page: 129 -->
**7.6.7 PC(PLC) Link Response Time**

The maximum value for the transmission time (T) of one cycle can be calculated using the following
formula.

The various items in the formula are calculated as described below.

- 1 Ts (transmission time per station)
Ts = scan time + Tpc (PC(PLC) link sending time)

Tpc = Ttx (sending time per byte) x Pcm (PLC link sending size)
Ttx = 1/(baud rate x 1000) x 11 ms …. Approx. 0.096 ms at 115.2 kbps
Pcm = 23 + (number of relay words + number of register words) x 4

- 2 Tlt (link table sending time)
Tlt = Ttx (sending time per byte) x Ltm (link table sending size)

Ttx = 1/(baud rate x 1000) x 11 ms …. Approx. 0.096 ms at 115.2 kbps
Ltm = 13 + 2 x n (n = number of stations being added)

- 3 Tso (master station scan time)
This should be confirmed using the programming tool.

- 4 Tlk (link addition processing time) …. If no stations are being added, Tlk = 0.
Tlk = Tlc (link addition command sending time) + Twt (addition waiting time) + Tls (sending time for
command to stop transmission if link error occurs) + Tso (master station scan time)

Tlc = 10 x Ttx (sending time per byte)
Ttx = 1/(baud rate x 1000) x 11 ms …. Approx. 0.096 ms at 115.2 kbps
Twt = Initial value 400 ms (can be changed using SYS1 system register instruction)
Tls = 7 x Ttx (sending time per byte)
Ttx = 1/(baud rate x 1000) x 11 ms …. Approx. 0.096 ms at 115. 2 kbps
Tso = Master station scan time

**Calculation example 1**
**When all stations have been added to a 16-unit link, the largest station number is 16, relays and**
**registers have been evenly allocated, and the scan time for each PLCs is 1 ms.**
Ttx = 0.096  Each Pcm = 23 + (4 + 8) x 4 = 71 bytes  Tpc = Ttx x Pcm = 0.096 x 71 ≒ 6.82 ms
Each Ts = 1 + 6.82 = 7.82 ms  Tlt = 0.096 x (13 + 2 x 16) = 4.32 ms
Given the above conditions, the maximum value for the transmission time (T) of one cycle will be:
**T max. = 7.82 x 16 + 4.32 + 1 = 130.44 ms**

**Calculation example 2**
**When all stations have been added to a 16-unit link, the largest station number is 16, relays and**
**registers have been evenly allocated, and the scan time for each PLC is 5 ms**
Ttx = 0.096  Each Pcm = 23 + (4 + 8) x 4 = 71 bytes  Tpc = Ttx x Pcm = 0.096 x 71 ≒ 6.82 ms
Each Ts = 5 + 6.82 = 11.82 ms  Tlt = 0.096 x (13 + 2 x 16) = 4.32 ms

**Given the above conditions, the maximum value for the transmission time (T) of one cycle will**
**be:**
**T max. = 11.82 x 16 + 4.32 + 5 = 198.44 ms**

7-45

<!-- page: 130 -->
**Calculation example 3**
**When all but one station have been added to a 16-unit link, the largest station number is 16,**
**relays and registers have been allocated evenly, and the scan time for each PLC is 5 ms.**
Ttx = 0.096  Each Ts = 5 + 6.82 = 11.82 ms
Tlt = 0.096 x (13 + 2 x 15) ≒ 4.13 ms
Tlk = 0.96 + 400 + 0.67 + 5 ≒ 407 ms
Note: The default value for the addition waiting time is 400 ms.

Given the above conditions, the maximum value for the transmission time (T) of one cycle will be:
**T max. = 11.82 x 15 + 4.13 + 5 + 407 = 593.43 ms**

**Calculation example 4**
**When all stations have been added to an 8-unit link, the largest station number is 8, relays and**
**register have been evenly allocated, and the scan time for each PLC is 5 ms.**
Ttx = 0.096  Each Pcm = 23 + (8 + 16) x 4 = 119 bytes
Tpc = Ttx x Pcm = 0.096 x 119 ≒ 11.43 ms
Each Ts = 5 + 11.43 = 16.43 ms  Tlt = 0.096 x (13 + 2 x 8) ≒ 2.79 ms

Given the above conditions, the maximum value for the transmission time (T) of one cycle will be:
**T max. = 16.43 x 8 + 2.79 + 5 = 139.23 ms**

**Calculation example 5**
**When all stations have been added to a 2-unit link, the largest station number is 2, relays and**
**registers have been evenly allocated, and the scan time for each PLC is 5 ms.**
Ttx = 0.096  Each Pcm = 23 + (32 + 64) x 4 = 407 bytes
Tpc = Ttx x Pcm = 0.096 x 407 ≒ 39.072 ms
Each Ts = 5 + 39.072 = 44.072 ms  Tlt = 0.096 x (13 + 2 x 2) ≒ 1.632 ms

Given the above conditions, the maximum value for the transmission time (T) of one cycle will be:
**T max. = 44.072 x 2 + 1.632 + 5 = 94.776 ms**

**Calculation example 6**
**When all stations have been added to a 2-unit link, the largest station number is 2, 32 relays and**
**2 register words have been evenly allocated, and the scan time for each PLC is 1 ms.**
Ttx = 0.096  Each Pcm = 23 + (1 + 1) x 4 = 31 bytes
Tpc = Ttx x Pcm = 0.096 x 31 ≒ 2.976 ms
Each Ts = 1 + 2.976 = 3.976 ms  Tlt = 0.096 x (13 + 2 x 2) ≒ 1.632 ms

Given the above conditions, the maximum value for the transmission time (T) of one cycle will be:
**T max. = 3.976 x 2 + 1.632 + 1 = 10.584 ms**

**Note:**

- In the description, “stations that have been added” refers to stations which are connected between

station no. 1 and the largest station number and for which the power supply has been turned on.

- Comparing examples 2 and 3, the transmission cycle time is longer if there is one station that has not

been added to the link. As a result the PC(PLC) link response time is longer.

- The SYS1 instruction can be used to minimize the transmission cycle time even if there are one or

more stations that have not been added to the link.

7-46

<!-- page: 131 -->
**Reducing the transmission cycle time when there are stations that have not been added**
If there are stations that have not been added to the link, the Tlk time (link addition processing time) and
with this the transmission cycle time will be longer.

With the SYS1 instruction, the link addition waiting time Twt in the above formula can be reduced. Thus,
SYS1 can be used to minimize the increase in the transmission cycle time.

**<Programming example of SYS1 instruction>**

**(SYS1, M PCLK1T0, 100)**

Function: Setting SYS1 to change the waiting time for a link to be added to the PC(PLC) link from the

default value of 400 ms to 100 ms.
Keywords: Setting for key word no. 1: PCLK1T0

Permissible range for key word no. 2: 10 to 400 (10 ms to 400 ms)

**Note:**
**If there are any units that have not been added to the link, the setting should not be changed as**
**long as a longer link transmission cycle time does not cause any problem.**

- The SYS1 instruction should be executed at the beginning of the program, at the rise of R9014. The

same waiting time should be set for all linked PLCs.

- The waiting time should be set to a value of at least twice the maximum scan time for any of the PLCs

connected to the link.

- If a short waiting time has been set, there may be PLCs that cannot be added to the link even if their

power supply is on. (The shortest time that can be set is 10 ms.)

7-47

<!-- page: 132 -->
**Error detection time for transmission assurance relays**
The power supply of any given PLC fails or is turned off, it takes (as a default value) 6.4 seconds for the
transmission assurance relay of the PLC to be turned off at the other stations. This time period can be
shortened using the SYS1 instruction.

**<Programming example of SYS1 instruction>**

**(SYS1, M PCLK1T1, 100)**

Function: Setting SYS1 to change the time that the PC(PLC) link transmission assurance is off from the

default value of 6400 ms to 100 ms.
Keywords: Setting for key word no. 1: PCLK1T1

Permissible range for key word no. 2: 100 to 6400 (100 ms to 6400 ms)

**Note:**
**The setting should not be changed as long as a longer transmission assurance relay detection**
**time does not cause any problems.**

- The SYS1 instruction should be executed at the beginning of the program, at the rise of R9014. The

same time should be set for all linked PLCs.

- The time should be set to a value of at least twice the maximum transmission cycle time when all of the

PLCs are connected to the link.

- If short time has been set, the transmission assurance relay may not function properly. (The shortest

time that can be set is 100 ms.)

7-48

<!-- page: 133 -->
### **7.7 MODBUS RTU Communication**

**7.7.1 Overview of Functions**

- The MODBUS RTU protocol enables the communication between the FP0R and other devices

(including our FP-X, FP-e, Programmable display GT series, KT temperature control unit and MODBUS
device made by other companies).

- Enables to have conversations if the master unit sends instructions (command messages) to slave

units and the slave units respond (response messages) according to the instructions.

- Enables the communication between the devices of max. 99 units as the master function and slave

function is equipped.

**About MODBUS RTU**

- The MODBUS RTU communication is a function for the master unit to read and write the data in slave

units communicating between them.

- There are ASCII mode and RTU (binary) mode in the MODBUS protocol, however, the FP0R is

supported with the RTU (binary) mode only.

**Master function**
Writing and reading data for various slaves is available using the F145 (SEND) and F146 (RECV)
instructions.
Individual access to each slave and the global transmission is possible.
Use Type II instructions of F145 and F146 (Type directly specifying MODBUS address) to
communication with MODBUS devices made by other companies.

**Slave function**
If the slave units receive a command message from the master unit, they send back the response
message corresponding to the content.
Do not execute the F145 (SEND) or F146 (RECV) instructions when the unit is used as a slave unit.

7-49

<!-- page: 134 -->
|START|ADDRESS|FUNCTION|DATA|CRC CHECK|END|
|---|---|---|---|---|---|
|<br>3.5-character time|<br>8 bits||<br>n*8 bits|<br>16 bits|<br>3.5-character time|

**ADDRESS (Unit No.)** 8 bits, 0 to 99 (decimal)
Note1) 0= Broadcast address
Note2) Slave unit No. is 1 to 99 (decimal)
Note3) For MODBUS, 0 to 247 (decimal)
**FUNCTION** 8 bits
**DATA** Varies depending on commands.
**CRC** 16 bits
**END** 3.5-character time (Differs depending on baud rate. Refer to reception
judgement time.)

**Response in normal status**
The same message as a command is returned for single write command.
A part of a command message (6 bytes from the beginning) is returned for multiple write command.

**Response in abnormal status**
In case a parameter disabled to be processed is found in a command (except transmission error)

**Error code contents**

1: Function code error
2: Device number error (out of range)
3: Device quantity error (out of range)

**Reception done judgment time**
The process for receiving a message completes when the time that is exceeding the time mentioned
below has passed after the final data was received.

|Baud rate|Reception done judgment time|
|---|---|
|<br>2400|<br>Approx. 13.3 ms|
|<br>4800|<br>Approx. 6.7 ms|
|<br>9600|<br>Approx. 3.3 ms|
|<br>19200|<br>Approx. 1.7 ms|
|<br>38400|<br>Approx. 0.8 ms|
|<br>57600|<br>Approx. 0.6 ms|
|<br>115200|<br>Approx. 0.3 ms|

Note) The reception done judgment time is an approx. 32-bit time.

7-50

<!-- page: 135 -->
|Executable<br>instructions for<br>master|Code<br>(decimal)|Name (MODBUS<br>original)|Name for FP0R|Remarks<br>(Reference No.)|
|---|---|---|---|---|
|<br>F146 (RECV)|01|Read Coil Status|Read Y and R Coils|0X|
|<br>F146 (RECV)|<br>02|<br>Read Input Status|<br>Read X Input|<br>1X|
|<br>F146 (RECV)|<br>03|<br>Read Holding Registers|<br>Read DT|<br>4X|
|<br>F146 (RECV)|<br>04|<br>Read Input Registers|<br>Read WL and LD|<br>3X|
|<br>F145 (SEND)|<br>05|<br>Force Single Coil|<br>Write Single Y and R|<br>0X|
|<br>F145 (SEND)|<br>06|<br>Preset Single Register|<br>Write DT 1 Word|<br>4X|
|<br>Cannot be issued|<br>08|<br>Diagnostics|<br>Loopback Test|<br>|
|<br>F145 (SEND)|<br>15|<br>Force Multiple Coils|<br>Write Multiple Ys<br>and Rs|<br>0X|
|F145 (SEND)|16|Preset Multiple Registers|<br>Write DT Multiple<br>Words|4X|
|Cannot be issued|22|Mask Write 4X Register|<br>Write DT Mask|4X|
|<br>Cannot be issued|<br>23|<br>Read/Write 4X Registers|<br>Read/Write DT|<br>4X|

|MODBUS reference No.|||Data on BUS<br>(hexadecimal)|PLC device No.|
|---|---|---|---|---|
|Coil||000001-001760|<br>0000-06DF|Y0-Y109F|
|Coil||<br>002049-006144|<br>0800-17FF|<br>R0-R255F|
|Input||<br>100001-101760|<br>0000-06DF|<br>X0-X109F|
|<br>Holding<br>register|C10, C14, C16|<br>400001-412315|<br>0000-301B|<br>DT0-DT12314|
|<br>Holding<br>register|<br>C32, T32, F32|<br>400001-432765|<br>0000-7FFC|<br>DT0-DT32764|
|<br> <br>Input register||<br>300001-300128|<br>0000-007F|<br>WL0-WL127|
|<br> <br>Input register||<br>302001-302256|<br>07D0-08CF|<br>LD0-LD255|

7-51

<!-- page: 136 -->
**7.7.2 Setting Communication Parameters**

**Settings for baud rate and communication format**
The settings for baud rate and communication format of the COM port are entered using a programming
tool.

**Setting with FPWIN GR**
Select "Options" in the menu bar, and then select "PLC Configuration". Click the "COM Port" tab.

**No. 410 Unit number**
**The unit number can be set within a range of 1 to 99.**

**No. 412 Communication mode**
Click on, and select “MODBUS RTU link”.

**No. 413 Communication Format setting**
The default setting of communication format is as below.
Set the communication format to match the external device connected to the communication port.
**(The terminator and header cannot be changed.)**
**Char. Bit: 8 bits**
**Parity: Odd**
**Stop Bit: 1 bit**
**Terminator: Setting disable**
**Header: Setting disable**

**No. 415 Baud rate setting**
The default setting for the baud rate is "9600 bps". Set the value to match the external device connected
to the communication port. For using the RS485 type, make the same setting as that of the baud rate
switches (19200 or 115200 bps).

7-52

<!-- page: 137 -->
**7.7.3 MODBUS Master**

Use the F145 (SEND) “Data send” or F146 (RECV) “Data receive” instruction to use the MODBUS
master function.

**Sample program**

7-53

<!-- page: 138 -->
**Flow chart**

**The above program executes the operation 1 to 3 repeatedly.**
1. Updates the write data if the write data (DT50 and DT51) and the read data (DT60 and DT61) are
matched.
2. Writes the DT50 and DT51 of the local unit into the data DT0 and DT1 in the unit number 1 from the
COM port.
3. Reads the data DT0 and DT1 in the unit number 1 into the data DT60 and DT61 of the local unit from
the COM port.

7-54

<!-- page: 139 -->
**Sample program (For Type II)**
Use a program as below to directly specify a MODBUS address.

7-55

<!-- page: 140 -->
**Flow chart (For Type II)**

**The above program executes the operation 1 to 3 repeatedly.**
1. Updates the write data if the write data (DT50 and DT51) and the read data (DT60 and DT61) are
matched.
2. Writes the DT50 and DT51 of the local unit into the data No. H7788 in the unit number 07 from the
COM port.
3. Reads the data No. H7788 in the unit number 07 into the data DT60 and DT61 of the local unit from
the COM port.

7-56

<!-- page: 141 -->
# **Chapter 8** **High-speed Counter, Pulse Output and** **PWM Output Functions**

<!-- page: 142 -->
8-2

<!-- page: 143 -->
### **8.1 Overview of Each Functions**

**8.1.1 Three Pulse Input/Output Functions**

The high-speed counter function counts external
inputs such as those from sensors or encoders.
When the count reaches the target value, this
function turns on/off the desired output.

**PWM output function**

Combined with a commercially available motor
driver, the function enables positioning control.
With the exclusive instruction, you can perform
trapezoidal control, home return, and JOG
operation.

By using the exclusive instruction, the PWM output
function enables a pulse output of the desired duty
ratio.

8-3

<!-- page: 144 -->
**8.1.2 Performance of Built-in High-speed Counter**

**Number of Channel**

- There are six channels for the built-in high-speed counter

- The channel number allocated for the high-speed counter will change depending on the function being
used.

**Counting range**

- K-2, 147, 483, 648 to K+2, 147, 483, 647 (Coded 32-bit binary)

- The built-in high-speed counter is a ring counter. Consequently, if the counted value exceeds the
maximum value, it returns to the minimum value. Similarly, if the counted value drops below the
minimum value, it goes back to the maximum value and continues counting from there.

8-4

<!-- page: 145 -->
### **8.2 Function Specifications and Restricted Items**

**8.2.1 Specifications**

|High-speed counter<br>channel No.||Input/output<br>contact No. being<br>used|Memory area being used|||Performance<br>specifications||
|---|---|---|---|---|---|---|---|
|<br>**High-speed counter**<br>**channel No.**||<br>**Input contact**<br>**number (value in**<br>**parenthesis is**<br>**reset input)**<br>**Note1) **|**Control**<br>**flag**|**Elapsed**<br>**value area**|**Target**<br>**value area**|**Mini-mum**<br>**input pulse**<br>**width**<br>**Note2) **|**Maximum**<br>**counting**<br>**speed**|
|[Single phase]<br>Incremental,<br>Decremental|CH0|<br> <br>X0<br>(X2)|R9110|DT90300<br>to<br>DT90301|DT90302<br>to<br>DT90303|10µs|6CH:<br>50 kHz|
|[Single phase]<br>Incremental,<br>Decremental|CH1|X1<br>(X2)|R9111|<br>DT90304<br>to<br>DT90305|<br>DT90306<br>to<br>DT90307|||
|[Single phase]<br>Incremental,<br>Decremental|CH2|X3<br>(X5)|R9112|<br>DT90308<br>to<br>DT90309|<br>DT90310<br>to<br>DT90311|||
|[Single phase]<br>Incremental,<br>Decremental|CH3|X4<br>(X5)|R9113|<br>DT90312<br>to<br>DT90313|<br>DT90314<br>to<br>DT90315|||
|[Single phase]<br>Incremental,<br>Decremental|CH4<br>Note3)|X6<br>(None)|R9114|<br>DT90316<br>to<br>DT90317|<br>DT90318<br>to<br>DT90319|||
|[Single phase]<br>Incremental,<br>Decremental|CH5<br>Note3)|X7<br>(None)|R9115|<br>DT90320<br>to<br>DT90321|<br>DT90322<br>to<br>DT90323|||
|[2-phase]<br>2-phase input<br>One input,<br>Direction<br>distinction|CH0|X0<br>X1<br>(X2)|R9110|<br>DT90300<br>to<br>DT90301|<br>DT90302<br>to<br>DT90303|25µs|1CH:<br>15kHz<br>2CH:<br>15kHz<br>3CH:<br>10kHz|
|[2-phase]<br>2-phase input<br>One input,<br>Direction<br>distinction|CH2|<br>X3<br>X4<br>(X5)|R9112|<br>DT90308<br>to<br>DT90309|<br>DT90310<br>to<br>DT90311|||
|[2-phase]<br>2-phase input<br>One input,<br>Direction<br>distinction|CH4<br>Note3)|<br>X6<br>X7<br>(None)|R9114|<br>DT90316<br>to<br>DT90317|<br>DT90318<br>to<br>DT90319|||

Note1) The reset input X2 can be set to either CH0 or CH1. The reset input X5 can be set to either CH2
or CH3. The inputs X4 to X7 are also used for the home input of the pulse output function. It is necessary
to set how to use each input by system registers.
Note2) For information on minimum input pulse width, also refer to <8.3.3 Minimum Input Pulse Width>.
Note3) CH4 and CH5 cannot be used for the C10 type.
Note4) The maximum counting speed is the values when executing with the conditions of each item
(counting method or number of channels) only. These values are not available if executing the highspeed counter match ON/OFF instruction, other pulse I/O process simultaneously or executing the
interrupt program.

8-5

<!-- page: 146 -->
|High-speed counter<br>channel No.|||Input/output contact number<br>used|||||Memory area used||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|<br>**High-speed counter**<br>**channel No.**|||<br>**CW**<br>**or**<br>**pulse** <br>**out-**<br>**put**|<br>**CCW**<br>**or**<br>**sign**<br>**out-**<br>**put**|<br>**Deviation**<br>**counter clear**<br>**output**||<br>**Home**<br>**input **<br>**Note3) **|**Near**<br>**home**<br>**input**<br>**Note2) **|**Position**<br>**control**<br>**starting**<br>**input**<br>**Note5)**|**Pulse**<br>**output**<br>**instruct**<br>**-tion**<br>**flag**|**Elapsed**<br>**value**<br>**area**|**Target**<br>**value area**|**Target**<br>**area for**<br>**match**<br>**on-off**|
|<br>**High-speed counter**<br>**channel No.**|||<br>**CW**<br>**or**<br>**pulse** <br>**out-**<br>**put**|<br>**CCW**<br>**or**<br>**sign**<br>**out-**<br>**put**|<br>**C16**|<br>**C32**<br>**T32**<br>**F32**||||||||
|Indepen-<br>dence|CH0||Y0|Y1|Y6|<br>Y8|X4|DT90052 <br><bit4>|X0|R9120|DT90400<br>DT90401|DT90402<br>DT90403|DT90404<br>DT90405|
|Indepen-<br>dence|CH1||Y2|Y3|Y7|Y9|X5||X1|R9121|<br>DT90410<br>DT90411|<br>DT90412<br>DT90413|<br>DT90414<br>DT90415|
|Indepen-<br>dence|CH2||Y4|Y5|None|<br>YA|X6||X2|R9122|<br>DT90420<br>DT90421|<br>DT90422<br>DT90423|<br>DT90424<br>DT90425|
|Indepen-<br>dence|CH3||Y6|Y7|None|<br>YB|X7||X3|R9123|<br>DT90430<br>DT90431|<br>DT90432<br>DT90433|<br>DT90434<br>DT90435|
|Linear<br>Interpola-<br>tion|CH0|X axis|Y0|Y1|Y6|Y8|X4||-|R9120|<br>DT90400<br>DT90401|<br>DT90402<br>DT90403|<br>DT90404<br>DT90405|
|Linear<br>Interpola-<br>tion|CH1|Y axis|Y2|Y3|Y7|Y9|X5|||R9121|<br>DT90410<br>DT90411|<br>DT90412<br>DT90413|<br>DT90414<br>DT90415|
|Linear<br>Interpola-<br>tion|CH2|X axis|Y4|Y5|None|<br>YA|X6|||R9122|<br>DT90420<br>DT90421|<br>DT90422<br>DT90423|<br>DT90424<br>DT90425|
|Linear<br>Interpola-<br>tion|CH3|Y axis|Y6|Y7|None|<br>YB|X7|||R9123|<br>DT90430<br>DT90431|<br>DT90432<br>DT90433|<br>DT90434<br>DT90435|

Note1) The pulse output function is available only for the transistor output type.
Note2) When using CH2 or CH3 with the C16 type, the deviation counter clear output cannot be used.

Also, Y6 and Y7 are also used for the pulse output of CH3 and the deviation counter clear of CH0
or CH1, and they can be used only as one of the outputs.
Note3) The home inputs X4 to X7 are also used for the input of the high-speed counter. It is necessary to

set how to use each input by system registers.
Note4) The near home input is used by assigning an arbitrary contact and operating the bit 4 of the

special data register DT90052 with the instruction (F0).
Note5) The home control start input is used for the trigger to start the position control when using the

JOG positioning instruction (F171). It is used by specifying X0 to X3 with the system register or
assigning an arbitrary contact and operating the bit 6 of the special data register DT90052 with
the instruction (F0).
Note6) For the linear interpolation, CH0 and CH1 or CH2 and CH3 are used in combination.
Note7) The output frequency is the value only when the conditions of each item (such as output method

or No. of channels) are executed. This is the value when the pulse input/output process is not
simultaneously performed or interrupt program is not executed.

|High-speed<br>counter<br>channel No.|Output<br>contact No.<br>used|Pulse output<br>instruction<br>flag|Output frequency|Duty|
|---|---|---|---|---|
|<br>CH0|<br>Y0|<br>R9120|6 Hz to 4.8 kHz|0.0% to 99.9%<br>(Resolution: 1000)|
|<br>CH1|<br>Y2|<br>R9121|||
|<br>CH2|<br>Y4|<br>R9122|||
|<br>CH3|<br>Y6|<br>R9123|||

Note) The PWM output function is only available with the transistor output type.

8-6

<!-- page: 147 -->
**8.2.2 Functions Used and Restrictions**

**Simplified chart - Maximum counting speed of High-speed counter**
The maximum counting speed of the high-speed counter varies according to No. of channels to be used
or the simultaneous use of the pulse output function. Use the chart below as a guide.

||||||||||Max. counting speed<br>(Frequency kHz)||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|<br> <br>|||||||||<br>**Combination with pulse output function**<br>**(Trapezoidal control, No change in speed**<br>**50kHz)**||||
|**Combination of high-speed counter**<br> <br>|||||||||<br>**No pulse output**<br>||<br>**Pulse output 1 CH**<br>||
|**Single-phase**||||||**2-phase**|||**Single-**<br>**phase**<br>|**2-phase**|**Single-**<br>**phase**<br>|**2-phase**|
|**CH0**<br>|**CH1**<br>|<br>**CH2**<br>|<br>**CH3**<br>|<br>**CH4**<br>|**CH5**<br>|<br>**CH0**|<br>**CH2**|<br>**CH4**|||||
|<br>A <br>|<br> <br>|||||<br> <br> <br>-|||<br>50<br>|-|<br>50<br>|-|
|<br>A <br>||<br> <br>|||||||<br>50<br>||||
|<br>A <br>|||<br> <br>||||||<br>50<br>||||
|<br>A <br>||||<br> <br>|||||<br>50<br>||||
|<br>A <br>|||||<br> <br>||||<br>50<br>||<br>40<br>||
|<br>A|||||||||<br>50||<br>40||
|<br> <br> <br> <br> <br> <br>-||||||A <br>|<br>||<br>-|15<br>|<br>-|14<br>|
|<br> <br> <br> <br> <br> <br>-||||||<br>A <br>||<br> <br>||<br>15<br>||<br>10<br>|
|<br> <br> <br> <br> <br> <br>-||||||<br>A||||<br>10|||
|<br>||A <br>|<br>|||<br>A <br>|<br> <br>||50<br>|<br>15<br>|50<br>|<br>14<br>|
|<br> <br>||<br>A <br>||<br> <br>||<br>A <br>|<br> <br>||<br>50<br>|<br>15<br>|<br>50<br>|<br>14<br>|
|<br> <br>||<br>A <br>|||<br> <br>|<br>A <br>|<br> <br>||<br>50<br>|<br>15<br>|<br>50<br>|<br>14<br>|
|<br> <br>||<br>A <br>|||||<br> <br>||<br>50<br>|<br>15<br>|<br>50<br>|<br>14<br>|
|<br> <br>||||<br>A <br>|<br> <br>|<br>A <br>||<br> <br>|<br>50<br>|<br>15<br>|<br>50<br>|<br>10<br>|
|<br>||||<br>A||||<br>|<br>50|<br>15|<br>50|<br>10|
|<br>A <br>|<br> <br>|||||||<br>A <br>|<br>50<br>|<br>15<br>|<br>50<br>|<br>12<br>|
|<br>A <br>||<br> <br>||||||<br>A <br>|<br>50<br>|<br>13<br>|<br>50<br>|<br>12<br>|
|<br>A <br>|||<br> <br>|||||<br>A <br>|<br>50<br>|<br>12<br>|<br>50<br>|<br>11<br>|
|<br>A <br>||||<br> <br>||||<br>A <br>|<br>50<br>|<br>12<br>|<br>50<br>|<br>9 <br>|
|<br>A <br>|<br> <br>||||||<br>A <br>||<br>50<br>|<br>13<br>|<br>50<br>|<br>10<br>|
|<br>A||<br>|||||<br>A||<br>50|<br>12|<br>50|<br>10|

Note) The maximum counting speed may be lower than the above-mentioned values when the

change of pulse output speed, CAM control instruction, target value match ON/OFF
instruction and other interrupt programs are executed simultaneously.

8-7

<!-- page: 148 -->
|Max. counting speed<br>(Frequency kHz)||||||
|---|---|---|---|---|---|
|<br>**Combination with pulse output function**<br>**(Trapezoidal control, No change in speed 50kHz)**||||||
|<br>**Pulse output 2 CH**<br>||<br>**Pulse output 3 CH**<br>||<br>**Pulse output 4 CH**<br>||
|**Single-**<br>**phase**<br>|**2-phase**|**Single-**<br>**phase**<br>|**2-phase**|**Single-**<br>**phase**<br>|**2-phase**|
|<br>50<br>|-|<br>50<br>|-|<br>30<br>|-|
|<br>50<br>||<br>35<br>||<br>25<br>||
|<br>50<br>||<br>30<br>||<br>20<br>||
|<br>40<br>||<br>30<br>||<br>20<br>||
|<br>35<br>||<br>29<br>||<br>20<br>||
|<br>30||<br>24||<br>15||
|<br>-|10<br>|<br>-|10<br>|<br>-|10<br>|
|<br>-|<br>9 <br>||<br>8 <br>|||
|<br>-|<br>9||<br>8|||
|50<br>|<br>10<br>|44<br>|<br>10<br>|30<br>|<br>10<br>|
|<br>50<br>|<br>10<br>|<br>40<br>|<br>10<br>|<br>28<br>|<br>10<br>|
|<br>44<br>|<br>10<br>|<br>30<br>|<br>10<br>|<br>25<br>|<br>10<br>|
|<br>35<br>|<br>10<br>|<br>25<br>|<br>10<br>|<br>20<br>|<br>10<br>|
|<br>50<br>|<br>9 <br>|<br>35<br>|<br>8 <br>|<br>28<br>|<br>8 <br>|
|<br>40|<br>9|<br>30|<br>8|<br>25|<br>8|
|<br>50<br>|<br>10<br>|<br>50<br>|<br>10<br>|<br>40<br>|<br>8 <br>|
|<br>50<br>|<br>10<br>|<br>45<br>|<br>8 <br>|<br>35<br>|<br>7 <br>|
|<br>50<br>|<br>9 <br>|<br>40<br>|<br>8 <br>|<br>30<br>|<br>7 <br>|
|<br>50<br>|<br>8 <br>|<br>35<br>|<br>8 <br>|<br>30<br>|<br>7 <br>|
|<br>50<br>|<br>10<br>|<br>50<br>|<br>8 <br>|<br>40<br>|<br>8 <br>|
|<br>50|<br>9|<br>45|<br>8|<br>35|<br>7|

Note) The maximum counting speed may be lower than the above-mentioned

values when the change of pulse output speed, CAM control instruction,
target value match ON/OFF instruction and other interrupt programs are
executed simultaneously.

8-8

<!-- page: 149 -->
**FP0R pulse output performance**

|Single-phase||||Maximum output frequency kHz|
|---|---|---|---|---|
|**CH0**|<br>**CH1**|<br>**CH2**|**CH3**||
|<br>Available|<br>|||50|
|<br>Available||<br>||<br>50|
|<br>Available|||<br>|<br>50|
|<br>Available||||<br>50|

Note) Even if all channels are used, they can be used within the ranges above.

|Linear interpolation||Maximum output frequency kHz<br>(Composite speed)|
|---|---|---|
|<br>**CH0**|<br>**CH2**||
|<br>Available|<br>|<br>50|
|<br>Available||<br>50|

Note) Even if all channels are used for the interpolation function, they can be used within the ranges

above.

Note) The maximum counting speed may be lower than the above-mentioned values when the change

of pulse output speed, CAM control instruction, target value match ON/OFF instruction and other
interrupt programs are executed simultaneously.

8-9

<!-- page: 150 -->
### **8.3 High-speed Counter Function**

**8.3.1 Overview of High-speed Counter Function**

|Type of control|Instruction<br>number|Description|
|---|---|---|
|Reset/disabling of<br>counter|<br>F0|Performs controls such as resetting the high-speed counter of<br>the specified channel or disabling the count.|
|<br>Read/Write of<br>elapsed value|F1|<br>Reads and writes the elapsed value of the high-speed counter.|
|<br>Target value<br>match ON/OFF<br>control|F166|Turns on (F166 instruction) or off (F167 instruction) the specified<br>output when the elapsed value of the high-speed counter<br>reaches the target value. The output is used by presetting with<br>an instruction such as the SET/RET instruction.|
|<br>Target value<br>match ON/OFF<br>control|F167||
|Cam control|F165|<br>Turns on or off a maximum of 31 points of internal relays<br>according to the elapsed value of the high-speed counter and the<br>predetermined table.|
|Input pulse<br>measurement|F178|<br>Measures the pulse number and cycle of the high-speed counter.|

**Setting the system register**
In order to use the high-speed counter function, it is necessary to set system register numbers nos. 400
and 401.

**8.3.2 Input Modes and Count**

8-10

<!-- page: 151 -->
**Count for reset input**

The reset input is executed by the interruption at (1) on (edge)
and (2) off (edge).
(1) on (edge) … Count disable, Elapsed value clear
(2) off (edge) … Count enable
DT90052 (bit2): “able/disable” setting of the input can be set
by the reset input.

**8.3.3 Minimum Input Pulse Width**

For the period T (1/frequency), a minimum input pulse width of T/2 (single-phase input) or T/4 (twophase input) is required.

8-11

<!-- page: 152 -->
**8.3.4 I/O Allocation**

- As shown in the table in the previous section “8.2.1”, the inputs and outputs used will differ depending
on the channel number being used.

- The output turned on and off can be specified from Y0 to Y7 as desired with instructions F166 (HC1S)
and F167 (HC1R).
**When using CH0 with incremental input and** **When using CH0 with two-phase input and**

- The output turned on and off when the target
value is reached can be specified from Y0 to Y7
as desired.

Reference: <8.2.1 Table of Specifications>

- The output turned on and off when the target
value is reached can be specified from Y0 to Y7
as desired.

**8.3.5 Instructions used with High-speed Counter Function**

**High-speed counter control instruction (F0)**

- This instruction is used for counter operations such as software reset and count disable.

- Specify this instruction together with the special data register DT90052.

- Once this instruction is executed, the settings will remain until this instruction is executed again.

**Operations that can be performed with this instruction**

- Counter software reset (bit0)

- Counting operation enable/disable (bit1)

- Hardware reset enable/disable (bit2)

- Clear high-speed counter instructions F166 to F167 (bit3)

- Clear target value match interrupt (bit3)

**Example: Performing a software reset**

In the above program, the reset is performed in step
(1) and 0 is entered just after that in step (2). The
count is now ready for operation. If it is only reset,
counting will not be performed.

8-12

<!-- page: 153 -->
**High-speed counter/pulse output control flag area of FP0R**

                             - The area DT90052 for writing channels
and control codes is allocated as shown in
the left figure.

                              - Control codes written with an F0 (MV)
instruction are stored by channel in
special data registers DT90370 to
DT90375.

Note) In the reset input setting, the reset
input allocated in the high-speed counter
setting of the system registers are defined
to “enable/disable”.

8-13

|Channel No.|Control code flag monitor area|
|---|---|
|<br>CH0|<br>DT90370|
|<br>CH1|<br>DT90371|
|<br>CH2|<br>DT90372|
|<br>CH3|<br>DT90373|
|<br>CH4|<br>DT90374|
|<br>CH5|<br>DT90375|

<!-- page: 154 -->
**Elapsed value write and read instruction (F1)**

- This instruction writes or reads the elapsed value of the high-speed counter.

- Specify this instruction together with the elapsed value area of high-speed counter after the special
data register DT90300.

- If the F1 (DMV) instruction is executed specifying DT90300, the elapsed value will be stored as 32-bit
data in the combined area of special data registers DT90300 and DT90301.

- Use this F1 (DMV) instruction to set the elapsed value.

**Example 1: Writing the elapsed value**

Set the initial value of K3000 in the high-speed
counter.

**Example 2: Reading the elapsed value**

Read the elapsed value of the high-speed
counter and copies it to DT100 and DT101.

**Note:**
The elapsed value area varies during scanning. Replace it with an arbitrary data register at the beginning
of the program as necessary in cases such as using it several times in the program.

**Target value match ON instruction (F166)**
**Example 1:**

If the elapsed value (DT90300 and DT90301)
for channel 0 matches K10000, output Y7 turns
on.
**Example 2:**

If the elapsed value (DT90308 and DT90309)
for channel 2 matches K20000, output Y6 turns
on.

**Target value match OFF instruction (F167)**
**Example 1:**

If the elapsed value (DT90304 and DT90305)
for channel 1 matches K30000, output Y4 turns
off.
**Example 2:**

If the elapsed value (DT90312 and DT90313)
for channel 3 matches K40000, output Y5 turns
off.

8-14

<!-- page: 155 -->
**Input pulse measurement instruction (F178)**

- This instruction is used to measure the pulse number and cycle of a specified high-speed counter

channel when using the high-speed counter function.

- The pulse number to be measured is counted in a specified counting cycle.

- The one pulse (on-off cycle) right after the execution of the instruction is measured as the pulse cycle.

**Setting conditions:**

- Channel No.: 0

                          - Storage location of measured pulse number:

DT200 to DT201

                         - No. of moving average of measured pulse number:

Once

                         - Measurement cycle of measured pulse number:

100ms

                         - Pulse cycle measurement by 1µs and 1 ms

                           - Storage location of measured pulse cycle (1 µs

unit): DT202 to DT203

                          - Storage location of measured pulse cycle (1 ms

unit): DT204 to DT205

                          - Measurement limit of measured pulse cycle (1ms

unit): 2s

**Operation of F178 instruction (In case of the above sample program)**

Example) When a single pulse of 250Hz was measured repeatedly
Pulse number measured within 100 ms: 25 (Error±1) is stored in DT200 and DT201.
Pulse cycle: 1/250 x 10 [6] = 4000 (Error±1) is stored in DT202 and DT203.
Pulse cycle: 1/250 x 10 [3] = 4 (Error±1) is stored in DT204 and DT205.

8-15

<!-- page: 156 -->
**8.3.6 High-speed counter control flag**

Note that there are the following restrictions on using each function of the high-speed counter.

**Allocation and role of high-speed counter control flag**

- When a high-speed counter instructions (F165/F166/F167/F178) is executed, the high-speed counter

control flag of the corresponding channel is ON. No other high-speed counter instruction can be
executed as long as this flag is ON.

|Channel No.|High-speed counter control flag|
|---|---|
|<br>CH0|<br>R9110|
|<br>CH1|<br>R9111|
|<br>CH2|<br>R9112|
|<br>CH3|<br>R9113|

**Operation of high-speed counter control flag**

- The high-speed counter flag varies during scanning. Replace it with an internal relay at the beginning of

the program when using it several times in the program.

8-16

<!-- page: 157 -->
**8.3.7 Sample program**

**Positioning operations with a single speed inverter**

**Program**

|I/O No.|Description|
|---|---|
|<br>**X0**|<br>Encoder input|
|<br>**X5**|<br>Operation start signal|
|<br>**Y0**|<br>Inverter operation signal|
|<br>**R100**|<br>Positioning operation running|
|<br>**R101**|<br>Positioning operation start|
|<br>**R102**|<br>Positioning done pulse|
|<br>**R9110**|<br>High-speed counter CH0 control flag|

When X5 is turned on, Y0 turns on and the conveyor begins moving. When the elapsed value (DT90300
and DT90301) reaches K5000, Y0 turns off and the conveyor stops.

8-17

<!-- page: 158 -->
**Positioning operations with a double speed inverter**

8-18

|I/O No.|Description|
|---|---|
|<br>**X0**|<br>Encoder input|
|<br>**X5**|<br>Operation start signal|
|<br>**Y0**|<br>Inverter operation signal|
|<br>**Y1**|<br>Inverter high-speed signal|
|<br>**R100**|<br>Positioning operation running|
|<br>**R101**|<br>Positioning operation start|
|<br>**R102**|<br>Arrival at deceleration point|
|**R103**|Positioning done pulse|
|<br>**R900C**|<br>Comparison instruction <flag>|
|<br>**R9110**|High-speed counter CH0 control flag|

<!-- page: 159 -->
**Program**
When X5 is turned on, Y0 and Y1 turn on and the conveyor begins moving. When the elapsed value
(DT90300 and DT90301) reaches K4500, Y1 turns off and the conveyor begins decelerating. When the
elapsed value reaches K5000, Y0 turns off and the conveyor stops.

8-19

<!-- page: 160 -->
### **8.4 Pulse Output Function**

**8.4.1 Overview of Pulse Output Function**

|Type of control|Instruction<br>number|Description|
|---|---|---|
|Forced stop,<br>deceleration stop|<br>F0|Controls to stop a specified channel.|
|<br>Read/Write of<br>elapsed value|F1|Reads and writes the elapsed value of the built-in high-speed<br>counter during the pulse output control.|
|<br>JOG operation|F172|<br>Outputs pulses as long as the execution condition is on.|
|<br>Home return|<br>F177|<br>Performs the home return in a specified channel.|
|<br>Trapezoidal<br>control|<br>F171|<br>Automatically outputs pulses with the trapezoidal control by<br>specifying the initial speed, target speed, acceleration time,<br>deceleration time and target value.|
|JOG positioning|F171|<br>Outputs specified pulses after the position control start input<br>during the JOG operation.|
|Data table control|F174|<br>Outputs pulses according to a specified data table.|
|<br>Linear<br>interpolation|<br>F175|<br>Performs the linear interpolation control by specifying the<br>composite speed, acceleration time, deceleration time, X-axis<br>target value and Y-axis target value.|

**Setting the system register**
For using the pulse output function, it is necessary to set the system register No. 402.

8-20

<!-- page: 161 -->
**8.4.2 Types of Pulse Output Method and Operation Modes**

**Clockwise/counter-clockwise output method**

Control is carried out using two
pulses: a forward rotation pulse and a
reverse rotation pulse.

**Pulse/direction output method (forward: OFF/reverse: ON)**

Control is carried out using one pulse
output to specify the speed and
another to specify the direction of
rotation with on/off signals. In this
mode, forward rotation is carried out
when the rotation direction signal is
OFF.

**Pulse/direction output method (forward: ON/reverse: OFF)**

Control is carried out using one pulse
output to specify the speed and
another to specify the direction of
rotation with on/off signals. In this
mode, forward rotation is carried out
when the rotation direction signals is
ON.

8-21

<!-- page: 162 -->
**Operation mode**
**Incremental <Relative value control>**

|Selected<br>Mode<br>Target<br>value|CW/CCW|Pulse and direction<br>forward OFF/<br>reverse ON|Pulse and direction<br>forward ON/<br>reverse OFF|HSC counting<br>Method|
|---|---|---|---|---|
|<br>**Positive**|**Pulse output**<br>**from CW**|**Pulse output when**<br>**direction output is**<br>**OFF**|**Pulse output when**<br>**direction output is**<br>**ON**|**Incremental**|
|**Negative**|**Pulse output**<br>**from CCW**|<br>**Pulse output when**<br>**direction output is**<br>**ON**|<br>**Pulse output when**<br>**direction output is**<br>**OFF**|**Decremental**|

**Example:**
When the current position (value of elapsed value area) is 5000, the pulse of 1000 is output from CW by
executing the pulse output instruction with the target value +1000, and the current position will be 6000.

**Absolute <Absolute value control>**

|Selected<br>Mode<br>Target<br>value|CW/CCW|Pulse and direction<br>forward OFF/<br>reverse ON|Pulse and direction<br>forward ON/<br>reverse OFF|HSC counting<br>method|
|---|---|---|---|---|
|<br>**Target value**<br>**greater than**<br>**current value**|**Pulse output**<br>**from CW**|**Pulse output when**<br>**direction output is**<br>**OFF**|**Pulse output when**<br>**direction output is**<br>**ON**|**Incremental**|
|<br>**Target value**<br>**less than**<br>**current value**|**Pulse output**<br>**from CCW**|<br>**Pulse output when**<br>**direction output is**<br>**ON**|<br>**Pulse output when**<br>**direction output is**<br>**OFF**|**Decremental**|

**Example:**
When the current position (value of elapsed value area) is 5000, the pulse of 4000 is output from CCW
by executing the pulse output instruction with the target value +1000, and the current position will be
1000.

8-22

<!-- page: 163 -->
**8.4.3 I/O Allocation**

**Double pulse input driver**
**(CW pulse input and CCW pulse input method)**

- Two output contacts are used as a pulse output for “CW, CCW”.

- The I/O allocation of pulse output terminal and home input is determined by the channel used.

- Set the control code for F171 (SPDH) instruction to “CW/CCW”.

**<When using CH0>** **<When using CH2>**

- X0 or any other input can be specified for the - X1 or any other input can be specified for the
near home input. near home input.

**Single pulse input driver**
**(pulse input and directional switching input method)**

- One output point is used as a pulse output and the other output is used as a direction output.

- The I/O allocation of pulse output terminal, direction output terminal, and home input is determined by
the channel used.

- Near home input is substituted by allocating the desired contact and turning on and off the <bit4> of
special data register DT90052.

- Up to four driver systems can be connected.

**<When using CH0>** **<When using CH2>**

- X0 or any other input can be specified for the
near home input.

Reference: <8.2.1 Table of Specifications>

- X1 or any other input can be specified for the
near home input.

8-23

<!-- page: 164 -->
**Wiring example**

Note) When the stepping motor input is a 5 V optical coupler type, connect a resister of 2 kΩ (1/2 W) to
R1, and connect a resistor of 2 kΩ (1/2 W) − 470 Ω (2 W) to R2.

|I/O No.|Description|
|---|---|
|<br>**X4**|<br>Home sensor input|
|<br>**X0**|<br>Near home sensor input|
|<br>**X8**|<br>Positioning start signal (+)|
|<br>**X9**|<br>Positioning start signal (-)|
|<br>**XA**|<br>Home return start signal|
|<br>**XB**|<br>JOG start signal (+)|
|<br>**XC**|<br>JOG start signal (-)|
|<br>**XD**|<br>Overrunning signal|
|<br>**Y0**|<br>Pulse output CW|
|<br>**Y1**|<br>Pulse output CCW|

8-24

<!-- page: 165 -->
**8.4.4 Pulse output control instructions (F0) (F1)**

**Pulse output control instruction (F0)**

- This instruction is used for resetting the built-in high-speed counter, stopping the pulse output, and
setting and resetting the near home input.

- Specify this F0 (MV) instruction together with special data register DT90052.

- Once this instruction is executed, the settings will remain until this instruction is executed again.

**Example 1:**
**Enable the near home input during home return operations and begin deceleration.**

In these programs, the near home input is
enabled in step (1) and 0 is entered just after
that in step (2) to perform the preset operations.

|DT90052<br>Bit No.|Type of<br>control|Description|
|---|---|---|
|<br>0|<br>Software reset|Resets the value in an elapsed value area (Example: For CH0,<br>DT90400 and DT90401).|
|1|Count<br>disable/enable|<br>Disables or enables the count of an elapsed value area<br>(Example: For CH0, DT90400 and DT90401).|
|2|<br>Clear of pulse<br>output control|<br>Clears the control of the target value match ON/OFF instructions<br>F166/F167.|
|3|<br>Stop of pulse<br>output|<br>Forcibly stops the pulse output during the execution of the pulse<br>output instructions F171 to F177.|
|4|<br>Near home<br>input|<br>Enables the near home input when executing the home return<br>instruction F177. Allocates an arbitrary input to the near home<br>input.|
|5|Deceleration<br>stop request|<br>Forcibly stops the pulse output during the execution of the pulse<br>output instructions F171 to F177.|
|6 <br>|<br>Request of<br>position control|<br>Can be used as an input to start positioning control when<br>executing the JOG positioning instruction (F171).|

8-25

<!-- page: 166 -->
**FP0R Pulse output control flag area**

|Channel No.|Control code monitor area|
|---|---|
|<br>CH0|<br>DT90380|
|<br>CH1|<br>DT90381|
|<br>CH2|<br>DT90382|
|<br>CH3<br>|<br>DT90383|

8-26

- The area DT90052 for writing channels
and control codes is allocated as shown in
the left figure.

- Control codes written with an F0 (MV)
instruction are stored by channel in special
data register DT90380 to DT90383.

<!-- page: 167 -->
**8.4.5 Forced Stop, Deceleration Stop (F0) Instruction**

**Pulse output control instruction (F0)**

- Forced stop and deceleration stop is executed by F0(MV) instruction in combination with the special

data register DT90052. Once this instruction is executed, the settings will remain until this instruction is
executed again.

**[Example ] Performing the forced stop of pulse output.**

**[Example 2] Performing the deceleration stop of pulse output**

**Note:**

- Performing a forced stop may cause the elapsed value at the PLC output side to differ from the elapsed

value at the motor input side. Therefore, you must execute a home return after pulse output has
stopped..

- When executing the forced stop (pulse output stop) with the pulse output control instruction (F0), the

operations being executed with various instructions are cancelled and the pulse output is immediately
stopped. When the forced stop request flag (bit3 of DT90052) is on, instructions cannot be executed.

- When executing the deceleration stop with the pulse output control instruction (F0), the operations

being executed with various instructions are cancelled and the deceleration operation starts. When the
deceleration stop request flag (bit5 of DT90052) is on, instructions cannot be executed. As for the data
table control instruction (F174), the operation is similar to that of the forced stop.

- After the execution of the forced stop or deceleration stop, pulses are not output unless the execution

condition of each pulse output instruction (F171 to F177) changes from OFF to ON.

8-27

<!-- page: 168 -->
**8.4.6 Elapsed Value Read and Write (F1) Instruction**

**Elapsed value read and write instruction (F1)**

- This instruction is used to read and write the pulse number counted by the pulse output control.

- Specify this F1 (DMV) instruction in combination with the pulse output elapsed area after the special

data register DT90400.

- When executing the F1 (DMV) instruction with DT90400, the elapsed value is stored as 32-bit data in

the combined area of the special data registers DT90400 and DT90401.

- The elapsed values can be read or written with this F1 (DMV) instruction only.

**Example 1: Writing the elapsed value**

Set the initial value K3000 in the pulse output
CH0.

**Example 2: Reading the elapsed value**

Read the elapsed value of the pulse output
CH0 to DT100 and DT101.

**Note:**

|Channel No.|Pulse output elapsed value area|
|---|---|
|<br>CH0|<br>DT90400 to DT90401|
|<br>CH1|<br>DT90410 to DT90411|
|<br>CH2|<br>DT90420 to DT90421|
|<br>CH3|<br>DT90430 to DT90431|

The elapsed value area varies during scanning. Replace it with an arbitrary data register at the beginning
of the program as necessary in cases such as using it several times in the program.

8-28

<!-- page: 169 -->
**8.4.7 JOG Operation Instruction (F172)**

- This instruction is used to output pulses according to a specified parameter when the trigger (execution

condition) is on.

- When the trigger (execution condition) turns off, deceleration is performed within a specified

deceleration time. However, if the trigger turns on again, acceleration is performed up to the target
speed again.

- When the deceleration stop is requested by the F0 instruction during the pulse output, the deceleration

stop is performed.

- There are two kinds of control method, which are type 0 and type 1.

**Operation modes of JOG operation**
There are two operation modes for the JOG operation, which are type 0 and type 1. Those operation
specifications for the specified target value differ.
Type 0

Type 1

8-29

<!-- page: 170 -->
**Sample program JOG operation: Type 0 (No target value)**
The explanation below shows the case that pulses are output from Y0 when using forward rotation and
Y1 when using reverse rotation with the following conditions; Initial speed: 1 kHz, Target speed: 7kHz,
Acceleration time: 100 ms, Deceleration time: 1000 ms.

|Data<br>register<br>No.|Setting item (Unit)|Example of sample<br>program|Settable range|
|---|---|---|---|
|<br>DT300|Control code|Type 0 (No target value)<br>Output type: CW/CCW<br>H1000 0000 (Forward)<br>H1000 0010 (Reverse)|Set according to the control code<br>on the next page.|
|DT302|Initial speed (Hz)|<br>K1000|K1 to K50000|
|<br>DT304|<br>Target speed (Hz)|<br>K7000|<br>K1 to K50000|
|<br>DT306|<br>Acceleration time<br>(ms)|<br>K100|<br>K1 to K32760|
|DT308|<br>Deceleration time<br>(ms)|K100|K1 to K32760|
|DT310|<br>Target value<br>(pulses )|K0|K-2,147,483,648 to<br>K+2,147,483,647|

Note)
1.Each setting item occupies 2-word data registers.
2.When the control type 0 (No target value) is specified for the control code, the target value (pulse
number) of data table is invalid.
3.For the JOG operation, the time from the initial speed to the maximum speed (50 kHz) is specified as
acceleration time or deceleration time. For the details, refer to "8.4.17 Difference in
Acceleration/Deceleration Characteristics Between Instructions".

8-30

<!-- page: 171 -->
**Precautions during programming**

- For using the pulse output function, it is necessary to set the system register No. 402.

- Performing rewriting during RUN stops the pulse output.

8-31

<!-- page: 172 -->
**Sample program JOG operation: Type 1 (With target value)**

- The explanation below shows the case that pulses are output from Y0 when using forward rotation and

Y1 when using reverse rotation with the following conditions; Initial speed: 1 kHz, Target speed: 5kHz,
Acceleration time: 120 ms, Deceleration time: 120 ms.

- When the elapsed value (absolute value) reaches K324000 (positive direction) and K-45600 (negative

direction), the deceleration stop is performed.

|Data<br>register<br>No.|Setting item (Unit)|Example of sample program|Settable range|
|---|---|---|---|
|<br>DT300|Control code|Type 1 (With target value)<br>Absolute<br>CW/CCW<br>H1001 0010|Set according to the control code<br>on the next page.|
|DT302|Initial speed (Hz)|<br>K1000|K1 to K50000|
|<br>DT304|<br>Target speed (Hz)|<br>K5000|<br>K1 to K50000|
|<br>DT306|<br>Acceleration time (ms)|<br>  K120|<br>K1 to K32760|
|<br>DT308|<br>Deceleration time (ms)|<br>  K120|<br>K1 to K32760|
|<br>DT310|<br>Target value (pulses)|<br>324000 (Positive direction)<br>K-45600 (Negative direction)|<br>K-2,147,483,648 to<br>K+2,147,483,647|

Note)
1.Each setting item occupies 2-word data registers.
2.When the control type 0 (No target value) is specified for the control code, the target value (pulse
number) of data table is invalid.
3.For the JOG operation, the time from the initial speed to the maximum speed (50 kHz) is specified as
acceleration time or deceleration time. For the details, refer to "8.4.17 Difference in
Acceleration/Deceleration Characteristics Between Instructions".

8-32

<!-- page: 173 -->
**Sample program**

**Precautions during programming**

- For using the pulse output function, it is necessary to set the system register No. 402.

- Performing rewriting during RUN stops the pulse output.

8-33

<!-- page: 174 -->
**8.4.8 Home Return Instruction (F177)**

- When the trigger (execution condition) turns on, the home return is performed according to a specified

data table.

- On the completion of the home return, the elapsed value area is reset to "0".
**Operation modes of Home return operation**
There are two kinds of operation modes, which are type 0 and type 1.

Type 0
The home input is effective regardless of whether or not there is a near home input, whether
deceleration is taking place, or whether deceleration has been completed. Also, the home return can be
performed without the near home input.

Type 1
In this mode, the home input is effective only after deceleration (started by near home input) has been
completed. If the leading edge of home input (off to on) is detected during the operation at a creep speed
after the deceleration operation, the pulse output stops.

8-34

<!-- page: 175 -->
**Sample program: Home return**
The explanation below shows the case that home return is performed with the following conditions; Initial
speed: 1 kHz, Target speed: 5 kHz, Creep speed: 500 Hz, Acceleration time: 300 ms, Deceleration time:
500 ms.

|Data<br>register<br>No.|Setting item (Unit)|Example of sample program|Settable range|
|---|---|---|---|
|<br>DT200|Control code|Home return type 1<br>Operating direction: Reverse<br>CW/CCW<br>H1001 0010|Set according to the control code<br>on the next page.|
|DT202|Initial speed (Hz)|<br>K1000|K1 to K50000|
|<br>DT204|<br>Target speed (Hz)|<br>K5000|<br>K1 to K50000|
|<br>DT206|<br>Acceleration time (ms)|<br>  K300|<br>K1 to K32760|
|<br>DT208|<br>Deceleration time (ms)|<br>  K500|<br>K1 to K32760|
|<br>DT210|<br>Creep speed (Hz)|<br>K500|<br>K1 to K50000|
|DT212|Deviation counter clear<br>signal output time|K0 (Not output)|K0:Not output deviation counter<br>clear signal<br>K1 to K200 x 0.5ms(0.5ms to<br>100ms)|

Note)
1. Each setting item occupies 2-word data registers.
2. The time from the initial speed to the target speed is specified as acceleration time. The time from the
target speed to the creep speed is specified as deceleration time. For the details, refer to "8.4.17
Difference in Acceleration/Deceleration Characteristics Between Instructions".

8-35

<!-- page: 176 -->
**Precautions during programming**

- For using the pulse output function, it is necessary to set the system register No. 402.

- When the deceleration stop is requested by the F0 instruction during the pulse output, the deceleration

stop is performed.

- Even when the home input is on, the pulse output starts by the execution of this instruction.

- When the near home input turns on during acceleration, the deceleration operation starts.

8-36

<!-- page: 177 -->
**8.4.9 Trapezoidal Control Instruction (F171)**

- This instruction automatically performs trapezoidal control according to the specified data table while

the trigger (execution condition) is on.
**Control method of Trapezoidal control instruction (F171): Type 0 and Type 1**
There are two kinds of operation modes, which are type 0 and type 1.

**Type 0**

- For type 0, the time from the initial speed to the target speed is specified as acceleration time or

deceleration time.

- The time specified in a program is set as the acceleration time to be processed in the PLC as is. The

same is true for the deceleration time.

- After the execution of the instruction, the speed up to the target speed can be changed.

**Type 1**

- For type 1, the time from the initial speed to the maximum speed (50 kHz) is specified as acceleration

time or deceleration time.

- When the target speed is below 50 kHz, the acceleration time processed in the PLC is relatively shorter

than the time specified in a program. The same is true for the deceleration time.

- Use the type 1 to change the speed to a speed faster than the target speed after the execution of the

instruction.

- After the execution, the speed up to the maximum speed, 50 kHz can be changed.

**Note:**
For the details of the difference in acceleration/deceleration characteristics, refer to "8.4.17 Difference in
Acceleration/Deceleration Characteristics Between Instructions".

8-37

<!-- page: 178 -->
**Sample program: Trapezoidal control Type 0 (F171)**
The explanation below shows the case that pulses are output from Y0 with the following conditions;
Initial speed: 1 kHz, Target speed: 10 kHz, Acceleration time: 100 ms, Deceleration time: 1000 ms,
Movement amount: 30000 pulses.

|Data<br>register<br>No.|Setting item (Unit)|Example of sample program|Settable range|
|---|---|---|---|
|<br>DT100|Control code|Type 0<br>Incremental<br>CW/CCW<br>H1000 0000|Set according to the control code<br>on the next page.|
|DT102|Initial speed (Hz)|<br>K1000|K1 to K50000|
|<br>DT104|<br>Target speed (Hz)|<br>K10000|<br>K1 to K50000|
|<br>DT106|<br>Acceleration time (ms)|<br>  K100|<br>K1 to K32760|
|<br>DT108|<br>Deceleration time (ms)|<br>  K1000|<br>K1 to K32760|
|<br>DT110|<br>Target value (pulses)|<br>K30000|<br>K-2,147,483,648 to<br>K+2,147,483,647|

Note)
1. Each setting item occupies 2-word data registers.
2. For type 0, the time from the initial speed to the target speed is specified as acceleration time or
deceleration time.
For the details, refer to "8.4.17 Difference in Acceleration/Deceleration Characteristics Between
Instructions".

8-38

<!-- page: 179 -->
**Precautions during programming**

- For using the pulse output function, it is necessary to set the system register No. 402.

- Performing rewriting during RUN stops the pulse output.

- When the deceleration stop is requested by the F0 instruction during the pulse output, the deceleration

stop is performed.

- When the instruction is started during the interrupt program, specify the execution in the interrupt

program with the control code. When describing the same channel in both the normal program and the
interrupt program, be sure to program not to execute them simultaneously.

8-39

<!-- page: 180 -->
**8.4.10 Speed Change After Starting Trapezoidal Control Type 0 (F171)**

- The explanation below shows the program to change the speed to a speed below the target speed

during the trapezoidal control.
Use the type 0 to change the speed to a speed slower than the target speed.

**Precautions during programming**

- To change the speed, specify the execution condition of F171 instruction to be always executed.

- Using the type 0 enables to perform the acceleration/deceleration control up to the target value.

- Speed cannot be changed when the instruction is executed in the interrupt program.

8-40

<!-- page: 181 -->
**8.4.11 Speed Change After Starting Trapezoidal Control Type 1 (F171)**

- The explanation below shows the program to change the speed to a speed over the target speed

during the trapezoidal control.

- Use the type 1 to change the speed to a speed faster than the target speed.

**Precautions during programming**

- To change the speed, specify the execution condition of F171 instruction to be always executed.

- Using the type 1 enables to perform the acceleration/deceleration control up to the maximum speed (50

kHz).

- Speed cannot be changed when the instruction is executed in the interrupt program.

8-41

<!-- page: 182 -->
**8.4.12 Precautions When Changing Speed (Common to F171 and F172)**

**Precautions during programming**

- To change the speed, specify the execution condition of instruction to be always executed.

- Using the type 0 of trapezoidal control instruction (F171) enables to perform the

acceleration/deceleration control up to the target value. Using the type 1 of trapezoidal control
instruction (F171) enables to perform the acceleration/deceleration control up to the maximum speed
(50 kHz).

- The speed cannot be changed during the deceleration requested by the deceleration stop and during

the deceleration to stop at the target position.

- Acceleration cannot be performed from that position when the elapsed value goes beyond the

acceleration forbidden area starting position. The acceleration forbidden area starting position can be
monitored by the special data registers shown in the table below.

- The speed cannot be changed to a value below the deceleration minimum speed. If a value below the

deceleration minimum speed is specified, the speed will be corrected. The deceleration minimum
speed can be monitored by the special data registers shown in the table below.

|Channel No.|Deceleration minimum speed area|Acceleration forbidden area<br>starting position area|
|---|---|---|
|CH0|DT90407|DT90408 to DT90409|
|CH1|DT90417|DT90418 to DT90419|
|CH2|DT90427|DT90428 to DT90429|
|CH3<br>|DT90437|DT90438 to DT90439|

8-42

<!-- page: 183 -->
**8.4.13 JOG Positioning Control Instruction (F171)**

- When the trigger (execution condition) turns on, the JOG operation is started. When the position control

start input becomes effective, a specified pulse is output and the deceleration stop is performed.

- The position control start input becomes effective when the leading edge of the external inputs X0 to X3

or the bit 6 of the special data register DT90052 is detected. To use the external inputs X0 to X3,
specify them by the system register No. 402 for each channel.

**Control method of JOG positioning control instruction (F171): Type 0 and Type 1**
Type 0

- Once the trigger (execution condition) turns on, the JOG operation is started, and acceleration is

performed up to the target speed.

- When the position control start input becomes effective, pulses are output up to a specified target value.

- The speed can be changed by rewriting the target speed during the operation after executing the

instruction.

Type 1

- Once the trigger (execution condition) turns on, the JOG operation is started, and acceleration is

performed up to the target speed 1.

- When the position control start input becomes effective, the speed is changed to the target speed 2 at a

specified changeover time and pulses are output up to a specified target value.

- The speed cannot be changed after executing the instruction.

When Target speed 1 > Target speed 2

When Target speed 1 < Target speed 2

8-43

<!-- page: 184 -->
**Note:**

- When the position control start input does not turn on, the pulse output will not stop. Create a program

to stop the operation when an error occurs, with a combination of the forced stop by the F0 instruction
(bit 3 of DT90052) and the deceleration stop by the F0 instruction (bit 5 of DT90052). As for the
position control start input, only the leading edge is detected.

- When the pulse number from turning on the position control start input until stopping is small relative to

a specified deceleration time, the operation stops before decelerating to the initial speed. When it is
large relative to a specified deceleration time, deceleration starts after holding the target speed.

- Performing rewriting during RUN stops the pulse output.

- When the deceleration stop is requested by the F0 instruction during the pulse output, the deceleration

stop is performed.

- When the position control start input turns on in the acceleration area, the deceleration stop is

performed.

8-44

<!-- page: 185 -->
**Sample program: JOG positioning operation: Type 0**

- When the trigger (execution condition) is on, the JOG operation is started. When the position control

start input turns on, a specified pulse is output and the deceleration stop is performed.

|Data<br>register No.|Setting item (Unit)|Example of sample program|Settable range|
|---|---|---|---|
|<br>DT300|Control code|JOG positioning Type 0<br>CW/CCW<br>H1010 0000|Set according to the control<br>code on the next page.|
|DT302|Initial speed (Hz)|<br>K1000|K1 to K50000|
|<br>DT304|<br>Target speed (Hz)|<br>K25000|<br>K1 to K50000|
|<br>DT306|<br>Acceleration time (ms)|<br>K300|<br>K1 to K32760|
|<br>DT308|<br>Deceleration time (ms)|<br>  K450|<br>K1 to K32760|
|<br>DT310|<br>Target value (pulses)|<br>K20000|<br>K-2,147,483,648 to<br>K+2,147,483,647|

Note)
1.Each setting item occupies 2-word data registers.
2.For the type 0 of JOG positioning control instruction (F171), the time from the initial speed to the
maximum speed (50 kHz) is specified as acceleration time or deceleration time. For the details, refer to
"8.4.17 Difference in Acceleration/Deceleration Characteristics Between Instructions".
3.When the target value is set to zero, the operation stops once the position control start input turns on.

8-45

<!-- page: 186 -->
- Only when the target value is set to "0", the pulse output direction can be reversed by changing the

output type assignment from "0,1,2" to "4,5,6".
**Precautions during programming**

- For using the pulse output function, it is necessary to set the system register No. 402.

- When the instruction is started during the interrupt program, specify the execution in the interrupt

program with the control code. When describing the same channel in both the normal program and the
interrupt program, be sure to program not to execute them simultaneously.

8-46

<!-- page: 187 -->
**Sample program: JOG positioning operation: Type 1**

- When the trigger (execution condition) is on, the JOG operation is started. When the position control

start input turns on, the position control is performed up to a specified target value after changing the
target speed at the changeover time specified in advance.

|Data<br>register<br>No.|Setting item (Unit)|Example of sample program|Settable range|
|---|---|---|---|
|<br>DT300|Control code|H1011 0000<br>JOG positioning Type 1<br>CW/CCW|Set according to the control code<br>on the next page.|
|DT302|Initial speed (Hz)|<br>K1000|K1 to K50000|
|<br>DT304|<br>Target speed 1 (Hz)|<br>K5000|<br>K1 to K50000|
|<br>DT306|<br>Acceleration time (ms)|<br>  K300|<br>K1 to K32760|
|<br>DT308|<br>Target speed 2 (Hz)|<br>K20000|<br>K1 to K50000|
|<br>DT310|<br>Changeover time (ms)|<br>  K100|<br>K1 to K32760|
|DT312|Deceleration time (ms)|K300|K1 to K32760|
|DT314|Target value (pulses)|K100000|K-2,147,483,648 to<br>K+2,147,483,647|

Note)
1.Each setting item occupies 2-word data registers.
2.For the type 1 of JOG positioning control instruction, the time from the initial speed to the target speed
1 is specified as acceleration time, the time from the target speed 1 to the target speed 2 is as
changeover time, and the time from the target speed 2 to the initial speed is as deceleration time. For
the details, refer to "8.4.17 Difference in Acceleration/Deceleration Characteristics Between
Instructions".

8-47

<!-- page: 188 -->
**Precautions during programming**

- For using the pulse output function, it is necessary to set the system register No. 402.

- When the instruction is started during the interrupt program, specify the execution in the interrupt

program with the control code. When describing the same channel in both the normal program and the
interrupt program, be sure to program not to execute them simultaneously.

8-48

<!-- page: 189 -->
**8.4.14 JOG Positioning Control Type 0 - Change Speed (F171)**

- Use the type 1 to change the speed to a speed faster than the target speed.

**Precautions during programming**

- To change the speed, specify the execution condition of F171 instruction to be always executed.

- Using the type 1 enables to perform the acceleration/deceleration control up to the maximum speed (50

kHz).

8-49

<!-- page: 190 -->
**8.4.15 Data Table Control Instruction (F174)**

- Pulses are output from the specified channel according to the specified data table.

- Positioning is performed sequentially according to the values of data tables, and stops at the data table

that the value of pulse output stop (K0) is written.

|Data<br>register<br>No.|Setting item (Unit)|Example of sample<br>program|Settable range|
|---|---|---|---|
|<br>DT400|Control code|H1000 0010<br>Absolute<br>CW/CCW|Set according to the control code<br>on the next page.|
|DT402|Frequency 1 (Hz)|<br>K1000|Set frequencies in the following<br>range.<br>K1 to K50000<br> <br>Set target values in the following<br>range.<br>K-2,147,483,648 to<br>K+2,147,483,647|
|<br>DT404|<br>Target value 1 (pulses)|<br>K1000||
|<br>DT406|<br>Frequency 2 (Hz)|<br>K2500||
|<br>DT408|<br>Target value 2 (pulses)|<br>K4000||
|<br>DT410|<br>Frequency 3 (Hz)|<br>K5000||
|<br>DT412|<br>Target value 3 (pulses)|<br>K9000||
|<br>DT414|<br>Frequency 4 (Hz)|<br>K1000||
|<br>DT416|<br>Target value 4 (pulses)|<br>K11000||
|<br>DT418|<br>End of table|<br>K0|K0 fixed|

Note)
Each setting item occupies 2-word data registers.

8-50

<!-- page: 191 -->
**Precautions during programming**

- When the deceleration stop is requested by the F0 instruction during the pulse output, an operation

similar to the forced stop is performed and the pulse output stops immediately.

8-51

<!-- page: 192 -->
**8.4.16 Linear Interpolation Control Instruction (F175)**

- The linear interpolation controls positioning with two axes according to the specified data table.

- Specify the number (K0 or K2) corresponding to the channel (CH0 or CH2) assigned to the X axis to

execute the F175 instruction.

|Data<br>register<br>No.|Setting item (Unit)|Example of sample<br>program|Settable range|
|---|---|---|---|
|<br>DT500|Control code|H1000 0000<br>Increment<br>CW/CCW|Set according to the control code<br>on the next page.|
|DT502|Composite speed (Initial<br>speed) (Hz)|<br>K500|K6 to K50000|
|DT504|<br>Composite speed (Target<br>speed) (Hz)|K5000|K6 to K50000|
|DT506|<br>Acceleration time (ms)|K300|K1 to K32760|
|<br>DT508|<br>Deceleration time (ms)|<br>K300|<br>K1 to K32760|
|<br>DT510|<br>X-axis target value (pulses)|<br>K5000|<br>K-8,388,608 to K+8,388,607|
|<br>DT512|<br>Y-axis target value (pulses)|<br>K2000|<br>K-8,388,608 to K+8,388,607|
|<br>DT514|<br>X-axis component speed<br>(Initial speed) (Hz)|<br> <br>The result is stored as 2 words in real type.<br>。||
|DT516|X-axis component speed<br>(Target speed) (Hz)|||
|DT518|Y-axis component speed<br>(Initial speed) (Hz)|||
|DT520|Y-axis component speed<br>(Target speed) (Hz)|||

Note) Each setting item occupies 2-word data registers.

8-52

<!-- page: 193 -->
- For using the pulse output function, it is necessary to set the system register No. 402.

- Specify the composite speed to make the component speed of each axis be 6 Hz or more.

- Set the composite speed (Initial speed) to be 30 Hz or less.

- For the linear interpolation instruction (F175), specify the same value for the acceleration time and

deceleration time.

- To perform the operation only to the negative direction in the incremental mode, set the target value to

zero.

- To perform the operation only to the negative direction in the absolute mode, set the target value to the

same as the current value.

- When the deceleration stop is requested by the F0 instruction during the pulse output, the deceleration

stop is performed.

8-53

<!-- page: 194 -->
**8.4.17 Difference in Acceleration/Deceleration Characteristics Between**
**Instructions**

- The method to calculate the acceleration/deceleration time and the speed table for

acceleration/deceleration differs according to the type of pulse output instructions.

- Select an appropriate type of instruction according to applications.

**Acceleration/deceleration characteristics of each instruction**
Common to JOG operation Type 0 and Type 1 (F172)

- Specify the time from the initial speed to the maximum speed (50 kHz) as acceleration time and the

time from the maximum speed (50 kHz) to the initial speed as deceleration time in the program. The
actual acceleration/deceleration time is relatively shorter than the specified acceleration/deceleration
time.

- Each section between the initial speed and the maximum speed (50 kHz), and between the maximum

speed (50 kHz) and the initial speed is divided into the speed table of 30 steps to calculate the speed.
Therefore, the acceleration/deceleration is not as smooth compared to other control patterns especially
when the target speed is low.

Common to Home return operation Type 0 and Type 1 (F177)

- Specify the time from the initial speed to the target speed as acceleration time and the time from the

target speed to the creep speed as deceleration time in the program.

- Each section between the initial speed and the target speed, and between the target speed and the

creep speed is divided into the speed table of 30 steps to calculate the speed. Therefore, the
acceleration/deceleration is smoother compared to other control patterns.

8-54

<!-- page: 195 -->
Trapezoidal control Type 0 (F171)

- Specify the time from the initial speed to the target speed as acceleration time and the time from the

target speed to the initial speed as deceleration time in the program.

- Each section between the initial speed and the target speed, and between the target speed and the

initial speed is divided into the speed table of 30 steps to calculate the speed. Therefore, the
acceleration/deceleration is smoother compared to the trapezoidal control type 1.

- After the execution of the instruction, the speed can be changed within the range of the target speed.

To change the target speed to the one faster than the target speed right after the execution, select the
type 1..

Trapezoidal control Type 1 (F171)

- Specify the time from the initial speed to the maximum speed (50 kHz) as acceleration time and the

time from the maximum speed (50 kHz) to the initial speed as deceleration time in the program. The
actual acceleration/deceleration time is relatively shorter than the specified acceleration/deceleration
time.

- Each section between the initial speed and the maximum speed (50 kHz), and between the maximum

speed (50 kHz) and the initial speed is divided into the speed table of 30 steps to calculate the speed.
Therefore, the acceleration/deceleration is not as smooth compared to other control patterns especially
when the target speed is low. To use in a low-speed area with a device such as a stepping motor,
select the trapezoidal control Type 0.

- After the execution of the instruction, the speed can be changed within the range of the maximum

speed (50 kHz).

8-55

<!-- page: 196 -->
JOG positioning control Type 0 (F171)

- Specify the time from the initial speed to the maximum speed (50 kHz) as acceleration time and the

time from the maximum speed (50 kHz) to the initial speed as deceleration time in the program. The
actual acceleration/deceleration time is relatively shorter than the specified acceleration/deceleration
time.

- Each section between the initial speed and the maximum speed (50 kHz), and between the maximum

speed (50 kHz) and the initial speed is divided into the speed table of 30 steps to calculate the speed.
Therefore, the acceleration/deceleration is not as smooth compared to the JOG positioning control
Type 1 especially when the target speed is low. To use in a low-speed area with a device such as a
stepping motor, select the type 1.

- After the execution of the instruction, the speed can be changed within the range of the maximum

speed (50 kHz).

JOG positioning control Type 1 (F171)

- Specify the time from the initial speed to the target speed 1 as acceleration time, the time from the

target speed 1 to the target speed 2 as the changeover time and the time from the target speed 2 to the
initial speed as deceleration time in the program.

- Each section between the initial speed and the target speed 1, between the target speed 1 and the

target speed 2, and between the target speed 2 and the initial speed is divided into the speed table of
30 steps to calculate the speed. Therefore, the acceleration/deceleration is smoother compared to the
JOG positioning control Type 0.

- The speed cannot be changed after the execution of the instruction.

8-56

<!-- page: 197 -->
**8.4.18 Pulse Output Instruction Flag**

- Note that there are the following restrictions on using each function of the pulse output
**Allocation and role of pulse output instruction flag**

- When a pulse output instruction (F171/F172/F174/F175/F177) or PWM output instruction (F173) is

executed and pulses are being output, the pulse output instruction flag of the corresponding channel is
ON. No other pulse output instruction can be executed as long as this flag is ON.

- The pulse output instruction flags are allocated to each channel.

|Channel|Pulse output instruction flag|
|---|---|
|<br>CH0|<br>R9120|
|<br>CH1|<br>R9121|
|<br>CH2|<br>R9122|
|<br>CH3|<br>R9123|

**Operation of pulse output instruction flag**

- The pulse output instruction flags vary even during scanning. Replace them with internal relays at the

beginning of the program when using them several times in the program.

**8.4.19 Common Precautions for Pulse Output Instructions**

- Note that there are the following restrictions on using each function of the pulse output
**Precautions when using instructions in PULSE+SIGN mode (Common to F171, F172, F175, F177)**

- When each instruction is executed, pulses are output approx. 300µs after the direction signal has been

output; the motor drive characteristics are simultaneously taken into consideration.
**Stop by pulse output control instruction (F0) (Common to F171, F172, F174, F175, F177)**

- When executing the deceleration stop with the pulse output control instruction (F0), the operations

being executed with various instructions are cancelled and the deceleration operation starts. When the
deceleration stop request flag (bit 5 of DT90052) is on, instructions cannot be executed. As for the data
table control instruction (F174), the operation is similar to that of the forced stop.

- When executing the forced stop (pulse output stop) with the pulse output control instruction (F0), the

operations being executed with various instructions are cancelled and the pulse output is immediately
stopped. When the forced stop request flag (bit 3 of DT90052) is one, instructions cannot be executed.
**Specification of initial speed and speed error (Common to F171, F172, F174, F175, F177)**

- Note that there are the following characteristics according to the initial speed specified with each

instruction.
(1) When the initial speed is 1 Hz or higher, and lower than 46 Hz, the control can be performed up to 10

kHz.
(2) When the initial speed is 46 Hz or higher, and lower than 184 Hz, the control can be performed up to

the maximum frequency.
(3) When the initial speed is 184 Hz or higher, the control can be performed up to the maximum

frequency. The speed error will be smallest.
**Control code and quick start (Common to F171, F172, F175)**

- When "Calculation only" is specified in the digit to set the output of the control code of each instruction,

the pulse output is not performed.

- Instructions can be quickly started when executing them for the same channel and with the same

parameter after executing calculation only.
**Duty cycle of pulse output (Common to F171, F172, F174, F175, F177)**

- Pulses are output with a 25% duty cycle.

8-57

<!-- page: 198 -->
### **8.5 PWM Output Function**

**8.5.1 Overview**

**PWM output function**
With the F173 (PWMH) instruction, the pulse width modulation output of the specified duty ratio is
obtained.
**System register setting**
In order to use the PWM output function, it is necessary to set system register numbers no.402.

**8.5.2 PWM Output Instruction F173**

While X6 is on, a pulse with a period of 1 ms and duty
ratio of 50% is output from Y0 of specified channel
CH0.
When the program runs, the data table will be as
shown below.

|Data table||
|---|---|
|<br>**DT100**|Control code *1<br>: K13|
|<br>**DT101**<br>|<br> <br>Duty *2<br>: 50%|

|K|Frequency (Hz)|Period (ms)|
|---|---|---|
|<br>K3<br>|<br>6 <br>|<br>166.67<br>|
|<br>K4<br>|<br>7.5<br>|<br>133.33<br>|
|<br>K5<br>|<br>12.5<br>|<br>80.00<br>|
|<br>K6<br>|<br>25<br>|<br>40.00<br>|
|<br>K7<br>|<br>50<br>|<br>20.00<br>|
|<br>K8<br>|<br>100<br>|<br>10.00<br>|
|<br>K9<br>|<br>200<br>|<br>5.00<br>|
|<br>K10<br>|<br>400<br>|<br>2.50<br>|
|<br>K11<br>|<br>600<br>|<br>1.67<br>|
|<br>K12<br>|<br>800<br>|<br>1.25<br>|
|<br>K13<br>|<br>1.0 k<br>|<br>1.00<br>|
|<br>K14<br>|<br>1.2 k<br>|<br>0.83<br>|
|<br>K15<br>|<br>1.6 k<br>|<br>0.63<br>|
|<br>K16<br>|<br>2.0 k<br>|<br>0.50<br>|
|<br>K17<br>|<br>3.0 k<br>|<br>0.33<br>|
|<br>K18<br>|<br>4.8 k|<br>0.21|

***2: Specify the duty by setting the K constant.**
**Duty: K0 to K999(1000 resolutions)**

**Note:**

- If a value outside the specified range is written to the duty area while the instruction is being executed,
a frequency corrected to the maximum value is output. If written when instruction execution is started,
an operation error is occurred.

8-58

<!-- page: 199 -->
# **Chapter 9**

# **Security Functions**

<!-- page: 200 -->
### **9.1 Password Protect Function**

**9.1.1 Password Protect Function**

This function is used to prohibit reading and writing programs and system registers by setting a
password on the FP0R.
There are two ways to set a password as below.
**1. Sets using the programming tool.**
**2. Sets using an instruction (SYS1 instruction).**

|Digit number of<br>password|Usable characters|
|---|---|
|<br>4-digit password|4 characters of the following 16 characters, 0 to 9 and A to F, can be used.|
|<br>8-digit password|<br>A maximum of 8 one-byte characters (case-sensitive) and symbols can be used.|

**Note: Precautions on the password setting**
Do not forget your password. If you forget your password, you cannot read programs. (Even if you ask
us for your password, we cannot crack it.)

9-2

<!-- page: 201 -->
**9.1.2 Setting using Programming Tool**

**Setting using FPWIN GR**
1. Select [Online Edit Mode] under the [Online] on the menu bar, or press the [CTRL] and [F2] keys at
the same time, to switch to the [Online] screen.
2. Select or “Set PLC Password” under “Tool” on the menu bar. The following display will be shown.

Indicates the current status of the password
setting.

Specify the type of the password to be used.
Specify an operation mode.
Access: Accesses programs by inputting a
password.
Protect: Sets a password.
Unprotect: Releases the password setting.

Input a password.
Those are the settings when using the FP

memory loader (Ver. 2.0 or later).

**Confirmation the contents of the password setting**
**Confirm the settings indicated in the dialog box.**

**Current status**

|Item|Settings|
|---|---|
|<br>Password is not set|<br> Password is not set.|
|<br>4 digits Protect|<br> Four-digit password, and access is prohibited.|
|<br>4 digits Available to access|<br> Four-digit password, and access is allowed.<br>(The status that inputting the password completes and that can<br>access programs.)|
|8 digits Protect|<br> Eight-digit password, and access is prohibited.|
|<br>8 digits Available to access|<br>Eight-digit password, and access is allowed.<br>(The status that inputting the password completes and that can<br>access programs.)|

**Available retry counts**
**This is the number of times that you can input the password in succession (up to 3 times). Every**
**time incorrect password is input, the number will decrease.**
**If you fail to input the correct password for 3 times in succession, you cannot access the**
**program.**
Turn the power supply of the FP0R off and then on again to try to input the password again.

**Note:**
If the power supply of the PLC is turned on/off with the setting that the access is allowed, the setting will
be that the PLC is protected again.

9-3

<!-- page: 202 -->
**How to prohibit access with password**
1. Select "Tool" > "Set PLC Password" in the menu bar.

2. Set the items in the table below, and click on the “Settings” button.

|Item|Settings|
|---|---|
|<br>Digit number|<br>Select “4 digits” or “8 digits”.|
|Operation Mode|Select “Protect”.|
|4 digits or 8 digits|Input a password to be set.|

3. Input the password for confirmation again, and click the [OK] button.

4. Click the "OK" button.

9-4

<!-- page: 203 -->
**How to permit access with password**
1. Select "Tool" > "Set PLC Password" in the menu bar.

Set the items in the table below, and click on the “Settings” button.

|Item|Settings|
|---|---|
|<br>Digit number|<br>Select “4 digits” or “8 digits”.|
|Operation Mode|Select “Access”.|
|4 digits or 8 digits|Input the set password.|

3. Click the "OK" button.

**Note:**
If the power supply of the PLC is turned on/off when the access is permitted, the PLC will be password
protected again.

9-5

<!-- page: 204 -->
**How to cancel the password protection**
Following two methods are available to cancel the password setting.

||Description|Program|
|---|---|---|
|<br>Unprotect|<br>Cancels the registered password to be specified.|<br>All programs are retained.|
|Force cancel|Erases all programs and security information to<br>cancel the setting forcibly.|All programs are deleted.<br>(The upload protection<br>setting is also deleted.)|

**How to cancel the password protection (Programs are retained.)**
1. Select "Tool" > "Set PLC Password" in the menu bar.

2. Set the items in the table below, and click on the “Settings” button.

|Item|Settings|
|---|---|
|<br>Digit number|<br>Select “4 digits” or “8 digits”.|
|Operation Mode|Select “Unprotect”.|
|4 digits or 8 digits<br>|Input the set password.|

3. Click the "OK" button.

**Note:**
Unless the access is permitted, the cancellation of password cannot be executed.

9-6

<!-- page: 205 -->
**How to force cancel (Programs and security information are all deleted.)**
1. Select "Tool" > "Set PLC Password" in the menu bar.

2. Click the "Force Cancel" button.

3. Confirm the message and click the "OK" button.
If the current status is “Password is not set”, this procedure has completed. All programs and security

9-7

<!-- page: 206 -->
### **9.2 Upload Protection**

**9.2.1 Upload Protection**

**Overview of program upload protection function**

- This function is to prohibit reading programs and system registers by setting to disable program

uploading.

- If the upload protection is set, note that the ladder programs and system registers will be disabled to be

uploaded after that. Transferring programs to the FP memory loader will be also unperformable.

- The setting can be cancelled using the programming tool, however, all ladder programs, system

registers and password information will be deleted when the setting is cancelled.

- Editing the files that are controlled with a PC can be carried out online using the programming tool.

However, the programs will be broken if the programs are not absolutely matched. When using this
function, store ladder programs as files without fail.
**Interaction with the password protect function**

- The password setting can be specified simultaneously for the PLC in which this function is set.

- This function can be also set in a password-protected PLC.

**Note:**
When performing "Release the upload-protection by compulsion"

- All programs and security information will be deleted when the upload protection setting is cancelled.

We cannot restore the deleted programs even if you ask us. We cannot read the data of the PLC in
which the program upload protection has been set. Keeping your programs is your responsibility.

**9.2.2 Setting Method**

Use the programming tool to set the upload protection on the control unit.

**Upload protection setting with FPWIN GR**
1. Select "Online" > "Online Edit Mode" in the menu bar, and press the CTRL and F2 keys. The screen is
switched to "Online Monitor".
2. Select "Tool" > "Upload settings" in the menu bar.

3. Select "Set the PLC cannot be uploaded.", and press the "Execute" button.

**Force Cancel with FPWIN GR**
Select "Release the upload-protection by compulsion" in the "Upload settings" dialog box, and press the
"Execute" button.

9-8

<!-- page: 207 -->
### **9.3 Setting Function for FP Memory Loader**

**9.3.1 Setting Function for FP Memory Loader**

The following two functions of the FP memory loader (AFP8670/AFP8671) (*) can be set through the
FP0R.
**Limited distribution function**
**(Programs can be downloaded only to the units which the same password has been set.)**
When downloading a program from the memory loader, the program can be downloaded only when the
program stored in the memory loader matches the password set for the PLC with this function enabled.

**Upload protection setting function**
If this function is valid, the PLC will be in the upload protection state by downloading a program to the
PLC from the FP memory loader.

9-9

<!-- page: 208 -->
**9.3.2 Setting Method**

**Setting with FPWIN GR**
1. Select "Online" > "Online Edit Mode" in the menu bar, and press the CTRL and F2 keys.
The screen is switched to "Online Monitor".
2. Select "Tool" > "Set PLC Password" in the menu bar.

|Item|Settings|
|---|---|
|<br>Digit number|<br>Select "8 digits".|
|<br>Operation Mode|<br>Select “Protect”.|
|<br>8 digits password|<br>Enter a 8-digit password.|
|<br>Setting of FP memory loader option|<br>Check the box of the function to use.<br>- Limited distribution function<br> → "Allow the download in case of same password"<br>- Enable the upload protection setting.<br> → "Set that PLC cannot be uploaded"|

**Note:**
This function is available only when a 8-digit password has been set.

9-10

<!-- page: 209 -->
**9.3.3 Table of Corresponding Operations of FP Memory Loader Security**
**Function**

Note that the operation differs according to the combination of the program stored in the FP memory
loader and the status of the PLC to which is written.

|Status of destination PLC<br>Program in FP memory loader|Password|4-digit password|8-digit password|
|---|---|---|---|
|<br>**Status of destination PLC**<br>**Program in FP memory loader**|<br>**Not set**|<br>**Protected**||
|- Password is unset.<br>or<br>- 4-bit or 8-bit password is set.|<br>○|||
|<br>- 8-digit password is set<br>and<br>- "Allow the download in case of same<br>password" is set|`×`||●|
|<br>- 8-digit password is set<br>and<br>- "Set that PLC cannot be uploaded" is set.|○ <br>Note1)|||
|<br>- 8-digit password is set<br>and<br>- "Allow the download in case of same<br>password" is set<br>and<br>- "Set that PLC cannot be uploaded" is set.|`×` <br>Note2)|`×` <br>Note1)|●|

- : Download possible - : Download possible only for models with the same password
`×` : Download impossible
Note1) The upload protection setting is not available in FP memory loader Ver1.*.
Note2) Although programs cannot be downloaded with FP memory loader Ver.2 or later, only the upload
protection setting is activated.

|Status of FP memory loader|Password setting for FP0R after download|
|---|---|
|<br>No password setting|<br>The password will be cleared.|
|<br>4-digit password setting|<br>The password will be overwritten with a new 4-digit password.|
|<br>8-digit password setting<br>Limited distribution setting: Off|<br>The password will be overwritten with a new 8-digit password.|
|<br>8-digit password setting<br>Limited distribution setting: On|The password will not change.<br>(The program itself will not be downloaded.)|

9-11

<!-- page: 210 -->
### **9.4 Table of Security Settings/Cancel**

|||Status of security||||
|---|---|---|---|---|---|
|||**Security not**<br>**set**|<br>**Upload**<br>**protection**|<br>**4-digit**<br>**password**|**8-digit**<br>**password**|
|Sets/<br>Cancels|Upload protection|<br>A|<br>|<br>A||
|Sets/<br>Cancels|<br>4-digit password|<br>A||<br>|<br>N/A|
|Sets/<br>Cancels|<br>8-digit password|<br>A||<br>N/A|<br>|

9-12

A: Available  N/A: Not available

<!-- page: 211 -->
# **Chapter 10**

# **Other Functions**

<!-- page: 212 -->
### **10.1 P13 (PICWT) Instruction**

**Data registers of 32765 words can be stored and used in the built-in ROM (F-ROM data area)**
**control unit using the P13 (PICWT) instruction.**

**Note the followings for the use:**

**1. Restrictions on the number of writing**
Writing can be performed within 10000 times. If writing continues for more than that, the correct
operation cannot be guaranteed.

**2.The power supply turns off when the P13 (PICWT) instruction is being executed.**
If the power supply turns off during this instruction is being executed, the hold type area may not be kept.
(Also, when the power is shut off during rewriting in the RUN mode, the same event may occur.)

10-2

<!-- page: 213 -->
### **10.2 Sampling Trance Function**

**10.2.1 Overview**

The sampling trace function is available for the FP0R. Using this function enables to take samplings and
record (accumulate) the state of arbitrary data of 16 bits + 3 data registered in the PLC at an arbitrary
timing, and to examine the changes in the bit and data in details after stopping sampling at an arbitrary
timing.

The sampling trace function is used by [Time chart monitor] under the online menu of the FPWIN GR.

**The instructions, functions, special relays and special registers related to the sampling trace**

|Number|Name|Operation|
|---|---|---|
|<br>F155 (SMPL)<br>|<br>sampling instruction|<br>|
|<br>F156 (STRG)<br>|<br>Sampling stop trigger instruction|<br>|
|R902C|<br>Sample point flag|<br>OFF = Sampling by instruction<br>ON = Sampling at regular time intervals|
|R902D|Sampling trace end flag|<br>When sampling trace starts = 0 stops = 1|
|<br>R902E|<br>Sampling trigger flag|<br>Turns on when sampling stop trigger is on.|
|<br>R902F|<br>Sampling enable flag|<br>Turns on when sampling operation starts.|
|<br>DT90028<br>|<br>Interval of sampling trace|<br>K0 = For sampling by instruction<br>K1 to K3000 (10 ms to 30 seconds) For<br>sampling at regular time intervals|

**10.2.2 Details of Sampling Trace Function**

**No. of data collectable at one sampling: 16 bits + 3 data**
**Sampling capacity (No. of samples accumulable): 300 samples (C10, C14, C16)**

**1000 samples (C32, T32, F32)**
**Types of sampling timing (When an instruction is executed, or at regular time intervals)**
1: Sampling at regular time intervals From 10 ms
2: Sampling by F155 (SMPL) instruction

Sampling for every scan can be executed by the instruction.
Also, more than one sampling can be executed in one scan.
Timing for the execution of the F155 (SMPL) instruction can be set by the ladder sequence.

It is not possible to activate the sampling at regular time intervals and the sampling by the F155 (SMPL)
instruction simultaneously.

**How to stop sampling**
Methods of the stop trigger (request): Following two methods are available.

1: Deactivate request by the tool software
2: Deactivate request by the F156 (STRG) instruction

If the stop trigger activates, the PLC will continue to take samplings for the specified number of delay,
and then stop the sampling operation.
Once the sampling operation stops, the data will be automatically retrieved by the tool software and will
be indicated in a time chart.
The number of samples before and after the trigger point can be adjusted by the number of delay. When
using the 32-point type with the initial settings (number of samples: 1000, number of delay: 100), the
number of samples before and after the trigger point is 900 and 1000 respectively.

10-3

<!-- page: 214 -->
**Operation image of sampling trace**

**10.2.3 How to Use Sampling Trace**

**1. Sampling at regular time intervals**
1) Register the bit/word device to be monitored by the time chart monitor function of FPWIN GR.
2) Specify the sampling configurations.
Set the mode of the sampling configurations to "TRACE".

10-4

<!-- page: 215 -->
**2. Sampling by instruction**
1) Register the bit/word device to be monitored by the time chart monitor function of FPWIN GR.
2) Specify the sampling configurations.
Set the mode of the sampling configurations to " TRACE ".

**3. Read data by trigger**
1) Stop sampling by stopping monitoring the trace that has been started in the above procedure 1 or 2
on the time chart display of FPWIN GR. The data will be indicated in the time chart.
Stop monitoring. (Stop with the button, stop by the "Trigger Break" in the menu, or stop by the F156

**Reference:** <FPWIN GR Help>

10-5

<!-- page: 216 -->
### **10.3 Time Constant Processing**

The input time constants for 16 points of the CPU input X0 to XF can be set by the system registers 430
to 433.
If this setting is specified, an operation like the equivalent circuit below will be performed.
By the setting, the noises or chattering of input will be removed.

CXn = Input signal of Xn contact
Xn = Image memory of input Xn

**Note:**

- The input signal of X contact is retrieved at the timing of the normal I/O update.

- If the partial update instruction is executed for the input in the time constant processing, the time

constant processing will be invalid, and the input status at the time will be read out and set.

- The time constant processing can be performed for the input other than X0 to XF (add-on cassettes or

expansion units) by the F182 (FILTR) instruction.

- The timer instruction is not used for the timer processing in this equivalent circuit.

- The time constant processing is invalid when the high-speed counter, pulse catch or interrupt has been

specified.

|System register<br>No.|Control unit input<br>I/O No.|Applicable model||
|---|---|---|---|
|<br>**System register**<br>**No.**|<br>**Control unit input**<br>**I/O No.**|<br>**C10/C14/C16**|**C32/T32/F32**|
|<br>430|<br>X0 to X3|<br>A||
|<br>431|<br>X4 to X7|<br>A||
|<br>432|<br>X8 to XB|<br>N/A|<br>A|
|<br>433|<br>XC to XF|<br>N/A|<br>A|

A: Available  N/A: Not available

10-6

<!-- page: 217 -->
# **Chapter 11** **Self-Diagnostic and Troubleshooting**

<!-- page: 218 -->
### **11.1 Self-Diagnostic function**

**11.1.1 LED Display for Status Condition**

||LED status|||Description|Operation<br>status|
|---|---|---|---|---|---|
|<br>|<br>**RUN**|<br>**PROG.**|<br>**ERROR/**<br>**ALARM**|||
|Normal<br>condition|Light (on)|Off|<br>Off|Normal operation|Operation|
|Normal<br>condition|<br>Off|<br>Light (on)|<br>Off|<br>PROG. mode|<br>Stop|
|Normal<br>condition|<br>Flashes||<br>Off|<br>Forcing input/output in Run mode|<br>Operation|
|Abnormal<br>condition|<br>Light (on)|<br>Off|<br>Flashes|<br>Self-diagnostic error (Operation is<br>running.)|<br>Operation|
|Abnormal<br>condition|Off|Light (on)|Flashes|<br>Self-diagnostic error (Operation stops.)|Stop|
|Abnormal<br>condition|<br>Light (on)<br>or off||<br>Light<br>(on)|<br>System watchdog timer has been<br>activated|<br>Stop|

- The control unit has a self-diagnostic function which
identifies errors and stops operation if necessary.

- When an error occurs, the status of the status indicator
LEDs on the control unit vary, as shown in the table above.

**11.1.2 Operation Mode When an Error Occurs**

Normally, when an error occurs, the operation stops.
When the duplicated output error or operation error occurs, the user may select whether operation is to
be continued or stopped by setting the system registers. You can set the error which operation is to be
continued or stopped using the programming tool software as shown below.

**“PLC System Register” setting menu on programming tool software**
To specify the steps to be taken by the FPWIN GR if a PLC error occurs, select “PLC System Register
setting” under “Option” on the menu bar, and click on the “Action on Error” tab. The screen shown below

**Example1: When allowing duplicated output**
Turn off the check box for No. 20. When operation is resumed, it will not be handled as an error.
**Example2: When continuing operation even a calculation error has occurred**
Turn off the check box for No. 26. When operation is resumed, it will be continued, but will be handled as
an error.

11-2

<!-- page: 219 -->
### **11.2 Troubleshooting**

**11.2.1 If ERROR/ALARM LED is Flashing**

**Condition: The self-diagnostic error occurs**
**Procedure 1**
Check the error contents (error code) using the programming tool.

**Using FPWIN GR**
With the FPWIN GR, if a PLC error occurs during programming or debugging and the RUN mode is
changed to the PROG. mode, the following status display dialog box is displayed automatically. Check
the contents of the self-diagnosed error.

**Status display dialog box**

If the error is an operation error, the
error address can be confirmed in
this dialog box.

**Key Point:**
To display the status display dialog box, select “Status Display” under “Online” on the menu bar.

**Using FPWIN Pro**
With the FPWIN Pro, the contents of the self-diagnostic error can be checked in the following PLC status
dialog box. Select "PLC status" under "Monitor" in the menu to display this dialog box.

11-3

<!-- page: 220 -->
**Procedure 2**
**<For error code is 1 to 9>**

**- Condition**

There is a syntax error in the program.

**- Operation 1**

Change to PROG. mode and clear the error.

**- Operation 2**

Execute a total-check function using FPWIN GR to determine the location of the syntax error.
Or execute a check or compile using FPWIN Pro to determine the location of the syntax error.

**<For error code is 20 or higher>**

**- Condition**

A self-diagnostic error other than a syntax error has occurred.

**- Operation**

Use the programming tool in PROG. mode to clear the error.

**Using FPWIN GR/FPWIN Pro**
Click on the “Clear Error” button in the “Status display dialog box”. Error code 43 and higher can be
cleared.

- In the PROG. mode, the power supply can be turned off and then on again to clear the error, but all of
the contents of the operation memory except hold type data are cleared.

- An error can also be cleared by executing a self-diagnostic error set instruction F148 (ERR).

**Key Point:**
When an operation error (error code 45) occurs, the address at which the error occurred is stored in
special data registers DT90017 and DT90018. If this happens, click on the “Operation Err” button in the
“Status display dialog box” and confirm the address at which the error occurred before cancelling the
error.

11-4

<!-- page: 221 -->
**11.2.2 If ERROR LED is ON**

**Condition: The system watchdog timer has been activated and the operation of PLC has been**
**activated.**

**Procedure 1**
Set the mode selector of PLC from RUN to PROG. mode and turn the power off and then on.

- If the ERROR/ALARM LED is turned on again, there is probably an abnormality in the FP0R control
unit. Please contact your dealer.

- If the ERROR/ALARm LED is flashed, go to chapter 11.2.1.

**Procedure 2**
Set the mode selector from PROG. to RUN mode.

- If the ERROR/ALARM LED is turned on, the program execution time is too long. Check the program.

**Check**
(1) Check if instructions such as “JMP” or “LOOP” are programmed in such a way that a scan never finish.
(2) Check if interrupt instructions are executed in succession.

**11.2.3 ALL LEDs are OFF**

**Procedure 1**
Check wiring of power supply.

**Procedure 2**
Check if the power supplied to the FP-X control unit is in the range of the rating.

- Be sure to check the fluctuation of the voltage.

**Procedure 3**
Disconnect the power supply wiring to the other devices if the power supplied to the FP-X control unit is
shared with them.

- If the LED on the control unit turn on at this moment, increase the capacity of the power supply or
prepare another power supply for other devices.

- Please contact your dealer for further questions.

11-5

<!-- page: 222 -->
**11.2.4 Diagnosing Output Malfunction**

Proceed from the check of the output side to the check of the input side.

**Check of output condition 1: Output indicator LEDs are on**
**Procedure 1**
Check the wiring of the loads.
**Procedure 2**
Check if the power is properly supplied to the loads.

- If the power is properly supplied to the load, there is probably an abnormality in the load. Check the
load again.

- If the power is not supplied to the load, there is probably an abnormality in the output section. Please
contact your dealer.

**Check of output condition 2: Output indicator LEDS are off**
**Procedure 1**
Monitor the output condition using a programming tool.

- If the output monitored is turned on, there is probably a duplicated output error.
**Procedure 2**
Forcing on the output using forcing input/output function.

- If the output indicator LED is turned on, go to input condition check.

- If the output indicator LED remains off, there is probably an abnormality in the output unit. Please
contact your dealer.

**Check of input condition 1: Input indicator LEDs are off**
**Procedure 1**
Check the wiring of the input devices.
**Procedure 2**
Check that the power is properly supplied to the input terminals.

- If the power is properly supplied to the input terminal, there is probably an abnormality in the input unit.
Please contact your dealer.

- If the power is not supplied to the input terminal, there is probably an abnormality in the input device or
input power supply. Check the input device and input power supply.

**Check of input condition 2: Input indicator LEDs are on**
**Procedure**
Monitor the input condition using a programming tool.

- If the input monitored is off, there is probably an abnormality with the input unit. Please contact your
dealer.

- If the input monitored is on, check the leakage current at the input devices (e.g., two-wire type sensor)
and check the program again.

**Check**
(1) Check for the duplicated use of output. Check whether the output has been rewritten using the highlevel instruction.
(2)Check the program flow when a control instruction such as MCR or JMP is used.

11-6

<!-- page: 223 -->
**11.2.5 A Protect Error Message Appears**

**When a password function is used**
**Procedure**
Enter a password in the “Set PLC Password” menu (FPWIN GR), “Security settings” menu (FPWIN Pro)
and change it to the state to enable “Access”.
**Using FPWIN GR**
(1)Select “Set PLC Password” under “Tool” on the menu bar.
(2)The PLC password setting dialog box shown below is displayed. Turn on the radio button next to
“Access”, enter a password, and click on the “Settings” button.

**Using FPWIN Pro**
(1) Select "Security Settings" under "Online" on the menu bar.
(2)The security setting dialog box shown below is displayed. Input the password in the field of "PLC
access", and click the "Login" button.

11-7

<!-- page: 224 -->
**11.2.6 PROG Mode does not Change to RUN**

**Condition: A syntax error or a self-diagnosed error that caused operation to stop has occurred.**

**Procedure 1**
Check if the ERROR/ALARM LED is flashing.

**Example:**
If the ERROR/ALARM LED is flashing, check <11.2.1 If ERROR/ALARM LED is Flashing >.

**Procedure 2**
Execute a total check (FPWIN GR) or check/compile (FPWIN Pro) to determine the location of the
syntax error.
**Using FPWIN GR**
Select “Debug” on the menu bar, and select “Totally check program”. Click on the “Execute” button in the
total check dialog box.

**Using FPWIN Pro**
Select "Compile All" under "Project", or "Check" under "Object" on the menu bar.
As the dialog box is displayed, check the contents.

11-8

<!-- page: 225 -->
### **11.3 Operation Errors**

**11.3.1 Outline of Operation Errors**

- An operation error is a condition in which operation is impossible when a high-level instruction is

executed.

- When an operation error occurs, the ERROR/ALARM LED on the control unit will blink and the

operation error flags (R9007 and R9008) will turn on.

- The operation error code "E45" is set at special data register DT90000.

- The error address is stored in special data registers DT90017 and DT90018.
**Types of operation error**
**1. Address error**
The memory address (number) specified by index modification is outside the area which can be used.
**2. BCD data error**
Operation is attempted on non-BCD data when an instruction handling BCD is executed, or BCD
conversion is attempted on data which is not within the possible conversion range.
**3. Parameter error**
In an instruction requiring the specification of control data, the specified data is outside the possible
range.
**4. Over area error**
The data manipulated by a block instruction exceeds the memory range.

**11.3.2 Operation Mode When an Operation Error Occurs**

- Normally, the operation stops when an operation error occurs.

- When you set system register 26 to "continuation", the control unit operates even if an operation error

occurs.
**Using FPWIN GR**
1. Set the mode of the CPU to RPOG.
2. Select the "Option" in "PLC Configuration" option from the menu bar.
3. On the "PLC Configuration" menu, select "Action on error". This displays system registers 20 to 26.
4. Remove the check of system register 26.
5. Press the "OK" to write the setting to the PLC.
**Using FPWIN Pro**
1. Change the mode to offline.
2. Select "Action on error" from the system register table of the project navigator.
3. Change the setting of No. 26.

11-9

<!-- page: 226 -->
**11.3.3 Dealing with Operation Errors**

**<Procedure>**
**1. Check the location of the error.**
Check the address where the error occurred, which is stored in DT90017 and DT90018, and make sure
the high-level instruction for that address is correct and appropriate.
**2. Clear the error.**
Use a programming tool to clear the error.

- When using FPWIN GR, select "Online" -> "Status Display" in the menu bar.

Execute "Clear Error".

- When using FPWIN Pro, select "Monitor" -> "PLC Status". Press the "Error Clear" button.

- An error can be cleared by turning the power off and on in PROG. mode, however, the contents of the

operation memory except the hold type data will be cleared.

- An error can also be cleared by executing a self-diagnostic error set instruction (F148).

- If the mode selector is set to "RUN", RUN will resume as soon as the error is cleared. So if the cause of

the error is not removed, the error may seem not to be cleared.

**11.3.4 Points to Check in Program**

**1. Check if an extraordinarily large value or negative value was stored in the index register.**
<Example> When a data register is modified using an index register

In this case, index register modifies the address of data register DT0. However, it may exceed the
addressable range of the data register depending on the data in I0. If the value exceeds the range, an
operation error will occur. The same is true when the contents of I0 are a negative value.

**2. Is there any data which cannot be converted using BCD** ↔ **BIN data conversion?**
<Example> When BCD-to-BIN conversion is attempted

In this case, if DT0 contains a hexadecimal number with one of the digits A through F such as 12A4,
conversion will be impossible and an operation error will result.
<Example> When BIN-to-BCD conversion is attempted

In this case, if DT1 contains a negative value or a value greater than K9999, an operation error will occur.

**3. Check if the devisor of a division instruction is “0”.**
<Example>

In this case, if the content of DT100 is "0", an operation error will occur.

11-10

<!-- page: 227 -->
# **Chapter 12** **Precautions During Programming**

<!-- page: 228 -->
### **12.1 Use of Duplicated Output**

**12.1.1 Duplicated Output**

**What is duplicated output?**

- Duplicated output refers to repeatedly specifying the same output in a sequence program.

- If the same output is specified for the "OT" and "KP" instructions, it is considered to be duplicated

output.
(Even if the same output is used for multiple instructions, such as the SET, RST instruction or highlevel instruction (such as data transfer), it is not regarded as duplicated output.)

- If you enter RUN mode while the duplicated output condition exists, it will be normally flagged as an

error. (The ERROR/ALARM LED will flash and the self-diagnostic error flag R9000 will go on.)

**How to check for duplicated use**
You can check for duplicated outputs in the program using the programming tool, by the following
method.

**Using FPWIN GR**
Select the "Debug" → "Totally Check Program" in the menu bar, and click "Execute". If there are any
duplicated outputs, an error message and the address will be displayed.

**Using FPWIN Pro**
If there are any duplicated outputs, an error message and the address will be displayed when compiling
programs.

**Enabling duplicated output**

- If you need to use output repeatedly due to the content of the program, duplicated output can be

enabled.

- In this case, change the setting of system register 20 to "enable".

- When this is done, an error will not occur when the program is executed.

12-2

<!-- page: 229 -->
**12.1.2 When Output is Repeated with an OT, KP, SET or RST Instruction**

**Condition of internal and output relays during operation**

- When instructions are repeatedly used which output to internal and output relays such as transfer

instructions and OT, KP, SET and RST instructions, the contents are rewritten at each step during
operation.
**<Example> Processing when SET, RST and OT instructions are used (X0 to X2 are all on).**

**The output is determined by the final operation results**

- If the same output is used by several instructions such as the OT, KP, SET, RST or data transfer

functions, the output obtained at the I/O update is determined by the final results of the operation.
**<Example> Output to the same output relay Y0 with OT, KP, SET and RST instructions.**

When X0 to X2 are all on, Y0 is output as off at I/O update.

- If you need to output a result while processing is still in progress, use a partial I/O update instruction

(F143).

12-3

<!-- page: 230 -->
### **12.2 Handling Index Registers**

**12.2.1 Index Registers**

- Like other registers, index registers have 14 points, I0 to ID, for reading and writing 16-bit data.

- Use an index register to indirectly specify a memory area number. (This is called index modification.)
**<Example> Transferring the contents of data register DT100 to the number specified by the**

**contents of an index register.**

In this example, the number of the destination data register varies depending on the contents of I0 with
DT0 acting as a base. For example, when I0 contains K10, the destination will be DT10, and when I0 is
K20, the destination will be DT20.

- In this way, index registers allow the specification of multiple memory areas with a single instruction,

and thus index registers are very convenient when handling large amounts of data.

**12.2.2 Memory Areas Which can be Modified with Index Registers**

- Index registers can be used to modify other types of memory areas in addition to data registers DT.

<Example> I0WX0, I0WY1, I0WR0, I0SV0, I0EV2, I0DT100

- Constants can be also modified.

<Example> I0K10, I0H1001

- An index register cannot modify another index register.

<Example> I0I0, I0I1

- When using index modification with an instruction which handles 32-bit data, specify with I0. In this

case, I0 and I1 are handled together as 32-bit data.

12-4

<!-- page: 231 -->
**12.2.3 Example of Using an Index Register**

**Repeatedly reading in external data**

When R0 turns on, 0 is written to index register I0.
When the R1 turns on, the contents of input WX3 is transferred to the data register specified by

I0DT0.
Add 1 to I0.
In this case, the contents of I0 will change successively, and the destination data register will be as
follows.

|Input times of R1|Contents of I0|Destination data register|
|---|---|---|
|<br>1st<br>2nd<br>3rd<br>:|<br>0 <br>1 <br>2 <br>:|<br>DT0<br>DT1<br>DT2<br>:|

**Inputting and outputting data based on a number specified by an input**

Convert the BCD timer number data in WX1 to binary and set it in index register I0.
Convert the BCD timer set value in WX0 to binary and store in the timer set value area SV specified

by contents of I0.

**<Example 2> Taking external output of the elapsed value in a timer number specified by a digital**

Convert the BCD timer number data in WX1 to binary and set it in index register I0.
Convert the elapsed value data EV in the timer specified by I0 to BCD, and output it to output relay

WY0.

12-5

<!-- page: 232 -->
### **12.3 Instructions of Leading Edge Detection Method**

**12.3.1 Instructions of Leading Edge Detection Method**

**Instructions using the leading edge detection operation**
1. DF (leading edge differential) instruction
2. Count input for CT (counter) instruction
3. Count input for F118 (UCD up-down counter) instruction
4. Shift input for SR (shift register) instruction
5. Shift input for F119 (LRSR left-right shift register) instruction
6. NSTP (next step) instruction
7. Differential execution type high-level instruction (P13)

**Leading edge detection method**

- An instruction with a leading edge detection method operates only in the scan where its trigger

(execution condition) is detected switching from off to on.
1. Standard operation

2. Leading edge detection operation

**How to perform leading edge detection**
The condition of the previous execution and the condition of the current execution are compared, and the
instruction is executed only if the previous condition was off and the current condition is on. In any other
case, the instruction is not executed.

**Precautions when using an instruction which performs leading edge detection**

- When RUN begins, for example when the system is powered on, the off -> on change of the execution

condition (trigger) is not detected. Execution of the instruction will take place as explained on the next
page.

- When used with one of the instructions indicated in instructions 1 to 6 below which change the order of

execution of instructions, the operation of the instruction may change depending on input timing. Take
care regarding this point.

**Be careful when using leading edge detection type instructions with control instructions, such**
**as;**
1. MC and MCE instructions
2. JP and LBL instructions
3. LOOP and LBL instructions
4. CNDE instruction
5. Step ladder instructions
6. Subroutine instructions

12-6

<!-- page: 233 -->
**12.3.2 Operation and Precautions When RUN starts**

**Operation of first scan after RUN begins**

- The leading edge detection instruction is not executed when the mode has been switched to the RUN

mode, or when the power supply is booted in the RUN mode, if the trigger (execution condition) is

- If you need to execute an instruction when the trigger (execution condition) is on prior to switching to

RUN mode, make a program as below using R9014 (initial pulse off relay). (R9014 is a special internal
relay which is off during the first scan and turns on at the second scan.)

12-7

<!-- page: 234 -->
**12.3.3 Precautions When Using a Control Instruction**

- If a leading edge detection instruction is in a control instruction, it will be executed only under the

following condition: The leading edge detection instruction was off when the execution condition of the
previous control instruction was reset, and the leading edge detection instruction is on when the
execution condition of the current control instruction becomes on.

- When a leading edge detection instruction is used with an instruction which changes the order of

instruction execution such as MC, MCE, JP or LBL, the operation of the instruction may change as
follows depending on input timing. Take care regarding this point.

12-8

<!-- page: 235 -->
### **12.4 Precautions for Programming**

**Programs which are not executed correctly**
Do no write the following programs as they will not be executed correctly.

- When X1 was on prior to X0, Y0 will not be on even if X0 becomes on.

- TMX5 will activate if X1 becomes on regardless of whether X0 is on or off.

- When X2 was on prior to X0, Y1 will not be on even if X0 becomes on.

When a combination of contacts are set as the trigger (execution condition) of a differential instruction
(DF) or timer instruction, do not use an AND stack (ANS) instruction, read stack (RDS) instruction, or
pop stack (POPS) instruction.

**Examples in which the above programs are rewritten correctly**

12-9

<!-- page: 236 -->
### **12.5 Rewrite Function During RUN**

**12.5.1 Operation of Rewrite During RUN**

**How operation of rewrite during RUN is performed**
Rewriting programs can be executed even in RUN mode. When a rewrite is attempted during RUN, the
tool service time is temporarily extended, program rewriting is performed, and operation is resumed
without the need to change the mode. For this reason, the time of the scan during the RUN rewrite
extends from several ms to several hundreds of ms.

**Operation during rewrite**
1. External output (Y) is held.
2. External input (X) is ignored.
3. The timer (T) stops the clock.
4. Rise and fall changes in the inputs of differential instructions (DF), counter instructions (CT), and
left/right sift registers are ignored.
5. Interrupt functions are stopped.
6. Internal clock relays (special internal relays) are also stopped.
7. Pulse output is stopped during the rewrite.

**Set values for timer/counter instructions**
All set values specified with decimal constants (K) in timer and counter instructions are preset in the
corresponding set value areas (SV). Values in the elapsed value area (EV) do not change/

**Operation of rewrite during RUN complete flag**
The rewrite during RUN complete flag (R9034) is a special internal relay that goes on for only the first
scan following the completion of rewriting in the RUN mode. It can be used instead of the initial pulse
relay following a change in the program.

12-10

<!-- page: 237 -->
**12.5.2 Cases Where Rewriting During Run is Not Possible**

**When the timeout error message is indicated:**
Even if the timeout error message is indicated, it is highly possible that the program in PLC has been
already rewritten. Carry out the following operations.

**1. When ladder symbol mode**
As a ladder editing is left, set it to the offline edit mode. Complete the program conversion in the tool
software, and then change to the online edit mode to check.
**2. When boolean mode**
A ladder editing is cleared.
Set it to the offline edit mode and carry out the editing operation again. After the operation, change to the
online edit mode to check.

**When the timeout error occurs using the through mode in GT series programmable display**
Extend the timeout time of the programmable display using the GTWIN.
(The default setting is 5 seconds.)

Select "Transfer" from "File" in the menu bar.
The "Transfer data" screen will open.
Select "Condition" to open "Communication
Setting" screen.
Change the value for "Timeout".
Click "OK" button to complete the change of
setting.

12-11

<!-- page: 238 -->
**Cases where rewriting is not possible during RUN**
**1. When the result of rewriting is a syntax error.**

**<Example>**
When executing the rewriting which does not form the following pair of instructions.
1. Step ladder instructions (SSTP/STPE)
2. Subroutine instructions (SUB/RET)
3. Interrupt instructions (INT/IRET)
4. JP/LBL
5. LOOP/LBL
6. MC/MCE
Also, rewriting is not possible during RUN in case of other syntax error.

**2. During the forced input/output operation**

**Interrupt restrictions**
When using interrupt, high-speed counter, pulse output or PWM output functions, do not perform a
rewrite during RUN.
If a rewrite during RUN is executed, the operation as below will be performed. Exercise caution.

**1. Interrupt programs will be disabled.**
**Enable by executing an ICTL instruction once again.**

**2. The high-speed counter will continue to count.**
Target value match on/off instructions (F166/F167) will continue.
Coincidence interrupt programs will be disabled when the F166/F167 instruction is running.

**3. The pulse output/PWM output stops when the rewriting is performed. The operation after the**

|Mode|Instruction<br>No.|Name|Operation after the completion<br>of rewriting during RUN|
|---|---|---|---|
|FP0<br>compatibility<br>mode|<br>F168(SPD1)|Pulse output (Trapezoidal control)|<br>The operation before rewriting<br>continues.|
|FP0<br>compatibility<br>mode|F168(SPD1)|Pulse output (Home return)|<br>The operation before rewriting<br>continues.|
|FP0<br>compatibility<br>mode|F169(PLS)|Pulse output (JOG operation)|<br>Stop|
|FP0<br>compatibility<br>mode|<br>F170(PWM)|<br>PWM output|<br>Stop|
|FP0R mode|<br>F171(SPDH)|<br>Pulse output (Trapezoidal control)|<br>Stop|
|FP0R mode|<br>F171(SPDH)|<br>Pulse output(JOG positioning)|<br>Stop|
|FP0R mode|<br>F172(PLSH)|<br>Pulse output (JOG operation)|<br>Stop|
|FP0R mode|<br>F173(PWMH)|<br>PWM output|<br>Stop|
|FP0R mode|<br>F174(SP0H)|<br>Pulse output (Selectable data table<br>control operation)|<br>The operation before rewriting<br>continues.|
|FP0R mode|F175(SPSH)|<br>Pulse output (Linear interpolation)|<br>The operation before rewriting<br>continues.|
|FP0R mode|F177(HOME)|Pulse output (Home return)|<br>The operation before rewriting<br>continues.|

**4. The regular sampling trace will not stop.**

12-12

<!-- page: 239 -->
**12.5.3 Procedures and Operation of Rewrite During RUN**

|Item||FPWIN GR<br>Ladder symbol mode|FPWIN GR<br>Boolean mode|
|---|---|---|---|
|Rewrite procedure||<br>Maximum of 128 steps.<br>Changes are performed by block.<br>When PG conversion is executed<br>online, the program will be<br>rewritten.<br> <br> <br> <br>|<br>Rewriting performed by step.<br>Caution is required as rewriting<br>takes place simultaneously with the<br>change.|
|Operation<br>of each<br>instruction|OT/KP|<br>If an instruction written in block a is<br>detected in block b, the condition<br>before the rewrite will be held.|If an instruction written in block a is<br>detected in block b, the condition<br>before the rewrite will be held. Y<br>contact relays which are on will be<br>held in the on state. To turn them<br>off in the RUN mode, use forced<br>output. To turn them off in the RUN<br>mode, use forced output.|
|Operation<br>of each<br>instruction|TM/CT|If an instruction written in block a is<br>detected in block b, the condition<br>before the rewrite will be held.<br>Set values specified by K constants<br>in TM/CT instructions are preset in<br>all of the corresponding SV in the<br>program. (Elapsed values EV do<br>not change.)|<br>If an instruction written in block a is<br>detected in block b, the condition<br>before the rewrite will be held.<br>Set values specified by K constants<br>in TM/CT instructions are preset in<br>all of the corresponding SV in the<br>program. (Elapsed values EV do<br>not change.)|
|Operation<br>of each<br>instruction|Fun<br>High-level<br>instructions|<br>If an instruction written in block a is<br>detected in block b, the condition<br>before the rewrite will be held.|<br>If deleted, the output memory area<br>will be held.|
|Operation<br>of each<br>instruction|<br>MC/<br>MCE|<br>When writing MC/MEC instructions,<br>be sure to write the instructions as a<br>pair.|Writing or deleting a single<br>instruction during RUN is not<br>possible.<br>Write or delete the instruction in<br>FPWIN GR ladder symbol mode.|
|Operation<br>of each<br>instruction|CALL/<br>SUB/<br>RET|A subroutine is a program<br>appearing between SUBn and RET<br>instructions.<br>Be sure to write it to an address<br>which follows the ED instruction.|<br>Write in the order: RET, SUB, CALL<br>Delete in the order: CALL, SUB,<br>RET|
|Operation<br>of each<br>instruction|INT/<br>IRET|<br>An interrupt program is a program<br>appearing between INTn and IRET<br>instructions. Be sure to write it to an<br>address which follows the ED<br>instruction.|Write in the order: IRET, INT<br>Delete in the order: INT, IRET|

12-13

<!-- page: 240 -->
|Item||FPWIN GR<br>Ladder symbol mode|FPWIN GR<br>Boolean mode|
|---|---|---|---|
|Operation<br>of each<br>instruction|SSTP/<br>STPE|<br>A distance with the same number<br>cannot be defined twice.<br>An SSTP instruction cannot be<br>written in a subprogram.|<br>Writing and deletion of a single<br>instruction is not possible for a<br>program with no step ladder area.<br>Write or delete both instructions<br>simultaneously in FPWIN GR ladder<br>symbol mode.<br>In the case of an SSTP instruction<br>only, writing and deletion of a single<br>instruction is possible for a program<br>with a step ladder area.|
|Operation<br>of each<br>instruction|JP/<br>LOOP/LBL|Be sure to write the instruction for<br>setting the loop number before LBL-<br>LOOP instructions.|<br>Write in the order: JP-LBL or<br>LOOP-LBL<br>Delete in the order: LBL-JP or LBL-<br>LOOP|

12-14

<!-- page: 241 -->
### **12.6 Processing During Forced Input and Output**

**12.6.1 Processing When Forced Input/Output is Initiated During RUN**

**1. Processing of external input (X)**

- Regardless of the state of the input from the input device, forced on/off operation will take precedence

at a contact specified for forced input/output in the above procedure B. At this time, the input LED will
not blink, however, the area of input X in the operation memory will be rewritten.

- As for contacts not specified, the on/off state will be read according to the input status from the input

device.

**2. Processing of external output (Y)**

- Regardless of the state of the result of operation, forced on/off will take precedence at a contact

specified for forced input/output in the above procedure A. At this time, the area of output Y in the
operation memory will be forcibly rewritten. External output will take place according to the input/output
update timing in the above diagram.

- The on/off state of contacts not specified will be determined by the operation result.

**3. Processing of Timer (T) and Counter (C)**

- Regardless of the timer/counter input condition, forced on/off operation will take precedence at a

contact specified for forced input/output. At this time, the contact of the timer (T) or counter (C) in the
operation memory will be rewritten. Timing and counting will not take place during control.

- The on/off state of contacts not specified will be determined by the operation result.

**Operation during operation**
For small-sized PLCs FP0, FP0R, FPΣ and FP-X
The internal relay R or output Y specified by OT or KP instruction is rewritten according to the results of
operation. However, as the R or Y is set/reset again right before the peripheral service (as the above
procedure C), the monitoring value with the tooling software or the output to external devices is forcibly
rewritten to a specified value.

For medium-sized PLCs FP2, FP2SH
For the internal relay R and output Y specified by OT or KP instruction, the value of the forced
processing has a priority. When rewritten by a high-level instruction, the result of the instruction has a
priority.

12-15

<!-- page: 242 -->
12-16

<!-- page: 243 -->
# **Chapter 13**

# **Specifications**

<!-- page: 244 -->
### **13.1 Table of Specifications**

**13.1.1 General Specifications**

|Item|Description|||
|---|---|---|---|
|<br>Rated operating voltage|<br>24 V DC|||
|<br>Operating voltage range|<br>  20.4 to 28.8 V DC|||
|<br>Allowable momentary<br>power off time|<br>C10, C14, C16: 5 ms(at 20.4 V), 10 ms(at 21.6 V)|||
|<br>Allowable momentary<br>power off time|<br>C32, T32, F32 : 10 ms(at 20.4 V)|||
|Fuse|<br>Built-in (Not replaceable)|||
|<br>Ambient temperature|<br>0 to +55°C|||
|<br>Storage temperature|<br>-40 to +70°C (T32 only: -20 to +70°C)|||
|<br>Ambient humidity|<br>10 to 95 % RH (at 25°C, No condensation)|||
|<br>Storage humidity|<br>10 to 95 % RH (at 25°C, No condensation)|||
|<br>Breakdown voltage<br>(Detection current: 5 mA)|<br>|Tr output type|Ry output type|
|<br>Breakdown voltage<br>(Detection current: 5 mA)|<br>Between “input terminals” and “output<br>terminals”|<br>500 V AC<br>for 1 minute|<br>1500 V AC<br>for 1 minute|
|<br>Breakdown voltage<br>(Detection current: 5 mA)|<br>Between “output terminals” and “output<br>terminals” (Between different commons)|<br>-|<br>1500 V AC<br>for 1 minute|
|<br>Breakdown voltage<br>(Detection current: 5 mA)|<br>Between “input terminals” and “power/ground<br>terminals”|500 V AC<br>for 1 minute|<br>500 V AC<br>for 1 minute|
|<br>Breakdown voltage<br>(Detection current: 5 mA)|<br>Between “output terminals” and<br>“power/ground terminals”|<br>500 V AC<br>for 1 minute|<br>1500 V AC<br>for 1 minute|
|<br>Breakdown voltage<br>(Detection current: 5 mA)|<br>Between “ground terminal” and “power<br>terminal”|<br>500 V AC<br>for 1 minute||
|Insulation resistance<br>(Test voltage: 500 V DC)|<br>|<br>Tr output type|<br>  Ry output type|
|Insulation resistance<br>(Test voltage: 500 V DC)|<br>Between “input terminals” and “output<br>terminals”|<br>Over 100 MΩ||
|Insulation resistance<br>(Test voltage: 500 V DC)|<br>Between “output terminals” and “output<br>terminals” (Between different commons)|-|Over 100 MΩ|
|Insulation resistance<br>(Test voltage: 500 V DC)|<br>Between “input terminals” and “power/ground<br>terminals”|Over 100 MΩ||
|Insulation resistance<br>(Test voltage: 500 V DC)|<br>Between “output terminals” and<br>“power/ground terminals”|Over 100 MΩ||
|Insulation resistance<br>(Test voltage: 500 V DC)|<br>Between “ground terminals” and “power<br>terminal”|Over 100 MΩ||
|Vibration resistance|<br>5 to 9 Hz, Single amplitude of 3.5 mm, 1 sweep/min.,<br>9 to 150 Hz, Constant acceleration of 9.3 m/s2, 1 sweep/min.,<br>10 min. on 3 axes (Towards X,Y & Z directions)<br>|||
|Shock resistance|<br>147 m/s2, 4 times on 3 axes (Towards X,Y & Z directions)|||
|<br>Noise immunity|<br>1000 V[P-P] with pulse width 50 ns, 1μs (using a noise simulator)<br>(Power supply terminal)|||
|Operating condition|<br>Must be free from corrosive gases and excessive dust|||
|<br>Overvoltage category|<br>Category II|||
|<br>Pollution level|<br>Pollution level 2|||
|<br>Weight|<br>C10:100g, C14:105g, C16:85g, C32:115g, T32:120g, F32:115g<br>E16T/P, E16X : 65g, E16YT/P: 70g, E32T/P: 80g, E8X: 60g, E8YT/P: 60g,<br>E8RS/M: 90g, E16RS/M: 100g, E8YRS: 95g|||

13-2

<!-- page: 245 -->
|||Control unit<br>current<br>consumption|Expansion<br>unit current<br>consumption|Input circuit<br>current<br>consumption|Output circuit<br>current<br>consumption|
|---|---|---|---|---|---|
|<br>||<br>This is the current<br>consumed from<br>the control unit<br>power supply<br>connector. If<br>expansion units or<br>intelligent units are<br>added, the current<br>is increased by the<br>value indicated<br>below.|<br>This is the<br>current<br>consumed from<br>the expansion<br>unit power<br>supply<br>connector. If a<br>unit is not listed<br>below, it means<br>that it has no<br>power supply<br>connector|<br>This is the<br>current<br>consumed by the<br>input circuits of<br>the various units.<br>This value<br>indicates the<br>current that flows<br>into the input<br>circuit.|<br>This is the current<br>consumed by the<br>output circuits of<br>the various units.<br>This value<br>indicates the<br>current used to<br>drive the output<br>circuits. This value<br>does not include<br>the load current<br>value.|
|FP0R<br>control unit|FP0R-C10|100 mA or less|<br>−|15.9 mA or less|<br>−|
|FP0R<br>control unit|<br>FP0R-C14|<br>120 mA or less|<br>−|<br>21.1 mA or less|<br>−|
|FP0R<br>control unit|<br>FP0R-C16|<br>70 mA or less|<br>−|<br>21.1 mA or less|<br>20 mA or less|
|FP0R<br>control unit|<br>FP0R-C32<br>FP0R-T32<br>FP0R-F32|<br>90 mA or less|<br>−|<br>42.2 mA or less|<br>40 mA or less|
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E8X|10 mA or less||37.6 mA or less|−|
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E8R|<br>10 mA or less|<br>50 mA or less|<br>18.8 mA or less|<br>−|
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E8YR|<br>10 mA or less|<br>100 mA or less|<br>−||
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E8YT/P|<br>15 mA or less|<br>−||<br>26 mA or less|
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E16X|<br>10 mA or less|<br>−|<br>75.2 mA or less|<br>−|
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E16R|<br>20 mA or less|<br>100 mA or less|<br>37.6 mA or less|<br>−|
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E16T/P|<br>20 mA or less|<br>−|<br>37.6 ma or less|<br>26 mA or less|
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E16YT/P|<br>25 mA or less|<br>−||<br>52 mA or less|
|FP0/FP0R<br>expansion<br>unit|<br>FP0-E32T/P|<br>35 mA or less|<br>−|<br>75.2 mA or less|<br>52 mA or less|
|FP0<br>intelligent<br>unit|<br>FP0-A21|<br>20 mA or less|<br>100 mA or less|<br>−||
|FP0<br>intelligent<br>unit|<br>FP0-A80|<br>20 mA or less|<br>60 mA or less|<br>−||
|FP0<br>intelligent<br>unit|<br>FP0-A04V|<br>20 mA or less|<br>100 mA or less|<br>−||
|FP0<br>intelligent<br>unit|<br>FP0-A04I|<br>20 mA or less|<br>130 mA or less|<br>−||
|FP0<br>intelligent<br>unit|<br>FP0-TC4<br>FP0-TC8<br>FP0-RTD6|<br>25 mA or less|<br>−|||
|FP0<br>intelligent<br>unit|<br>FP0-IOL|30 mA or less|40 mA or less|−||
|FP0<br>intelligent<br>unit|<br>FP0-CCLS|<br>40 mA or less||<br>−||
|<br>Programmable display<br>(5 VDC, RS232C type)||<br>80 mA or less|<br>−|||
|<br>C-NET<br>adapter S2|<br>AFP15402|50 mA or less|−|||

13-3

<!-- page: 246 -->
**13.1.2 Control Specifications**

|Item||C10, C14|C16|C32|T32|F32|
|---|---|---|---|---|---|---|
|<br>Programming method<br>||<br> <br> <br> <br> <br>Relay symbol<br>|||||
|<br>Control method<br> <br>||<br>Cyclic operation<br>|||||
|<br>Program<br>memory<br>|<br>Built-in memory<br>|<br>Flash ROM<br> <br>|||||
|<br>Program<br>memory<br>|<br>Memory capacity<br>|<br>16000 steps<br>||32000 steps<br>|||
|<br>Program<br>memory<br>|<br>Rewriting during<br>RUN<br>|<br> <br>Available (Simultaneous rewriting capacity: 512 steps)<br>|||||
|<br>Program<br>memory<br>|<br>Download during<br>RUN<br>|Available (All programs)<br>|||||
|<br>Program<br>memory<br>|<br>Security function<br>|Password function (4-digit, 8-digit), Read protection setting<br>|||||
|Comment<br>memory|<br>Memory capacity<br>|<br>328 kbytes (All comments including I/O comments, annotations,<br>interlinear comments)<br>|||||
|Comment<br>memory|Download during<br>RUN|<br>Available (All comments)<br>|||||
|<br>I/O update time & base time||Without expansion units: 0.2 ms or less<br>With expansion units: 0.2 ms or less + (1×the number of expansion<br>unit) ms<br>|||||
|Operation<br>speed<br>|Up to 3k steps|<br>Basic instruction: from 0.08 μs, Timer instruction: 2.2 μs,<br>High-level instruction: from 0.32μs (MV instruction)<br>|||||
|Operation<br>speed<br>|After 3k steps<br>|<br>Basic instruction: from 0.58 μs, Timer instruction: 3.66 μs,<br>High-level instruction: from 1.62μs (MV instruction)<br>|||||
|Basic instruction<br>||<br>Approx. 110 types<br>|||||
|<br>High-level instruction<br>||<br>Approx. 210 types<br>|||||
|<br>External input  (X)<br>||<br>1760 points<br>|||||
|<br>External output (Y)<br>||<br>1760 points<br>|||||
|<br>Internal Relay  (R)<br>||<br>4096 points<br>|||||
|<br>Special Internal Relay(R)<br>||<br>224 points<br>|||||
|<br>Link Relay (L)||<br>2048 points<br>|||||
|<br>Timer/Counter (T/C)<br>||<br>1024 points (Factory default: Timer 1008 points: T0 to T1007,<br>Counter 16 points: C1008 to C1023)<br> <br>|||||
|Data register(DT)<br>||<br>12315 words<br>||<br>32765 words<br>|||
|<br>Special data register(DT)<br>||<br> <br>440 words (DT90000 to DT90443)<br>|||||
|<br>Link data register (LD)<br>||<br>256 words<br>|||||
|<br>Index register (I0 to ID)<br>||<br>14 words<br>|||||
|<br>Master control relay(MCR)<br>||<br>256 points<br>|||||
|<br>Number of labels (JMP, LOOP)<br>||<br>256 labels<br>|||||
|<br>Differential points<br>||<br>Number of points that is within the program capacity<br>|||||
|<br>Number of step ladder<br>||<br>1000 stages<br>|||||
|<br>Number of subroutines||<br>500 subroutines<br>|||||
|<br>Sampling trace<br>||<br>Available  Sampling by commands/Sampling at regular time<br>intervals<br>For one sampling: 16 bits + 3 words<br>C10/C14/C16=300 samples<br>C32/T32/F32=1000 samples<br>|||||
|High speed counter (HSC)<br>||<br>At single phase 6 points (Max. 50 kHz) or second phase 3 points<br>(Max. 15 kHz)*1 <br> <br>|||||
|Pulse output<br>||<br>- <br>|<br>4 points (Max. 50 kHz)~~  *1 *2~~ <br>||||
|<br>PWM output<br>||<br>- <br>|<br>4 points (Max. 4.8 kHz)~~  *1 *2~~ <br>||||
|<br>Pulse catch input<br>||<br>  <br>8 points in total (including HSC and interrupt input)<br>|||||
|<br>Interrupt program||<br>Input: 8 programs (C10 only. Input: 6 programs)<br>Periodical: 1 program<br>Pulse match: 4 programs|||||
|Periodical interrupt||<br>0.5 ms unit: 0.5 ms to 1.5 s/10 ms unit: 10 ms to 30 s|||||
|<br>Constant scan||<br>0.5 ms unit: 0.5 ms to 600 ms|||||

13-4

<!-- page: 247 -->
|Item||C10, C14|C16|C32|T32|F32|
|---|---|---|---|---|---|---|
|Flash<br>ROM<br>Backup*3|<br>Backup by F12,<br>P13Instruction|<br> <br> <br> <br> <br>All areas*4 <br>|||||
|Flash<br>ROM<br>Backup*3|<br>Auto backup when<br>power is OFF*4|Counter: 16 points<br>Internal relay: 128 points<br>Data register : 315 words<br>||||-|
|RAM backup<br>||<br>- <br>|||All areas~~*5~~ <br>(Built-in<br>backup<br>battery)*6 <br>|All areas*5 <br>|
|Clock/Calendar~~*7~~ <br>||- <br>|||<br>Available|-|
|<br>Communication port<br>||<br> <br> <br>Tool port/USB port/COM port<br>|||||
|<br>Self-diagnosis functions<br>||<br>Watchdog timer (Approx. 690 ms), program syntax checking|||||

*1) The specification is when rated input voltage is at 24 V DC and temperature at 25 °C.
Frequency may decrease depending on voltage, temperature or operating condition.
*2) No. of channels: A total of 4 channels is available for pulse output and PWM output.
Frequency: Pulse output can be specified up to 50 kHz. PWM output can be specified up to 4.8 kHz.
An error on the pulse width that is a maximum of 40µs may occur for the setting value depending on
voltage, temperature or operating condition.
*3) Guaranteed number of writing is up to 10000 times.
*4) Auto backup area when power is off
Type C10, C14, C16 C32, T32

C1008 to 1023 (C: Contact, EV: Elapsed value) C1008 to 1023 (C: Contact, EV: Elapsed value)

Backup

R2480 to 255F R2480 to 255F

area

DT12000 to 12314 DT32450 to 32764

*5) All the areas of timer/counter, internal relays, link relays, link registers and data registers can be held.
Non-hold areas and hold areas can be specified by the setting of system register.
*6) Notes about built-in backup battery (T32 only)
Secondary battery is used for this product.
It has not been charged when it is shipped from the factory. Energize and charge it before you use it.
The secondary battery does not have a function to notify the battery voltage reduction. However, if
the battery is out of charge and the hold area becomes indefinite, the values in the hold areas will be
cleared to 0 when the power is turned on next time.
(We recommend to add a program for clearing the data to 0 when the values in hold areas become
indefinite.)

Backup
area

C1008 to 1023 (C: Contact, EV: Elapsed value)
R2480 to 255F
DT12000 to 12314

When ambient temperature is 70 °C: 14 days
When ambient temperature is 25 °C: 50 days
When ambient temperature is -20 °C: 25 days

**- Predicted backup life**
When ambient temperature is 55 °C: 430 days
When ambient temperature is 45 °C: 1200 days
When ambient temperature is 40 °C: 2100 days
When ambient temperature is 35 °C: 3300 days
When ambient temperature is 34 °C or lower: 10 years
(The temperature when the power is off has little influence on the battery life.)
*7) Precision of Clock/Calendar (T32 only):
When ambient temperature is 0 °C: Less than 104 seconds per month
When ambient temperature is 25 °C: Less than 51 seconds per month
When ambient temperature is 55 °C: Less than 155 seconds per month

13-5

<!-- page: 248 -->
**13.1.3 Communication Specifications**

||Description|
|---|---|
|<br>Interface <br>|<br>RS232C <br>|
|<br>Transmission distance <br>|<br>15 m <br>|
|<br>Baud rate <br>|<br>2400,4800,9600,19200,38400,57600,115200 bit/s <br>|
|<br>Communication method|<br>Half-duplex operation <br>|
|<br>Synchronous method|<br>Asynchronous communication method <br>|
|<br>Transmission format <br>|<br>Data length    7 bits / 8 bits <br>|
|<br>Transmission format <br>|<br>Parity: None/Even/Odd <br>|
|<br>Transmission format <br>|<br>Start code:  STX / No STX <br>|
|<br>Transmission format <br>|<br>End code:  CR / CR+LF / None / ETX <br>|
|<br>Transmission format <br>|<br>Stop bit: 1 bit / 2 bits <br>|
|Order of data transmission <br>|<br>Transmits from bit 0 character by character. <br>|
|<br>Communication function|<br>Computer link (Slave) <br>Modem initialization <br>General-purpose communication (In the RUN mode only)|

||Description|
|---|---|
|<br>Standard (Baud rate) <br>|<br>USB2.0 Fullspeed <br>|
|<br>Communication mode <br>|<br>Computer link (Slave)|

||Description|
|---|---|
|<br>Interface <br>|<br>RS232C <br>|
|<br>Transmission distance <br>|<br>15 m <br>|
|<br>Baud rate <br>|<br>2400,4800,9600,19200,38400,57600,115200 bit/s <br>|
|<br>Communication method <br>|<br>Half-duplex communication <br>|
|<br>Synchronous method|<br>Start stop synchronous system <br>|
|<br>Communication format <br>|<br>Data length: 7 bits/8bits <br>Parity: None/Even/Odd <br>Start code: STX/No STX <br>End code: CR/CR+LF/None/ETX <br>Stop bit: 1 bit/2 bits <br>|
|Order of data transmission|<br>Transmits from bit 0 character by character. <br>|
|<br>Communication function|<br>Computer link (Master/Slave) <br>Modem initialization <br>General-purpose communication <br>MODBUS RTU (Master/Slave) <br>PC(PLC) link (A maximum of 16 units can be connected by converting<br>to RS485.)|

||Baud rate|Data length|Parity|Stop bit|
|---|---|---|---|---|
|<br>Tool port <br>|<br>9600 bit/s <br>|<br>8 bits <br>|<br>Odd <br>|<br>1 bit <br>|
|<br>COM port (RS232C port)|<br>9600 bit/s|<br>8 bits|<br>Odd|<br>1 bit|

13-6

<!-- page: 249 -->
|Item||Description|
|---|---|---|
|<br>**Interface **||<br>RS485|
|<br>**Communication mode**||<br>1:N communication<br>|
|<br>**Transmission distance**||<br>Max. 1200 m~~Note1) 2)~~ <br>|
|<br>**Baud rate**||<br>19200, 115200 bps Note2) 3))|
|<br>**Communication method**||Two-wire, half-duplex transmission|
|<br>**Synchronous method**||<br>Start stop synchronous system|
|<br>**Transmission line**||<br>Shielded twisted-pair cable or VCTF|
|<br>**Transmission**<br>**code**|**Computer link**|<br>ASCII|
|<br>**Transmission**<br>**code**|<br>**General-purpose serial**<br>**communication**|<br>ASCII, Binary|
|<br>**Transmission**<br>**code**|<br>**MODBUS RTU**|Binary|
|**Communication**<br>**format (to be set**<br>**by system**<br>**register)Note4) **<br>|<br>**Data length**|<br>7 bits/8bits|
|**Communication**<br>**format (to be set**<br>**by system**<br>**register)Note4) **<br>|<br>**Parity**|7 bits/8bits|
|**Communication**<br>**format (to be set**<br>**by system**<br>**register)Note4) **<br>|<br>**Stop bit**|None/Even/Odd|
|**Communication**<br>**format (to be set**<br>**by system**<br>**register)Note4) **<br>|<br>**Start code**|STX/No STX|
|**Communication**<br>**format (to be set**<br>**by system**<br>**register)Note4) **<br>|<br>**End code**<br>|CR/CR+LF/None/ETX|
|<br>**No. of connected units**~~**Note2) 5)**~~||Transmits from bit 0 character by character.|
|<br>**Communication function**||<br>Computer link (Master/Slave)<br>Modem initialization<br>General-purpose communication<br>MODBUS RTU (Master/Slave)<br>PC(PLC) link|

Note1) When connecting a commercially available device that has an RS485 interface, please confirm
operation using the actual device. In some cases, the number of units, transmission distance, and baud
rate vary depending on the connected device.
Note2) The values for the transmission distance, baud rate and number of units should be within the

should be the same. Only 19200 bps can be specified when the C-NET adapter is connected with the
RS485 interface.
Note4) The start code and end code can be used only in the general-purpose serial communication
mode.
Note5) Unit numbers should be registered by the system register.

|Port type|Baud rate|Data length|Parity|Stop bit|
|---|---|---|---|---|
|<br>Tool port <br>|<br>9600 bit/s <br>|<br>8 bits <br>|<br>Odd <br>|<br>1 bit <br>|
|<br>COM port (RS485 port) <br>|<br>115200 bit/s|<br>8 bits|<br>Odd|<br>1 bit|

**Note:**
If the potential difference between the power supplies of RS485 devices exceeds 4 V, the unit may not
communicate as it is the non-isolated type. The large potential difference leads to the damage to the
devices.

13-7

<!-- page: 250 -->
### **13.2 I/O Number Allocation**

**13.2.1 I/O Numbers for FP0R Control Unit**

|Unit type|Allocation points|I/O No.|
|---|---|---|
|<br>C10|<br>Input: 6 points|<br>X0 to X5|
|<br>C10|<br>Output: 4 points|<br>Y0 to Y3|
|C14|<br>Input: 8 points|<br>X0 to X7|
|C14|<br>Output: 6 points|<br>Y0 to Y5|
|C16|<br>Input: 8 points|<br>X0 to X7|
|C16|<br>Output: 8 points|<br>Y0 to Y7|
|C32/T32/F32|<br>Input: 16 points|<br>X0 to XF|
|C32/T32/F32|<br>Output: 16 points|<br>Y0 to YF|

13-8

<!-- page: 251 -->
**13.2.2 I/O Numbers for FP0 Expansion Unit**

- I/O numbers do not need to be set as I/O allocation is performed automatically by the PLC when an
expansion I/O unit is added.

|Unit type||Allocation points|Expansion<br>unit 1|Expansion<br>unit 2|Expansion<br>unit 3|
|---|---|---|---|---|---|
|FP0/FP0R<br>expansion unit|E8X|Input: 8 points|<br>X20 to X27|<br>X40 to X47|<br>X60 to X67|
|FP0/FP0R<br>expansion unit|<br>E8R|<br>Input: 4 points|<br>X20 to X23|<br>X40 to X43|<br>X60 to X63|
|FP0/FP0R<br>expansion unit|<br>E8R|<br>Output: 4 points|<br>Y20 to Y23|<br>Y40 to Y43|<br>Y60 to Y63|
|FP0/FP0R<br>expansion unit|E8YT/P<br>E8YR|<br>Output: 8 points|<br>Y20 to Y27|<br>Y40 to Y47|<br>Y60 to Y67|
|FP0/FP0R<br>expansion unit|<br>E16X|Input: 16 points|X20 to X2F|X40 to X4F|X60 to X6F|
|FP0/FP0R<br>expansion unit|<br>E16R<br>E16T/P|<br>Input: 8 points|<br>X20 to X27|<br>X40 to X47|<br>X60 to X67|
|FP0/FP0R<br>expansion unit|<br>E16R<br>E16T/P|<br>Output: 8 points|<br>Y20 to Y27|<br>Y40 to Y47|<br>Y60 to Y67|
|FP0/FP0R<br>expansion unit|<br>E16YT/P|<br>Output: 16 points|<br>Y20 to Y2F|<br>Y40 to Y4F|<br>Y60 to Y6F|
|FP0/FP0R<br>expansion unit|<br>E32T/P|<br>Input: 16 points|<br>X20 to X2F|<br>X40 to X4F|<br>X60 to X6F|
|FP0/FP0R<br>expansion unit|<br>E32T/P|<br>Output: 16 points|<br>Y20 to Y2F|<br>Y40 to Y4F|<br>Y60 to Y6F|
|FP0 analog I/O<br>unit|FP0-A21|<br>Input: 16 points<br>(ch0)|<br>WX2<br>(X20 to X2F)|<br>WX4<br>(X40 to X4F)|<br>WX6<br>(X60 to X6F)|
|FP0 analog I/O<br>unit|FP0-A21|<br>Input: 16 points<br>(ch1)|<br>WX3<br>(X30 to X3F)|<br>WX5<br>(X50 to X5F)|<br>WX7<br>(X70 to X7F)|
|FP0 analog I/O<br>unit|FP0-A21|<br>Output: 16 points|<br>WY2<br>(Y20 to Y2F)|<br>WY4<br>(Y40 to Y4F)|<br>WY6<br>(Y60 to Y6F)|
|FP0 A/D<br>converter unit<br>FP0<br>thermocouple<br>unit|FP0-A80<br>FP0-TC4<br>FP0-TC8|Input: 16 points<br>(ch0, 2, 4, 6)|<br>WX2<br>(X20 to X2F)|<br>WX4<br>(X40 to X4F)|<br>WX6<br>(X60 to X6F)|
|FP0 A/D<br>converter unit<br>FP0<br>thermocouple<br>unit|FP0-A80<br>FP0-TC4<br>FP0-TC8|Input: 16 points<br>(ch1, 3, 5, 7)|WX3<br>(X30 to X3F)|WX5<br>(X50 to X5F)|WX7<br>(X70 to X7F)|
|<br>FP0<br>RTD unit|FP0-RTD|Input (16 points)<br>CH0, 2, 4|WX2<br>(X20 to X2F)|WX4<br>(X40 to X4F)|WX6<br>(X60 to X6F)|
|<br>FP0<br>RTD unit|FP0-RTD|<br>Input (16 points)<br>CH1, 3, 5|<br>WX3<br>(X30 to X3F)|<br>WX5<br>(X50 to X5F)|<br>WX7<br>(X70 to X7F)|
|<br>FP0<br>RTD unit|FP0-RTD|<br>Output (16 points)|<br>WY2<br>(Y20 to Y2F)|<br>WY4<br>(Y40 to Y4F)|<br>WY6<br>(Y60 to Y6F)|
|FP0 D/A<br>converter unit|FP0-A04V<br>FP0-A04I|Input: 16 points|<br>WX2<br>(X20 to X2F)|<br>WX4<br>(X40 to X4F)|<br>WX6<br>(X60 to X6F)|
|FP0 D/A<br>converter unit|FP0-A04V<br>FP0-A04I|Output: 16 points<br>(ch0, 2)|<br>WY2<br>(Y20 to Y2F)|<br>WY4<br>(Y40 to Y4F)|<br>WY6<br>(Y60 to Y6F)|
|FP0 D/A<br>converter unit|FP0-A04V<br>FP0-A04I|<br>Output: 16 points<br>(ch1, 3)|<br>WY3<br>(Y30 to Y3F)|<br>WY5<br>(Y50 to Y5F)|<br>WY7<br>(Y70 to Y7F)|
|FP0 I/O link<br>unit|FP0-IOL|<br>Input: 32 points|<br>X20 to X3F|<br>X40 to X5F|<br>X60 to X7F|
|FP0 I/O link<br>unit|FP0-IOL|<br>Output: 32 points|<br>Y20 to Y3F|<br>Y40 to Y5F|<br>Y60 to Y7F|

- The data of each channel for FP0 A/D converter unit (FP0-A80), FP0 thermocouple unit (FP0TC4/FP0-TC8), FP0 D/A converter unit (FP0-A04V/P0-A04I) is switched and read/write using a
program that includes the flag for switching converted data.

- Regarding FP0 CC-Link slave unit, please refer to the exclusive manual.

13-9

<!-- page: 252 -->
### **13.3 Relays, Memory Areas and Constants**

|Item||Number of points and range of<br>memory area available for use||Function|
|---|---|---|---|---|
|**Item**<br>||<br>**C10, C14, C16**<br>|<br>**C32, T32, F32**<br>||
|**Relay**|**External input**~~**Note1)**~~** (X)**<br>|<br> <br>1760 points (X0 to X109F)<br>||Turns on or off based on external input.<br>|
|**Relay**|<br>**External output**~~**Note1)**~~** (Y)**<br>|<br>1760 points (Y0 to Y109F)<br>||<br>Externally outputs on or off state<br>|
|**Relay**|<br>**Internal relay**~~**Note2)**~~** (R)**<br>|<br>4096 points (R0 to R255F)<br>||<br>Relay which turns on or off only within program.<br>|
|**Relay**|<br>**Link relay**~~**Note2)**~~** (L)**|<br>2048 points (L0 to L127F)||<br>This relay is a shared relay used for PLC link.<br>|
|**Relay**|<br>**TimerNote2) (T)**|<br>1024 points (T0 to T1007/C1008 to<br>C1023)Note3)||<br>This goes on when the timer reaches the<br>specified time. It corresponds to the timer<br>number.<br>|
|**Relay**|**CounterNote2) (C)**|||<br>This goes on when the counter increments. It<br>corresponds to the counter number.<br>|
|**Relay**|**Special internal relay (R)**|224 points (from R9000)||<br>Relay which turns on or off based on specific<br>conditions and is used as a flag.<br>|
|**Memory area**|**External inputNote1) (WX)**<br>|110 words (WX0 to WX109)||<br>Code for specifying 16 external input points as<br>one word (16 bits) of data.<br>|
|**Memory area**|**External output**~~**Note1)**~~ <br>**(WY)**|110 words (WY0 to WY109)||<br>Code for specifying 16 external output points as<br>one word (16 bits) of data.<br>|
|**Memory area**|<br>**Internal relayNote2)(WR)**|256 words (WR0 to WR255)||<br>Code for specifying 16 internal relay points as<br>one word (16 bits) of data.<br>|
|**Memory area**|**Link relay (WL)**|128 words (WL0 to WL127)<br> <br>||<br>Code for specifying 16 link relay points as one<br>word (16 bits) of data.|
|**Memory area**|**Data registerNote2) (DT)**|12315 words<br>(DT0 to<br>DT12314)|32765 words<br>(DT0 to<br>DT32764)|<br>Data memory used in program. Data is handled<br>in 16-bit units (one word).<br>|
|**Memory area**|**Link registerNote2) (LD)**|<br> <br>256 words (LD0 to LD255)||This is a shared data memory which is used<br>within the PLC link. Data is handled in 16-bit<br>units (one word).<br>|
|**Memory area**|**Timer/Counter set value**<br>**areaNote2) (SV)**|1024 words (SV0 to SV1023)||<br>Data memory for storing a target value of a timer<br>and setting value of a counter. Stores by<br>timer/counter number<br>|
|**Memory area**|**Timer/Counter elapsed**<br>**value areaNote2) (EV)**<br>|1024 words (EV0 to EV1023)<br>||<br>Data memory for storing the elapsed value<br>during operation of a timer/counter. Stores by<br>timer/counter number.<br>|
|**Memory area**|**Special data register**<br>**(DT)**|440 words<br>(DT90000 to DT90439)||<br>Data memory for storing specific data. Various<br>settings and error codes are stored.<br>|
|**Memory area**|<br>**Index register (I)**<br>|<br>14 words (I0 to ID)||<br>Register can be used as an address of memory<br>area and constants modifier.|
|**Control**<br>**Instruction point**|<br>**Master control relay**<br>**points (MCR)**<br>|<br>256 points|||
|**Control**<br>**Instruction point**|<br> <br>**Number of labels**<br>**(JP and LOOP)**<br>|256 points<br>|||
|**Control**<br>**Instruction point**|<br> <br>**Number of step ladders**<br>|1000 stages<br>|||
|**Control**<br>**Instruction point**|<br> <br>**Number of subroutines**|<br>500 subroutines<br>|||
|**Control**<br>**Instruction point**|<br> <br>**Number of interrupt**<br>**programs**<br>|<br>C10: 11 programs (6 external input points, 1 periodical interrupt point, 4-pulse match<br>points)<br>Other than C10: 13 programs (8 external input points, 1 periodical interrupt point, 4-<br>pulse match points)<br>|||
|**Constant**<br>|**Decimal constants**<br>**(Integer type) (K)**<br>|<br>K-32, 768 to K32, 767 (for 16-bit operation)<br>|||
|**Constant**<br>|**Decimal constants**<br>**(Integer type) (K)**<br>|<br>K-2, 147, 483, 648 to K2, 147, 483, 647 (for 32-bit operation)<br>|||
|**Constant**<br>|<br>**Hexadecimal constants**<br>**(H)**|<br>H0 to HFFFF (for 16-bit operation)<br>|||
|**Constant**<br>|<br>**Hexadecimal constants**<br>**(H)**|<br>H0 to HFFFFFFFF (for 32-bit operation)<br>|||
|**Constant**<br>|<br>**Floating point type (F)**<br>|<br>F-1.175494 x 10~~-38~~ to F-3.402823 x 10~~38~~ <br>|||
|**Constant**<br>|<br>**Floating point type (F)**<br>|<br>F 1.175494 x 10~~-38~~ to F 3.402823 x 10~~38~~ <br>|||

points available for use is determined by the hardware configuration.
Note2) There are two types, one is the hold type that the last state is stored even if the power supply turns off or the

mode is changed to PROG. mode from RUN mode, and the other is the non-hold type that the state is reset.
For C10/C14/C16/C32: The hold type areas and non-hold type areas are fixed. For information on the

sections of each area, refer to the performance specifications.
For T32/F32: The settings of the hold type areas and non-hold type areas can be changed using the system

registers.
On T32, if the battery has run out, the data in the hold area may be indefinite (Not cleared to 0)
Note3) The points for the timer and counter can be changed by the setting of system register 5. The number given in

the table are the numbers when system register 5 is at its default setting.

13-10

<!-- page: 253 -->
### **13.4 Power Supply Unit and I/O Link Unit Specifications**

**13.4.1 Power Supply Unit Specifications (AFP0634)**

|Item||Description|
|---|---|---|
|Input|<br>Rated operating voltage|<br>100-240 V AC|
|Input|<br>Operating voltage range|<br>85-264 V AC|
|Input|<br>Rated frequency|<br>50/60 Hz|
|Input|<br>Operating frequency|<br>47 to 63 Hz|
|Input|<br>The number of phase|<br>Single phase|
|Input|<br>Inrush current|<br>30 A(0-p) or less (Cold start)|
|Input|<br>Leakage current|<br>0.75 mA or less|
|Input|<br>Holding time|<br>10 ms or more|
|Output|<br>Rated voltage|<br>24 V DC|
|Output|<br>Voltage accuracy|<br>±5%|
|Output|<br>Rated current|<br>0.7 A|
|Output|<br>Operating output current|<br>0 to 0.7 A|
|Output|<br>Output ripple|<br>500 mV or less|
|Output|<br>Over current regulation|<br>0.735 A or more|
|Output|<br>Over voltage regulation|<br>Possible|
|<br>Life time||<br>20000h ( at 55°C)|

**13.4.2 I/O Link Unit Specifications (AFP0732)**

|Item|Description|
|---|---|
|<br>Communication method|<br>Two-wire half-duplex communication|
|<br>Synchronous method|<br>Start stop synchronous system|
|<br>Transmission line|<br>Duplex cable (twisted-pair cable or<br>VCTF 0.75 mm2 x 2C <JIS> or equivalent)|
|Transmission distance (Total length)|<br>Max. 700 m (when using twisted-pair cable)<br>Max. 400 m (when using VCTF cable)|
|Baud rate|<br>0.5Mbps<br>|
|<br>No. of I/O points per one I/O link unit|<br>64 points (Input: 32 points + Output: 32 points)Note)|
|<br>Remote I/O map allocation|<br>32X/32Y|
|<br>Interface|<br>RS485-compliant|
|<br>Transmission error check|<br>CRC method|

Note) Those numbers of points are the numbers that can be used for I/O link via a host computer and
the network MEWNET-F. When setting the output of the I/O link error flag to ON (available), it is 63
points (31 input points & 32 input points).

13-11

<!-- page: 254 -->
13-12

<!-- page: 255 -->
# **Chapter 14**

# **Dimensions and Others**

<!-- page: 256 -->
### **14.1 Dimensions**

**14.1.1 C10/C14 Control Unit (Terminal Block)**

(Unit: mm)
Note) As for the expansion unit, refer to the dimensions only.
Target expansion units: E8RS, E16RS

14-2

<!-- page: 257 -->
**14.1.2 C10/C14 Control Unit (Molex Connector)**

(Unit: mm)
Note) As for the expansion unit, refer to the dimensions only.

Target expansion units: E8RM,E16RM

14-3

<!-- page: 258 -->
**14.1.3 C16 Control Unit (MIL Connector)**

(Unit: mm)
Note) As for the expansion unit, refer to the dimensions only.

Target expansion units: E16X, E16YT, E16YP, E16T, E16P, E8X, E8YT, E8YP

14-4

<!-- page: 259 -->
**14.1.4 C32/T32/F32 Control Unit (MIL Connector)**

(Unit: mm)
Note) As for the expansion unit, refer to the dimensions only.

Target FP0 expansion units: E32T, E32P

14-5

<!-- page: 260 -->
**14.1.5 Power Supply Unit**

**14.1.6 I/O Link Unit**

**14.1.7 When Using DIN Rail**

14-6

(Unit: mm)

(Unit: mm)

(Unit: mm)

<!-- page: 261 -->
### **14.2 Cable/Adapter Specifications**

**14.2.1 AFC8503/AFC8503S (PC connection cable)**

(Unit: mm)

**14.2.2 AFC85305/AFC8531/AFC8532 (For extending for the tool port)**

(Unit: mm)

14-7

<!-- page: 262 -->
14-8

<!-- page: 263 -->
# **Chapter 15**

# **Appendix**

<!-- page: 264 -->
### **15.1 System Registers / Special Internal Relays / Special** **Data Registers**

**Precaution for System Registers**

**What is the system register area**

- System registers are used to set values (parameters) which determine operation ranges and functions
used. Set values based on the use and specifications of your program.

- There is no need to set system registers for functions which will not be used.

**Type of system registers**
**The registers to be used depend on each PLC.**

**1. Allocation of timers and counters (System registers 5)**
The number of timers and counters is set by specifying the starting counter number.

**2. Hold/non-hold type setting (System registers 6 to 13)**
When these registers are set to "hold type", the values in the relays and data memory will be retained
even if the system is switched to PROG. mode or the power is turned off. If set to "non-hold type" the
values will be cleared to "0".

**3. Operation mode setting on error (System registers 20, 23 and 26)**
Set the operation mode when errors such as battery error, duplicated use of output, I/O verification error
and operation error occur.

**4. Time settings (System registers 31 to 34)**
Set time-out error detection time and the constant scan time.

**5. MEWNET-W0 PC(PLC) link settings (System registers 40 to 47, 50 to 55, and 57)**
These settings are for using link relays and link registers for MEWNET-W0 PC(PLC) link communication.
Note) The default value setting is "no PC(PLC) link communication".

**6. Input settings (System registers 400 to 405)**
When using the high-speed counter function, pulse catch function or interrupt function, set the operation
mode and the input number to be used for the function.

**7. Tool and COM ports communication settings (System registers 410 to 421)**
Set these registers when the Tool port and COM ports are to be used for computer link, general-purpose
serial communication, PC(PLC) link, and modem communication.

**8. Input time constant settings (System registers 430 to 433)**
Changing the input signal width to be loaded enables to prevent the malfunctions caused by chattering
or noises.

15-2

<!-- page: 265 -->
**Checking and changing the set value of system register**
If you are going to use a value which is already set(the value which appears when read),
there is no need write it again.

**Using programming tool software**
**Produce:**
1. Set the control unit in the PROG mode.
2.Option ->PLC Configuration
3.When the function for which setting are to be entered is selected in the PLC Configuration
dialog box, the value and setting status for the selected system register are displayed.
To change the value and setting status, write in the new value and /or select the setting status.
4.To register these settings, choose OK

**Precautions for system register setting**
-System register settings are effective from the time they are set.

However, input settings, tool port, COM port, and modem connection settings become effective when
the mode is changed from PROG. to RUN. With regard to the modem connection setting, when the
power is turned off and on or when the mode is changed from PROG. to RUN, the controller sends a
command to the modem which enables it for reception.
-When the initialized operation is performed, all set system register values (parameters) will be initialized

15-3

<!-- page: 266 -->
**15.1.1 Table of System Registers for FP0R**

||No.|Name|Default<br>value|Descriptions|
|---|---|---|---|---|
|**Hold/**<br>**Non-**<br>**hold 1**|**5 **|Starting number setting for<br>counter<br>|<br>1008|0 to 1024|
|**Hold/**<br>**Non-**<br>**hold 1**|**6 **|<br>Hold type area starting number<br>setting for timer and counter<br>(T32/F32)<br>|1008|0 to 1024|
|**Hold/**<br>**Non-**<br>**hold 1**|**7 **|<br>Hold type area starting number<br>setting for internal relays<br>(T32/F32)<br>|248|0 to 256|
|**Hold/**<br>**Non-**<br>**hold 1**|**8 **|<br>Hold type area starting number<br>setting for data registers<br>(T32/F32)|0|0 to 32765|
|**Hold/**<br>**Non-**<br>**hold 1**|**14**|<br>Hold or non-hold setting for step<br>ladder process<br>(T32/F32)<br>|Non-hold|Hold/Non-hold|
|**Hold/**<br>**Non-**<br>**hold 1**|**4 **|<br>Previous value is held for a<br>leading edge detection<br>instruction (DF instrucion) with<br>MCNote)|Hold|Hold/<br>Non-hold|
|**Hold/**<br>**Non-**<br>**hold 2**|**10**|<br>Hold type area starting word<br>number for PC(PLC) link relays<br>(for PC(PLC) link 0) (T32/F32)<br>|0|0 to 64|
|**Hold/**<br>**Non-**<br>**hold 2**|**11**|<br>Hold type area starting word<br>number for PC(PLC) link relays<br>(for PC(PLC) link 1) (T32/F32)<br>|64|64 to 128|
|**Hold/**<br>**Non-**<br>**hold 2**|**12**|<br>Hold type area starting number<br>for PC(PLC) link registers<br>(for PC(PLC) link 0) (T32/F32)<br>|0|0 to 128|
|**Hold/**<br>**Non-**<br>**hold 2**|**13**|<br>Hold type area starting number<br>for PC(PLC) link registers<br>(for PC(PLC) link 1) (T32/F32)<br>|128|128 to 256|
|**Action**<br>**on**<br>**error**|**20**|<br>Disable or enable setting for<br>duplicated output<br>|Disabled|Disabled/Enabled|
|**Action**<br>**on**<br>**error**|**23**|<br>Operation setting when an I/O<br>verification error occurs<br>|Stop|Stop/Continuation of operation|
|**Action**<br>**on**<br>**error**|**26**|<br>Operation setting when an<br>operation error occurs<br>|Stop<br>|Stop/Continuation of operation|
|**Time**<br>**set-**<br>**ting**<br>|**31**|<br>Wait time setting for multi-frame<br>communication<br>|6500.0<br>ms|10 to 81900 ms|
|**Time**<br>**set-**<br>**ting**<br>|**32**|<br>Communication timeout setting<br>for SEND/RECV, RMRD/RMWT<br>commands|<br>10000.0<br>ms|10 to 81900 ms<br>|
|**Time**<br>**set-**<br>**ting**<br>|**34**|<br>Constant value settings for scan<br>time|Normal<br>scan|0: Normal scan<br>0 to 600 ms: Scans once each<br>specified time interval|

15-4

<!-- page: 267 -->
||No.|Name|Default<br>value|Descriptions|
|---|---|---|---|---|
|**PC**<br>**(PLC)**<br>**link 0**<br>**set-**<br>**ting**|**40**|Range of link relays used for<br>PC(PLC) link<br>|<br>0|0 to 64 words|
|**PC**<br>**(PLC)**<br>**link 0**<br>**set-**<br>**ting**|**41**|<br>Range of link data registers<br>used for PC(PLC) link<br>|0|0 to 128 words|
|**PC**<br>**(PLC)**<br>**link 0**<br>**set-**<br>**ting**|**42**<br>|<br>Starting word number for link<br>relay transmission<br>|0 <br>|0 to 63<br>|
|**PC**<br>**(PLC)**<br>**link 0**<br>**set-**<br>**ting**|**43**|<br>Link relay transmission size<br>|0|0 to 64 words|
|**PC**<br>**(PLC)**<br>**link 0**<br>**set-**<br>**ting**|<br>**44**|<br>Starting number for link data<br>register tranmission<br>|<br>0|<br>0 to 127|
|**PC**<br>**(PLC)**<br>**link 0**<br>**set-**<br>**ting**|**45**|<br>Link data register transmission<br>size|0|0 to 127 words|
|**PC**<br>**(PLC)**<br>**link 0**<br>**set-**<br>**ting**|**46**|<br>PC(PLC) link switch flag<br>|Normal|Normal/reverse|
|**PC**<br>**(PLC)**<br>**link 0**<br>**set-**<br>**ting**|<br>**47**|Maximum unit number setting<br>for MEWNET-W0 PC(PLC) link<br>|<br>16|1 to 16|
|**PC**<br>**(PLC)**<br>**link 1**<br>**set-**<br>**ting)**|**50**|<br>Range of link relays used for<br>PC(PLC) link<br>|0|0 to 64 words|
|**PC**<br>**(PLC)**<br>**link 1**<br>**set-**<br>**ting)**|**51**|<br>Range of link data registers<br>used for PC(PLC) link<br>|0|0 to 128 words|
|**PC**<br>**(PLC)**<br>**link 1**<br>**set-**<br>**ting)**|**52**<br>|<br>Starting word number for link<br>relay transmission<br>|64<br>|64 to 127<br>|
|**PC**<br>**(PLC)**<br>**link 1**<br>**set-**<br>**ting)**|**53**|<br>Link relay transmission size<br>|0|0 to 64 words|
|**PC**<br>**(PLC)**<br>**link 1**<br>**set-**<br>**ting)**|<br>**54**|<br>Starting number for link data<br>register tranmission<br>|<br>128|<br>128 to 255|
|**PC**<br>**(PLC)**<br>**link 1**<br>**set-**<br>**ting)**|**55**|<br>Link data register transmission<br>size<br>|0|0 to 127 words|
|**PC**<br>**(PLC)**<br>**link 1**<br>**set-**<br>**ting)**|**57**|<br>Maximum unit number setting<br>for MEWNET-W0 PC(PLC) link|16|1 to 16|

15-5

<!-- page: 268 -->
|||No.|Name|Default value|Descriptions||
|---|---|---|---|---|---|---|
|<br>**Controller input settings 1**|<br>**High-speed counter**|<br>**400**|<br>**High-speed**<br>**counter**<br>**operation**<br>**mode**<br>**settings (X0**<br>**to X2)**|<br>CH0:<br>Do not set input<br>X0 as high-speed<br>counter|CH0|<br>Do not set input X0 as high-speed counter.<br>Two-phase input (X0, X1)<br>Two-phase input (X0, X1), Reset input (X2)<br>Incremental input (X0)<br>Incremental input (X0), Reset input (X2)<br>Decremental input (X0)<br>Decremental input (X0), Reset input (X2)<br>Individual input (X0, X1)<br>Individual input (X0, X1), Reset input (X2)<br>Incremental/decremental control input (X0, X1)<br>Incremental/decremental control input (X0, X1),<br>Reset input (X2)|
|<br>**Controller input settings 1**|<br>**High-speed counter**|<br>**400**|<br>**High-speed**<br>**counter**<br>**operation**<br>**mode**<br>**settings (X0**<br>**to X2)**|CH1:<br>Do not set input<br>X1 as high-speed<br>counter|CH1|<br>Do not set input X1 as high-speed counter.<br>Incremental input (X1)<br>Incremental inptu (X1), Reset input (X2)<br>Decremental input (X1)<br>Decremental input (X1), Reset input (X2)|
|<br>**Controller input settings 1**|<br>**High-speed counter**|**400**|**High-speed**<br>**counter**<br>**operation**<br>**mode**<br>**settings (X3**<br>**to X5)**|CH2:<br>Do not set input<br>X3 as high-speed<br>counter|CH2|<br>Do not set input X3 as high-speed counter.<br>Two-phase input (X3, X4)<br>Two-phase input (X3, X4), Reset input (X5)<br>Incremental input (X3)<br>Incremental input (X3), Reset input (X5)<br>Decremental input (X5)<br>Decremental input (X5), Reset input (X5)<br>Individual input (X3, X4)<br>Individual input (X3, X4), Reset input (X5)<br>Incremental/decremental control (X3, X4)<br>Incremental/decremental control (X3, X4),<br>Reset input (X5)|
|<br>**Controller input settings 1**|<br>**High-speed counter**|**400**|**High-speed**<br>**counter**<br>**operation**<br>**mode**<br>**settings (X3**<br>**to X5)**|CH3:<br>Does not set<br>input X4 as high-<br>speed counter|CH3|<br>Does not set input X4 as high-speed counter.<br>Incremental input (X4)<br>Incremental input (X4), Reset input (X5)<br>Decremental input (X4)<br>Decremental input (X4), Reset input (X5)|
|**Controller input**<br>**settings 2**|<br>**High-speed counter**|**401**|**High-speed**<br>**counter/**<br>**pulse output**<br>**settings**<br>**(X6 to X7)**|CH4:<br>Do not set input<br>X6 as high-speed<br>counter<br>|CH4|<br>Do not set input X6 as high-speed counter.<br>Incremental input (X6)<br>Decremental input (X6)<br>Two-phase input (X6, X7)<br>Individual input (X6, X7)<br>Incremental/decremental control input (X6, X7)|
|**Controller input**<br>**settings 2**|<br>**High-speed counter**|**401**|**High-speed**<br>**counter/**<br>**pulse output**<br>**settings**<br>**(X6 to X7)**|CH5:<br>Do not set input<br>X7 as high-speed<br>counter|CH5|<br>Do not set input X7 as high-speed counter.<br>Incremental input (X7)<br>Decremental input (X7)|

Note1) If the operation mode is set to Two-phase, incremental/decremental, or incremental/decremental
control, the setting for CH1 or CH3 is invalid in system register 400 and the setting for CH5 is
invalid in system register 401.
Note2) If reset input settings overlap, the CH1 setting takes precedence in system register 400 and the
CH3 setting takes precedence in system register 401.
Note3) If system register 400 to 403 have been set simultaneously for the same input relay, the follwing
precedence order is effective: [High-speed counter]→[Pulse catch]→[Interrupt input].
<Example>
When the high-speed counter is being used in the addition input mode, even if input X0 is
specified as an interrupt input or as pulse catch input, those settings are invalid, and X0
functions as counter input for the high-speed counter.

15-6

<!-- page: 269 -->
|||No.|Name|Default<br>value|Descriptions|
|---|---|---|---|---|---|
|**Transistor type C16 or over**|**Controller output settings 2 (PLS/PWM)**|**402**|**Pulse/**<br>**PWM output**<br>**settings**<br>**(Y0 to Y7)**|<br>CH0:<br>Normal<br>output|Normal output (Y0, Y1)<br>Pulse output (Y0, Y1)<br>Pulse output (Y0, Y1)/Home input X4<br>Pulse output (Y0, Y1)/Home input X4/Position<br>control starting input X0<br>PWM output (Y0), Normal output (Y1)<br>|
|**Transistor type C16 or over**|**Controller output settings 2 (PLS/PWM)**|**402**|**Pulse/**<br>**PWM output**<br>**settings**<br>**(Y0 to Y7)**|CH1:<br>Normal<br>output|<br>Normal output (Y2, Y3)<br>Pulse output (Y2, Y3)<br>Pulse output (Y2, Y3)/Home input X5<br>Pulse output (Y3, Y4)/Home input X5/Position<br>control starting input X1<br>PWM output (Y2), Normal output (Y3)<br>|
|**Transistor type C16 or over**|**Controller output settings 2 (PLS/PWM)**|**402**|**Pulse/**<br>**PWM output**<br>**settings**<br>**(Y0 to Y7)**|CH2:<br>Normal<br>output|<br>Normal output (Y4, Y5)<br>Pulse output (Y4, Y5)<br>Pulse output (Y4, Y5)/Home input X6<br>Pulse output (Y4, Y5)/Home input X6/Position<br>control starting input X2<br>PWM output (Y4), Normal output (Y5)<br>|
|**Transistor type C16 or over**|**Controller output settings 2 (PLS/PWM)**|**402**|**Pulse/**<br>**PWM output**<br>**settings**<br>**(Y0 to Y7)**|CH3:<br>Normal<br>output|<br>Normal output (Y6, Y7)<br>Pulse output (Y6, Y7)<br>Pulse output (Y6, Y7)/Home input X7<br>Pulse output (Y6, Y7)/Home input X7/Position<br>control starting input X3<br>PWM output (Y6), Normal output (Y7)<br>|
|**Inter-**<br>**rupt/**<br>**Pulse**<br>**catch**<br>**settings**||**403**|**Pulse catch**<br>**input settings**|Not set|<br> <br> <br>The pressed contact is set for the pulse catch.<br>|
|**Inter-**<br>**rupt/**<br>**Pulse**<br>**catch**<br>**settings**||**404**|**Interrupt input**<br>**settings**|Not set|<br> <br>The pressed contact is set for the interrupt input.<br>|
|**Inter-**<br>**rupt**<br>**edge**<br>**settings**<br>||**405**<br>|**Interrupt edge**<br>**setting for**<br>**controller input**<br>|Leading<br>edge<br>|<br> <br>The pressed contact is up and set to trailing edge.<br>|

The output that has been set to the pulse output/PWM output cannot be used as the normal
output.
Note2) X4 to X7 can be used as the home input of the pulse output CH0 to CH3.

When using the home return function of the pulse output, always set the home input. In that
case, X4 to X7 cannot be set as the high-speed counter.
Note3) C16 type:

     - For performing the home return for the pulse output CH0 with deviation counter clear, the
above Y6 should be set to the normal output to use Y6 for the deviation counter clear signal.

     - For performing the home return for the pulse output CH1 with deviation counter clear, the
above Y7 should be set to the normal output to use Y7 for the deviation counter clear signal.

    - The home return cannot be performed for the pulse output CH2 with deviation counter clear.
Note4) C32/T32/F32 type:

When performing theo home return with deviation counter clear, the deviation counter clear
signals corresponding to each CH are used fixedly as follows; CH0=Y8, CH1=Y9, CH2=YA,
CH3=YB
For performing the home return for each type,
it is necessary to specify the home input corresponding to each channel to be used for the home
return in the system register 401.
Home input corresponding to each channel: CH0=4, CH1=X5, CH2=X6, CH3=X7
For performing the JOG positioning for each type,
it is necessary to specify the position control starting input signal corresponding to each channel
to be used for the JOG positioning.
Note3) The settings for pulse catch and interrupt input can only be specified in system registers 403 to
405.

15-7

<!-- page: 270 -->
||No.|Name|Default<br>value|Descriptions|
|---|---|---|---|---|
|**Tool**<br>**port**<br>**set-**<br>**ting**|**410**|**Unit No. setting**<br>|<br>1|1 to 99<br>|
|**Tool**<br>**port**<br>**set-**<br>**ting**|<br>**412**|<br>**Communication**<br>**mode setting**<br>|<br>Computer link|<br>Computer link<br>General-purpose communicationsNote2)|
|**Tool**<br>**port**<br>**set-**<br>**ting**|<br>**412**|<br>**Selection of modem**<br>**connection**|Disabled|<br>Enabled/Disabled<br>|
|**Tool**<br>**port**<br>**set-**<br>**ting**|**413**|<br>**Communication**<br>**format setting**<br>|Data lenght<br>bit: 8 bits<br>Parity check:<br>“with odd”<br>Stop bit: 1 bit|Enter the settings for the various items.<br>- Data lenght bit: 7 bits/8 bits<br>- Parity check: none/with odd/with even<br>- Stop bit: 1 bit/2 bits<br>- The following setting is valid only when<br>the communication mode specified by<br>system register 412 has been set to<br>“General-purpose serial communication”.<br>- Terminator CR/CR+LF/None/ETX<br>- Header: STX not exist/STX exist<br>|
|**Tool**<br>**port**<br>**set-**<br>**ting**|**415**|**Communication**<br>**speed (Baud rate)**<br>**setting**<br>|9600 bps|<br>2400 bps / 4800 bps / 9600 bps /<br>19200 bps / 38400 bps / 57600 bps /<br>115200 bps|
|**Tool**<br>**port**<br>**set-**<br>**ting**|**420**|<br>**Starting address for**<br>**received buffer of**<br>**general (serial data)**<br>**communication mode**<br>|4096|<br>0 to 32764|
|**Tool**<br>**port**<br>**set-**<br>**ting**|**421**<br>|<br>**Buffer capacity**<br>**setting for data**<br>**received of general**<br>**(serial data)**<br>**communication mode**<br>|2048<br>|0 to 2048<br>|
|**COM**<br>**port**<br>**set-**<br>**ting**<br>|**410**|<br>**Unit No. setting**|1|1 to 99<br>|
|**COM**<br>**port**<br>**set-**<br>**ting**<br>|<br>**412**|<br>**Communication**<br>**mode setting**<br>|<br>Computer link|<br>Computer link<br>General-purpose serial communication<br>PC(PLC) link<br>MODBUS RTU|
|**COM**<br>**port**<br>**set-**<br>**ting**<br>|<br>**412**|**Selection of modem**<br>**connection**|Disabled|<br>Enabled/Disabled<br>|
|**COM**<br>**port**<br>**set-**<br>**ting**<br>|**413**|<br>**Communication**<br>**format setting**<br>|Data lenght<br>bit: 8 bits<br>Parity check:<br>Odd<br>Stop bit: 1 bit|Enter the settings for the various items.<br>- Data lenght bit: 7 bits/8 bits<br>- Parity check: none/with odd/with even<br>- Stop bit: 1 bit/2 bits<br>- The following setting is valid only when<br>the communication mode specified by<br>system register 412 has been set to<br>“General-purpose serial communication”.<br>- Terminator CR/CR+LF/None/ETX<br>- Header: STX not exist/STX exist<br>|
|**COM**<br>**port**<br>**set-**<br>**ting**<br>|**415**|**Communication**<br>**speed (Baud rate)**<br>**setting**<br>|9600 bps|<br>2400 bps / 4800 bps / 9600 bps /<br>19200 bps / 38400 bps / 57600 bps /<br>115200 bps|
|**COM**<br>**port**<br>**set-**<br>**ting**<br>|**416**|<br>**Starting address for**<br>**received buffer of**<br>**general (serial data)**<br>**communication mode**<br>|0|<br>0 to 32764|
|**COM**<br>**port**<br>**set-**<br>**ting**<br>|**417**<br>|<br>**Buffer capacity**<br>**setting for data**<br>**received of general**<br>**(serial data)**<br>**communication mode**<br>|2048<br>|0 to 2048<br>|

Data length is 8 bits, odd parity, stop bit is 1.
The communication speed (baud rate) is fixed at 115200 bps.
Note2) The general-purpose communication with the tool port is available only in RUN mode. In PROG

mode, the computer link mode must be used regardless of settings.

15-8

<!-- page: 271 -->
|Item|Add-<br>ress|Name|Default<br>value|Description|
|---|---|---|---|---|
|**Cont-**<br>**roller**<br>**input**<br>**time**<br>**cons-**<br>**tant**<br>**set-**<br>**tings**|<br>**430**|**Controller input time**<br>**constant setting 1**<br>**X0 to X3**<br>|<br>1 ms|None<br>0.1 ms<br>0.5 ms<br>1 ms<br>2 ms<br>4 ms<br>8 ms<br>16 ms<br>32 ms<br>64 ms|
|**Cont-**<br>**roller**<br>**input**<br>**time**<br>**cons-**<br>**tant**<br>**set-**<br>**tings**|**431**|<br>**Controller input time**<br>**constant setting 1**<br>**X4 to X7**<br>|||
|**Cont-**<br>**roller**<br>**input**<br>**time**<br>**cons-**<br>**tant**<br>**set-**<br>**tings**|**432**|<br>**Controller input time**<br>**constant setting 2**<br>**X8 to XB**<br>**(C32/T32/F32)**<br>|||
|**Cont-**<br>**roller**<br>**input**<br>**time**<br>**cons-**<br>**tant**<br>**set-**<br>**tings**|**433**|<br>**Controller input time**<br>**constant setting 2**<br>**XC to XF**<br>**(C32/T32/F32)**|||

15-9

Note) X6 and X7 is invalid for C10.

<!-- page: 272 -->
**15.1.2 Table of Special Internal Relays for FP0R**

The special internal relays turn on and off under special conditions. The on and off states are not output
externally. Writing is not possible with a programming tool or an instruction.

|Relay No.|Name|Description|
|---|---|---|
|<br>**R9000**<br>|<br>**Self-diagnostic**<br>**error flag**<br>|<br>Turns on when a self-diagnostic error occurs.<br>⇒ The content of self-diagnostic error is stored in DT90000.<br>|
|**R9001**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R9002**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R9003**|<br>**Not used**<br>|<br>|
|<br>**R9004**<br>|<br>**I/O verification**<br>**error flag**<br>|<br>Turns on when an I/O verification error occurs.<br>|
|**R9005**<br>|<br>**Not used**<br>|<br>|
|<br>**R9006**|<br>**Not used**|<br> <br>|
|<br>**R9007**|<br>**Operation error**<br>**flag (hold)**|<br>Turns on and keeps the on state shen an operation error occurs.<br>⇒The address where the error occurred is stored in DT90017.<br>(indicates the first operation error which occurred).<br>|
|**R9008**|**Operation error**<br>**flag (non-hold)**|<br>Turns on for an instant when an operation error occurs.<br>⇒The address where the operation error occurred is stored in<br>DT90018. The contents change each time a new error occurs.<br>|
|**R9009**|**Carry flag**|<br>This is set if an overflow or underflow occurs in the calculation<br>results, and as a result of a shift system instruction being executed.<br>|
|**R900A**|**> Flag**|<br>Turns on for an instant when the compared results become larger<br>in the comparison instructions (F60 to F63).<br>|
|**R900B**|**= Flag**|<br>Turns on for an instant,<br>- when the compared results are equal in the comparison<br>instructions (F60 to F63).<br>- when the calculated results become 0 in the arithmetic<br>instructions.<br>|
|**R900C**|**< Flag**|<br>Turns on for an instant when the compared results become smaller<br>in the comparison instructions (F60 to F63).<br>|
|**R900D**|**Auxiliary timer**<br>**instruction flag**<br>|<br>Turns on when the set time elapses (set value reaches 0) in the<br>timing operation of the F137(STMR)/F183(DSTM) auxiliary timer<br>instruction. The flag turns off when the trigger for auxiliary timer<br>instruction turns off.|
|**R900E**|**Tool port**<br>**communication**<br>**error**|<br>Turns on when communication error at tool port is occurred.<br>|
|**R900F**|<br>**Constant scan**<br>**error flag**|Turns on when scan time exceeds the time specified in system<br>register 34 during constant scan execution.<br>This goes on if 0 has been set using system register 34.|

A: Available, N/A: Not available

15-10

<!-- page: 273 -->
|Relay No.|Name|Description|
|---|---|---|
|<br>**R9010**|<br>**Always on relay**|<br>Always on.|
|<br>**R9011**|<br>**Always off relay**|Always off.|
|<br>**R9012**|<br>**Scan pulse relay**|Turns on and off alternately at each scan.|
|<br>**R9013**|<br>**Initial (on type)**<br>**pulse relay**|Goes on for only the first scan after operation (RUN) has been<br>started, and goes off for the second and subsequent scans.|
|**R9014**|<br>**Initial (off type)**<br>**pulse relay**|<br>Goes off for only the first scan after operation (RUN) has been<br>started, and goes on for the second and subsequent scans.|
|**R9015**|<br>**Step ladder initial**<br>**pulse relay (on**<br>**type)**|<br>Turns on for only the first scan of a process after the boot at the<br>step ladder control.|
|**R9016**|<br>**Not used**||
|<br>**R9017**|<br>**Not used**|<br> <br> <br>|
|<br>**R9018**|<br>**0.01 s clock**<br>**pulse relay**|Repeats on/off operations in<br>0.01 sec. cycles.<br> <br>|
|**R9019**|**0.02 s clock**<br>**pulse relay**|Repeats on/off operations in<br>0.02 s. cycles.<br> <br>|
|**R901A**|**0.1 s clock pulse**<br>**relay**|Repeats on/off operations in 0.1<br>s. cycles.<br> <br>|
|**R901B**|**0.2 s clock pulse**<br>**relay**|Repeats on/off operations in 0.2<br>s. cycles.<br> <br>|
|**R901C**|**1 s clock pulse**<br>**relay**|Repeats on/off operations in 1 s.<br>cycles.<br> <br>|
|**R901D**|**2 s clock pulse**<br>**relay**|Repeats on/off operations in 2 s.<br>cycles.<br> <br>|
|**R901E**|**1 min clock pulse**<br>**relay**|Repeats on/off operations in 1<br>min. cycles.<br>|
|**R901F**|**Not used**||

15-11

A: Available, N/A: Not available

<!-- page: 274 -->
|Relay No.|Name|Description|
|---|---|---|
|<br>**R9020**|<br>**RUN mode flag**|<br>Turns off while the mode selector is set to PROG.<br>Turns on while the mode selector is set to RUN.|
|**R9021**|**Not used**|<br>|
|<br>**R9022**|<br>**Not used**|<br>|
|<br>**R9023**|<br>**Not used**|<br>|
|<br>**R9024**|<br>**Not used**|<br>|
|<br>**R9025**|<br>**Not used**|<br>|
|<br>**R9026**|<br>**Message flag**|<br>Turns on while the F149 (MSG) instruction is executed.|
|<br>**R9027**|<br>**Not used**|<br>|
|<br>**R9028**|<br>**Not used**|<br>|
|<br>**R9029**|<br>**Forcing flag**|<br>Turns on during forced on/off operation for input/output relay<br>timer/counter contacts.|
|**R902A**|**Interrupt enable**<br>**flag**|<br>Turns on while the external interrupt trigger is enabled by the ICTL<br>instruction.|
|**R902B**|<br>**Interrupt error**<br>**flag**|<br>Turns on when an interrupt error occurs.|
|**R902C**|<br>**Sample point flag**|Sampling by the instruction=0<br>Sampling at constant time intervals=1|
|**R902D**|**Sampling trace**<br>**end flag**|<br>When the sampling operation stops=1,<br>When the sampling operation starts=0|
|**R902E**|<br>**Sampling stop**<br>**trigger flag**|<br>When the sampling stop trigger activates=1<br>When the sampling stop trigger stops=0|
|**R902F**|<br>**Sampling enable**<br>**flag**|<br>When sampling starts=1<br>When sampling stops=0|

A: Available, N/A: Not available

15-12

<!-- page: 275 -->
|Relay No.|Name|Description|
|---|---|---|
|<br>**R9030**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R9031**|<br>**Not used**|<br> <br>|
|<br>**R9032**|<br>**COM port**<br>**communication mode**<br>**flag**<br>|<br>- Turns on when the general-purpose communication function<br>is being used<br>- Goes off when the MEWTOCOL-COM or the PLC link<br>function is being used.<br>|
|**R9033**|**Print instruction**<br>**execution flag**<br>|<br>Off: Printing is not executed.<br>On: Execution is in progress.<br>|
|**R9034**<br>|<br>**RUN overwrite**<br>**complete flag**<br>|<br>Goes on for ony the first scan following completion of a rewrite<br>during the RUN operation.<br>|
|**R9035**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R9036**|<br>**Not used**|<br> <br>|
|<br>**R9037**|<br>**COM port**<br>**communication error**<br>**flag**<br>|<br>- Goes on is a transmission error occurs during data<br>communication.<br>- Goes off when a request is made to send data, using the<br>F159 (MTRN) instruction.|
|**R9038**|**COM port  reception**<br>**done flag during**<br>**general purpose**<br>**communication**<br>|<br>- Turns on when the terminator is received during general -<br>purpose serial communication.|
|**R9039**<br>|<br>**COM port**<br>**transmission done**<br>**flag during general-**<br>**purpose serial**<br>**communication**<br>|- Goes on when transmission has been completed in general-<br>purpose serial communication.<br>- Goes off when transmission is requested in general-purpose<br>serial communication.<br>|
|**R903A**<br>|<br>**Not used**<br>|<br>|
|<br>**R903B**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R903C**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R903D**|<br>**Not used**<br>|<br>|
|<br>**R903E**|<br>**TOOL port  reception**<br>**done flag during**<br>**general purpose**<br>**communication**<br>|<br>- Turns on the terminator is received during general -purpose<br>serial communication.|
|**R903F**|<br>**TOOL port**<br>**transmission done**<br>**flag during general-**<br>**purpose serial**<br>**communication**|- Goes on when transmission has been completed in general-<br>purpose serial communication.<br>- Goes off when transmission is requested in general-purpose<br>serial communication.|

A: Available, N/A: Not available
Note) R9030 to R9030F can be changed during 1 scan.

15-13

<!-- page: 276 -->
|Relay<br>No.|Name|Description|
|---|---|---|
|<br>**R9040**|**TOOL port**<br>**operation mode**<br>**flag**<br>|- Turns on when the general-purpose communication function is being<br>used<br>- Goes off when the computer link function is being used.|
|**R9041**<br>|<br>**COM port  PLC**<br>**link flag**<br>|<br>Turn on while the PLC link function is used.<br>|
|**R9042**<br>|<br>**Not used**<br>|<br>|
|<br>**R9043**|<br>**Not used**|<br> <br>|
|<br>**R9044**|<br>**COM port**<br>**SEND/RECV**<br>**instruction**<br>**execution flag**<br>|<br>Monitors whether the F145 (SEND) or F146 (RECV) instructions can<br>be executed or not.<br>Off: None of the above mentioned instructions can be executed.<br>(During executing the instruction)<br>On: One of the above mentioned instructions can be executed.|
|**R9045**<br>|**COM port**<br>**SEND/RECV**<br>**instruction**<br>**execution end**<br>**flag**<br>|<br>Monitors if an abnormality has been detected during the execution of<br>the F145 (SEND) or F146 (RECV) instructions as follows:<br>Off: No abonormality detected.<br>On: An abnormality detected. (communication error)<br>End code: DT90124<br>|
|**R9046**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R9047**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R9048**<br>|<br>**Not used**<br>|<br>|
|<br>**R9049**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R904A**<br>|<br>**Not used**<br>|<br> <br>|
|<br>**R904B**<br>|<br>**Not used**|<br>|
|<br>**R904C**<br>**to R904F**|<br>**Not used**|<br>|

A: Available, N/A: Not available
Note) R9040 to R904F can be changed during 1 scan.

|Relay<br>No.|Name|Description|
|---|---|---|
|<br>**R9050**<br>|**MEWNET-W0**<br>**PLC link**<br>**transmission**<br>**error flag**|When using MEWNET-W0<br>- Turns on when a transmission error occurs at PLC link.<br>- Turns on when there is an error in the PLC link area settings.|
|**R9051 to**<br>**R905F**|<br>**Not used**||

15-14

<!-- page: 277 -->
|Relay No.|Name||Description|
|---|---|---|---|
|<br>**R9060**|<br>**MEWNET-**<br>**W0**<br>**PC(PLC)**<br>**link 0**<br>**trans-**<br>**mission**<br>**assurance**<br>**relay**|<br>**Unit**<br>**No.1**|<br>~~Turns on when Unit No. 1 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9061**||**Unit**<br>**No.2**|<br>~~Turns on when Unit No. 2 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9062**||**Unit**<br>**No.3**|<br>~~Turns on when Unit No. 3 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9063**||**Unit**<br>**No.4**|<br>~~Turns on when Unit No. 4 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9064**||**Unit**<br>**No.5**|<br>~~Turns on when Unit No. 5 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9065**||**Unit**<br>**No.6**|<br>~~Turns on when Unit No. 6 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9066**||**Unit**<br>**No.7**|<br>~~Turns on when Unit No. 7 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9067**||**Unit**<br>**No.8**|<br>~~Turns on when Unit No. 8 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9068**||**Unit**<br>**No.9**|<br>~~Turns on when Unit No. 9 is communicating properly in PC(PLC)~~<br>link 0 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R9069**||**Unit**<br>**No.10**|<br>~~Turns on when Unit No. 10 is communicating properly in~~<br>PC(PLC) link 0 mode. Turns off when operation is stopped, when<br>an error occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R906A**||**Unit**<br>**No.11**|<br>~~Turns on when Unit No. 11 is communicating properly in~~<br>PC(PLC) link 0 mode. Turns off when operation is stopped, when<br>an error occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R906B**||**Unit**<br>**No.12**|<br>~~Turns on when Unit No. 12 is communicating properly in~~<br>PC(PLC) link 0 mode. Turns off when operation is stopped, when<br>an error occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R906C**||**Unit**<br>**No.13**|<br>~~Turns on when Unit No. 13 is communicating properly in~~<br>PC(PLC) link 0 mode. Turns off when operation is stopped, when<br>an error occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R906D**||**Unit**<br>**No.14**|<br>~~Turns on when Unit No. 14 is communicating properly in~~<br>PC(PLC) link 0 mode. Turns off when operation is stopped, when<br>an error occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R906E**||**Unit**<br>**No.15**|<br>~~Turns on when Unit No. 15 is communicating properly in~~<br>PC(PLC) link 0 mode. Turns off when operation is stopped, when<br>an error occurs, or when not in the PC(PLC) link 0 mode.<br>|
|**R906F**||**Unit**<br>**No.16**|<br>~~Turns on when Unit No. 16 is communicating properly in~~<br>PC(PLC) link 0 mode. Turns off when operation is stopped, when<br>an error occurs, or when not in the PC(PLC) link 0 mode.|

A: Available, N/A: Not available

15-15

<!-- page: 278 -->
|Relay No.|Name||Description|
|---|---|---|---|
|<br>**R9070**|<br>**MEWNET-**<br>**W0**<br>**PC(PLC)**<br>**link 0**<br>**operation**<br>**mode relay**|<br>**Unit**<br>**No.1**<br>|<br>Turns on when Unit No. 1 is in the RUN mode.<br>Turns off when Unit No. 1 is in the PROG. mode.<br>|
|**R9071**||<br>**Unit**<br>**No.2**<br>|<br>Turns on when Unit No. 2 is in the RUN mode.<br>Turns off when Unit No. 2 is in the PROG. mode.<br>|
|**R9072**||<br>**Unit**<br>**No.3**<br>|<br>Turns on when Unit No. 3 is in the RUN mode.<br>Turns off when Unit No. 3 is in the PROG. mode.<br>|
|**R9073**||<br>**Unit**<br>**No.4**<br>|<br>Turns on when Unit No. 4 is in the RUN mode.<br>Turns off when Unit No. 4 is in the PROG. mode.<br>|
|**R9074**||<br>**Unit**<br>**No.5**<br>|<br>Turns on when Unit No. 5 is in the RUN mode.<br>Turns off when Unit No. 5 is in the PROG. mode.<br>|
|**R9075**||<br>**Unit**<br>**No.6**<br>|<br>Turns on when Unit No. 6 is in the RUN mode.<br>Turns off when Unit No. 6 is in the PROG. mode.<br>|
|**R9076**||<br>**Unit**<br>**No.7**<br>|<br>Turns on when Unit No. 7 is in the RUN mode.<br>Turns off when Unit No. 7 is in the PROG. mode.<br>|
|**R9077**||<br>**Unit**<br>**No.8**<br>|<br>Turns on when Unit No. 8 is in the RUN mode.<br>Turns off when Unit No. 8 is in the PROG. mode.<br>|
|**R9078**||<br>**Unit**<br>**No.9**<br>|<br>Turns on when Unit No. 9 is in the RUN mode.<br>Turns off when Unit No. 9 is in the PROG. mode.<br>|
|**R9079**||<br>**Unit**<br>**No.10**<br>|<br>Turns on when Unit No. 10 is in the RUN mode.<br>Turns off when Unit No. 10 is in the PROG. mode.<br>|
|**R907A**||<br>**Unit**<br>**No.11**<br>|<br>Turns on when Unit No. 11 is in the RUN mode.<br>Turns off when Unit No. 11 is in the PROG. mode.<br>|
|**R907B**||<br>**Unit**<br>**No.12**<br>|<br>Turns on when Unit No. 12 is in the RUN mode.<br>Turns off when Unit No. 12 is in the PROG. mode.<br>|
|**R907C**||<br>**Unit**<br>**No.13**<br>|<br>Turns on when Unit No. 13 is in the RUN mode.<br>Turns off when Unit No. 13 is in the PROG. mode.<br>|
|**R907D**||<br>**Unit**<br>**No.14**<br>|<br>Turns on when Unit No. 14 is in the RUN mode.<br>Turns off when Unit No. 14 is in the PROG. mode.<br>|
|**R907E**||<br>**Unit**<br>**No.15**<br>|<br>Turns on when Unit No. 15 is in the RUN mode.<br>Turns off when Unit No. 15 is in the PROG. mode.<br>|
|**R907F**||<br>**Unit**<br>**No.16**|<br>Turns on when Unit No. 16 is in the RUN mode.<br>Turns off when Unit No. 16 is in the PROG. mode.|

A: Available, N/A: Not available

15-16

<!-- page: 279 -->
|Relay No.|Name||Description|
|---|---|---|---|
|<br>**R9080**|<br>**MEWNET-**<br>**W0**<br>**PC(PLC)**<br>**link 1**<br>**trans-**<br>**mission**<br>**assurance**<br>**relay**|<br>**Unit**<br>**No.1**|<br>~~Turns on when Unit No. 1 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R9081**||**Unit**<br>**No.2**|<br>~~Turns on when Unit No. 2 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R9082**||**Unit**<br>**No.3**|<br>~~Turns on when Unit No. 3 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R9083**||**Unit**<br>**No.4**|<br>~~Turns on when Unit No. 4 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R9084**||**Unit**<br>**No.5**|<br>~~Turns on when Unit No. 5 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R9085**||**Unit**<br>**No.6**|<br>~~Turns on when Unit No. 6 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R9086**||**Unit**<br>**No.7**|<br>~~Turns on when Unit No. 7 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R9087**||**Unit**<br>**No.8**|<br>~~Turns on when Unit No. 8 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R9088**||**Unit**<br>**No.9**|<br>~~Turns on when Unit No. 9 is communicating properly in PC(PLC)~~<br>link mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link mode.<br>|
|**R9089**||**Unit**<br>**No.10**|<br>~~Turns on when Unit No. 10 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R908A**||**Unit**<br>**No.11**|<br>~~Turns on when Unit No. 11 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R908B**||**Unit**<br>**No.12**|<br>~~Turns on when Unit No. 12 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R908C**||**Unit**<br>**No.13**|<br>~~Turns on when Unit No. 13 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R908D**||**Unit**<br>**No.14**|<br>~~Turns on when Unit No. 14 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R908E**||**Unit**<br>**No.15**|<br>~~Turns on when Unit No. 15 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.<br>|
|**R908F**||**Unit**<br>**No.16**|<br>~~Turns on when Unit No. 16 is communicating properly in PC(PLC)~~<br>link 1 mode. Turns off when operation is stopped, when an error<br>occurs, or when not in the PC(PLC) link 1 mode.|

A: Available, N/A: Not available

15-17

<!-- page: 280 -->
|Relay No.|Name||Description|
|---|---|---|---|
|<br>**R9090**|<br>**MEWNET-**<br>**W0**<br>**PC(PLC)**<br>**link 1**<br>**operation**<br>**mode relay**|<br>**Unit**<br>**No.1**<br>|<br>Turns on when Unit No. 1 is in the RUN mode.<br>Turns off when Unit No. 1 is in the PROG. mode.<br>|
|**R9091**||<br>**Unit**<br>**No.2**<br>|<br>Turns on when Unit No. 2 is in the RUN mode.<br>Turns off when Unit No. 2 is in the PROG. mode.<br>|
|**R9092**||<br>**Unit**<br>**No.3**<br>|<br>Turns on when Unit No. 3 is in the RUN mode.<br>Turns off when Unit No. 3 is in the PROG. mode.<br>|
|**R9093**||<br>**Unit**<br>**No.4**<br>|<br>Turns on when Unit No. 4 is in the RUN mode.<br>Turns off when Unit No. 4 is in the PROG. mode.<br>|
|**R9094**||<br>**Unit**<br>**No.5**<br>|<br>Turns on when Unit No. 5 is in the RUN mode.<br>Turns off when Unit No. 5 is in the PROG. mode.<br>|
|**R9095**||<br>**Unit**<br>**No.6**<br>|<br>Turns on when Unit No. 6 is in the RUN mode.<br>Turns off when Unit No. 6 is in the PROG. mode.<br>|
|**R9096**||<br>**Unit**<br>**No.7**<br>|<br>Turns on when Unit No. 7 is in the RUN mode.<br>Turns off when Unit No. 7 is in the PROG. mode.<br>|
|**R9097**||<br>**Unit**<br>**No.8**<br>|<br>Turns on when Unit No. 8 is in the RUN mode.<br>Turns off when Unit No. 8 is in the PROG. mode.<br>|
|**R9098**||<br>**Unit**<br>**No.9**<br>|<br>Turns on when Unit No. 9 is in the RUN mode.<br>Turns off when Unit No. 9 is in the PROG. mode.<br>|
|**R9099**||<br>**Unit**<br>**No.10**<br>|<br>Turns on when Unit No. 10 is in the RUN mode.<br>Turns off when Unit No. 10 is in the PROG. mode.<br>|
|**R909A**||<br>**Unit**<br>**No.11**<br>|<br>Turns on when Unit No. 11 is in the RUN mode.<br>Turns off when Unit No. 11 is in the PROG. mode.<br>|
|**R909B**||<br>**Unit**<br>**No.12**<br>|<br>Turns on when Unit No. 12 is in the RUN mode.<br>Turns off when Unit No. 12 is in the PROG. mode.<br>|
|**R909C**||<br>**Unit**<br>**No.13**<br>|<br>Turns on when Unit No. 13 is in the RUN mode.<br>Turns off when Unit No. 13 is in the PROG. mode.<br>|
|**R909D**||<br>**Unit**<br>**No.14**<br>|<br>Turns on when Unit No. 14 is in the RUN mode.<br>Turns off when Unit No. 14 is in the PROG. mode.<br>|
|**R909E**||<br>**Unit**<br>**No.15**<br>|<br>Turns on when Unit No. 15 is in the RUN mode.<br>Turns off when Unit No. 15 is in the PROG. mode.<br>|
|**R909F**||<br>**Unit**<br>**No.16**|<br>Turns on when Unit No. 16 is in the RUN mode.<br>Turns off when Unit No. 16 is in the PROG. mode.|

A: Available, N/A: Not available

15-18

<!-- page: 281 -->
|Relay<br>No.|Name||Description|
|---|---|---|---|
|<br>**R9110**|**High-speed**<br>**counter**<br>**control flag**|**HSC-CH0**|- Turns on the channel of high-speed counter during the<br>control using F165(CAM0), F166(HC1S), F167(HC1R),<br>F178(PLSM) instructions.<br>- Turns off when the control is cleared or this instruction is<br>completed.|
|<br>**R9111**||<br>**HSC-CH1**||
|<br>**R9112**||<br>**HSC-CH2**||
|<br>**R9113**||<br>**HSC-CH3**||
|<br>**R9114**||<br>**HSC-CH4**||
|<br>**R9115**||<br>**HSC-CH5**||
|<br>**R9116 to**<br>**R911F**|<br>**Not used**|||
|<br>**R9120**|**Pulse output**<br>**instruction**<br>**flag**|**PLS-CH0**|- Turns on while the pulses are being output using<br>F171(SPDH), F172 (PLSH), F173(PWMH), F174 (SP0H),<br>F175(SPSH), F177(HOME) instructions.|
|<br>**R9121**||<br>**PLS-CH1**||
|<br>**R9122**||<br>**PLS-CH2**||
|<br>**R9123**||<br>**PLS-CH3**||
|<br>**R9124 to**<br>**R912F**|<br>**Not used**|||
|<br>**R9130**|**Pulse output**<br>**control flag**|**PLS-CH0**|- Turns on the channel of pulse output during the control<br>using F166(HC1S), F167(HC1R) instructions.<br>- Turns off when the control is cleared or this instruction is<br>completed.|
|<br>**R9131**||<br>**PLS-CH1**||
|<br>**R9132**||<br>**PLS-CH2**||
|<br>**R9133**||<br>**PLS-CH3**||
|<br>**R9134 to**<br>**R913F**|<br>**Not used**|||

A: Available, N/A: Not available

15-19

<!-- page: 282 -->
**15.1.3 Table of Special Data Registers for FP0R**

|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90000**|**Self-diagnostic error**<br>**code**|The self-diagnostic error code is stored here<br>when a self-diagnostic error occurs.|<br>A|<br>N/A|
|**DT90001**|<br>**Not used**|<br>-|N/A||
|<br>**DT90002**|<br>**Not used**|<br>|<br>N/A||
|<br>**DT90003**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90004**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90005**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90006**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90007**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90008**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90009**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90010**|<br>**Extension (right side)**<br>**I/O verify error unit**<br>**[0 to 3]**|<br>When the state of installation of FP0<br>expansion I/O unit has changed since the<br>power was turned on, the bit corresponding to<br>the unit No. will turn on. Monitor using binary<br>display.<br>|<br>A|<br>N/A|
|**DT90011**|**Not used**|-|N/A||
|<br>**DT90012**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90013**|<br>**Not used**|<br>-|<br>N/A||

15-20

<!-- page: 283 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90014**|**Operation auxiliary**<br>**register for data shift**<br>**instruction**|One shift-out hexadecimal digit is stored in bit<br>positions 0 to 3 when the data shift instruction,<br>F105 (BSR) or F106 (BSL) is executed. The<br>value can be read and written by executing F0<br>(MV) instruction.|<br>A||
|**DT90015**|**Operation auxiliary**<br>**register for division**<br>**instruction**|<br>The divided remainder (16-bit) is stored in<br>DT90015 when the division instruction F32(%)<br>or F52(B%) instruction is executed. The<br>divided remainder (32-bit) is stored in<br>DT90015 and DT90016 when the division<br>instruction F33(D%) or F53(DB%) is<br>executed. The value can be read and written<br>by executing F0(MV) instruction.|A||
|**DT90016**|||A||
|**DT90017**|**Operation error**<br>**address (hold type)**|After commencing operation, the address<br>where the first operation error occurred is<br>stored. Monitor the address using decimal<br>display.<br>|A|N/A|
|**DT90018**|**Operation error**<br>**address (latest type)**|<br>The address where an operation error<br>occurred is stored. Each time an error occurs,<br>the new address overwrites the previous<br>address.<br>|A|N/A|
|**DT90019**|**2.5 ms ring counter**<br>**Note1) **|<br>The data stored here is increased by one<br>every 2.5 ms. (H0 to HFFFF)<br>Difference between the values of the two<br>points (absolute value) x 2.5 ms = Elapsed<br>time between the two points.<br>|A|N/A|
|**DT90020**|**10**µ**s ring counter**<br>**Note1) Note2) **|<br>The data stored here is increased by one<br>every 10.67µs. (H0 to HFFFF)<br>Difference between the values of the two<br>points (absolute value) x 10.67µs = Elapsed<br>time between the two points.<br>Note) The exact value is 10.67µs.|A|N/A|
|**DT90021**|**Not used**|<br>-|N/A||

Note1) It is renewed once at the beginning of each one scan.
Note2) As DT90020 is renewed even if F0(MV), DT90020 and D instruction is being executed, it can be

used to measure the block time.

15-21

<!-- page: 284 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90022**|**Scan time (current**<br>**value)Note) **|The current scan time is stored here. Scan<br>time is calculated using the formula:<br>Scan time (ms) = stored data (decimal) x 0.1<br>ms<br>Example: K50 indicates 5 ms.|<br>A|<br>N/A|
|**DT90023**|**Scan time (minimum**<br>**value)Note) **|<br>The minimum scan time is stored here. Scan<br>time is calculated using the formula:<br>Scan time (ms) = stored data (decimal) x 0.1<br>ms<br>Example: K50 indicates 5 ms.|A|N/A|
|**DT90024**|**Scan time (maximum**<br>**value)Note) **|<br>The maximum scan time is stored here. The<br>scan time is calculated using the formula:<br>Scan time (ms) = stored data (decimal) x 0.1<br>ms<br>Example: K125 indicates 12.5 ms.|A|N/A|
|**DT90025**|**Mask condition**<br>**monitoring register**<br>**for interrupts**<br>**(INT0 to 11)**|<br>The mask conditions of interrupts using the<br>instruction can be stored here. Monitor using<br>binary display.<br>|A|N/A|
|**DT90026**|**Not used**|-|N/A||
|<br>**DT90027**|<br>**Periodical interrupt**<br>**interval (INT24)**|<br>The value set by ICTL instruction is stored.<br>K0: periodical interrupt is not used.<br>K1 to K3000: 0.5ms to 1.5s or 10ms to 30s|<br>A|<br>N/A|
|**DT90028**|**Sample trace interval**|<br>K0: Sampling by the SMPL instruction<br>K1 to K3000 (x 10 ms): 10 ms to 30 s|A|N/A|
|**DT90029**|**Not used**|<br>-|N/A||
|<br>**DT90030**|<br>**Character storage by**<br>**F149 MSG instruction**|<br>The contents of the specified message (Data<br>length) are stored in these special data<br>registers when F149 (MSG) instruction is<br>executed.|<br>A|<br>N/A|
|<br>**DT90031**|||||
|<br>**DT90032**|||||
|<br>**DT90033**|||||
|<br>**DT90034**|||||
|<br>**DT90035**|||||
|<br>**DT90036**|**Not used**|-|N/A||

Note) Scan time display is only possible in RUN mode, and shows the operation cycle time. (In PROG.

mode, the scan time for the operation is not displayed.) The maximum and minimum values are
cleared each time the mode is switched from RUN to PROG.

15-22

<!-- page: 285 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90037**|**Work1 for SRC**<br>**instructions**|The number of data that match the searched<br>data is stored here when F96 (SRC)<br>insturction is executed.|<br>A|<br>N/A|
|**DT90038**|**Work2 for SRC**<br>**instructions**|<br>The position of the first matching data is<br>stored here when an F96 (SRC) instruction is<br>executed.|A|N/A|
|**DT90039**|**Not used**|<br>-|N/A||
|<br>**DT90040**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90041**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90042**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90043**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90044**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90045**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90046**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90047**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90048**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90049**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90050**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90051**|<br>**Not used**|<br>- <br>|<br>N/A||
|<br>**DT90052**|<br>**High-speed counter**<br>**control flag**|<br>The pulse output instruction can be continued<br>or cleared by writing a value with MV<br>instruction (F0).<br> <br>Control code setting<br> <br>|<br>A||

15-23

<!-- page: 286 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90052**|**Pulse output control**<br>**flag**|A value can be written with F0 (MV) instruction<br>to reset the high-speed counter, disable<br>counting, continue or clear high-speed counter<br>instruction.<br> <br>Control code setting<br> <br>|<br>A||

15-24

<!-- page: 287 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90053**|**Clock/calender**<br>**monitor (hour/minute)**<br>**(T32 only)**|Hour and minute data of the clock/calender<br>are stored here. This data is read-only data. It<br>cannot be overwritten.<br> <br> <br>|<br>A|<br>N/A|
|**DT90054**|**Clock/calender setting**<br>**(minute/second)**<br>**(T32 only)**|The year, month, day, hour, minute, second<br>and day-of-the-week data for the<br>clock/calender is stored. The built-in<br>clock/calender will operate correctly through<br>the year 2099 and supports leap years. The<br>clock/calender can be set by writing a value<br>using a programming tool software or a<br>program that uses the F0 (MV) instruction.(see<br>example for DT90058)<br> <br> <br> <br>As a day of the week is not automatially set on<br>FPWIN GR, fix what day is set to 00, and set<br>each value for 00 to 06.<br>|A||
|**DT90055**|**Clock/calender setting**<br>**(day/hour)**<br>**(T32 only)**||||
|**DT90056**|**Clock/calender setting**<br>**(year/month)**<br>**(T32 only)**||||
|**DT90057**|**Clock/calender setting**<br>**(day-of-the-week)**<br>**(T32 only)**||||

15-25

<!-- page: 288 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90058**|**Clock/calender setting**<br>**and 30 seconds**<br>**correction register**<br>**(T32 only)**|The clock/calender is adjusted as follows.<br>**When setting the clock/calender by**<br>**program**<br>By setting the highest bit of DT90058 to 1, the<br>time becomes that written to DT90054 to<br>DT90057 by F0 (MV) instruction. After the<br>time is set, DT90058 is cleared to 0. (Cannot<br>be performed with any instruction other than<br>F0 (MV) instruction.)<br> <br><Example><br>Set the time to 12:00:00 on the 5th day when<br>the X0 turns on.<br> <br> <br> <br>Note) If the values of DT90054 to DT90057<br>are changed with the programming tool<br>software, the time will be set when the new<br>values are written. Therefore, it is<br>unnecessary to write to DT90058.<br> <br>**When the correcting times less than 30**<br>**seconds**<br>By setting the lowest bit of DT90058 to 1, the<br>value will be moved up or down and become<br>exactly 0 seconds. After the correction is<br>completed, DT90058 is cleared to 0.<br> <br>Example:<br>Correct to 0 seconds with X0: on<br> <br>At the time of coorection, if between 0 and 29<br>seconds, it will be moved down, and if<br>between 30 and 59 seconds, it will be moved<br>up.<br>In the example above, if the time was 5<br>minutes 29 seconds, it will become 5 minutes<br>0 seconds;and, if the time was 5 minutes 35<br>seconds, it will become 6 minutes 0 seconds.<br>|<br>A||
|**DT90059**|**Communication error**<br>**code**|<br>Error code is sotred here when a<br>communication error occurs.|N/A||

15-26

<!-- page: 289 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90060**|**Step ladder process**<br>**(0 to 15)**|Indicates the startup condition of the step<br>ladder process. When the process starts up,<br>the bit corresponding to the process number<br>turns on.<br> <br>Monitor using binary display.<br> <br> <br> <br>Note) A programming tool software can be<br>used to write data.|<br>A|<br>A <br>Note)|
|**DT90061**|<br>**Step ladder process**<br>**(16 to 31)**||||
|**DT90062**|<br>**Step ladder process**<br>**(32 to 47)**||||
|**DT90063**|<br>**Step ladder process**<br>**(48 to 63)**||||
|**DT90064**|<br>**Step ladder process**<br>**(64 to 79)**||||
|**DT90065**|<br>**Step ladder process**<br>**(80 to 95)**||||
|**DT90066**|<br>**Step ladder process**<br>**(96 to 111)**||||
|**DT90067**|<br>**Step ladder process**<br>**(112 to 127)**||||
|**DT90068**|<br>**Step ladder process**<br>**(128 to 143)**||||
|**DT90069**|<br>**Step ladder process**<br>**(144 to 159)**||||
|**DT90070**|<br>**Step ladder process**<br>**(160 to 175)**||||
|**DT90071**|<br>**Step ladder process**<br>**(176 to 191)**||||
|**DT90072**|<br>**Step ladder process**<br>**(192 to 207)**||||
|**DT90073**|<br>**Step ladder process**<br>**(208 to 223)**||||
|**DT90074**|<br>**Step ladder process**<br>**(224 to 239)**||||
|**DT90075**|<br>**Step ladder process**<br>**(240 to 255)**||||
|**DT90076**|<br>**Step ladder process**<br>**(256 to 271)**||||
|**DT90077**|<br>**Step ladder process**<br>**(272 to 287)**||||
|**DT90078**|<br>**Step ladder process**<br>**(288 to 303)**||||
|**DT90079**|<br>**Step ladder process**<br>**(304 to 319)**||||
|**DT90080**|<br>**Step ladder process**<br>**(320 to 335)**||||
|**DT90081**|<br>**Step ladder process**<br>**(336 to 351)**||||

15-27

<!-- page: 290 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90082**|**Step ladder process**<br>**(352 to 367)**|Indicates the startup condition of the step<br>ladder process. When the process starts up,<br>the bit corresponding to the process number<br>turns on .<br> <br>Monitor using binary display.<br> <br> <br> <br>Note) A programming tool software can be<br>used to write data.|<br>A|<br>A <br>Note)|
|**DT90083**|<br>**Step ladder process**<br>**(368 to 383)**||||
|**DT90084**|<br>**Step ladder process**<br>**(384 to 399)**||||
|**DT90085**|<br>**Step ladder process**<br>**(400 to 415)**||||
|**DT90086**|<br>**Step ladder process**<br>**(416 to 431)**||||
|**DT90087**|<br>**Step ladder process**<br>**(432 to 447)**||||
|**DT90088**|<br>**Step ladder process**<br>**(448 to 463)**||||
|**DT90089**|<br>**Step ladder process**<br>**(464 to 479)**||||
|**DT90090**|<br>**Step ladder process**<br>**(480 to 495)**||||
|**DT90091**|<br>**Step ladder process**<br>**(496 to 511)**||||
|**DT90092**|<br>**Step ladder process**<br>**(512 to 527)**||||
|**DT90093**|<br>**Step ladder process**<br>**(528 to 543)**||||
|**DT90094**|<br>**Step ladder process**<br>**(544 to 559)**||||
|**DT90095**|<br>**Step ladder process**<br>**(560 to 575)**||||
|**DT90096**|<br>**Step ladder process**<br>**(576 to 591)**||||
|**DT90097**|<br>**Step ladder process**<br>**(592 to 607)**||||

15-28

<!-- page: 291 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90098**|**Step ladder process**<br>**(608 to 623)**|Indicates the startup condition of the step<br>ladder process. When the process starts up,<br>the bit corresponding to the process number<br>turns on.<br> <br>Monitor using binary display<br> <br> <br> <br>A programming tool software can be used to<br>write data.|<br>A||
|**DT90099**|<br>**Step ladder process**<br>**(624 to 639)**||||
|**DT90100**|<br>**Step ladder process**<br>**(640 to 655)**||||
|**DT90101**|<br>**Step ladder process**<br>**(656 to 671)**||||
|**DT90102**|<br>**Step ladder process**<br>**(672 to 687)**||||
|**DT90103**|<br>**Step ladder process**<br>**(688 to 703)**||||
|**DT90104**|<br>**Step ladder process**<br>**(704 to 719)**||||
|**DT90105**|<br>**Step ladder process**<br>**(720 to 735)**||||
|**DT90106**|<br>**Step ladder process**<br>**(736 to 751)**||||
|**DT90107**|<br>**Step ladder process**<br>**(752 to 767)**||||
|**DT90108**|<br>**Step ladder process**<br>**(768 to 783)**||||
|**DT90109**|<br>**Step ladder process**<br>**(784 to 799)**||||
|**DT90110**|<br>**Step ladder process**<br>**(800 to 815)**||||
|**DT90111**|<br>**Step ladder process**<br>**(816 to 831)**||||
|**DT90112**|<br>**Step ladder process**<br>**(832 to 847)**||||
|**DT90113**|<br>**Step ladder process**<br>**(848 to 863)**||||
|**DT90114**|<br>**Step ladder process**<br>**(864 to 879)**||||
|**DT90115**|<br>**Step ladder process**<br>**(880 to 895)**||||
|**DT90116**|<br>**Step ladder process**<br>**(896 to 911)**||||
|**DT90117**|<br>**Step ladder process**<br>**(912 to 927)**||||
|**DT90118**|<br>**Step ladder process**<br>**(928 to 943)**||||
|**DT90119**|<br>**Step ladder process**<br>**(944 to 959)**||||
|**DT90120**|<br>**Step ladder process**<br>**(960 to 975)**||||
|**DT90121**|<br>**Step ladder process**<br>**(976 to 991)**||||
|**DT90122**|<br>**Step ladder process**<br>**(992 to 999)**<br>**(higher byte is not used.)**||||

15-29

<!-- page: 292 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90123**|**Not used**|-|<br>N/A||
|<br>**DT90124**|<br>**COM SEND/RECV**<br>**instruction end code**|<br>For details, refer to Programming Manual<br>(F145 and F146).|<br>N/A||
|**DT90125**|<br>**Not used**|<br>-|N/A||
|<br>**DT90126**|<br>**Forced ON/OFF**<br>**operating station**<br>**display**|<br>Used by the system|<br>N/A||
|**DT90127**<br>**to**<br>**DT90139**|<br>**Not used**|-|N/A||
|<br>**DT90140**|**MEWNET-W0**<br>**PC(PLC) link 0 status**|The number of times the receiving operation<br>is performed.|A|N/A|
|**DT90141**||<br>The current interval between two receiving<br>operations: value in the register x 2.5ms|||
|**DT90142**||<br>The minimum inerval between two receiving<br>operations: value in the register x 2.5ms|||
|**DT90143**||<br>The maximum interval between two receiving<br>operations: value in the register x 2.5ms|||
|**DT90144**||<br>The number of times the sending operation is<br>performed.|||
|**DT90145**||<br>The current interval between two sending<br>operations: value in the register x 2.5ms|||
|**DT90146**||<br>The minimum interval between two sending<br>operations: value in the register x 2.5ms|||
|**DT90147**||<br>The maximum interval between two sending<br>operations: value in the register x 2.5ms|||
|**DT90148**|**MEWNET-W0**<br>**PC(PLC) link 1 status**|<br>The number of times the receiving operation<br>is performed.|A|N/A|
|**DT90149**||<br>The current interval between two receiving<br>operations: value in the register x 2.5ms|||
|**DT90150**||<br>The minimum inerval between two receiving<br>operations: value in the register x 2.5ms|||
|**DT90151**||<br>The maximum interval between two receiving<br>operations: value in the register x 2.5ms|||
|**DT90152**||<br>The number of times the sending operation is<br>performed.|||
|**DT90153**||<br>The current interval between two sending<br>operations: value in the register x 2.5ms|||
|**DT90154**||<br>The minimum interval between two sending<br>operations: value in the register x 2.5ms|||
|**DT90155**||<br>The maximum interval between two sending<br>operations: value in the register x 2.5ms|||
|**DT90156**|**MEWNET-W0**<br>**PC(PLC) link 0 status**|<br>Area used for measurement of receiving<br>interval.|A|N/A|
|**DT90157**||<br>Area used for measurement of sending<br>interval.|||

15-30

<!-- page: 293 -->
|Address|Name|Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|
|**DT90158**|**MEWNET-W0**<br>**PC(PLC) link 1 status**|Area used for measurement of receiving<br>interval.|<br>A|<br>N/A|
|**DT90159**||<br>Area used for measurement of sending<br>interval.|||
|**DT90160**|**MEWNET-W0**<br>**PC(PLC) link 0 unit No.**|<br>Stores the unit No. of PC(PLC) link 0.|A|N/A|
|**DT90161**|<br>**MEWNET-W0**<br>**PC(PLC) link 0 error**<br>**flag**|Stores the error contents of PC(PLC) link 0.|A|N/A|
|**DT90162**<br>**to**<br>**DT90169**|<br>**Not used**|-|N/A||
|<br>**DT90170**|**MEWNET-W0**<br>**PC(PLC) link 0 status**|Duplicated destination for PC(PLC) inter-link<br>address|A|N/A|
|**DT90171**||<br>Counts how many times a token is lost.|||
|<br>**DT90172**||<br>Counts how many times two or more tokens<br>are detected.|||
|**DT90173**||<br>Counts how many times a signal is lost.|||
|<br>**DT90174**||<br>No. of times underfined commands have<br>been received.|||
|**DT90175**||<br>No. of times sum check errors have occurred<br>during reception.|||
|**DT90176**||<br>No. of times format errors have occurred in<br>received data.|||
|**DT90177**||<br>No. of times transmission errors have<br>occurred.|||
|**DT90178**||<br>No. of times procedural errors have occurred.|||
|<br>**DT90179**||<br>No. of times overlapping parent units have<br>occurred.|||
|**DT90180**<br>**to**<br>**DT90189**|**Not used**|<br>-|N/A||
|<br>**DT90190**|**Not used**|-|N/A||
|<br>**DT90191**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90192**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90193**|<br>**Not used**|<br>-|<br>N/A||
|<br>**DT90194**<br>**to**<br>**DT90218**|<br>**Not used**|<br>-|<br>N/A||

15-31

<!-- page: 294 -->
|Address|Name||Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|---|
|**DT90219**|**Unit No. (Station No.)**<br>**selection for DT90220 to**<br>**DT90251**||0: Unit No. (Station No.) 1 to 8,<br>1: Unit No. (Station No.) 9 to 16|<br>A||
|**DT90220**|<br>**PC(PLC)**<br>**link**<br>**Unit**<br>** (station)**<br>**No. 1 or 9**|**System regis-**<br>**ter 40 and 41**|The contents of the system register settings<br>partaining to the PLC inter-link function for<br>the various unit numbers are stored as<br>shown below.<br> <br><Example><br>When DT90219 is 0<br> <br> <br> <br>• When the system register 46 in the home<br>unit is in the standard setting, the values in<br>the home unit are copied in the system<br>registers 46 and 47.<br>When the system register 46 in the home<br>unit is in the reverse setting, the registers<br>40 to 45 and 47 corresponding to the<br>home unit mentioned in the left column will<br>be changed to 50 to 55 and 57, and the<br>system register 46 will be set as it is.<br>Also, the system registers 40 to 45<br>corresponding to other units will be<br>changed to the values which the received<br>values are corrected, and the registers 46<br>and 57 in the home unit are set for the<br>registers 46 and 47.|A|N/A|
|**DT90221**||<br>**System regis-**<br>**ter 42 and 43**||||
|**DT90222**||<br>**System regis-**<br>**ter 44 and 45**||||
|**DT90223**||<br>**System regis-**<br>**ter 46 and 47**||||
|**DT90224**|**PC(PLC)**<br>**link**<br>**Unit**<br>**(station)**<br>**No. 2 or 10**|<br>**System regis-**<br>**ter 40 and 41**||||
|**DT90225**||<br>**System regis-**<br>**ter 42 and 43**||||
|**DT90226**||<br>**System regis-**<br>**ter 44 and 45**||||
|**DT90227**||<br>**System regis-**<br>**ter 46 and 47**||||
|**DT90228**|**PC(PLC)**<br>**link**<br>**Unit**<br>**(station)**<br>**No. 3 or 11**|<br>**System regis-**<br>**ter 40 and 41**||||
|**DT90229**||<br>**System regis-**<br>**ter 42 and 43**||||
|**DT90230**||<br>**System regis-**<br>**ter 44 and 45**||||
|**DT90231**||<br>**System regis-**<br>**ter 46 and 47**||||
|**DT90232**|**PC(PLC)**<br>**link**<br>**Unit**<br>**(station)**<br>**No. 4 or 12**|<br>**System regis-**<br>**ter 40 and 41**||||
|**DT90233**||<br>**System regis-**<br>**ter 42 and 43**||||
|**DT90234**||<br>**System regis-**<br>**ter 44 and 45**||||
|**DT90235**||<br>**System regis-**<br>**ter 46 and 47**||||
|**DT90236**|**PC(PLC)**<br>**link**<br>**Unit**<br>**(station)**<br>**No. 5 or 13**|<br>**System regis-**<br>**ter 40 and 41**||||
|**DT90237**||<br>**System regis-**<br>**ter 42 and 43**||||
|**DT90238**||<br>**System regis-**<br>**ter 44 and 45**||||
|**DT90239**||<br>**System regis-**<br>**ter 46 and 47**||||

15-32

<!-- page: 295 -->
|Address|Name||Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|---|
|**DT90240**|**PC(PLC)**<br>**link**<br>**Unit**<br>**(station)**<br>**No. 6 or 14**|**System regis-**<br>**ter 40 and 41**|The contents of the system register<br>settings partaining to the PLC inter-link<br>function for the various unit numbers are<br>stored as shown below.<br> <br><Example> when DT90219 is 0.<br> <br> <br>• When the system register 46 in the<br>home unit is in the standard setting, the<br>values in the home unit are copied in<br>the system registers 46 and 47.<br>When the system register 46 in the<br>home unit is in the reverse setting, the<br>registers 40 to 45 and 47<br>corresponding to the home unit<br>mentioned in the left column will be<br>changed to 50 to 55 and 57, and the<br>system register 46 will be set as it is.<br>Also, the system registers 40 to 45<br>corresponding to other units will be<br>changed to the values which the<br>received values are corrected, and the<br>registers 46 and 57 in the home unit<br>are set for the registers 46 and 47.|<br>A|<br>N/A|
|**DT90241**||**System regis-**<br>**ter 42 and 43**||||
|**DT90242**||**System regis-**<br>**ter 44 and 45**||||
|**DT90243**||**System regis-**<br>**ter 46 and 47**||||
|**DT90244**|**PC(PLC)**<br>**link**<br>**Unit (sta-**<br>**tion) No. 7**<br>**or 15**|**System regis-**<br>**ter 40 and 41**||||
|**DT90245**||**System regis-**<br>**ter 42 and 43**||||
|**DT90246**||**System regis-**<br>**ter 44 and 45**||||
|**DT90247**||**System regis-**<br>**ter 46 and 47**||||
|**DT90248**|**PC(PLC)**<br>**link**<br>**Unit (sta-**<br>**tion) No. 8**<br>**or 16**|**System regis-**<br>**ter 40 and 41**||||
|**DT90249**||**System regis-**<br>**ter 42 and 43**||||
|**DT90250**||**System regis-**<br>**ter 44 and 45**||||
|**DT90251**||**System regis-**<br>**ter 46 and 47**||||
|**DT90252**|**Not used**|||N/A||
|<br>**DT90253**|<br>**Not used**||<br>|||
|<br>**DT90254**|<br>**Not used**||<br>|||
|<br>**DT90255**|<br>**Not used**||<br>|||
|<br>**DT90256**|<br>**Not used**||<br>|N/A||

15-33

<!-- page: 296 -->
|Address|Name|||Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|---|---|
|**DT90300**|**Elapsed**<br>**value**<br>**area**|**Lower words**|**HSC-CH0**|Counting area for input (X0) or<br>(X0, X1) of the main unit.|<br>A|<br>A Note)|
|**DT90301**||**Higher words**|||A|A Note)|
|**DT90302**|**Target**<br>**value**<br>**area**|**Lower words**||The target value is set when<br>instructions F166 (HC1S) and<br>F167 (HC1R) are executed.|A|A Note)|
|**DT90303**||**Higher words**|||A|A Note)|
|**DT90304**|**Elapsed**<br>**value**<br>**area**|**Lower words**|**HSC-CH1**|Counting area for input (X1) of<br>the main unit.|A|A Note)|
|**DT90305**||**Higher words**|||A|A Note)|
|**DT90306**|**Target**<br>**value**<br>**area**|**Lower words**||The target value is set when<br>instructions F166 (HC1S) and<br>F167 (HC1R) are executed.|A|A Note)|
|**DT90307**||**Higher words**|||A|A Note)|
|**DT90308**|**Elapsed**<br>**value**<br>**area**|**Lower words**|**HSC-CH2**|Counting area for input (X2) or<br>(X2, X3) of the main unit.|A|A Note)|
|**DT90309**||**Higher words**|||A|A Note)|
|**DT90310**|**Target**<br>**value**<br>**area**|**Lower words**||The target value is set when<br>instructions F166 (HC1S) and<br>F167 (HC1R) are executed.|A|A Note)|
|**DT90311**||**Higher words**|||A|A Note)|
|**DT90312**|**Elapsed**<br>**value**<br>**area**|**Lower words**|**HSC-CH3**|Counting area for input (X3) of<br>the main unit.|A|A Note)|
|**DT90313**||**Higher words**|||A|A Note)|
|**DT90314**|**Target**<br>**value**<br>**area**|**Lower words**||The target value is set when<br>instructions F166 (HC1S) and<br>F167 (HC1R) are executed.|A|A Note)|
|**DT90315**||**Higher words**|||A|A Note)|
|**DT90316**|**Elapsed**<br>**value**<br>**area**|**Lower words**|**HSC-CH4**|Counting area for input (X4) or<br>(X4, X5) of the main unit.|A|A Note)|
|**DT90317**||**Higher words**|||A|A Note)|
|**DT90318**|**Target**<br>**value**<br>**area**|**Lower words**||The target value is set when<br>instructions F166 (HC1S) and<br>F167 (HC1R) are executed.|A|A Note)|
|**DT90319**||**Higher words**|||A|A Note)|

Note) Writing in the elapsed value area is available by F1 (DMV) instruction only.
Writing in the target value area is available by F166 (HC1S) and F167 (HC1R) instructions only.

15-34

<!-- page: 297 -->
|Address|Name|||Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|---|---|
|**DT90320**|**Elapsed**<br>**value**<br>**area**|**Lower words**|**HSC-CH5**|Counting area for input (X5) of<br>the main unit.<br>|<br>A|<br>A <br>Note1) <br>|
|**DT90321**||**Higher words**|||A|<br>A <br>Note1) <br>|
|**DT90322**|**Target**<br>**value**<br>**area**<br>|**Lower words**||The target value is set when<br>instructions F166 (HC1S) and<br>F167 (HC1R) are executed.<br>|A|<br>A <br>Note1) <br>|
|**DT90323**<br>||**Higher words**<br>|||A <br>|<br>A <br>Note1) <br>|
|**DT90324**<br>|**Not used**<br>||||N/A|<br>N/A|
|<br>**DT90325**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90326**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90327**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90328**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90329**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90330**<br>|<br>**Not used**<br>|||<br>|<br>N/A||
|<br>**DT90331**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90332**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90333**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90334**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90335**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90336**<br>|<br>**Not used**<br>|||<br>|<br>N/A||
|<br>**DT90337**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90338**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90339**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90340**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90341**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90342**<br>|<br>**Not used**<br>|||<br>|<br>N/A||
|<br>**DT90343**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90344**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90345**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90346**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90347**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90348**<br>|<br>**Not used**<br>|||<br>|<br>N/A||
|<br>**DT90349**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90350**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90351**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90352**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90353**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90354**<br>|<br>**Not used**<br>|||<br>|<br>N/A||
|<br>**DT90355**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90356**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90357**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90358**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90359**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90360**<br>|<br>**Not used**<br>|||<br>|<br>N/A||
|<br>**DT90361**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90362**<br>|<br>**Not used**<br>|||<br> <br>|<br>N/A<br>||
|<br>**DT90363**|<br>**Not used**|||<br>|<br>N/A||

Note1) Writing in the elapsed value area is available by F1 (DMV) instruction only.

Writing in the target value area is available by F166 (HC1S) and F167 (HC1R) instructions only.

15-35

<!-- page: 298 -->
|Address|Name||Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|---|
|**DT90370**|**Control flag monitor**<br>**area**|**HSC-CH0**|When HSC control is executed by<br>F0 (MV)S, DT90052 instruction,<br>the setting value for the target CH<br>is stored in each CH.|<br>A|<br>N/A|
|<br>**DT90371**||<br>**HSC-CH1**||<br>A|<br>N/A|
|<br>**DT90372**||<br>**HSC-CH2**||<br>A|<br>N/A|
|<br>**DT90373**||<br>**HSC-CH3**||<br>A|<br>N/A|
|<br>**DT90374**||<br>**HSC-CH4**||<br>A|<br>N/A|
|<br>**DT90375**||<br>**HSC-CH5**||<br>A|<br>N/A|
|<br>**DT90376**|<br>**Not used**||-|<br>N/A||
|<br>**DT90377**|<br>**Not used**||<br>-|<br>N/A||
|<br>**DT90378**|<br>**Not used**||<br>-|<br>N/A||
|<br>**DT90379**|<br>**Not used**||<br>-|<br>N/A||
|<br>**DT90380**|<br>**Control flag monitor**<br>**area (Transistor**<br>**output type only)**|**PLS-CH0**|<br>When pulse output control is<br>executed by F0 (MV)S, DT90052<br>instruction, the setting value for the<br>target CH is stored in each CH.|<br>A|<br>N/A|
|<br>**DT90381**||<br>**PLS-CH1**||<br>A|<br>N/A|
|<br>**DT90382**||<br>**PLS-CH2**||<br>A|<br>N/A|
|<br>**DT90383**||<br>**PLS-CH3**||<br>A|<br>N/A|
|<br>**DT90384**|<br>**Not used**||-|<br>N/A||
|<br>**DT90385**|<br>**Not used**||<br>-|<br>N/A||
|<br>**DT90386**|<br>**Not used**||<br>-|<br>N/A||
|<br>**DT90387**|<br>**Not used**||<br>-|<br>N/A||
|<br>**DT90388**|<br>**Not used**||<br>-|<br>N/A||
|<br>**DT90389**|<br>**Not used**||<br>-|<br>N/A||

15-36

<!-- page: 299 -->
|Address|Name|||Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|---|---|
|**DT90400**|**Elapsed value**<br>**area**|**Lower words**|**PLS-**<br>**CH0**|Available for the transistor<br>output type only.<br>Note) When controlling the<br>pulse output CH by<br>F166(HC1S), F167(HC1R)<br>instructions, the target<br>value is stored.<br>The target value for match<br>ON/OFF is stored.<br>|<br>A||
|**DT90401**||**Higher words**|||A||
|**DT90402**|**Target value**<br>**area**|**Lower words**|||A|N/A|
|**DT90403**||**Higher words**|||A|N/A|
|**DT90404**|**Target value**<br>**area for match**<br>**ON/OFF**<br>|**Lower words**|||A|N/A|
|**DT90405**||**Higher words**|||A|N/A|
|**DT90406**|<br>**Corrected**<br>**speed of initial**<br>**speed**<br>|**Lower words**||The initial speed of the<br>calculated result is stored.<br>|A|N/A|
|**DT90407**|<br>**Deceleration**<br>**minimum**<br>**speed**|||The minimum speed for the<br>change of speed.|A|N/A|
|**DT90408**|<br>**Acceleration**<br>**forbidden area**<br>**starting**<br>**position**|**Lower words**||If the elapsed value corsses<br>over this position when<br>changing the speed,<br>acceleration cannot be<br>performed.|A|N/A|
|**DT90409**||**Higher words**|||A|N/A|
|**DT90410**|**Elapsed value**<br>**area**|**Lower words**|**PLS-**<br>**CH1**|<br>Available for the transistor<br>output type only.<br>Note) When controlling the<br>pulse output CH by<br>F166(HC1S), F167(HC1R)<br>instructions, the target<br>value is stored.<br>The target value for match<br>ON/OFF is stored.<br>|A||
|**DT90411**||**Higher words**|||A||
|**DT90412**|**Target value**<br>**area**|**Lower words**|||A|N/A|
|**DT90413**||**Higher words**|||A|N/A|
|**DT90414**|**Target value**<br>**area for match**<br>**ON/OFF**<br>|**Lower words**|||A|N/A|
|**DT90415**||**Higher words**|||A|N/A|
|**DT90416**|<br>**Corrected**<br>**speed of initial**<br>**speed**<br>|**Lower words**||The initial speed of the<br>calculated result is stored.<br>|A|N/A|
|**DT90417**|<br>**Deceleration**<br>**minimum**<br>**speed**|||The minimum speed for the<br>change of speed.|A|N/A|
|**DT90418**|<br>**Acceleration**<br>**forbidden area**<br>**starting**<br>**position**|**Lower words**||If the elapsed value corsses<br>over this position when<br>changing the speed,<br>acceleration cannot be<br>performed.|A|N/A|
|**DT90419**||**Higher words**|||A|N/A|

15-37

<!-- page: 300 -->
|Address|Name|||Description|Read-<br>ing|Writ-<br>ing|
|---|---|---|---|---|---|---|
|**DT90420**|**Elapsed value**<br>**area**|**Lower words**|**PLS-**<br>**CH2**|Available for the transistor<br>output type only.<br>Note) When controlling the<br>pulse output CH by<br>F166(HC1S), F167(HC1R)<br>instructions, the target<br>value is stored.<br>The target value for match<br>ON/OFF is stored.<br>|<br>A||
|**DT90421**||**Higher words**|||A||
|**DT90422**|**Target value**<br>**area**|**Lower words**|||A|N/A|
|**DT90423**||**Higher words**|||A|N/A|
|**DT90424**|**Target value**<br>**area for match**<br>**ON/OFF**<br>|**Lower words**|||A|N/A|
|**DT90425**||**Higher words**|||A|N/A|
|**DT90426**|<br>**Corrected**<br>**speed of initial**<br>**speed**<br>|**Lower words**||The initial speed of the<br>calculated result is stored.<br>|A|N/A|
|**DT90427**|<br>**Deceleration**<br>**minimum**<br>**speed**|||The minimum speed for the<br>change of speed.|A|N/A|
|**DT90428**|<br>**Acceleration**<br>**forbidden area**<br>**starting**<br>**position**|**Lower words**||If the elapsed value corsses<br>over this position when<br>changing the speed,<br>acceleration cannot be<br>performed.|A|N/A|
|**DT90429**||**Higher words**|||A|N/A|
|**DT90430**|**Elapsed value**<br>**area**|**Lower words**|**PLS-**<br>**CH3**|<br>Available for the transistor<br>output type only.<br>Note) When controlling the<br>pulse output CH by<br>F166(HC1S), F167(HC1R)<br>instructions, the target<br>value is stored.<br>The target value for match<br>ON/OFF is stored.<br>|A||
|**DT90431**||**Higher words**|||A||
|**DT90432**|**Target value**<br>**area**|**Lower words**|||A|N/A|
|**DT90433**||**Higher words**|||A|N/A|
|**DT90434**|**Target value**<br>**area for match**<br>**ON/OFF**<br>|**Lower words**|||A|N/A|
|**DT90435**||**Higher words**|||A|N/A|
|**DT90436**|<br>**Corrected**<br>**speed of initial**<br>**speed**<br>|**Lower words**||The initial speed of the<br>calculated result is stored.<br>|A|N/A|
|**DT90437**|<br>**Deceleration**<br>**minimum**<br>**speed**|||The minimum speed for the<br>change of speed.|A|N/A|
|**DT90438**|<br>**Acceleration**<br>**forbidden area**<br>**starting**<br>**position**|**Lower words**||If the elapsed value corsses<br>over this position when<br>changing the speed,<br>acceleration cannot be<br>performed.|A|N/A|
|**DT90439**||**Higher words**|||A|N/A|

15-38

<!-- page: 301 -->
### **15.2 Table of Basic Instructions**

|Name|Boolean|Symbol|Description|Steps *3|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|
|**Sequence basic instructions**<br> <br>|||||||||||
|<br>**Start**<br> <br>|<br>**ST**|<br>|Begins a logic operation with a Form A<br>(normally open) contact.<br>|1 <br>(2)|||||||
|<br>**Start Not**<br> <br>|**ST/**|<br>|<br>Begins a logic operation with a Form B<br>(normally closed) contact.<br>|<br>1 <br>(2)|||||||
|<br>**Out**<br> <br>|**OT**|<br>|<br>Outputs the operated result to the specified<br>output.<br>|<br>1 <br>(2)|||||||
|<br>**Not**<br> <br>|**/ **|<br>|<br>Inverts the operated result up to this<br>instruction.<br>|<br>1|||||||
|<br>**AND**<br> <br>|**AN**||<br>Connects a Form A (normally open) contact<br>serially.<br>|1 <br>(2)|||||||
|<br>**AND Not**<br> <br>|**AN/**|<br>|<br>Connects a Form B (normally closed) contact<br>serially.<br>|<br>1 <br>(2)|||||||
|<br>**OR**<br> <br>|**OR**|<br>|<br>Connects a Form A (normally open) contact<br>in parallel.<br>|<br>1 <br>(2)|||||||
|<br>**OR Not**<br> <br>|**OR/**|<br>|<br>Connects a Form B (normally closed) contact<br>in parallel.<br>|<br>1 <br>(2)|||||||
|<br>**Leading**<br>**edge**<br>**start**<br>|**ST**↑|<br>|<br>Begins a logic operation only for one scan<br>when the leading edge of the trigger is<br>detected.<br>|<br>2|||*2<br>||||
|<br>**Trailing**<br>**edge**<br>**start**<br>|**ST**↓||<br>Begins a logic operation only for one scan<br>when the trailing edge of the trigger is<br>detected.<br>|2|||<br>*2<br>||||
|<br>**Leading**<br>**edge**<br>**AND**<br>|**AN**↑||<br>Connects a Form A (normally open) contact<br>serially only for one scan when the leading<br>edge of the trigger is detected.<br>|2|||<br>*2<br>||||
|<br>**Trailing**<br>**edge**<br>**AND**<br>|**AN**↓||<br>Connects a Form A (normally open) contact<br>serially only for one scan when the trailing<br>edge of the trigger is detected.<br>|2|||<br>*2<br>||||
|<br>**Leading**<br>**edge OR**<br> <br>|**OR**↑||<br>Connects a Form A (normally open) contact<br>in parallel only for one scan when the leading<br>edge of the trigger is detected.<br>|2|||<br>*2<br>||||
|<br>**Trailing**<br>**edge OR**<br> <br>|**OR**↓||<br>Connects a Form A (normally open) contact<br>in parallel only for one scan when the trailing<br>edge of the trigger is detected.<br>|2|||<br>*2<br>||||
|<br>**Leading**<br>**edge out**<br> <br>|**OT**↑||<br>Outputs the operated result to the specified<br>output only for one scan when leading edge<br>of the trigger is detected. (for pulse relay)<br>|2|||<br>||||
|<br>**Trailing**<br>**edge out**<br> <br>|**OT**↓ <br>||<br>Outputs the operated result to the specified<br>output only for one scan when trailing edge of<br>the trigger is detected. (for pulse relay)<br>|2|||||||
|<br>**Alterna-**<br>**tive out**|**ALT**<br>||<br>Inverts the output condition (on/off) each time<br>the leading edge of the trigger is detected.<br>|3|||||||
|<br>**AND**<br>**stack**|<br>**ANS**<br>|<br>|Connects the multiple instruction blocks<br>serially.<br>|1|||||||
|**OR stack**<br>|**ORS**<br>|<br>|Connects the multiple instruction blocks in<br>parallel.|1|||||||

: Available,  : Not available, : Not available partially
*1) The type of the devices that can be specified depends on the models.
*2) This instruction is available for FP-X Ver. 2.0 or later, and FPΣ Ver. 3.10 or later.
*3) In the FP2/FP2SH/10SH, when using X1280, Y1280, R1120 (special internal relay included), L1280, T256, C256 or
anything beyond for the ST, ST/, OT, AN, AN/, OR and OR/ instructions, the number of steps is shown in parentheses.
Also, in the FP2/FP2SH/FP10SH, when a relay number has an index modifier, the number of steps is shown in
parentheses. For the FPΣ and FP-X, the number of steps varies according to the relay number to be used.

15-39

<!-- page: 302 -->
|Name|Boolean|Symbol|Description|Steps *5 *6|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|
|**Push stack**|**PSHS**||Stores the operated result up to this<br>instruction. *2<br>|1|||||||
|**Read stack**|**RDS**||Reads the operated result stored by<br>the PSHS instruction. *2<br>|1|||||||
|**Pop stack**<br>|**POPS**<br>||<br>Reads and clears the operated result<br>stored by the PSHS instruction<br>|1|||||||
|<br>**Leading edge**<br>**differential**|<br>**DF**||Turns on the contact for only one<br>scan when the leading edge of the<br>trigger is detected.<br>|1|||||||
|**Trailing edge**<br>**differential**|**DF/**<br>||<br>Turns on the contact for only one<br>scan when the trailing edge of the<br>trigger is detected.<br>|1|||||||
|**Leading edge**<br>**differential**<br>**(initial execution**<br>**type)**|**DFI**||<br>Turns on the contact for only one<br>scan when the leading edge of the<br>trigger is detected. The leading edge<br>detection is possible on the first scan.<br>|1|||||||
|<br>**Set**<br>|**SET**<br>||Output is set to and held at on.<br>|3|||||||
|**Reset**<br>|**RST**|<br>|Output is set to and held at off.<br> <br>|3|||||||
|<br>**Keep**|**KP**|<br> <br>|Outputs at set trigger and holds until<br>reset trigger turns on.|1 <br>(2)|||||||
|**No operation**|**NOP**||No operation.|1|||||||
|**Basic function instructions**<br>|||||||||||
|<br>**On-delay timer**<br> <br> <br>|<br>**TML**||After set value “n” x 0.001 seconds,<br>timer contact “a” is set to on.<br>|3 <br>(4)||||||*3|
|<br>**On-delay timer**<br> <br> <br>|**TMR**||After set value “n” x 0.01 seconds,<br>timer contact “a” is set to on.<br>|<br>3 <br>(4)||||||<br>*3|
|<br>**On-delay timer**<br> <br> <br>|**TMX**||<br>After set value “n” x 0.1 seconds,<br>timer contact “a” is set to on.<br>|<br>3 <br>(4)||||||<br>*3|
|<br>**On-delay timer**<br> <br> <br>|**TMY**||After set value “n” x 1 second, timer<br>contact “a” is set to on.<br>|<br>4 <br>(5)||||||<br>*3|
|**Auxiliary timer**<br>**(16-bit)**|**F137**<br>**(STMR)**||<br>After set value “S” x 0.01 seconds,<br>the specified output and R900D are<br>set to on.<br>|<br>5||||||<br>|
|**Auxiliary timer**<br>**(32-bit)**|**F183**<br>**(DSTM)**||<br> <br>After set value “S” x 0.01 seconds,<br>the specified output and R900D are<br>set to on.<br>|7|||||||
|**Time constant**<br>**processing**|**F182**||<br> <br>Executes the filter processing for the<br>specified input.<br>|9|||||||
|<br>**Counter**<br> <br>|**CT**||<br>Decrements from the preset value “n”|3 <br>(4)||||||*3|

: Available,  : Not available, : Not available partially
*1) The type of the devices that can be specified depends on the models.
*2) The allowable number of using the PSHS and RDS instruction depends on the models.
*3) For FP2SH, FP10SH and FP-X Ver2.0 or later, any device can be set for the setting value of counter or timer instruction.
*4) This instruction is available for FP-X Ver. 2.0 or later.
*5) In the FP2/FP2SH/FP10SH, when using Y1280, R1120 (special internal relay included), L1280 or anything beyond for the
KP instruction, the number of steps is shown in parentheses. Also, in the FP2/FP2SH/FP10SH, when a relay number has
an index modifier, the number of steps is shown in parentheses.
*6) In the FP2/FP2SH/FP10SH, when timer 256 or higher, or counter 255 or lower, is used, the number of steps is the number
in parentheses. Also, in the FP2/FP2SH/FP10SH, when a timer number or counter number has an index modifier, the
number of steps is the number in parentheses. For the FPΣ and FP-X, the number of steps varies according to the
specified timer number or counter number.

15-40

<!-- page: 303 -->
|Name|Boolean|Symbol|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|
|**UP/DOWN**<br>**counter**|**F118**<br>**(UDC)**||Increments or decrements from the<br>preset value “S” based on up/down<br>input.|5|||||||
|**Shift**<br>**register**|**SR**<br> <br>|<br>|Shifts one bit of 16-bit [word internal<br>relay (WR)] data to the left.|1 <br>(2)<br>*1|||||||
|**Left/right**<br>**shift**<br>**register**|**F119**<br>**(LRSR)**<br> <br>|<br>|Shifts one bit of 16-bit data range<br>specified by “D1” and “D2” to the left or<br>to the right.|5|||||||
|<br>**Control instructions**|||||||||||
|<br>**Master**<br>**control**<br>**relay**|<br>**MC**<br>||Starts the master control program.|2|||||||
|<br>**Master**<br>**control**<br>**relay end**|**MCE**<br> <br>||Ends the master control program.|2|||||||
|<br>**Jump**<br> <br> <br> <br> <br>**Label**|<br>**JP**<br> <br> <br> <br>**LBL**||The program jumps to the label<br>instruction and continues from there.|2 <br>(3)<br>*2<br> <br>1|||||||
|**Auxiliary**<br>**jump**<br> <br>**Label**|<br>**F19**<br>**(SJP)**<br> <br>**LBL**||The program jumps to the label<br>instruction specified by “S” and<br>continues from there.|<br>3 <br> <br>1|||||||
|<br>**Loop**<br> <br> <br>**Label**|<br>**LOOP**<br> <br> <br>**LBL**||The program jumps to the label<br>instruction and continues from there (the<br>number of jumps is set in “S”).|4 <br>(5)<br>*3<br> <br>1|||||||
|**Break**<br> <br>|**BRK**||Stops program execution when the<br>predetermined trigger turns on in the<br>TEST/RUN mode only.|<br>1|||||||

: Available,  : Not available, : Not available partially
*1) In the FP2/FP2SH/FP10SH, when internal relay WR240 or higher is used, the number of steps is the number in
parentheses. Also, in the FP2/FP2SH/FP10SH, when the specified internal relay number (word address) has an index
modifier, the number of steps is the number in parentheses.
*2) In the FP2/FP2SH/FP10SH, when the number “n” in a jump instruction has an index modifier, the number of steps
isthenumber in parentheses.
*3) In the FP2/FP2SH/FP10SH, when the number “n” in a loop instruction has an index modifier, the number of steps is the
number in parentheses.

15-41

<!-- page: 304 -->
|Name|Boolean|Symbol|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|
|**End**<br>|**ED**||The operation of program is ended.<br>Indicates the end of a main program.|1|||||||
|<br>**Conditional**<br>**end**|**CNDE**||<br>The operation of program is ended when<br>the trigger turns on.|1|||||||
|<br>**Eject**<br>|**EJECT**||<br>Adds page break for use when printing.|1|||||||
|<br>**Step ladder instructions**|||||||||||
|<br>**Start step**|<br>**SSTP**||The start of program “n” for process<br>control|3|||||||
|**Next step**|**NSTL**<br>||<br>Starts the specified process “n” and<br>clears the process currently started.<br>(Scan execution type)|3|||||||
|**Next step**|**NSTP**<br>||<br>Starts the specified process “n” and<br>clears the process currently started.<br>(Pulse execution type)|3|||||||
|**Clear step**|**CSTP**||<br>Resets the specified process “n”.|3|||||||
|**Clear multi-**<br>**ple steps**|**SCLR**|<br>|Resets multiple processes specified by<br>“n1” and “n2”.|5|*1||||||
|<br>**Step end**|**STPE**|<br>|<br>End of step ladder area|1|||||||
|<br>**Subroutine instructions**|||||||||||
|<br>**Subroutine**<br>**call**<br>|<br>**CALL**||When the trigger is on: Executes the<br>subroutine.<br>When the trigger is off: Not execute the<br>subroutine. The output in the<br>subroutine is maintained.|2 <br>(3)<br>*2|||||||
|**Output off**<br>**type**<br>**subroutine**<br>**call**|**FCAL**||<br>When the trigger is on: Executes the<br>subroutine.<br>When the trigger is off: Not execute the<br>subroutine. But, the output in<br>the subroutine is cleared.|4 <br>(5)<br>*2|||||||
|**Subroutine**<br>**entry**|**SUB**||<br>Indicates the start of the subroutine<br>program “n”.|1|||||||
|<br>**Subroutine**<br>**return**|**RET**||<br>Ends the subroutine program.|1|||||||
|<br>**Interrupt instructions**|||||||||||
|<br>**Interrupt**|<br>**INT**||Indicates the start of the interrupt program<br>“n”.|1|||||||
|**Interrupt**<br>**return**|**IRET**||<br>Ends the interrupt program.|1|||||||
|<br>**Interrupt**<br>**control**<br>|**ICTL**||Select interrupt enable/disable or clear in<br>“S1” and “S2” and execute.|5|||||||

: Available,  : Not available, : Not available partially
*1) Available for FP-e only.
*2) In the FP2/FP2SH/FP10SH, when the number “n” of a subroutine program has an index modifier, the number of steps is
the number in parentheses.

15-42

<!-- page: 305 -->
|Name|Boolean|Symbol|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|
|**Special setting instructions**|||||||||||
|<br>**Communica-**<br>**tion condi-**<br>**tions setting**|<br>**SYS1**|<br>|Change the communication conditions<br>for the COM port or tool port based on<br>the contents specified by the character<br>constant.|13|||*1||||
|**Password**<br>**setting**|||<br>Change the password specified by the<br>PLC based on the contents specified by<br>the character constant.||||*2 <br>||||
|**Interrupt**<br>**setting**<br>|||<br>Set the interrupt input based on the<br>contents specified by the character<br>constant.||||<br>||||
|<br>**PLC link time**<br>**setting**<br>|||<br>Set the system setting time when a PLC<br>link is used, based on the contents<br>specified by the character constant.||||||||
|<br>**MEWTOCOL-**<br>**COM**<br>**response**<br>**control**|||<br>Change the communication conditions of<br>the COM. port or tool port for<br>MEWTOCOL-COM based on the<br>contents specified by the character<br>constant.||||||||
|**High-speed**<br>**counter**<br>**operation**<br>**mode**<br>**changing**|||<br>Change the operation mode of the high-<br>speed counter, based on the contents<br>specified by the character constant.||||<br>*3||||
|<br>**System**<br>**registers**<br>**“No. 40 to**<br>**No. 47”**<br>**changing**<br>|**SYS2**||Change the setting value of the system<br>register for the PLC link function.|7|||||||

: Available,  : Not available, : Not available partially

*1) With FP-X Ver2.0 or later, and FPΣ Ver 3.10 or later, the baud rate can be selected from 300, 600 or 1200 bps.

*2) With FPΣ 32k type, the 8-digit password can be selected.

*3) With FPΣ 32k type and FP-X Ver1.10 or later, it can be used.

15-43

<!-- page: 306 -->
|Name|Boolean|Symbol|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|
|**Data compare instructions**|||||||||||
|<br>**16-bit**<br>**data**<br>**compare**<br>**(Start)**|<br>**ST=**|<br>|<br>Begins a logic operation by comparing two 16-<br>bit data in the comparative condition “S1=S2”.|5|||||||
|<br>**16-bit**<br>**data**<br>**compare**<br>**(Start)**|**ST<>**|<br>|<br> <br> <br>Begins a logic operation by comparing two 16-<br>bit data in the comparative condition “S1<S2”<br>or “S1>S2”.|5|||||||
|<br>**16-bit**<br>**data**<br>**compare**<br>**(Start)**|**ST>**||<br> <br>Begins a logic operation by comparing two 16-<br>bit data in the comparative condition “S1>S2”.|5|||||||
|<br>**16-bit**<br>**data**<br>**compare**<br>**(Start)**|**ST>=**|<br>|<br> <br> <br>Begins a logic operation by comparing two 16-<br>bit data in the comparative condition “S1>S2”<br>or “S1=S2”.|5|||||||
|<br>**16-bit**<br>**data**<br>**compare**<br>**(Start)**|**ST<**||<br> <br>Begins a logic operation by comparing two 16-<br>bit data in the comparative condition “S1<S2”.|5|||||||
|<br>**16-bit**<br>**data**<br>**compare**<br>**(Start)**|**ST<=**|<br>|<br> <br> <br>Begins a logic operation by comparing two 16-<br>bit data in the comparative condition “S1<S2”<br>or “S1=S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(AND)**|**AN=**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 16-bit data in the<br>comparative condition “S1=S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(AND)**|**AN<>**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 16-bit data in the<br>comparative condition “S1<S2” or “S1>S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(AND)**|**AN>**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 16-bit data in the<br>comparative condition “S1>S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(AND)**|**AN>=**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 16-bit data in the<br>comparative condition “S1>S2” or “S1=S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(AND)**|**AN<**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 16-bit data in the<br>comparative condition “S1<S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(AND)**|**AN<=**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 16-bit data in the<br>comparative condition “S1<S2” or “S1=S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**OR=**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 16-bit data in the<br>comparative condition “S1=S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**OR<>**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 16-bit data in the<br>comparative condition “S1<S2” or “S1>S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**OR>**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 16-bit data in the<br>comparative condition “S1>S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**OR>=**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 16-bit data in the<br>comparative condition “S1>S2” or “S1=S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**OR<**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 16-bit data in the<br>comparative condition “S1<S2”.|5|||||||
|**16-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**OR<=**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 16-bit data in the<br>comparative condition “S1<S2” or “S1=S2”.|5|||||||

: Available,  : Not available, : Not available partially

15-44

<!-- page: 307 -->
|Name|Boolean|Symbol|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|
|**32-bit**<br>**data**<br>**compare**<br>**(Start)**|**STD=**||<br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)=(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(Start)**|**STD<>**||<br> <br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)<(S2+1, S2)” or “(S1+1, S1)>(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(Start)**|**STD>**||<br> <br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)>(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(Start)**|**STD>=**||<br> <br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)>(S2+1, S2)” or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(Start)**|**STD<**||<br> <br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)<(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(Start)**|**STD<=**||<br> <br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)<(S2+1, S2)” or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(AND)**|**AND=**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)=(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(AND)**|**AND<>**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”<br>or “(S1+1, S1)>(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(AND)**|**AND>**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)>(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(AND)**|**AND>=**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)>(S2+1, S2)”<br>or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(AND)**|**AND<**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(AND)**|**AND<=**||<br> <br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”<br>or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORD=**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)=(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORD<>**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”<br>or “(S1+1, S1)>(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORD>**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)>(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORD>=**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)>(S2+1, S2)”<br>or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORD<**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”.<br>|9|||||||
|**32-bit**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORD<=**||<br> <br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”<br>or “(S1+1, S1)=(S2+1, S2)”.|9|||||||

: Available,  : Not available, : Not available partially

15-45

<!-- page: 308 -->
|Name|Boolean|Symbol|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(Start)**|**STF=**||Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)=(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(Start)**|**STF<>**||<br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)<(S2+1, S2)” or “(S1+1, S1)>(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(Start)**|**STF>**||<br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)>(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(Start)**|**STF>=**||<br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)>(S2+1, S2)” or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(Start)**|**STF<**||<br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)<(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(Start)**|**STF<=**||<br>Begins a logic operation by comparing two 32-<br>bit data in the comparative condition “(S1+1,<br>S1)<(S2+1, S2)” or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(AND)**|**ANF=**||<br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)=(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(AND)**|**ANF<>**||<br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”<br>or “(S1+1, S1)>(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(AND)**|**ANF>**||<br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)>(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(AND)**|**ANF>=**||<br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)>(S2+1, S2)”<br>or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(AND)**|**ANF<**||<br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(AND)**|**ANF<=**||<br>Connects a Form A (normally open) contact<br>serially by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”<br>or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORF=**||<br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)=(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORF<>**||<br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”<br>or “(S1+1, S1)>(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORF>**||<br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)>(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORF>=**||<br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)>(S2+1, S2)”<br>or “(S1+1, S1)=(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORF<**||<br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”.<br>|9|||*1||||
|**Floating**<br>**point**<br>**type real**<br>**number**<br>**data**<br>**compare**<br>**(OR)**<br>|**ORF<=**||<br>Connects a Form A (normally open) contact in<br>parallel by comparing two 32-bit data in the<br>comparative condition “(S1+1, S1)<(S2+1, S2)”<br>or “(S1+1, S1)=(S2+1, S2)”.|9|||*1||||

: Available,  : Not available, : Not available partially
*1) This instruction is available for FP-X V1.10 or later and FPΣ 32k type

15-46

<!-- page: 309 -->
### **15.3 Table of High-level Instructions**

The high-level instructions are expressed by the prefixes “F” or “P” with numbers. For most of the high-level
instructions, “F” and “P” types are available. The differences between the two types are explained as follows:

- Instructions with the prefix “F” are executed in every scan while its trigger is in the on.

- Instructions with the prefix “P” are executed only when the leading edge of its trigger is detected.
For the FP0/FP0R/FPΣ/FP-X, the P type high-level instructions are not available.

|Num-<br>ber|Name|Boo-<br>lean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Data transfer instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F0**<br>**P0**<br>|<br>**16-bit data**<br>**move**<br>|<br>**MV**<br>**PMV**<br>|S, D<br>|(S)→(D)<br>|5|||||||
|<br>**F1**<br>**P1**<br>|<br>**32-bit data**<br>**move**<br>|<br>**DMV**<br>**PDMV**<br>|S, D<br>|(S+1, S)→(D+1, D)<br>|7|||||||
|<br>**F2**<br>**P2**<br> <br>|<br>**16-bit data**<br>**invert and**<br>**move**<br>|<br>**MV**<br>**PMV/**<br>|S, D<br>|<br>(S)→(D)<br>|5|||||||
|<br>**F3**<br>**P3**<br> <br>|<br>**32-bit data**<br>**invert and**<br>**move**<br>|**DMV/**<br>**PDMV/**<br>|S, D<br>|<br>(S+1, S)→(D+1, D)<br>|7|||||||
|<br>**F4**<br>**P4**<br>|<br>**Reading of**<br>**head word**<br>**No. of the**<br>**specified slot**<br>|**GETS**<br>**PGETS**<br>|S, D<br>|The head word No. of the specified slot is<br>read.<br>|5|||||*1||
|**F5**<br>**P5**<br>|<br>**Bit data**<br>**move**<br>|**BTM**<br>**PBTM**<br>|S, n,<br>D <br>|The specified one bit in “S” is transferred to<br>the specified one bit in “D”. The bit is<br>specified by “n”.<br>|7|||||||
|**F6**<br>**P6**<br> <br>|**Hexadecimal**<br>**digit (4-bit)**<br>**data move**<br>|**DGT**<br>**PDGT**<br>|S, n, d<br>|<br>The specified one digit in “S” is transferred<br>to the specified one digit in “D”. The digit is<br>specified by “n”.<br>|7|||||||
|<br>**F7**<br>**P7**<br>|<br>**Two 16-bit**<br>**data move**<br>|**MV2**<br>**PMV2**<br>|S1,<br>S2, D<br>|<br>(S1)→(D),<br>(S2)→(D+1)<br>|7|||||||
|<br>**F8**<br>**P8**<br>|<br>**Two 32-bit**<br>**data move**<br>|<br>**DMV2**<br>**PDMV2**<br>|<br>S1,<br>S2, D<br>|<br>(S1+1, S1)→(D+1, D),<br>(S2+1, S2)→(D+3, D+2)<br>|11|||||||
|<br>**F10**<br>**P10**<br>|<br>**Block move**<br>|<br>**BKMV**<br>**PBKMV**<br>|<br>S1,<br>S2, D<br>|<br>The data between “S1” and “S2” is<br>transferred to the area starting at “D”.<br>|7|||||||
|<br>**F11**<br>**P11**<br>|**Block copy**<br>|<br>**COPY**<br>**PCOPY**<br>|<br>S, D1,<br>D2<br>|<br>The data of “S” is transferred to the all area<br>between “D1” and “D2”.<br>|7|||||||
|<br>**F12**<br>|**Data read**<br>**from EEP-**<br>**ROM**<br>|<br>**ICRD**<br>|<br>S1,<br>S2, D<br>|<br>The data stored in the expansion memory<br>of the EEP-ROM specified by “S1” and “S2”<br>are transferred to the area starting at “D”.<br>|11|*2||||||
|**P13**<br>|<br>**Data write to**<br>**EEP-ROM**<br>|**PICWT**<br>|S1,<br>S2, D<br>|<br>The data specified by “S1” and “S2” are<br>transferred to the EEP-ROM starting at “D”.<br>|11|*2||||||
|**F12**<br>|<br>**Data read**<br>**from F-ROM**<br>|**ICRD**<br>|<br>S1,<br>S2, D<br>|<br>The data stored in the expansion memory<br>of the F-ROM specified by “S1” and “S2”<br>are transferred to the area starting at “D”.<br>|11|<br>||||||
|**P13**<br>|**Data write to**<br>**F-ROM**<br>|**PICWT**<br>|S1,<br>S2, D<br>|<br>The data specified by “S1” and “S2” are<br>transferred to the F-ROM starting at “D”.<br>|11|||||||
|**F12**<br>**P12**<br>|<br>**Data read**<br>**from IC card**<br>|**ICRD**<br>**PICRD**<br>|<br>S1,<br>S2, D<br>|<br>The data stored in the expansion memory<br>of the IC card specified by “S1” and “S2”<br>are transferred to the area starting at “D”.<br>|11|||||||
|**F13**<br>**P13**<br>|**Data write to**<br>**IC card**<br>|**ICWT**<br>**PICWT**<br>|S1,<br>S2, D<br>|<br>The data specified by “S1” and “S2” are<br>transferred to the IC card expansion<br>memory area starting at “D”.<br>|11|||||||
|**F14**<br>**P14**<br>|**Program read**<br>**from IC**<br>**memory card**|**PGRD**<br>**PPGRD**|S|<br>The program specified using “S” is<br>transferred into the CPU from IC memory<br>card and executes it.|3|||||||

15-47

: Available,  : Not available, : Not available partially
*1) This instruction is available for FP2/FP2SH Ver. 1.5 or later.FP10SH cannot be used
*2) This instruction is available for FP0 Ver. 2.0 or later and FP-e.

<!-- page: 310 -->
|Num-<br>ber|Name|Boo-lean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F15**<br>**P15**<br>|**16-bit data**<br>**exchange**<br>|**XCH**<br>**PXCH**<br>|D1, D2<br>|(D1)→(D2), (D2)→(D1)<br>|5|||||||
|<br>**F16**<br>**P16**<br>|<br>**32-bit data**<br>**exchange**<br>|<br>**DXCH**<br>**PDXCH**<br>|D1, D2<br>|(D1+1, D1)→(D2+1, D2)<br>(D2+1, D2)→(D1+1, D1)<br>|5|||||||
|<br>**F17**<br>**P17**<br> <br>|<br>**Higher/lower**<br>**byte in 16-bit**<br>**data exchange**<br>|<br>**SWAP**<br>**PSWAP**<br>|D <br>|<br>The higher byte and lower byte of “D”<br>are exchanged.<br>|3|||||||
|<br>**F18**<br>**P18**<br>|<br>**16-bit data**<br>**block**<br>**exchange**<br>|**BXCH**<br>**PBXCH**|D1,<br>D2, D3|Exchange the data between “D1” and<br>“D2” with the data specified by “D3”.|7|||||||
|<br>**Control instruction**<br> <br> <br> <br> <br>||||||||||||
|<br>**F19**<br> <br>|<br>**Auxiliary jump**<br>|**SJP**<br>|S|The program jumps to the label<br>instruction specified by “S” and<br>continues from there.|3|||||||
|<br>**Binary arithmetic instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F20**<br>**P20**<br>|<br>**16-bit data**<br>**addition**<br>|<br>**+ **<br>**P+**<br>|S, D<br>|(D)+(S)→(D)<br>|5|||||||
|<br>**F21**<br>**P21**<br>|<br>**32-bit data**<br>**addition**<br>|<br>**D+**<br>**PD+**<br>|S, D<br>|(D+1, D)+(S+1, S)→(D+1, D)<br>|7|||||||
|<br>**F22**<br>**P22**<br>|<br>**16-bit data**<br>**addition**<br>|<br>**+ **<br>**P+**<br>|S1,<br>S2, D<br>|(S1)+(S2)→(D)<br>|7|||||||
|<br>**F23**<br>**P23**<br>|<br>**32-bit data**<br>**addition**<br>|<br>**D+**<br>**PD+**<br>|<br>S1,<br>S2, D<br>|(S1+1, S1)+(S2+1, S2)→(D+1, D)<br>|11|||||||
|<br>**F25**<br>**P25**<br>|<br>**16-bit data**<br>**subtraction**<br>|<br>**- **<br>**P-**<br>|<br>S, D<br>|(D)-(S)→(D)<br>|5|||||||
|<br>**F26**<br>**P26**<br>|<br>**32-bit data**<br>**subtraction**<br>|<br>**D-**<br>**PD-**<br>|S, D<br>|(D+1, D)-(S+1, S)→(D+1, D)<br>|7|||||||
|<br>**F27**<br>**P27**<br>|<br>**16-bit data**<br>**subtraction**<br>|<br>**- **<br>**P-**<br>|S1,<br>S2, D<br>|(S1)-(S2)→(D)<br>|7|||||||
|<br>**F28**<br>**P28**<br>|<br>**32-bit data**<br>**subtraction**<br>|<br>**D-**<br>**PD-**<br>|<br>S1,<br>S2, D<br>|(S1+1, S1)-(S2+1, S2)→(D+1, D)<br>|11|||||||
|<br>**F30**<br>**P30**<br>|<br>**16-bit data**<br>**multiplication**<br>|<br>*** **<br>**P***<br>|<br>S1,<br>S2, D<br>|(S1)X(S2)→(D+1, D)<br>|7|||||||
|<br>**F31**<br>**P31**<br>|<br>**32-bit data**<br>**multiplication**<br>|<br>**D***<br>**PD***<br>|<br>S1,<br>S2, D<br>|(S1+1, S1)X(S2+1, S2)→(D+3, D+2,<br>D+1, D)<br>|11|||||||
|<br>**F32**<br>**P32**<br>|<br>**16-bit data**<br>**division**<br>|<br>**% **<br>**P%**<br>|<br>S1,<br>S2, D<br>|<br>(S1)÷(S2)→quotient (D)<br>remainder (DT9015)<br>|7|||||||
|<br>**F33**<br>**P33**<br>|<br>**32-bit data**<br>**division**<br>|<br>**D%**<br>**PD%**<br>|<br>S1,<br>S2, D<br>|<br>(S1+1, S1)÷(S2+1, S2)→quotient (D+1,<br>D)<br>remainder (DT9016, DT9015)<br>|11|||||||
|**F34**<br>**P34**<br> <br>|**16-bit data**<br>**multiplication**<br>**(result in 16**<br>**bits)**<br>|***W**<br>**P*W**<br>|S1,<br>S2, D<br>|<br>(S1)X(S2)→(D)<br>|7|||||||
|**F35**<br>**P35**<br>|<br>**16-bit data**<br>**increment**<br>|**+1**<br>**P+1**<br>|D <br>|(D)+1→(D)<br>|3|||||||
|<br>**F36**<br>**P36**<br>|<br>**32-bit data**<br>**increment**<br>|<br>**D+1**<br>**PD+1**<br>|D <br>|(D+1, D)+1→(D+1, D)<br>|3|||||||
|<br>**F37**<br>**P37**<br>|<br>**16-bit data**<br>**decrement**<br>|<br>**-1**<br>**P-1**<br>|D <br>|(D)-1→(D)<br>|3|||||||
|<br>**F38**<br>**P38**<br>|<br>**32-bit data**<br>**decrement**<br>|<br>**D-1**<br>**PD-1**<br>|D <br>|(D+1, D)-1→(D+1, D)<br>|3|||||||
|<br>**F39**<br>**P39**<br> <br>|<br>**32-bit data**<br>**multiplication**<br>**(result in 32**<br>**bits)**|<br>**D*D**<br>**PD*D**|S1,<br>S2, D|(S1+1, S1)x(S2+1, S2)→(D+1, D)|11|||||||

: Available,  : Not available, : Not available partially

15-48

<!-- page: 311 -->
|Num-<br>ber|Name|Boo-<br>lean|Operand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**BCD arithmetic instructions**||||||||||||
|<br>**F40**<br>**P40**|<br>**4-digit  BCD**<br>**data addition**|<br>**B+**<br>**PB+**|S, D|(D)+(S)→(D)|5|||||||
|<br>**F41**<br>**P41**|<br>**8-digit  BCD**<br>**data addition**|<br>**DB+**<br>**PDB+**|S, D|(D+1, D)+(S+1, S)→(D+1, D)|7|||||||
|<br>**F42**<br>**P42**|<br>**4-digit  BCD**<br>**data addition**|<br>**B+**<br>**PB+**|S1, S2, D|(S1)+(S2)→(D)|7|||||||
|<br>**F43**<br>**P43**|<br>**8-digit  BCD**<br>**data addition**|<br>**DB+**<br>**PDB+**|S1, S2, D|(S1+1, S1)+(S2+1, S2)→(D+1, D)|11|||||||
|<br>**F45**<br>**P45**|<br>**4-digit BCD data**<br>**subtraction**|<br>**B-**<br>**PB-**|S, D|(D)-(S)→(D)|5|||||||
|<br>**F46**<br>**P46**|<br>**8-digit BCD data**<br>**subtraction**|<br>**DB-**<br>**PDB-**|S, D|(D+1, D)-(S+1, S)→(D+1, D)|7|||||||
|<br>**F47**<br>**P47**|<br>**4-digit BCD data**<br>**subtraction**|<br>**B-**<br>**PB-**|S1, S2, D|(S1)-(S2)→(D)|7|||||||
|<br>**F48**<br>**P48**|<br>**8-digit BCD data**<br>**subtraction**|<br>**DB-**<br>**PDB-**|S1, S2, D|(S1+1, S1)-(S2+1, S2)→(D+1, D)|11|||||||
|<br>**F50**<br>**P50**|<br>**4-digit BCD data**<br>**multiplication**|<br>**B***<br>**PB***|S1, S2, D|(S1)X(S2)→(D+1, D)|7|||||||
|<br>**F51**<br>**P51**|<br>**8-digit BCD data**<br>**multiplication**|<br>**DB***<br>**PDB***|S1, S2, D|(S1+1, S1)X(S2+1, S2)→(D+3, D+2,<br>D+1, D)|11|||||||
|<br>**F52**<br>**P52**|<br>**4-digit BCD data**<br>**division**|<br>**B%**<br>**PB%**|S1, S2, D|<br>(S1)÷(S2)→quotient (D)<br>remainder (DT9015)|7|||||||
|<br>**F53**<br>**P53**|<br>**8-digit BCD data**<br>**division**|<br>**DB%**<br>**PDB%**|S1, S2, D|<br>(S1+1, S1)÷(S2+1, S2)→quotient<br>(D+1, D)<br>remainder (DT9016, DT9015)|11|||||||
|**F55**<br>**P55**|**4-digit BCD data**<br>**increment**|**B+1**<br>**PB+1**|D|<br>(D)+1→(D)|3|||||||
|<br>**F56**<br>**P56**|<br>**8-digit BCD data**<br>**increment**|<br>**DB+1**<br>**PDB+1**|D|(D+1, D)+1→(D+1, D)|3|||||||
|<br>**F57**<br>**P57**|<br>**4-digit BCD data**<br>**decrement**|<br>**B-1**<br>**PB-1**|D|(D)-1→(D)|3|||||||
|<br>**F58**<br>**P58**|<br>**8-digit BCD data**<br>**decrement**|<br>**DB-1**<br>**PDB-1**|D|(D+1, D)-1→(D+1, D)|3|||||||
|<br> <br> <br>**Data compare instructions**||||||||||||
|<br>**F60**<br>**P60**<br>|<br>**16-bit data**<br>**compare**|<br>**CMP**<br>**PCMP**|S1, S2|(S1)>(S2)→R900A: on<br>(S1)=(S2)→R900B: on<br>(S1)<(S2)→R900C: on|5|||||||
|<br>**F61**<br>**P61**<br>|**32-bit data**<br>**compare**|**DCMP**<br>**PDCMP**|S1, S2|<br>(S1+1, S1)>(S2+1, S2)→R900A: on<br>(S1+1, S1)=(S2+1, S2)→R900B: on<br>(S1+1, S1)<(S2+1, S2)→R900C: on|9|||||||
|<br>**F62**<br>**P62**<br> <br>|**16-bit data band**<br>**compare**|**WIN**<br>**PWIN**|S1, S2,<br>S3|<br>(S1)>(S3)→R900A: on<br>(S2)< or=(S1)< or=(S3)→R900B: on<br>(S1)<(S2)→R900C: on|7|||||||

: Available,  : Not available, : Not available partially

15-49

<!-- page: 312 -->
|Num-<br>ber|Name|Boo-<br>lean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F63**<br>**P63**<br> <br>|**32-bit data**<br>**band**<br>**compare**|**DWIN**<br>**PDWIN**|S1, S2,<br>S3|(S1+1, S1)>(S3+1, S3)→R900A: on<br>(S2+1, S2)< or=(S1+1, S1)< or=(S3+1,<br>S3)→R900B: on<br>(S1+1, S1)<(S2+1, S2)→R900C: on|13|||||||
|<br>**F64**<br>**P64**|**Block data**<br>**compare**|**BCMP**<br>**PBCMP**|S1, S2,<br>S3|<br>Compares the two blocks beginning with<br>“S2” and “S3” to see if they are equal.|7|||||||
|<br> <br> <br> <br> <br>**Logic operation instructions**||||||||||||
|<br>**F65**<br>**P65**|<br>**16-bit data**<br>**AND**|<br>**WAN**<br>**PWAN**|S1, S2, D|(S1) AND (S2)→(D)|7|||||||
|<br>**F66**<br>**P66**|<br>**16-bit data**<br>**OR**|<br>**WOR**<br>**PWOR**|S1, S2, D|(S1) OR (S2)→(D)<br>|7|||||||
|<br>**F67**<br>**P67**|<br>**16-bit data**<br>**exclusive**<br>**OR**|<br>**XOR**<br>**PXOR**|S1, S2, D|<br>{(S1) AND (S2)} OR {(S1) AND (S2)}→(D)<br>|7|||||||
|**F68**<br>**P68**<br>|<br>**16-bit data**<br>**exclusive**<br>**NOR**|**XNR**<br>**PXNR**|S1, S2, D|<br>{(S1) AND (S2)} OR {(S1) AND (S2)}→(D)<br>|7|||||||
|<br>**F69**<br>**P69**<br>|<br>**16-bit data**<br>**unite**|**WUNI**<br>**PWUNI**|S1, S2,<br>S3, D|<br>([S1] AND [S3]) OR ([S2] AND [S3])→(D)<br>When (S3) is H0, (S2)→(D)<br>When (S3) is HFFFF, (S1)→(D)|9|||||||
|**Data conversion instructions**||||||||||||
|<br>**F70**<br>**P70**<br>|<br>**Block check**<br>**code**<br>**calculation**|<br>**BCC**<br>**PBCC**|S1, S2,<br>S3, D|Creates the code for checking the data<br>specified by “S2” and “S3” and stores it in<br>“D”.<br>The calculation method is specified by<br>“S1”.|9|||||||
|**F71**<br>**P71**<br> <br>|**Hexadecima**<br>**l data**→ <br>**ASCII code**|**HEXA**<br>**PHEXA**|S1, S2, D|<br>Converts the hexadecimal data specified<br>by “S1” and “S2” to ASCII code and stores<br>it in “D”.<br>Example: HABCD→ H 42 41 44 43<br> <br>                                      B  A   D   C|7|||||||
|**F72**<br>**P72**<br> <br>|**ASCII code**<br>→** Hexadeci-**<br>**mal data**|**AHEX**<br>**PAHEX**|S1, S2, D|<br>Converts the ASCII code specified by “S1”<br>and “S2” to hexadecimal data and stores<br>it in “D”.<br>Example: H 44 43 42 41<br> → HCDAB<br>                     D  C   B   A|7|||||||
|**F73**<br>**P73**<br> <br>|**4-digit BCD**<br>**data**→ <br>**ASCII code**|**BCDA**<br>**PBCDA**|S1, S2, D|<br>Converts the four digits of BCD data<br>specified by “S1” and “S2” to ASCII code<br>and stores it in “D”.<br>Example: H1234→ H 32 31 34 33<br> <br>                                    2   1   4   3|7|||||||
|**F74**<br>**P74**<br> <br>|**ASCII code**<br>→** 4-digit**<br>**BCD data**|**ABCD**<br>**PABCD**|S1, S2, D|<br>Converts the ASCII code specified by “S1”<br>and “S2” to four digits of BCD data and<br>stores it in “D”.<br>Example: H 34 33 32 31<br> → H3412<br>                     4   3   2   1|9|||||||
|**F75**<br>**P75**<br> <br> <br> <br>|**16-bit binary**<br>**data**→ <br>**ASCII code**|**BINA**<br>**PBINA**|S1, S2, D|<br>Converts the 16 bits of binary data<br>specified<br>by “S1” to ASCII code and stores it in “D”<br>(area of “S2” bytes).<br>Example: K-100→ H 30 30 31 2D 20 20<br> <br>                                    0   0   1   -|7|||||||

: Available,  : Not available, : Not available partially

15-50

<!-- page: 313 -->
|Num-<br>ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F76**<br>**P76**<br> <br> <br>|**ASCII code**→ <br>**16-bit binary**<br>**data**<br>|**ABIN**<br>**PABIN**<br>|S1, S2,<br>D <br>|Converts the ASCII code specified by<br>“S1” and “S2” to 16 bits of binary data<br>and stores it in “D”.<br>Example: H 30 30 31 2D 20 20<br> → K-100<br>                     0   0   1   -<br>|7|||||||
|**F77**<br>**P77**<br> <br>|**32-bit binary**<br>**data**→** ASCII**<br>**code**<br>|**DBIA**<br>**PDBIA**<br>|S1, S2,<br>D <br>|<br>Converts the 32 bits of binary data<br>(S1+1,<br>S1) to ASCII code and stores it in D<br>(area of “S2” bytes).<br>|11|||||||
|**F78**<br>**P78**<br> <br>|**ASCII code**→ <br>**32-bit binary**<br>**data**<br>|**DABI**<br>**PDABI**<br>|S1, S2,<br>D <br>|<br>Converts the ASCII code specified by<br>“S1” and “S2” to 32 bits of binary data<br>and stores it in (D+1, D).<br>|11|||||||
|<br>**F80**<br>**P80**<br> <br> <br>|<br>**16-bit binary**<br>**data**→** 4-digit**<br>**BCD data**<br>|**BCD**<br>**PBCD**<br>|S, D<br>|<br>Converts the 16 bits of binary data<br>specified by “S” to four digits of BCD<br>data and stores it in “D”.<br>Example: K100→ H100<br>|5|||||||
|<br>**F81**<br>**P81**<br> <br>|**4-digit BCD**<br>**data**→** 16-bit**<br>**binary data**<br>|**BIN**<br>**PBIN**<br>|S, D<br>|<br>Converts the four digits of BCD data<br>specified by “S” to 16 bits of binary data<br>and stores it in “D”.<br>Example: H100→ K100<br>|5|||||||
|**F82**<br>**P82**<br> <br> <br>|**32-bit binary**<br>**data**→** 8-digit**<br>**BCD data**<br>|**DBCD**<br>**PDBCD**<br>|S, D<br>|<br>Converts the 32 bits of binary data<br>specified by (S+1, S) to eight digits of<br>BCD data and stores it in (D+1, D).<br>|7|||||||
|<br>**F83**<br>**P83**<br> <br>|**8-digit BCD**<br>**data**→** 32-bit**<br>**binary data**<br>|**DBIN**<br>**PDBIN**<br>|S, D<br>|Converts the eight digits of BCD data<br>specified by (S+1, S) to 32 bits of binary<br>data and stores it in (D+1, D).<br>|7|||||||
|<br>**F84**<br>**P84**<br> <br>|<br>**16-bit data**<br>**invert (com-**<br>**plement of 1)**<br>|**INV**<br>**PINV**<br>|D <br>|<br>Inverts each bit of data of “D”.<br>|3|||||||
|<br>**F85**<br>**P85**<br> <br>|<br>**16-bit data**<br>**complement**<br>**of 2**<br>|**NEG**<br>**PNEG**<br>|D <br>|Inverts each bit of data of “D” and adds<br>1 (inverts the sign).<br>|3|||||||
|<br>**F86**<br>**P86**<br> <br>|<br>**32-bit data**<br>**complement**<br>**of 2**<br>|**DNEG**<br>**PDNEG**<br>|D <br>|Inverts each bit of data of (D+1, D) and<br>adds 1 (inverts the sign).<br>|3|||||||
|<br>**F87**<br>**P87**<br>|<br>**16-bit data**<br>**absolute**<br>|**ABS**<br>**PABS**<br>|D <br>|Gives the absolute value of the data of<br>“D”.<br>|3|||||||
|<br>**F88**<br>**P88**<br>|<br>**32-bit data**<br>**absolute**<br>|<br>**DABS**<br>**PDABS**<br>|D <br>|<br>Gives the absolute value of the data of<br>(D+1, D).<br>|3|||||||
|<br>**F89**<br>**P89**<br> <br>|<br>**16-bit data**<br>**sign extension**<br>|<br>**EXT**<br>**PEXT**<br>|D <br>|<br>Extends the 16 bits of data in “D” to 32<br>bits in (D+1, D).<br>|3|||||||
|<br>**F90**<br>**P90**<br>|**Decode**<br>|**DECO**<br>**PDECO**<br>|S, n, D<br>|Decodes part of the data of “S” and<br>stores<br>it in “D”. The part is specified by “n”.<br>|7|||||||
|**F91**<br>**P91**<br>|**7-segment**<br>**decode**<br>|**SEGT**<br>**PSEGT**<br>|S, D<br>|<br>Converts the data of “S” for use in a 7-<br>segment display and stores it in (D+1,<br>D).<br>|5|||||||
|**F92**<br>**P92**<br>|**Encode**<br>|**ENCO**<br>**PENCO**<br>|S, n, D<br>|<br>Encodes part of the data of “S” and<br>stores it in “D”. The part is specified by<br>“n”.<br>|7|||||||
|**F93**<br>**P93**<br> <br>|**16-bit data**<br>**combine**|**UNIT**<br>**PUNIT**|S, n, D|<br>The least significant digit of each of the<br>“n” words of data beginning at “S” are<br>stored (united) in order in “D”.|7|||||||

: Available,  : Not available, : Not available partially

15-51

<!-- page: 314 -->
|Num-<br>ber|Name|Boo-<br>lean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F94**<br>**P94**<br> <br>|**16-bit data distribute**<br>|**DIST**<br>**PDIST**<br>|S, n,<br>D <br>|Each of the digits of the data of “S”<br>are stored in (distributed to) the least<br>significant digits of the areas<br>beginning at “D”.<br>|7|||||||
|**F95**<br>**P95**<br> <br>|**Character**→** ASCII**<br>**code**<br>|**ASC**<br>**PASC**<br>|S, D<br>|<br>Twelve characters of the character<br>constants of “S” are converted to<br>ASCII code and stored in “D” to<br>“D+5”.<br>|15|||||||
|**F96**<br>**P96**<br>|**16-bit table data**<br>**search**<br>|**SRC**<br>**PSRC**<br>|S1,<br>S2,<br>S3<br>|<br>The data of “S1” is searched for in<br>the areas in the range “S2” to “S3”<br>and the result is stored in DT9037<br>and DT9038<br>|7|||||||
|**F97**<br>**P97**<br> <br>|**32-bit table data**<br>**search**<br>|**DSRC**<br>**PDSRC**|S1,<br>S2,<br>S3|<br>The data of (S1+1, S1) is searched<br>for in the 32-bit data designated by<br>“S3”, beginning from “S2”, and the<br>result if stored in DT90037 and<br>DT90038.|11|||||||
|<br>**Data shift instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F98**<br>**P98**<br> <br>|<br>**Data table shift-out**<br>**and compress**<br>|**CMPR**<br>**PCMPR**<br>|D1,<br>D2,<br>D3<br>|Transfer “D2” to “D3”. Any parts of<br>the data between “D1” and “D2” that<br>are 0 are compressed, and shifted in<br>order toward “D2”.<br>|7|||||||
|**F99**<br>**P99**<br> <br>|**Data table shift-in**<br>**and compress**<br>|**CMPW**<br>**PCMP**<br>**W **<br>|S, D1,<br>D2<br>|<br>Transfer “S” to “D1”. Any parts of the<br>data between “D1” and “D2” that are<br>0 are compressed, and shifted in<br>order toward “D2”.<br>|7|||||||
|**F100**<br>**P100**<br>|**Right shift of**<br>**multiple bits (n bits)**<br>**in a 16-bit data**<br>|**SHR**<br>**PSHR**<br>|D, n<br>|<br>Shifts the “n” bits of “D” to the right.<br>|5|||||||
|**F101**<br>**P101**<br>|<br>**Left shift of multiple**<br>**bits (n bits) in a 16-**<br>**bit data**<br>|**SHL**<br>**PSHL**<br>|D, n<br>|Shifts the “n” bits of “D” to the left.<br>|5|||||||
|**F102**<br>**P102**<br> <br>|<br>**Right shift of n bits**<br>**in a 32-bit data**<br>|**DSHR**<br>**PDSHR**<br>|D, n<br>|Shifts the “n” bits of the 32-bit data<br>area specified by (D+1, D) to the<br>right.<br>|5|||||||
|<br>**F103**<br>**P103**<br>|**Left shift of n bits in**<br>**a 32-bit data**<br>|**DSHL**<br>**PDSHL**<br>|D, n<br>|<br>Shifts the “n” bits of the 32-bit data<br>area specified by (D+1, D) to the left.<br>|5|||||||
|<br>**F105**<br>**P105**<br>|<br>**Right shift of one**<br>**hexadecimal digit (4-**<br>**bit)**<br>|<br>**BSR**<br>**PBSR**<br>|D <br>|<br>Shifts the one digit of data of “D” to<br>the right.<br>|3|||||||
|**F106**<br>**P106**<br>|<br>**Left shift of one**<br>**hexadecimal digit**<br>**(4-bit)**<br>|**BSL**<br>**PBSL**<br>|D <br>|Shifts the one digit of data of “D” to<br>the left.<br>|3|||||||
|**F108**<br>**P108**<br>|<br>**Right shift of**<br>**multiple bits (n bits)**<br>|**BITR**<br>**PBITR**<br>|D1,<br>D2, n<br>|Shifts the “n” bits of data range by<br>“D1” and “D2” to the right.<br>|7|||||||
|<br>**F109**<br>**P109**<br>|<br>**Left shift of multiple**<br>**bits (n bits)**<br>|<br>**BITL**<br>**PBITL**<br>|<br>D1,<br>D2, n<br>|<br>Shifts the “n” bits of data range by<br>“D1” and “D2” to the left.<br>|7|||||||
|<br>**F110**<br>**P110**<br>|<br>**Right shift of one**<br>**word  (16-bit)**<br>|<br>**WSHR**<br>**PWSHR**<br>|<br>D1,<br>D2<br>|<br>Shifts the one word of the areas by<br>“D1” and “D2” to the right.<br>|5|||||||
|<br>**F111**<br>**P111**<br>|<br>**Left shift of one**<br>**word (16-bit)**<br>|<br>**WSHL**<br>**PWSHL**<br>|<br>D1,<br>D2<br>|<br>Shifts the one word of the areas by<br>“D1” and “D2” to the left.<br>|5|||||||
|<br>**F112**<br>**P112**<br>|<br>**Right shift of one**<br>**hexadecimal digit (4-**<br>**bit)**<br>|<br>**WBSR**<br>**PWBSR**<br>|<br>D1,<br>D2<br>|<br>Shifts the one digit of the areas by<br>“D1” and “D2” to the right.<br>|5|||||||
|**F113**<br>**P113**<br>|<br>**Left shift of one**<br>**hexadecimal digit (4-**<br>**bit)**|**WBSL**<br>**PWBSL**|D1,<br>D2|Shifts the one digit of the areas by<br>“D1” and “D2” to the left.|5|||||||

: Available,  : Not available, : Not available partially

15-52

<!-- page: 315 -->
|Num<br>-ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**FIFO instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F115**<br>**P115**<br>|<br>**FIFO buffer define**<br>|**FIFT**<br>**PFIFT**<br>|n, D<br>|The “n” words beginning from “D” are<br>defined in the buffer.<br>|5|||||||
|<br>**F116**<br>**P116**<br>|**Data read from**<br>**FIFO buffer**<br>|<br>**FIFR**<br>**PFIFR**<br>|S, D<br>|<br>The oldest data beginning from “S”<br>that was written to the buffer is read<br>and stored in “D”.<br>|5|||||||
|**F117**<br>**P117**<br>|**Data write into**<br>**FIFO buffer**<br>|**FIFW**<br>**PFIFW**|S, D|<br>The data of “S” is written to the buffer<br>starting from “D”.|5|||||||
|<br> <br> <br> <br>**Basic function instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F118**<br> <br>|<br>**UP/DOWN counter**<br>|**UDC**<br>|S, D<br>|Counts up or down from the value<br>preset in “S” and stores the elapsed<br>value in “D”.<br>|5|||||||
|**F119**<br> <br>|**Left/right shift**<br>**register**<br>|**LRSR**|D1,<br>D2|<br>Shifts one bit to the left or right with<br>the area between “D1” and “D2” as<br>the register.|5|||||||
|<br>**Data rotate instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F120**<br>**P120**<br>|<br>**16-bit data right**<br>**rotate**<br>|**ROR**<br>**PROR**<br>|D, n<br>|Rotates the “n” bits in data of “D” to<br>the right.<br>|5|||||||
|<br>**F121**<br>**P121**<br>|<br>**16-bit data left**<br>**rotate**<br>|<br>**ROL**<br>**PROL**<br>|D, n<br>|<br>Rotates the “n” bits in data of “D” to<br>the left.<br>|5|||||||
|<br>**F122**<br>**P122**<br>|<br>**16-bit data right**<br>**rotate with carry**<br>**flag (R9009) data**<br>|<br>**RCR**<br>**PRCR**<br>|D, n<br>|<br>Rotates the “n” bits in 17-bit area<br>consisting of “D” plus the carry flag<br>(R9009) data to the right.<br>|5|||||||
|**F123**<br>**P123**<br> <br>|<br>**16-bit data left**<br>**rotate with carry**<br>**flag (R9009) data**<br>|**RCL**<br>**PRCL**<br>|D, n<br>|<br>Rotates the “n” bits in 17-bit area<br>consisting of “D” plus the carry flag<br>(R9009) data to the left.<br>|5|||||||
|<br>**F125**<br>**P125**<br> <br>|<br>**32-bit data right**<br>**rotate**<br>|**DROR**<br>**PDROR**<br>|D, n<br>|<br>Rotates the number of bits specified<br>by “n” of the double words data (32<br>bits) specified by (D+1, D) to the<br>right.<br>|5|||||||
|**F126**<br>**P126**<br> <br>|**32-bit data left**<br>**rotate**<br>|**DROL**<br>**PDROL**<br>|D, n<br>|<br>Rotates the number of bits specified<br>by “n” of the double words data (32<br>bits) specified by (D+1, D) to the left.<br>|5|||||||
|<br>**F127**<br>**P127**<br> <br>|**32-bit data right**<br>**rotate with carry**<br>**flag (R9009) data**<br>|**DRCR**<br>**PDRCR**<br>|D, n<br>|<br>Rotates the number of bits specified<br>by “n” of the double words data (32<br>bits) specified by (D+1, D) to the right<br>together with carry flag (R9009) data.<br>|5|||||||
|**F128**<br>**P128**<br> <br>|**32-bit data left**<br>**rotate with carry**<br>**flag (R9009) data**<br>|**DRCL**<br>**PDRCL**<br>|D, n|<br>Rotates the number of bits specified<br>by “n” of the double words data (32<br>bits) specified by (D+1, D) to the left<br>together with carry flag (R9009) data.|5|||||||
|<br>**Bit manipulation instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F130**<br>**P130**<br>|<br>**16-bit data bit set**<br>|<br>**BTS**<br>**PBTS**<br>|D, n<br>|Sets the value of bit position “n” of<br>the data of “D” to 1.<br>|5|||||||
|<br>**F131**<br>**P131**<br>|**16-bit data bit**<br>**reset**<br>|<br>**BTR**<br>**PBTR**<br>|D, n<br>|<br>Sets the value of bit position “n” of<br>the data of “D” to 0.<br>|5|||||||
|<br>**F132**<br>**P132**<br>|<br>**16-bit data invert**<br>|<br>**BTI**<br>**PBTI**<br>|D, n<br>|<br>Inverts the value of bit position “n” of<br>the data of “D”.<br>|5|||||||
|<br>**F133**<br>**P133**<br>|**16-bit data bit test**<br>|<br>**BTT**<br>**PBTT**<br>|D, n<br>|<br>Tests the value of bit position “n” of<br>the data of “D” and outputs the result<br>to R900B.<br>|5|||||||
|**F135**<br>**P135**<br>|**Number of on (1)**<br>**bits in 16-bit data**<br>|**BCU**<br>**PBCU**<br>|S, D<br>|<br>Stores the number of on bits in the<br>data of “S” in “D”.<br>|5|||||||
|<br>**F136**<br>**P136**<br>|<br>**Number of on (1)**<br>**bits in 32-bit data**|<br>**DBCU**<br>**PDBCU**|S, D|<br>Stores the number of on bits in the<br>data of (S+1, S) in “D”.|7|||||||

: Available,  : Not available, : Not available partially

15-53

<!-- page: 316 -->
|Num<br>-ber|Name|Boo-<br>lean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Basic function instruction**<br> <br> <br> <br> <br>||||||||||||
|<br>**F137**<br> <br>|<br>**Auxiliary**<br>**timer (16-bit)**<br>|<br>**STMR**|S, D|Turns on the specified output and<br>R900D after 0.01 s× set value.|5|||||||
|<br> <br>  <br>**Special instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F138**<br>**P138**<br> <br> <br>|<br>**Hours, min-**<br>**utes and sec-**<br>**onds to**<br>**seconds data**<br>|**HMSS**<br>**PHMSS**<br>|S, D<br>|Converts the hour, minute and second<br>data of (S+1, S) to seconds data, and<br>the converted data is stored in (D+1, D).<br>|5|*1||||||
|<br>**F139**<br>**P139**<br> <br> <br>|<br>**Seconds to**<br>**hours,**<br>**minutes and**<br>**seconds data**<br>|**SHMS**<br>**PSHMS**<br>|S, D<br>|Converts the seconds data of (S+1, S)<br>to hour, minute and second data,<br>and the converted data is stored in<br>(D+1, D).<br>|5|*1||||||
|<br>**F140**<br>**P140**<br>|<br>**Carry flag**<br>**(R9009) set**<br>|**STC**<br>**PSTC**<br>|- <br>|<br>Turns on the carry flag (R9009).<br>|1|||||||
|<br>**F141**<br>**P141**<br>|<br>**Carry flag**<br>**(R9009) reset**<br>|<br>**CLC**<br>**PCLC**<br>|- <br>|Turns off the carry flag (R9009).<br>|1|||||||
|<br>**F142**<br>**P142**<br> <br>|<br>**Watching**<br>**dog timer**<br>**update**<br>|<br>**WDT**<br>**PWDT**<br>|S <br>|The time (allowable scan time for the<br>system) of watching dog timer is<br>changed to “S”× 0.1 (ms) for that scan.<br>|3|||||||
|<br>**F143**<br>**P143**<br>|<br>**Partial I/O**<br>**update**<br>|**IORF**<br>**PIORF**<br>|D1, D2<br>|<br>Updates the I/O from the number<br>specified by “D1” to the number<br>specified by “D2”.<br>|5|||||||
|**F144**<br> <br> <br> <br>|**Serial data**<br>**communica-**<br>**tion control**<br>|**TRNS**<br>|S, n<br>|<br>The COM port received flag (R9038) is<br>set to off to enable reception.<br>Beginning at “S”, “n” bytes of the data<br>registers are sent from the COM port.<br>|5|*2||||||
|<br>**F145**<br>**P145**<br>|**Data send**<br>|**SEND**<br>**PSEND**<br>|S1, S2,<br>D, N<br>|<br>Sends the data to another station in the<br>network (MEWNET). (via link unit)<br>|9|||||||
|<br>**F146**<br>**P146**<br>|**Data receive**<br>|<br>**RECV**<br>**PRECV**<br>|<br>S1, S2,<br>N, D<br>|<br>Receives the data to another station<br>in the network (MEWNET). (via link unit)<br>|9|||||||
|<br>**F145**<br>**P145**<br>|**Data send**<br>|<br>**SEND**<br>|<br>S1, S2,<br>D, N<br>|<br>Sends the data to the slave station as<br>the MOD bus master. (via COM port)<br>|9|||<br>*3||||
|<br>**F146**<br>**P146**<br>|**Data receive**<br>|**RECV**<br>|<br>S1, S2,<br>N, D<br>|<br>Receives the data from the slave station<br>as the MOD bus master. (via COM port)<br>|9|||<br> <br>*3||||
|<br>**F145**<br>**P145**<br>|**Data send**<br>|**SEND**<br>|<br>S1, S2,<br>D, N<br>|<br>Sends the data to the slave station of<br>the MOD bus master, type II.<br>|9|||<br> <br>*4|<br>*4|||
|<br>**F146**<br>**P146**<br>|**Data receive**<br>|**RECV**<br>|<br>S1, S2,<br>N, D<br>|<br>Receives the data from the slave station<br>of the MOD bus master, type II.<br>|9|||<br> <br>*4||||
|<br>**F145**<br>**P145**<br>|**Data send**<br>|**SEND**<br>|<br>S1, S2,<br>D, N<br>|<br>Sends the data to the slave station as<br>the MEWTOCOL master. (via COM<br>port)<br>|9|||<br> <br>*3||||
|**F146**<br>**P146**<br>|**Data receive**<br>|**RECV**<br>|S1, S2,<br>N, D<br>|<br>Receives the data from the slave station<br>as the MEWTOCOL master. (via COM<br>port)<br>|9|||<br>*3||||
|**F147**<br> <br> <br>|**Printout**<br>|**PR**<br>|S, D<br>|<br>Converts the ASCII code data in the<br>area starting with “S” for printing, and<br>outputs it to the word external output<br>relay WY specified by “D”.<br>|5|||||||
|**F148**<br>**P148**<br> <br>|**Self-**<br>**diagnostic**<br>**error set**<br>|**ERR**<br>**PERR**<br>|n <br>(n: k100<br>to K299)<br>|<br>Stores the self-diagnostic error number<br>“n” in (DT9000), turns R9000 on, and<br>turns on the ERROR LED.<br>|3|||||||
|<br>**F149**<br>**P149**<br>|<br>**Message**<br>**display**|**MSG**<br>**PMSG**|<br>S|<br>Displays the character constant of “S” in<br>the connected programming tool.|13|||||||

: Available,  : Not available, : Not available partially
*1) The instruction is available for FP0 T32 (V2.3 or later) and FP-e.
*2) This instruction is available for FP0 V1.20 or later and FP-e.
*3) This instruction is available for FP-X V1.20 or later and FPΣ 32k type.
*4) This instruction is available for FP-X V2.50 or later and FPΣ V3.20 or later.

15-54

<!-- page: 317 -->
|Num-<br>ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F150**<br>**P150**<br>|**Data read from**<br>**intelligent unit**<br>|**READ**<br>**PREAD**<br>|S1, S2,<br>n, D<br>|Reads the data from the<br>intelligent unit.<br>|9|||*3||||
|<br>**F151**<br>**P151**<br>|<br>**Data write into**<br>**intelligent unit**<br>|<br>**WRT**<br>**PWRT**<br>|<br>S1, S2,<br>n, D<br>|<br>Writes the data into the intelligent<br>unit.<br>|9|||<br>*3||||
|<br>**F152**<br>**P152**<br> <br>|<br>**Data read from**<br>**MEWNET-F**<br>**slave station**<br>|<br>**RMRD**<br>**PRMRD**<br>|<br>S1, S2,<br>n, D<br>|<br>Reads the data from the<br>intelligent unit at the MEWNET-F<br>(remote I/O) slave station.<br>|9|||<br>||||
|<br>**F153**<br>**P153**<br> <br>|<br>**Data write into**<br>**MEWNET-F**<br>**slave station**<br>|**RMWT**<br>**PRMWT**<br>|S1, S2,<br>n, D<br>|<br>Writes the data into the intelligent<br>unit at the MEWNET-F (remote<br>I/O) slave station.<br>|9|||||||
|<br>**F155**<br>**P155**<br>|<br>**Sampling**<br>|**SMPL**<br>**PSMPL**<br>|- <br>|<br>Starts sampling data.<br>|1|||*5|*4|||
|<br>**F156**<br>**P156**<br>|**Sampling**<br>**trigger**<br>|<br>**STRG**<br>**PSTRG**<br>|- <br>|When the trigger of this<br>instruction turns on, the sampling<br>trace stops.<br>|1|||<br>*5|<br>*4|||
|**F157**<br>**P157**<br>|**Time addition**<br>|**CADD**<br>**PCADD**<br> <br>|S1, S2,<br>D <br>|<br>The time after (S2+1, S2)<br>elapses from the time of (S1+2,<br>S1+1, S1) is stored in (D+2, D+1,<br>D).<br>|9|<br>*1||||||
|**F158**<br>**P158**<br> <br>|**Time**<br>**subtraction**<br>|**CSUB**<br>**PCSUB**<br> <br>|S1, S2,<br>D <br>|<br>The time that results from<br>subtracting (S2+1, S2) from the<br>time (S1+2, S1+1, S1) is stored<br>in (D+2, D+1, D).<br>|9|<br>*1||||||
|**F159**<br>**P159**<br> <br>|**Serial port**<br>**communication**<br>|**MTRN**<br>**PMTRN**<br>|S, n, D<br> <br>|<br>This is used to send data to an<br>external device through the<br>specified CPU COM port or MCU<br>COM port.<br>|7|||||*2|<br>*2|
|**F161**<br>**P161**<br>|**MCU serial port**<br>**reception**<br>|**MRCV**<br>**PMRCV**<br>|S,<br>D1,<br>D2|<br>Data is received from external<br>equipment via the COM port of<br>the specified MCU.|7|||||*2|<br>*2|
|<br>**BIN arithmetic instruction**<br> <br> <br> <br> <br>||||||||||||
|<br>**F160**<br>**P160**<br> <br>|<br>**Double word**<br>**(32-bit) data**<br>**square root**<br>|<br>**DSQR**<br>**PDSQR**<br>|S, D<br>|<br>√(S)→(D)<br>|7|||||||
|<br> <br>**High speed counter/Pulse output instruction for FP0, FP-e**<br> <br> <br> <br> <br>||||||||||||
|<br>**F0**<br> <br>|<br>**High-speed**<br>**counter and**<br>**Pulse output**<br>**controls**<br>|<br>**MV**<br>|<br>S,<br>DT9052<br>|<br>Performs high-speed counter and<br>Pulse output controls according<br>to the control code specified by<br>“S”. The control code is stored in<br>DT9052.<br>|5|||||||
|**1 **<br>|**Change and**<br>**read of the**<br>**elapsed value**<br>**of high-speed**<br>**counter and**<br>**Pulse output**<br>|**DMV**<br>|S,<br>DT9044<br>|<br>Transfers (S+1, S) to high-speed<br>counter and Pulse output elapsed<br>value area.<br>|7|||||||
|**1 **<br>|**Change and**<br>**read of the**<br>**elapsed value**<br>**of high-speed**<br>**counter and**<br>**Pulse output**<br>|**DMV**<br>|DT9044,<br>D <br>|<br>Transfers value in high-speed<br>counter and Pulse output elapsed<br>value area  to (D+1, D).<br>|7|||||||
|**F166**<br> <br>|<br>**High-speed**<br>**counter output**<br>**set (with**<br>**channel**<br>**specification)**|**HC1S**|n, S, Yn|<br>Turns output Yn on when the<br>elapsed value of the built-in high-<br>speed counter reaches the target<br>value of (S+1, S).|11|||||||

: Available,  : Not available, : Not available partially
*1) The instruction is available for FP0 T32 (V2.3 or later) and FP-e.
*2) The instruction is available for FP2/FP2SH Ver. 1.5 or later, and the pulse execution type can be specified.
FP10SH cannot be used.
*3) This instruction is available for FPΣ Ver. 2.0 or later.
*4) This instruction is only available for FP-X Ver.2.0 or later.
*5) This instruction is available for FPΣ Ver. 3.10 or later.

15-55

<!-- page: 318 -->
|Num-<br>ber|Name|Boo-<br>lean|Operand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F167**<br> <br>|**High-speed**<br>**counter output**<br>**reset (with**<br>**channel**<br>**specification)**<br>|**HC1R**<br>|n, S, Yn<br>|Turns output Yn off when the<br>elapsed value of the built-in high-<br>speed counter reaches the target<br>value of (S+1, S).<br>|11|||||||
|**F168**<br> <br>|<br>**Positioning**<br>**control (with**<br>**channel**<br>**specification)**<br>|**SPD1**<br>|S, n<br>|Outputs a positioning pulse from<br>the specified output (Y0 or Y1)<br>according to the contents of the<br>data table beginning at “S”.<br>|5|||||||
|**F169**<br> <br>|<br>**Pulse output (with**<br>**channel**<br>**specification)**<br>|**PLS**<br>|S, n<br>|<br>Outputs a pulse from the<br>specified output (Y0 or Y1)<br>according to the contents of the<br>data table beginning at “S”.<br>|5|||||||
|**F170**<br>|**PWM output (with**<br>**channel**<br>**specification)**<br>|**PWM**<br>|S, n<br>|<br>Performs PWM output from the<br>specified output (Y0 or Y1)<br>according to the contents of the<br>data table beginning at “S”.<br>|5|||||||
|<br>**High speed counter/Pulse output instruction for FP0R**<br> <br> <br> <br> <br>||||||||||||
|<br>**F0**<br> <br> <br> <br>|<br>**High-speed**<br>**counter and Pulse**<br>**output controls**<br>|<br>**MV**<br>|<br>S,<br>DT90052<br>|<br>Performs high-speed counter<br>and Pulse output controls<br>according to<br>the control code specified by “S”.<br>The control code is stored in<br>DT90052.<br>|5|||||||
|**F1**<br> <br>|**Change and read**<br>**of the elapsed**<br>**value of high-**<br>**speed counter**<br>**and Pulse output**|**DMV**|S,<br>DT90300<br>|<br>Transfers (S+1, S) to high-speed<br>counter and Pulse output<br>elapsed value area (DT90045,<br>DT90044).<br>|7|||||||
|**F1**<br> <br>|**Change and read**<br>**of the elapsed**<br>**value of high-**<br>**speed counter**<br>**and Pulse output**|**DMV**|DT90300,<br>D|<br>Transfers value in high-speed<br>counter and Pulse output<br>elapsed value area (DT90045,<br>DT90044) to (D+1, D).|7|||||||
|**F165**<br> <br> <br>|**Cam control**<br>|**CAM0**<br>|S <br>|<br>Controls cam operation (on/off<br>patterns of each cam output)<br>according to the elapsed value of<br>the high-speed counter.<br>|3|||||||
|**F166**<br> <br> <br> <br>|**Target value much**<br>**on (with channel**<br>**specification)**<br>**(High-speed**<br>**counter**<br>**control/Pulse**<br>**output control)**<br>|**HC1S**<br>|n, S, D<br>|<br>Turns output Yn on when the<br>elapsed value of the high-speed<br>counter or pulse output reaches<br>the target value of (S+1, S).<br>|11|||||||
|**F167**<br> <br>|<br>**Target value much**<br>**off (with channel**<br>**specification)**<br>**(High-speed**<br>**counter**<br>**control/Pulse**<br>**output control)**<br>|**HC1R**<br>|n, S, D<br>|Turns output Yn off when the<br>elapsed value of the high-speed<br>counter or pulse output reaches<br>the target value of (S+1, S).<br>|11|||||||
|**F171**<br> <br> <br>|<br>**Pulse output (JOG**<br>**positioning type**<br>**0/1) (Trapezoidal**<br>**control)**<br>|**SPDH**<br>|S, n<br>|Positioning pulses are output<br>from the specified channel, in<br>accordance with the contents of<br>the data table that starts with S.<br>|5|||||||
|**F172**<br> <br> <br>|<br>**Pulse output (JOG**<br>**operation 0 and 1)**<br>|**PLSH**<br>|S, n<br>|<br>Pulse strings are output from the<br>specified output, in accordance<br>with the contents of the data<br>table that starts with S.<br>|5|||||||
|**F173**<br> <br>|**PWM output (with**<br>**channel**<br>**specification)**|**PWMH**|S, n|<br>PWM output is output from the<br>specified output, in accordance<br>with the contents of the data<br>table that starts with S.|5|||||||

15-56

<!-- page: 319 -->
|Num-<br>ber|Name|Boolean|Operand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F174**<br> <br> <br>|**Pulse output**<br>**(Selectable data**<br>**table control**<br>**operation )**<br>|**SP0H**<br>|S, n<br>|Outputs the pulses from the<br>specified channel according to<br>the<br>data table specified by S.<br>|5|||||||
|**F175**<br> <br> <br>|<br>**Pulse output**<br>**(Linear**<br>**interpolation)**<br>|**SPSH**<br>|S, n<br>|<br>Pulses are output from channel,<br>in accordance with the<br>designated data table, so that<br>the path to the target position<br>forms a straight line.<br>|5|||||||
|**F176**<br> <br> <br>|**Pulse output**<br>**(Circular**<br>**interpolation)**<br>|**SPCH**<br>|S, n<br>|<br>Pulses are output from channel,<br>in accordance with the<br>designated data table, so that<br>the path to the target position<br>forms an arc.<br>|5|||||||
|**F177**<br>|**Pulse output**<br>**(Home return)**<br>|**HOME**<br>|S, n<br>|<br>Performs the home return<br>according to the specified data<br>table.<br>|7|||||||
|**F178**<br>|**Input pulse**<br>**measurement**<br>**(No. of pulses,**<br>**cycle for input**<br>**pulses)**|**PLSM**|S1, S2, D|<br>Measures the number of pulses<br>and cycle of pulses to be input<br>to the high-speed counter of the<br>specified channel.|5|||||||

15-57

<!-- page: 320 -->
|Num-<br>ber|Name|Boo-<br>lean|Operand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**High speed counter/Pulse output instruction for FP**Σ**/FP-X**<br> <br> <br> <br> <br>||||||||||||
|<br>**F0**<br> <br> <br> <br>|<br>**High-speed**<br>**counter and**<br>**Pulse output**<br>**controls**<br>|<br>**MV**<br>|<br>S, DT90052<br>|<br>Performs high-speed counter<br>and Pulse output controls<br>according to<br>the control code specified by<br>“S”. The control code is stored in<br>DT90052.<br>|5|||||||
|**F1**<br> <br> <br>|**Change and read**<br>**of the elapsed**<br>**value of high-**<br>**speed counter**<br>**and Pulse output**<br>|**DMV**<br>|FPΣ: <br>S, DT90044<br>FP-X:<br>S, DT90300<br>|<br>Transfers (S+1, S) to high-<br>speed counter and Pulse output<br>elapsed value area (DT90045,<br>DT90044).<br>|7|||||||
|**F1**<br> <br> <br>|**Change and read**<br>**of the elapsed**<br>**value of high-**<br>**speed counter**<br>**and Pulse output**<br>|**DMV**<br>|<br>FPΣ: <br>DT90044, D<br>FP-X:<br>DT90300, D<br>|<br>Transfers value in high-speed<br>counter and Pulse output<br>elapsed value area (DT90045,<br>DT90044) to (D+1, D).<br>|7|||||||
|**F166**<br> <br> <br> <br>|**Target value**<br>**much on (with**<br>**channel**<br>**specification)**<br>|**HC1S**<br>|<br>n, S, D<br>|<br>Turns output Yn on when the<br>elapsed value of the built-in<br>high-speed counter reaches the<br>target value of (S+1, S).<br>|11|||||||
|<br>**F167**<br> <br>|<br>**Target value**<br>**much off (with**<br>**channel**<br>**specification)**<br>|**HC1R**<br>|n, S, D<br>|<br>Turns output Yn off when the<br>elapsed value of the built-in<br>high-speed counter reaches the<br>target value of (S+1, S).<br>|11|||||||
|**F171**<br> <br> <br>|<br>**Pulse output**<br>**(with channel**<br>**specification)**<br>**(Trapezoidal**<br>**control and**<br>**home return)**<br>|**SPDH**<br>|S, n<br>|<br>Positioning pulses are output<br>from the specified channel, in<br>accordance with the contents of<br>the data table that starts with S.<br>|5|||||||
|**F172**<br> <br> <br>|<br>**Pulse output**<br>**(with channel**<br>**specification)**<br>**(JOG operation)**<br>|**PLSH**<br>|S, n<br>|Pulse strings are output from the<br>specified output, in accordance<br>with the contents of the data<br>table that starts with S.<br>|5|||||||
|**F173**<br> <br>|<br>**PWM output**<br>**(with channel**<br>**specification)**<br>|**PWMH**<br>|S, n<br>|<br>PWM output is output from the<br>specified output, in accordance<br>with the contents of the data<br>table that starts with S.<br>|5|||||||
|**F174**<br> <br> <br>|**Pulse output**<br>**(with channel**<br>**specification)**<br>**(Selectable data**<br>**table control**<br>**operation )**<br>|**SP0H**<br>|S, n<br>|<br>Outputs the pulses from the<br>specified channel according to<br>the<br>data table specified by S.<br>|5|||||||
|**F175**<br> <br> <br>|<br>**Pulse output**<br>**(Linear**<br>**interpolation)**<br>|**SPSH**<br>|S, n<br>|Pulses are output from channel,<br>in accordance with the<br>designated data table, so that<br>the path to the target position<br>forms a straight line.<br>|5|||<br>*2||||
|**F176**<br> <br> <br>|**Pulse output**<br>**(Circular**<br>**interpolation)**|**SPCH**|S, n|<br>Pulses are output from channel,<br>in accordance with the<br>designated data table, so that<br>the path to the target position<br>forms an arc.|5|||<br>*2||||

: Available,  : Not available, : Not available partially
*1) The elapsed value area differs depending on used channels.
*2) This instruction is available for FPΣ C32T2, C28P2, C32T2H and C28P2H.

15-58

<!-- page: 321 -->
|Num<br>-ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Screen display instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F180**<br> <br> <br>|<br>**FP-e screen**<br>**display**<br>**registration**<br>|<br>**SCR**<br>|S1, S2,<br>S3, S4<br>|Register the screen displayed on<br>the FP-e.<br>|9|<br>*1||||||
|<br>**F181**<br> <br>|<br>**FP-e screen**<br>**display**<br>**switching**<br>|**DSP**<br>|S|Specify the screen to be displayed<br>on the FP-e.|3|<br>*1||||||
|<br>**Basic function instruction**<br> <br> <br> <br> <br>||||||||||||
|<br>**F182**<br> <br>|<br>**Time**<br>**constant**<br>**processing**<br>|<br>**FILTR**<br>|S1, S2,<br>S3, D<br>|Executes the filter processing for<br>the specified input.<br>|9|||<br>*2|<br>*3|||
|**F183**<br> <br>|<br>**Auxiliary**<br>**timer (32-bit)**<br>|**DSTM**<br>|S, D|Turn on the specified output and<br>R900D after<br>0.01 s.× set value.|7||||||<br>*4|
|<br>**Data transfer instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F190**<br>**P190**<br>|<br>**Three 16-bit**<br>**data move**<br>|<br>**MV3**<br>**PMV3**<br>|S1, S2,<br>S3, D<br>|(S1)→(D), (S2)→(D+1),<br>(S3)→(D+2)<br>|10|||||||
|<br>**F191**<br>**P191**<br>|<br>**Three 32-bit**<br>**data move**<br>|<br>**DMV3**<br>**PDMV3**<br>|<br>S1, S2,<br>S3, D|<br>(S1+1, S1)→(D+1, D), (S2+1,<br>S2)→(D+3, D+2), (S3+1,<br>S3)→(D+5, D+4)|16|||||||
|<br>**Logic operation instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F215**<br>**P215**<br>|<br>**32-bit data**<br>**AND**<br>|<br>**DAND**<br>**PDAND**<br>|S1, S2,<br>D <br>|(S1+1, S1) AND (S2+1,<br>S2)→(D+1,<br>D)<br>|7 <br>|||||||
|**F216**<br>**P216**<br>|**32-bit data**<br>**OR**<br>|**DOR**<br>**PDOR**<br>|S1, S2,<br>D <br>|<br>(S1+1, S1) OR (S2+1, S2)→(D+1,<br>D)<br>|12|||||||
|<br>**F217**<br>**P217**<br>|<br>**32-bit data**<br>**XOR**<br>|<br>**DXOR**<br>**PDXOR**<br>|<br>S1, S2,<br>D <br>|<br> <br>{(S1+1, S1<br>) AND (S2+1, S2)} OR<br>{(S1+1, S1) AND (S2+1,<br>S2)}→(D+1, D)<br> <br>|12|||||||
|**F218**<br>**P218**<br>|**32-bit data**<br>**XNR**<br>|**DXNR**<br>**PDXNR**<br>|S1, S2,<br>D <br>|<br>{(S1+1, S1<br>) AND (S2+1, S2)} OR<br>{(S1+1, S1) AND (S2+1,<br>S2)}→(D+1, D)<br> <br>|12|||||||
|**F219**<br>**P219**<br>|**Double word**<br>**(32-bit) data**<br>**unites**<br>|**DUNI**<br>**PDUNI**<br>|S1, S2,<br>S3, D|<br>{(S1+1, S1) AND (S3+1, S3<br>)} OR<br>{(S2+1, S2) AND (S3+1,<br>S3)}→(D+1, D)|16|||||||
|<br> <br>**Data conversion instructions**<br> <br>  <br> <br> <br>||||||||||||
|<br>**F230**<br>**P230**<br> <br>|<br>**Time data**→ <br>**second**<br>**conversion**<br>|<br>**TMSEC**<br>**PTMSEC**<br>|S, D<br>|The specified time data ( a date<br>and time) is changed to the second<br>data.<br>|6|||<br>*5|<br>*6|<br>*7||
|<br>**F231**<br>**P231**<br>|<br>**Second**<br>**data**→** time**<br>**conversion**|**SECTM**<br>**PSECTM**|S, D|<br>The specified second data is<br>changed into time data (a date and<br>time).|6|||<br>*5|<br>*6|<br>*7||

: Available,  : Not available, : Not available partially
*1) This instruction is available for FP-e only.
*2) This instruction is available for FPΣ Ver. 3.10 or later.
*3) This instruction is only available for FP-X Ver.2.0 or later.
*4) This instruction is available for FP10SH Ver. 3.10 or later.
*5) This instruction is available for FPΣ 32k type.
*6) This instruction is available for FP-X Ver. 1.13 or later.
*7) This instruction is available for FP2/FP2SH Ver. 1.5 or later.FP10SH cannot be used.

15-59

<!-- page: 322 -->
|Num-<br>ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F235**<br>**P235**<br> <br>|**16-bit binary**<br>**data**→** Gray**<br>**code conversion**<br>|**GRY**<br>**PGRY**<br>|S, D<br>|Converts the 16-bit binary data of<br>“S” to gray codes, and the<br>converted result is stored in the “D”.<br>|6|||||||
|<br>**F236**<br>**P236**<br> <br>|<br>**32-bit binary**<br>**data**→** Gray**<br>**code conversion**<br>|**DGRY**<br>**PDGRY**<br>|S, D<br>|<br>Converts the 32-bit binary data of<br>(S+1, S) to gray code, and the<br>converted result is stored in the<br>(D+1, D).<br>|8|||||||
|**F237**<br>**P237**<br> <br>|**16-bit gray code**<br>→** binary data**<br>**conversion**<br>|**GBIN**<br>**PGBIN**<br>|S, D<br>|<br>Converts the gray codes of “S” to<br>binary data, and the converted<br>result is stored in the “D”.<br>|6|||||||
|<br>**F238**<br>**P238**<br> <br>|<br>**32-bit gray code**<br>→** binary data**<br>**conversion**<br>|**DGBIN**<br>**PDGBIN**<br>|S, D<br>|<br>Converts the gray codes of (S+1, S)<br>to binary data, and the converted<br>result is stored in the (D+1, D).<br>|8|||||||
|<br>**F240**<br>**P240**<br>|<br>**Bit line to bit**<br>**column**<br>**conversion**<br>|**COLM**<br>**PCOLM**<br>|S, n,<br>D <br>|<br>The values of bits 0 to 15 of “S” are<br>stored in bit “n” of (D to DC+15).<br>|8|||||||
|**F241**<br>**P241**<br>|<br>**Bit column to bit**<br>**line conversion**<br>|**LINE**<br>**PLINE**<br>|S, n,<br>D <br>|The values of bit “n” of (S) to (S+15)<br>are stored in bits 0 to 15 of “D”.<br>|8|||||||
|<br>**F250**<br>|<br>**Binary data**→ <br>**ASCII**<br>**conversion**<br>|<br>**BTOA**<br>|<br>S1,<br>S2, n,<br>D <br>|<br>Converts multiple binary data to<br>multiple ASCII data.<br>|12|||*1||||
|**F251**<br>|<br>**ASCII**→** binary**<br>**data conversion**<br>|**ATOB**<br>|<br>S1,<br>S2, n,<br>D <br>|Converts multiple ASCII data to<br>multiple binary data.<br>|12|||*1||||
|**F252**<br>|**ASCII data**<br>**check**<br>|**ACHK**<br>|<br>S1,<br>S2, n|Checks the ASCII data strings to be<br>used in F251 (ATOB) instruction.|10|||*2|*3|||
|<br> <br> <br> <br> <br>**Character strings instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F257**<br>**P257**<br> <br>|<br>**Comparing**<br>**character**<br>**strings**<br>|<br>**SCMP**<br>|S1,<br>S2<br>|These instructions compare two<br>specified character strings and<br>output the judgment results to a<br>special internal relay.<br>|10|||||||
|**F258**<br>**P258**<br>|**Character string**<br>**coupling**<br>|**SADD**<br>|S1,<br>S2, D<br>|<br>These instructions couple one<br>character string with another.<br>|12|||||||
|<br>**F259**<br>**P259**<br> <br>|<br>**Number of**<br>**characters in a**<br>**character string**<br>|**LEN**<br>|<br>S, D<br>|<br>These instructions determine the<br>number of characters in a character<br>string.<br>|6|||||||
|<br>**F260**<br>**P260**<br>|<br>**Search for**<br>**character string**<br>|**SSRC**<br>|S1,<br>S2, D<br>|<br>The specified character is searched<br>in a character string.<br>|10|||||||
|<br>**F261**<br>**P261**<br>|<br>**Retrieving data**<br>**from character**<br>**strings (right**<br>**side)**<br>|**RIGHT**<br>|<br>S1,<br>S2, D<br>|<br>These instructions retrieve a<br>specified number of characters from<br>the right side of the character string.<br>|8|||||||
|**F262**<br>**P262**<br> <br>|<br>**Retrieving data**<br>**from character**<br>**strings (left**<br>**side)**<br>|**LEFT**<br>|S1,<br>S2, D<br>|These instructions retrieve a<br>specified number of characters from<br>the left side of the character string.<br>|8|||||||
|**F263**<br>**P263**<br> <br>|<br>**Retrieving a**<br>**character string**<br>**from a character**<br>**string**<br>|**MIDR**<br>|S1,<br>S2,<br>S3, D<br>|These instructions retrieve a<br>character string consisting of a<br>specified number of characters from<br>the specified position in the<br>character string.<br>|10|||||||
|**F264**<br>**P264**<br> <br>|**Writing a**<br>**character string**<br>**to a character**<br>**string**<br>|**MIDW**<br>|S1,<br>S2, D,<br>n <br>|<br>These instructions write a specified<br>number of characters from a<br>character string to a specified<br>position in the character string.<br>|12|||||||
|**F265**<br>**P265**<br> <br>|<br>**Replacing**<br>**character**<br>**strings**|**SREP**|S, D,<br>p, n|<br>A specified number of characters in<br>a character string are rewritten,<br>starting from a specified position in<br>the character string.|12|||||||

: Available,  : Not available, : Not available partially
*1) This instruction is available for FPΣ 32k type.
*2) This instruction is available for FPΣ Ver. 3.10 or later.
*3) This instruction is only available for FP-X Ver.2.0 or later.

15-60

<!-- page: 323 -->
|Num-<br>ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Integer type data processing instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F270**<br>**P270**<br>|<br>**Maximum**<br>**value (word**<br>**data (16-bit))**<br>|<br>**MAX**<br>**PMAX**<br>|<br>S1,<br>S2, D<br>|Searches the maximum value in the<br>word data table between the “S1” and<br>“S2”, and stores it in the “D”. The<br>address relative to “S1” is stored in<br>“D+1”.<br>|8|*1||||||
|**F271**<br>**P271**<br> <br>|**Maximum**<br>**value (double**<br>**word data (32-**<br>**bit))**<br>|**DMAX**<br>**PDMAX**<br>|S1,<br>S2, D<br>|<br>Searches for the maximum value in<br>the double word data table between<br>the area selected with “S1” and “S2”,<br>and stores it in the “D”. The address<br>relative to “S1” is stored in “D+2”.<br>|8|*1||||||
|**F272**<br>**P272**<br> <br>|**Minimum value**<br>**(word data (16-**<br>**bit))**<br>|**MIN**<br>**PMIN**<br>|S1,<br>S2, D<br>|<br>Searches for the minimum value in<br>the word data table between the area<br>selected with “S1” and “S2”, and<br>stores it in the “D”. The address<br>relative to “S1” is stored in “D+1”.<br>|8|*1||||||
|**F273**<br>**P273**<br> <br>|**Minimum value**<br>**(double word**<br>**data (32-bit))**<br>|**DMIN**<br>**PDMIN**<br>|S1,<br>S2, D<br>|<br>Searches for the minimum value in<br>the double word data table between<br>the area selected with “S1” and “S2”,<br>and stores it in the “D”. The address<br>relative to “S1” is stored in “D+2”.<br>|8|*1||||||
|**F275**<br>**P275**<br> <br>|**Total and**<br>**mean values**<br>**(word data (16-**<br>**bit))**<br>|**MEAN**<br>**PMEAN**<br>|S1,<br>S2, D<br>|<br>The total value and the mean value of<br>the word data with sign from the area<br>selected with “S1” to “S2” are<br>obtained and stored in the “D”.<br>|8|*1||||||
|**F276**<br>**P276**<br> <br>|<br>**Total and**<br>**mean values**<br>**(double word**<br>**data (32-bit))**<br>|**DMEAN**<br>**PDMEAN**<br>|S1,<br>S2, D<br>|<br>The total value and the mean value of<br>the double word data with sign from<br>the area selected with “S1” to “S2”<br>are obtained and stored in the “D”.<br>|8|*1||||||
|**F277**<br>**P277**<br> <br>|<br>**Sort (word**<br>**data (16-bit))**<br>|**SORT**<br>**PSORT**<br>|S1,<br>S2,<br>S3<br>|<br>The word data with sign from the<br>area specified by “S1” to “S2” are<br>sorted in ascending order (the<br>smallest word is first) or descending<br>order (the largest word is first).<br>|8|*1||||||
|**F278**<br>**P278**<br> <br>|**Sort (double**<br>**word data (32-**<br>**bit))**<br>|**DSORT**<br>**PDSORT**<br>|S1,<br>S2,<br>S3<br>|<br>The double word data with sign from<br>the area specified by “S1” to “S2” are<br>sorted in ascending order (the<br>smallest word is first) or descending<br>order (the largest word is first).<br>|8|*1||||||
|**F282**<br>**P282**<br> <br>|**Scaling of**<br>**16-bit data**<br>|**SCAL**<br>**PSCAL**<br>|S1,<br>S2, D<br>|<br>The output value Y is found for the<br>input value X by performing scaling<br>for the given data table.<br>|8|*1||||||
|<br>**F283**<br>**P283**<br>|**Scaling of**<br>**32-bit data**<br>|**DSCAL**<br>**PDSCAL**<br>|S1,<br>S2, D<br>|<br>The output value Y is found for the<br>input value X by performing scaling<br>for the given data table.<br>|10|||||||
|**F284**<br>**P284**<br>|**Inclination**<br>**output of 16-bit**<br>**data**<br>|**RAMP**<br>|S1,<br>S2,<br>S3, D<br>|<br>Executes the linear output for the<br>specified time from the specified<br>initial value to the target value.|10|||*2||||
|<br> <br> <br>**Integer type non-linear function instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F285**<br>**P285**<br> <br>|<br>**Upper and**<br>**lower limit**<br>**control**<br>**(16-bit data)**|<br>**LIMT**<br>**PLIMT**|<br>S1,<br>S2,<br>S3, D|When S1>S3, S1→D <br>When S1<S3, S2→D <br>When S1<or = S3<or = S2, S3→D|10|*1||||||

: Available,  : Not available, : Not available partially
*1) This instruction is only available for FP-e Ver.1.2 or later.
*2) This instruction is only available for FP-X Ver.2.0 or later, and FPΣ Ver. 3.10 or later.

15-61

<!-- page: 324 -->
|Num-<br>ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F286**<br>**P286**<br> <br> <br>|**Upper and**<br>**lower limit**<br>**control**<br>**(32-bit data)**<br>|**DLIMT**<br>**PDLIMT**<br>|S1, S2,<br>S3, D<br>|When (S1+1, S1)>(S3+1, S3), (S1+1,<br>S1)→(D+1, D)<br>When (S2+1, S2)<(S3+1, S3), (S2+1,<br>S2)→(D+1, D)<br>When (S1+1, S1)<or = (S3+1, S3)<or<br>= (S2+1, S2), (S3+1, S3)→(D+1, D)<br>|16|*1||||||
|**F287**<br>**P287**<br> <br>|**Deadband**<br>**control**<br>**(16-bit data)**<br>|**BAND**<br>**PBAND**<br>|S1, S2,<br>S3, D<br>|<br>When S1>S3, S3−S1→D <br>When S2<S3, S3−S2→D <br>When S1<or = S3<or = S2, 0→D <br>|10|*1||||||
|<br>**F288**<br>**P288**<br> <br>|<br>**Deadband**<br>**control**<br>**(32-bit data)**<br>|**DBAND**<br>**PDBAND**<br>|S1, S2,<br>S3, D<br>|<br>When (S1+1, S1)>(S3+1, S3), (S3+1,<br>S3)−(S1+1, S1)→(D+1, D)<br>When (S2+1, S2)<(S3+1, S3), (S3+1,<br>S3)−(S2+1, S2)→(D+1, D)<br>When (S1+1, S1)<or = (S3+1, S3)<or<br>= (S2+1, S2),0→(D+1, D)<br>|16|*1||||||
|**F289**<br>**P289**<br> <br>|**Zone control**<br>**(16-bit data)**<br>|**ZONE**<br>**PZONE**<br>|S1, S2,<br>S3, D<br>|<br>When S3<0, S3+S1→D <br>When S3=0, 0→D <br>When S3>0, S3+S2→D <br>|10|*1||||||
|<br>**F290**<br>**P290**<br> <br>|**Zone control**<br>**(32-bit data)**<br>|**DZONE**<br>**PDZONE**<br>|S1, S2,<br>S3, D<br>|<br>When (S3+1, S3)<0, (S3+1,<br>S3)+(S1+1, S1)→(D+1, D)<br>When (S3+1, S3)=0, 0→(D+1, D)<br>When (S3+1, S3)>0, (S3+1,<br>S3)+(S2+1, S2)→(D+1, D)|16|*1||||||
|<br>**BCD type real number operation instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F300**<br>**P300**<br>|<br>**BCD type sine**<br>**operation**<br>|<br>**BSIN**<br>**PBSIN**<br>|<br>S, D<br>|SIN(S1+1, S1)→(D+1, D)<br>|6|||||||
|<br>**F301**<br>**P301**<br>|<br>**BCD type**<br>**cosine**<br>**operation**<br>|<br>**BCOS**<br>**PBCOS**<br>|S, D<br>|COS(S1+1, S1)→(D+1, D)<br>|6|||||||
|**F302**<br>**P302**<br>|<br>**BCD type**<br>**tangent**<br>**operation**<br>|**BTAN**<br>**PBTAN**<br>|S, D<br>|TAN(S1+1, S1)→(D+1, D)<br>|6|||||||
|**F303**<br>**P303**<br>|<br>**BCD type**<br>**arcsine**<br>**operation**<br>|**BASIN**<br>**PBASIN**<br>|S, D<br>|SIN~~-1~~(S1+1, S1)→(D+1, D)<br>|6|||||||
|**F304**<br>**P304**<br>|<br>**BCD type**<br>**arccosine**<br>**operation**<br>|**BACOS**<br>**PBACOS**<br>|S, D<br>|COS~~-1~~(S1+1, S1)→(D+1, D)<br>|6|||||||
|**F305**<br>**P305**<br>|<br>**BCD type**<br>**arctangent**<br>**operation**<br>|**BATAN**<br>**PBATAN**<br>|S, D<br>|TAN~~-1~~(S1+1, S1)→(D+1, D)<br>|6|||||||
|<br>**Floating-point type real number operation instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F309**<br>**P309**<br>|<br>**Floating-point**<br>**type data**<br>**move**<br>|<br>**FMV**<br>**PFMV**<br>|<br>S, D<br>|<br>(S+1, S)→(D+1, D)<br>|8|*2||||||
|**F310**<br>**P310**<br>|<br>**Floating-point**<br>**type data**<br>**addition**<br>|**F+**<br>**PF+**<br>|S1, S2,<br>D <br>|(S1+1, S1)+(S2+1, S2)→(D+1, D)<br>|14|*2||||||
|**F311**<br>**P311**<br>|<br>**Floating-point**<br>**type data**<br>**subtraction**<br>|**F-**<br>**PF-**<br>|S1, S2,<br>D <br>|(S1+1, S1)−(S2+1, S2)→(D+1, D)<br>|14|*2||||||
|**F312**<br>**P312**<br>|<br>**Floating-point**<br>**type data**<br>**multiplication**<br>|**F***<br>**PF***<br>|S1, S2,<br>D <br>|(S1+1, S1)×(S2+1, S2)→(D+1, D)<br>|14|*2||||||
|**F313**<br>**P313**<br>|<br>**Floating-point**<br>**type data**<br>**division**|**F%**<br>**PF%**|S1, S2,<br>D|(S1+1, S1)÷(S2+1, S2)→(D+1, D)|14|*2||||||

: Available,  : Not available, : Not available partially
*1) This instruction is only available for FP-e Ver.1.2 or later.
*2) This instruction is available for FP-e Ver.1.21 or later, and FP0 V2.1 or later.

15-62

<!-- page: 325 -->
|Num-<br>ber|Name|Boo-<br>lean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F314**<br>**P314**<br>|**Floating-point type**<br>**data sine operation**<br>|**SIN**<br>**PSIN**<br>|S, D<br>|SIN(S+1, S)→(D+1, D)<br>|10|*1||||||
|<br>**F315**<br>**P315**<br> <br>|<br>**Floating-point type**<br>**data cosine**<br>**operation**<br>|<br>**COS**<br>**PCOS**<br>|S, D<br>|COS(S+1, S)→(D+1, D)<br>|10|<br>*1||||||
|<br>**F316**<br>**P316**<br> <br>|<br>**Floating-point type**<br>**data tangent**<br>**operation**<br>|**TAN**<br>**PTAN**<br>|S, D<br>|TAN(S+1, S)→(D+1, D)<br>|10|*1||||||
|<br>**F317**<br>**P317**<br> <br>|<br>**Floating-point type**<br>**data arcsine**<br>**operation**<br>|**ASIN**<br>**PASIN**<br>|S, D<br>|SIN~~-1~~(S+1, S)→(D+1, D)<br>|10|*1||||||
|<br>**F318**<br>**P318**<br> <br>|<br>**Floating-point type**<br>**data arccosine**<br>**operation**<br>|**ACOS**<br>**PACOS**<br>|S, D<br>|COS~~-1~~(S+1, S)→(D+1, D)<br>|10|*1||||||
|<br>**F319**<br>**P319**<br>|<br>**Floating-point type**<br>**data arctangent**<br>**operation**<br>|**ATAN**<br>**PATAN**<br>|S, D<br>|TAN~~-1~~(S+1, S)→(D+1, D)<br>|10|*1||||||
|**F320**<br>**P320**<br>|<br>**Floating-point type**<br>**data natural**<br>**logarithm**<br>|**LN**<br>**PLN**<br>|S, D<br>|LN(S+1, S)→(D+1, D)<br>|10|*1||||||
|**F321**<br>**P321**<br>|<br>**Floating-point type**<br>**data exponent**<br>|**EXP**<br>**PEXP**<br> <br>|S, D<br>|EXP(S+1, S)→(D+1, D)<br>|10|*1||||||
|**F322**<br>**P322**<br>|**Floating-point type**<br>**data logarithm**<br>|<br>**LOG**<br>**PLOG**<br>|S, D<br>|LOG(S+1, S)→(D+1, D)<br>|10|*1||||||
|<br>**F323**<br>**P323**<br>|<br>**Floating-point type**<br>**data power**<br>|<br>**PWR**<br>**PPWR**<br>|S1,<br>S2, D<br>|(S1+1, S1) ^ (S2+1, S2)→(D+1,<br>D)<br>|14|<br>*1||||||
|<br>**F324**<br>**P324**<br>|<br>**Floating-point type**<br>**data square root**<br>|<br>**FSQR**<br>**PFSQR**<br>|<br>S, D<br>|<br> <br>√(S+1, S)→(D+1, D)<br>|10|<br>*1||||||
|<br>**F325**<br>**P325**<br>|<br>**16-bit integer data to**<br>**floating-point type**<br>**data conversion**<br>|<br>**FLT**<br>**PFLT**<br>|S, D<br>|<br>Converts the 16-bit integer data<br>with sign specified by “S” to real<br>number data, and the converted<br>data is stored in “D”.<br>|6|<br>*1||||||
|**F326**<br>**P326**<br>|**32-bit integer data to**<br>**floating-point type**<br>**data conversion**<br>|**DFLT**<br>**PDFLT**<br>|S, D<br>|<br>Converts the 32-bit integer data<br>with sign specified by (S+1, S) to<br>real number data, and the<br>converted data is stored in (D+1,<br>D).<br>|8|*1||||||
|**F327**<br>**P327**<br> <br>|**Floating-point type**<br>**data to 16-bit integer**<br>**conversion (the**<br>**largest integer not**<br>**exceeding the**<br>**floating-point type**<br>**data)**<br>|**INT**<br>**PINT**<br>|S, D<br>|<br>Converts real number data<br>specified by (S+1, S) to the 16-<br>bit integer data with sign (the<br>largest integer not exceeding the<br>floating-point data), and the<br>converted data is stored in “D”.<br>|8|*1||||||
|**F328**<br>**P328**<br> <br>|<br>**Floating-point type**<br>**data to 32-bit integer**<br>**conversion (the**<br>**largest integer not**<br>**exceeding the**<br>**floating-point type**<br>**data)**|**DINT**<br>**PDINT**|S, D|Converts real number data<br>specified by (S+1, S) to the 32-<br>bit integer data with sign (the<br>largest integer not exceeding the<br>floating-point data), and the<br>converted data is stored in (D+1,<br>D).|8|*1||||||

: Available,  : Not available, : Not available partially
*1) This instruction is available for FP-e Ver.1.21 or later, and FP0 V2.1 or later.

15-63

<!-- page: 326 -->
|Num-<br>ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F329**<br>**P329**<br> <br>|**Floating-point**<br>**type data to 16-bit**<br>**integer con-**<br>**version (rounding**<br>**the first decimal**<br>**point down to**<br>**integer)**<br>|**FIX**<br>**PFIX**<br>|S, D<br>|Converts real number data specified<br>by (S+1, S) to the 16-bit integer data<br>with sign (rounding the first decimal<br>point down), and the converted data<br>is stored<br>in “D”.<br>|8|*1||||||
|**F330**<br>**P330**<br> <br>|<br>**Floating-point**<br>**type data to 32-bit**<br>**integer con-**<br>**version (rounding**<br>**the first decimal**<br>**point down to**<br>**integer)**<br>|**DFIX**<br>**PDFIX**<br>|S, D<br>|Converts real number data specified<br>by (S+1, S) to the 32-bit integer data<br>with sign (rounding the first decimal<br>point down), and the converted data<br>is stored<br>in (D+1, D).<br>|8|*1||||||
|**F331**<br>**P331**<br> <br>|<br>**Floating-point**<br>**type data to 16-bit**<br>**integer con-**<br>**version (rounding**<br>**the first decimal**<br>**point off to**<br>**integer)**<br>|**ROFF**<br>**PROFF**<br>|S, D<br>|Converts real number data specified<br>by (S+1, S) to the 16-bit integer data<br>with sign (rounding the first decimal<br>point off), and the converted data is<br>stored in “D”.<br>|8|*1||||||
|**F332**<br>**P332**<br> <br>|<br>**Floating-point**<br>**type data to 32-bit**<br>**integer con-**<br>**version (rounding**<br>**the first decimal**<br>**point off to**<br>**integer)**<br>|**DROFF**<br>**PDROFF**<br>|S, D<br>|Converts real number data specified<br>by (S+1, S) to the 32-bit integer data<br>with sign (rounding the first decimal<br>point off), and the converted data is<br>stored in (D+1, D).<br>|8|*1||||||
|**F333**<br>**P333**<br> <br>|<br>**Floating-point**<br>**type data round-**<br>**ding the first**<br>**decimal point**<br>**down**<br>|**FINT**<br>**PFINT**<br>|S, D<br>|The decimal part of the real number<br>data specified in (S+1, S) is rounded<br>down, and the result is stored in<br>(D+1, D).<br>|8|*1||||||
|**F334**<br>**P334**<br>|<br>**Floating-point**<br>**type data round-**<br>**ding the first**<br>**decimal point off**<br>|**FRINT**<br>**PFRINT**<br>|S, D<br>|The decimal part of the real number<br>data stored in (S+1, S) is rounded<br>off, and the result is stored in (D+1,<br>D).<br>|8|*1||||||
|**F335**<br>**P335**<br>|<br>**Floating-point**<br>**type data sign**<br>**changes**<br>|**F+/-**<br>**PF+/-**<br>|S, D<br>|<br>The real number data stored in (S+1,<br>S) is changed the sign, and the<br>result is stored in (D+1, D).<br>|8|*1||||||
|**F336**<br>**P336**<br>|<br>**Floating-point**<br>**type data absolute**<br>|**FABS**<br>**PFABS**<br>|S, D<br>|<br>Takes the absolute value of real<br>number data specified by (S+1, S),<br>and the result (absolute value) is<br>stored in (D+1, D).<br>|8|*1||||||
|**F337**<br>**P337**<br>|**Floating-point**<br>**type data degree**<br>→** radian**<br>|**RAD**<br>**PRAD**<br>|S, D<br>|<br>The data in degrees of an angle<br>specified in (S+1, S) is converted to<br>radians (real number data), and the<br>result is stored in (D+1, D).<br>|8|*1||||||
|**F338**<br>**P338**<br> <br> <br>|**Floating-point**<br>**type data radian**<br>→** degree**<br>|**DEG**<br>**PDEG**<br>|S, D<br>|<br>The angle data in radians (real<br>number data) specified in (S+1, S) is<br>converted to angle data in degrees,<br>and the result is stored in (D+1, D).<br>|8|*1||||||
|<br> <br>**Floating-point type real number data processing instructions**<br> <br> <br> <br> <br>||||||||||||
|<br>**F345**<br>**P345**<br> <br>|<br>**Floating-point**<br>**type data compare**<br>|<br>**FCMP**<br>**PFCMP**<br>|<br>S1,<br>S2<br>|<br>(S1+1, S1)>(S2+1, S2)→ R900A: on<br>(S1+1, S1)=(S2+1, S2)→ R900B on<br>(S1+1, S1)<(S2+1, S2)→ R900C: on<br>|10|||||||
|<br>**F346**<br>**P346**<br> <br>|**Floating-point**<br>**type data band**<br>**compare**|**FWIN**<br>**PFWIN**|S1,<br>S2,<br>S3|<br>(S1+1, S1)>(S3+1, S3)→ R900A: on<br>(S2+1, S2)<or =(S1+1, S1)<or<br>=(S3+1, S3)→ R900B on<br>(S1+1, S1)<(S2+1, S2)→ R900C: on|14|||||||

: Available,  : Not available, : Not available partially
*1) This instruction is available for FP-e Ver.1.21 or later, and FP0 V2.1 or later.

15-64

<!-- page: 327 -->
|Num-<br>ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**F347**<br>**P347**<br>|**Floating-point**<br>**type data**<br>**upper and**<br>**lower limit**<br>**control**|**FLIMT**<br>**PFLIMT**|S1, S2,<br>S3, D|When (S1+1, S1)>(S3+1, S3),<br>(S1+1, S1)→(D+1, D)<br>When (S2+1, S2)<(S3+1, S3),<br>(S2+1, S2)→ (D+1, D)<br>When (S1+1, S1)<or = (S3+1,<br>S3)<or =(S2+1, S2), (S3+1,<br>S3)→(D+1, D)|17|||||||
|**F348**<br>**P348**<br>|**Floating-point**<br>**type data**<br>**dead-band**<br>**control**|**FBAND**<br>**PFBAND**|S1, S2,<br>S3, D|<br>When (S1+1, S1)>(S3+1, S3),<br>(S3+1, S3)−(S1+1, S1)→(D+1, D)<br>When (S2+1, S2)<(S3+1, S3),<br>(S3+1, S3)−(S2+1, S2)→ (D+1, D)<br>When (S1+1, S1)<or = (S3+1,<br>S3)<or =(S2+1, S2), 0.0→(D+1, D)|17|||||||
|**F349**<br>**P349**<br>|**Floating-point**<br>**type data**<br>**zone control**|**FZONE**<br>**PFZONE**|S1, S2,<br>S3, D|<br>When (S3+1, S3)<0.0,<br>(S3+1, S3)+(S1+1, S1)→(D+1, D)<br>When (S3+1, S3)=0.0, 0.0→ (D+1,<br>D)<br>When (S3+1, S3)>0.0, (S3+1,<br>S3)+(S2+1, S2)→(D+1, D)|17|||||||
|**F350**<br>**P350**<br>|**Floating-point**<br>**type data**<br>**maxi-mum**<br>**value**|**FMAX**<br>**PFMAX**|S1, S2,<br>D|<br>Searches the maximum value in the<br>real number data table between the<br>area selected with “S1” and “S2”,<br>and stores it in the (D+1, D). The<br>address relative to “S1” is stored in<br>(D+2).|8|||||||
|**F351**<br>**P351**<br> <br>|**Floating-point**<br>**type data**<br>**mini-mum**<br>**value**|**FMIN**<br>**PFMIN**|S1, S2,<br>D|<br>Searches the minimum value in the<br>real number data table between the<br>area selected with “S1” and “S2”,<br>and stores it in the (D+1, D). The<br>address relative to “S1” is stored in<br>(D+2).|8|||||||
|**F352**<br>**P352**<br> <br> <br>|**Floating-point**<br>**type data total**<br>**and mean**<br>**values**|**FMEAN**<br>**PFMEAN**|S1, S2,<br>D|<br>The total value and the mean value<br>of the real number data from the<br>area selected with “S1” to “S2” are<br>obtained. The total value is stored in<br>the (D+1, D) and the mean value is<br>stored in the (D+3, D+2).|8|||||||
|**F353**<br>**P353**<br> <br>|**Floating-point**<br>**type data sort**|**FSORT**<br>**PFSORT**|S1, S2,<br>S3|<br>The real number data from the area<br>specified by “S1” to “S2” are stored<br>in ascending order (the smallest<br>word is first) or descending order<br>(the largest word is first).|8|||||||
|**F354**<br>**P354**<br> <br>|**Scaling of**<br>**real number**<br>**data**|**FSCAL**<br>**PFSCAL**|S1, S2,<br>D|<br>Scaling (linearization) on a real<br>number data table is performed, and<br>the output (Y) to an input value (X)<br>is calculated.|12|||*1|*2|*3||

15-65

: Available,  : Not available, : Not available partially
*1) This instruction is available for FPΣ 32k type.
*2) This instruction is available for FP-X Ver. 1.13 or later.
*3) This instruction is available for FP2/FP2SH Ver. 1.5 or later. FP10SH cannot be used.

<!-- page: 328 -->
|Num-<br>ber|Name|Boolean|Ope-<br>rand|Description|Steps|FP0/FP-e|FP0R|FPΣ|FP-X|FP2|FP2SH/FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**Time series processing instruction**||||||||||||
|<br>**F355**<br> <br> <br>|<br>**PID processing**|<br>**PID**|S|PID processing is performed<br>depending on the control value<br>(mode and parameter) specified<br>by (S to S+2) and (S+4 to S+10),<br>and the result is stored in the<br>(S+3).|4|<br>*1||||||
|**F356**|**Easy PID**<br> <br>|**EZPID**|S1,<br>S2,<br>S3, S4|<br>Temperature control (PID) can be<br>easily performed using the image<br>of a temperature controller.|10|||<br>*2||||
|<br> <br> <br>**Compare instructions**||||||||||||
|<br>**F373**<br>**P373**<br> <br>|<br>**16-bit data**<br>**revision**<br>**detection**|**DTR**<br>**PDTR**|S, D|If the data in the 16-bit area<br>specified by “S” has changed<br>since the previous execution,<br>internal relay R9009 (carry flag)<br>will turn on. “D” is used to store<br>the data of the previous<br>execution.|6|||||||
|**F374**<br>**P374**<br> <br>|**32-bit data**<br>**revision**<br>**detection**|**DDTR**<br>**PDDTR**|S, D|<br>If the data in the 32-bit area<br>specified by (S+1, S) has changed<br>since the previous execution,<br>internal relay R9009 (carry flag)<br>will turn on. (D+1, D) is used to<br>store the data of the previous<br>execution.|6|||||||
|<br>**Index register bank processing instructions**||||||||||||
|<br>**F410**<br>**P410**<br>|<br>**Setting the**<br>**index register**<br>**bank number**|<br>**SETB**<br>**PSETB**|<br>n|Index register (I0 to ID) bank<br>number change over.|4|||||||
|<br>**F411**<br>**P411**<br>|<br>**Changing the**<br>**index register**<br>**bank number**|**CHGB**<br>**PCHGB**|n|Index register (I0 to ID) bank<br>number change over with<br>remembering preceding bank<br>number.|4|||||||
|**F412**<br>**P412**<br>|**Restoring the**<br>**index register**<br>**bank number**|**POPB**<br>**PPOPB**|-|<br>Changes index register (I0 to ID)<br>bank number back to the bank<br>before F411 (CHGB)/P411<br>(PCHGB) instruction.|2|||||||
|<br>**File register bank processing instructions**||||||||||||
|<br>**F414**<br>**P414**<br>|<br>**Setting the file**<br>**register bank**<br>**number**|<br>**SBFL**<br>**PSBFL**|<br>n|File register bank number change<br>over.|4||||||<br>*3|
|<br>**F415**<br>**P415**<br>|<br>**Changing the**<br>**file register**<br>**bank number**|**CBFL**<br>**PCBFL**|n|File register bank number change<br>over with remembering preceding<br>bank number.|4||||||<br>*3|
|<br>**F416**<br>**P416**<br> <br>|<br>**Restoring the**<br>**file register**<br>**bank number**|**PBFL**<br>**PPBFL**|-|<br>Changes file register bank<br>number back to the bank before<br>F415 (CBFL)/P415 (PCBFL)<br>instruction.|2||||||<br>*3|

: Available,  : Not available, : Not available partially
*1) This instruction is available for FP0 (V2.1 or later) only.
*2) This instruction is available for FP-X V.1.20 or later, and FPΣ 32k type.
*3) This instruction is not available for FP10SH.

15-66

<!-- page: 329 -->
### **15.4 Table of Error codes**
##  Difference in ERROR display

|Model|Display||Display method|
|---|---|---|---|
|<br>FP1,FP-M,FP2,FP3,FP10SH|<br>LED|ERROR.|<br>Continually lit|
|<br>FPΣ,FP0, FP0R, FP-X|<br>LED|<br>ERROR/ALARM|<br>Flashes/continually lit|
|<br>FP-e<br>|<br>Screen display|<br>ERR.|<br>Continually lit|

##  Error Confirmation When ERROR Turns ON

When the “ERROR” on the control unit (CPU unit) turns on or flashes, a self-diagnostic error or syntax
check error has occurred. Confirm the contents of the error and take the appropriate steps.

**-Error Confirmation Method**
Procedure:1.Use the programming tool software to call up the error code.
By executing the “STATUS DISPLAY”, the error code and content of error are displayed.
2.Check the error contents in the table of error codes using the error code ascertained above.

**-Syntax check error**
This is an error detected by the total check function when there is a syntax error or incorrect setting
written in the program. When the mode selector is switched to the RUN mode, the total check function
automatically activates and eliminates the possibility of incorrect operation from syntax errors in the
program.

**When a syntax check error is detected**
-ERROR turns on or flashes.
-Operation will not begin even after switching to the RUN mode.
-Remote operation cannot be used to change to RUN mode.

**Clearing a syntax check error**
By changing to the PROG. mode, the error will clear and the ERROR will turn off.

**Steps to take for syntax error**
Change to the PROG. mode, and then execute the total check function while online mode with the
programming tool connected. This will call up the content of error and the address where the error
occurred.
Correct the program while referring to the content of error.

15-67

<!-- page: 330 -->
**-Self-diagnostic Error**
This error occurs when the control unit (CPU unit) self-diagnostic function detects the occurrence of an
abnormality in the system. The self-diagnostic function monitors the memory abnormal detection, I/O
abnormal detection, and other devices.

**When a self-diagnostic error occurs**

- The ERROR turns on or flashes.

- The operation of the control unit (CPU unit) might stop depending on the content of error and the
system register setting.

- The error codes will be stored in the special data register DT9000(DT90000).

- In the case of operation error, the error address will be stored in the DT9017(DT90017) and
DT9018(DT90018).

**Clearing the self-diagnostic error**
At the “STATUS DISPLAY”, execute the “error clear”. Error codes 43 and higher can be cleared.
-You can use the initialize/test switch to clear an error. However, this will also clear the contents of
operation memory.
-Errors can also be cleared by turning off and on the power while in the PROG. mode.
However, the contents of operation memory, not stored with the hold type data, will also be cleared.
-The error can also be cleared depending on the self-diagnostic error set instruction F148(ERR).

**Steps to take for self-diagnostic error**
The steps to be taken will differ depending on the error contents. For more details, use the error code
obtained above and consult the table of self-diagnostic error codes.

##  MEWTOCOL-COM Transmission Errors

These are error codes from a PC or other computer device that occur during an abnormal response
when communicating with a PLC using MEWTOCOL-COM.

15-68

<!-- page: 331 -->
**15.4.1 Table of Syntax Check Error**

|Error<br>code|Name|Opera-<br>tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E1**|**Syntax**<br>**error**|Stops|A program with a syntax error has been written.<br>⇒ Change to PROG. mode and correct the<br>error.|A||||||||
|**E2**<br>**(Note) **|**Duplicated**<br>**output**<br>**error**|Stops|<br>Two or more OT(Out) instructions and<br>KP(Keep) instructions are programmed using<br>the same relay. Also occurs when using the<br>same timer/counter number.<br>⇒ Change to PROG. mode and correct the<br>program so that one relay<br>is not used for two or more OT instructions. Or,<br>set the duplicated output to “enable” in system<br>register 20. A timer/counter instruction double<br>definition error will be detected even if double<br>output permission has been selected.|A||||||||
|**E3**|**Not paired**<br>**error**|Stops|<br>For instructions which must be used in a pair<br>such as jump (JP and LBL), one instruction is<br>either missing or in an incorrect position.<br>⇒ Change to PROG. mode and enter the two<br>instructions which must<br>be used in a pair in the correct positions.|A||||||||
|**E4**|**Parameter**<br>**mismatch**<br>**error**|Stops|<br>An instruction has been written which does not<br>agree with system register settings. For<br>example, the number setting in a program does<br>not agree with the timer/counter range setting.<br>⇒ Change to PROG. mode, check the system<br>register settings, and change so that the<br>settings and the instruction agree.|A||||||||
|**E5**<br>**(Note)**|**Program**<br>**area error**|Stops|<br>An instruction which must be written in a<br>specific area (main program area or<br>subprogram area) has been written to a<br>different area (for example, a subroutine SUB<br>to RET is placed before an ED instruction).<br>⇒ Change to PROG. mode and enter the<br>instruction into the correct area.|A||||||||

A: Available
Note) This error is also detected if you attempt to execute a rewrite containing a syntax error during RUN.
In this case, nothing will be written to the CPU and operation will continue.

15-69

<!-- page: 332 -->
|Error<br>code|Name|Opera-<br>tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E6**|**Compile**<br>**memory**<br>**full error**|Stops|The program is too large to compile in the<br>program memory.<br>⇒ Change to PROG. mode and reduce the<br>total number of steps for the program.<br>-FP10SH<br>If memory expansion is possible, compilation<br>will become possible when the memory is<br>expanded.|A||||||A||
|**E7**|**High-level**<br>**instruction**<br>**type error**<br>|Stops|<br>In the program, high-level instructions, which<br>execute in every scan and at the leading edge<br>of the trigger, are programmed to be triggered<br>by one contact. (e.g. F0 (MV) and P0 (PMV)<br>are programmed using the same trigger<br>continuously.)<br>⇒ Correct the program so that the high-level<br>instructions executed in every scan and only<br>at the leading edge are triggered separately.|||A||||||
|**E8**|**High-level**<br>**instruction**<br>**operand**<br>**combina-**<br>**tion error**<br>|Stops|<br>There is an incorrect operand in an instruction<br>which requires a specific combination of<br>operands (for example, the operands must all<br>be of a certain type).<br>⇒ Enter the correct combination of operands.|A||||||||
|**E9**|<br>**No**<br>**program**<br>**error**|Stops|Program may be damaged.<br>⇒Try to send the program again.|||||||A||
|**E10**|<br>**Rewrite**<br>**during**<br>**RUN**<br>**syntax**<br>**error**|Conti-<br>nues|When inputting with the programming tool<br>software, a deletion, addition or change of<br>order of an instruction(ED, LBL, SUB, RET,<br>INT, IRET, SSTP, and STPE) that cannot<br>perform a rewrite during RUN is being<br>attempted. Nothing is written to the CPU.||||||A|||

A: Available

15-70

<!-- page: 333 -->
**15.4.2 Table of Self-Diagnostic Error**

|Error<br>code|Name|Opera-<br>tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E20**|**CPU error**<br>|Stops|Probably a hardware abnormality<br>⇒Please contact your dealer.||||||A|||
|**E21**|**RAM**<br>**error1**<br>|Stops|<br>Probably an abnormality in the internal RAM.<br>⇒Please contact your dealer.||||||A|||
|**E22**|<br>**RAM**<br>**error2**<br>|||||||||||
|**E23**|<br>**RAM**<br>**error3**<br>|||||||||||
|**E24**|<br>**RAM**<br>**error4**<br>|||||||||||
|**E25**|<br>**RAM**<br>**error5**<br>|||||||||||
|**E25**|<br>**Master**<br>**memory**<br>**model**<br>**unmatch**<br>**error**|Stops|The models of master memories are different.<br>Use the master memories created with the<br>same model.|||||A <br>*1)||||
|**E26**|<br>**User’s**<br>**ROM error**|Stops|FP-e,FP0,FP0R,FPΣ,and FP1<br>C14,C16:Probably a hardware abnormality.<br>⇒ Please contact your dealer.|A||||||||
|**E26**|<br>**User’s**<br>**ROM error**|Stops|FP-X:<br>When the master memory cassette is<br>mounted, the master memory cassette may<br>be damaged. Remove the master memory,<br>and check whether the ERROR turns off.<br>When the ERROR turned off, rewrite the<br>master memory as its contents are damaged,<br>and use it again.<br>When the ERROR does not turn off, please<br>contact your dealer.|||||||||
|**E26**|<br>**User’s**<br>**ROM error**|Stops|FP1 C24,C40,C56,C72,and FP-M:<br>Probably an abnormality in the memory unit<br>⇒Program the memory unit again and try to<br>operate. If the same error is detected, try to<br>operate with another memory unit.<br>|||||||||
|**E26**|<br>**User’s**<br>**ROM error**|Stops|FP2,FP2SH,FP10SH,and FP3:<br>There may be a problem with the installed<br>ROM.<br>-ROM is not installed.<br>-ROM contents are damaged.<br>-Program size stored on the ROM is larger<br>than the capacity of the ROM<br>⇒Check the contents of the ROM|||||||||
|**E27**|**Unit**<br>**installation**<br>**error**|Stops|<br>Units installed exceed the limitations.(i.e.,4 or<br>more link units)<br>⇒ Turn off the power and re-configure units<br>referring to the hardware manual.<br>|||A||||||
|**E28**|**System**<br>**register**<br>**error**|Stops|Probably an abnormality in the system<br>register.<br>⇒ Check the system register setting or<br>initialize the system registers.||||||A|||

*1) This error occurs on FP-X Ver2.0 or later. A: Available

15-71

<!-- page: 334 -->
|Error<br>code|Name|Opera-<br>tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E29**|**Configu-**<br>**ration**<br>**parameter**<br>**error**|Stops|A parameter error was detected in the<br>MEWNET-W2 configuration area. Set a<br>correct parameter.||||||A|||
|**E30**|<br>**Interrupt**<br>**error 0**|Stops|Probably a hardware abnormality.<br>⇒ Please contact your dealer.|||||||||
|**E31**|<br>**Interrupt**<br>**error 1**|Stops|An interrupt occurred without an interrupt<br>request . A hardware problem or error due to<br>noise is possible.<br>⇒ Turn off the power and check the noise<br>conditions.|A||||||||
|**E32**|**Interrupt**<br>**error 2**|Stops|<br>There is no interrupt program for an interrupt<br>which occurred.<br>⇒ Check the number of the interrupt program<br>and change it to agree with the interrupt<br>request..|A||||||||
|**E33**|**Multi-CPU**<br>**data**<br>**unmatch**<br>**error**|CPU2<br>Stops|<br>This error occurs when a FP3/FP10SH is<br>used as CPU2 for a multi-CPU system.<br>⇒Refer to “Multi-CPU system Manual”.|||||||A||
|**E34**|<br>**I/O status**<br>**error**|Stops|An abnormal unit is installed.<br>-FPΣ, FP0R(FP0R mode),FP-X, FP2,FP2SH<br>and FP10SH:<br>Check the contents of special data register<br>DT90036 and locate the abnormal unit. Then<br>turn off the power and replace the unit with a<br>new one.<br>-FP3:<br>Check the contents of special data register<br>DT9036 and locate the abnormal unit. Then<br>turn off the power and replace the unit with a<br>new one.|||A||||A||
|**E35**|**MEWNET-F**<br>**slave**<br>**illegal unit**<br>**error**|Stops|<br>A unit, which cannot be installed on the slave<br>station of the MEWNET-F link system, is<br>installed on the slave station.<br>⇒Remove the illegal unit from the slave<br>station.||||||A|||
|**E36**|**MEWNET-F**<br>**(remote**<br>**I/O)**<br>**limitation**<br>**error**|Stops|<br>The number of slots or I/O points used for<br>MEWNET-F(remote I/O) system exceeds the<br>limitation.<br>⇒Re-configure the system so that the<br>number of slots and I/O points is within the<br>specified range.||||||A|||
|**E37**|<br>**MEWNET-F**<br>**I/O**<br>**mapping**<br>**error**|Stops|<br>I/O overlap or I/O setting that is over the<br>range is detected in the allocated I/O and<br>MEWNET-F I/O map.<br>⇒Re-configure the I/O map correctly||||||A|||

A: Available

15-72

<!-- page: 335 -->
|Error<br>code|Name|Opera<br>-tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E38**|**MEWNET-F**<br>**slave I/O**<br>**terminal**<br>**mapping**<br>**error**|Stops|I/O mapping for remote I/O terminal<br>boards, remote I/O terminal units and I/O link<br>is not correct.<br>⇒Re-configure the I/O map for slave stations<br>according to the I/O points of the slave<br>stations.||||||A|||
|**E39**|**IC card**<br>**read error**|Stops|<br>When reading in the program from the IC<br>memory card(due to automatic reading<br>because of the dip switch setting or program<br>switching due to F14(PGRD) instruction):<br>- IC memory card is not installed.<br>- There is no program file or it is damaged.<br>- Writing is disabled.<br>- There is an abnormality in the<br>AUTOEXEC.SPG file.<br>- Program size stored on the card is larger<br>than the capacity of the CPU.<br>⇒Install an IC memory card that has the<br>program properly recorded and execute the<br>read once again.<br>|||||||A||
|**E40**|**I/O error**|Sele-<br>ctable|<br>Abnormal I/O unit.<br>FPΣ, FP-X:<br>Check the contents of special data register<br>DT90002 and abnormal FPΣ expansion unit<br>(application cassette for FP-X). Then check<br>the unit.<br>FP2 and FP2SH:<br>Check the contents of special data registers<br>DT90002,DT90003 and abnormal I/O unit.<br>Then check the unit.<br>Selection of operation status using system<br>register21:<br>-to continue operation, set 1<br>-to stop operation, set 0<br>Verification is possible in FPWIN GR/Pro at<br>“I/O error” in the status display function.<br>||||A|||||
|**E40**|**I/O error**|Sele-<br>ctable|MEWNET-TR communication error<br>FP3 and FP10SH:<br>Check the contents of special data<br>registers(FP3:DT9002,DT9003,FP10SH:DT9<br>0002,DT90003) and the erroneous master<br>unit and abnormal I/O unit. Then check the<br>unit.<br>Selection of operation status using system<br>register21:<br>-to continue operation, set 1<br>-to stop operation, set 0<br>Verification is possible in FPWIN GR/Pro at<br>“I/O error” in the status display function.|||||||||

A: Available

15-73

<!-- page: 336 -->
|Error<br>code|Name|Opera-<br>tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E41**|**Intelligent**<br>**unit error**|Selec-<br>table|An abnormality in an intelligent unit.<br>FPΣ, FP-X:<br>Check the contents of special data register<br>“DT90006” and locate the abnormal FP<br>intelligent unit (application cassette for FP-X).<br>FP2,FP2SH,and FP10SH:<br>Check the contents of special data registers<br>DT90006,DT90007 and locate the abnormal<br>intelligent unit. Then check the unit referring<br>to its manual..<br>Selection of operation status using system<br>register22:<br>-to continue operation, set 1<br>-to stop operation, set 0<br>FP3:<br>Check the contents of special data registers<br>DT9006,DT9007 and locate the abnormal<br>intelligent unit. Then check the unit referring<br>to its manual..<br>Selection of operation status using system<br>register22:<br>-to continue operation, set 1<br>-to stop operation, set 0<br>Verification is possible in FPWIN GR/Pro at<br>“I/O error” in the status display function.||||A|||||
|**E42**|**I/O unit**<br>**verify error**|Selec-<br>table|<br>I/O unit(Expansion unit) wiring condition has<br>changed compared to that at time of power-<br>up.<br>⇒ Check the contents of special data register<br>(FP0: DT9010,<br>FPΣ, FP-X: DT90010,DT90011) and locate<br>the erroneous expansion unit.<br>It checks whether an expansion connector is<br>in agreement.<br>⇒ Check the contents of special data register<br>(FP2,FP2SH,and<br>FP10SH:DT90010,DT90011,FP3<br>DT9010,DT9011)<br>Selection of operation status using system<br>register23:<br>-to continue operation, set 1<br>-to stop operation, set 0<br>Verification is possible in FPWIN GR/Pro at<br>“I/O error” in the status display function.||A|||||||

15-74

A: Available

<!-- page: 337 -->
|Error<br>code|Name|Opera-<br>tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E43**|**System**<br>**watching**<br>**dog timer**<br>**error**|Selec-<br>table|Scan time required for program execution<br>exceeds the setting of the system watching<br>dog timer.<br>⇒ Check the program and modify it so that<br>the program can execute a scan within the<br>specified time.<br>Selection of operation status using system<br>register24:<br>-to continue operation, set 1<br>-to stop operation, set 0|||||||A||
|**E44**|**Slave**<br>**station**<br>**connecting**<br>**time error**<br>**for**<br>**MEWNET-F**<br>**system**|Selec-<br>table|<br>The time required for slave station<br>connection exceeds the setting of the system<br>register 35.<br>Selection of operation status using system<br>register25:<br>-to continue operation, set 1<br>-to stop operation, set 0||||||A|||
|**E45**|<br>**Operation**<br>**error**|Selec-<br>table|Operation became impossible when a high-<br>level instruction was executed.<br>Selection of operation status using system<br>register26:<br>-to continue operation, set K1<br>-to stop operation, set K0<br>The address of operation error can be<br>confirmed in either special data registers<br>DT9017 and DT9018, or DT90017 and<br>DT90018. (It varies according to the model to<br>be used.)<br>DT9017, DT9018: FP-e, FP0,<br>FP0R(FP0 mode)<br>DT90017, DT90018: FP∑, FP-X,<br>FP0R(FP0R mode),<br>FP2, FP2SH, FP10SH<br>Verification is possible in FPWIN GR/Pro at<br>“I/O error” in the status display function.|A||||||||

A: Available

15-75

<!-- page: 338 -->
|Error<br>code|Name|Opera-<br>tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E46**|**Remote**<br>**I/O**<br>**commu-**<br>**nication**<br>**error**|Selec-<br>table|S-LINK error Occurs only in FP0-SL1<br>When one of the S-LINK errors (ERR1, 3 or<br>4) has been detected, error code E46 (remote<br>I/O (S-LINK) communication error) is stored.<br>Selection of operation status using system<br>register27:<br>-to continue operation, set K1<br>-to stop operation, set K0<br>||A|||||||
|**E46**|**Remote**<br>**I/O**<br>**commu-**<br>**nication**<br>**error**|Selec-<br>table|<br>MEWNET-F communication error<br>A communication abnormally was caused by<br>a transmission cable or during the power-<br>down of a slave station.<br>FP2, FP2SH, and FP10SH:<br> Check the contents of special data registers<br>DT90131 to DT90137 and locate the<br>abnormal slave station and recover the<br>communication condition.<br>FP3:<br> Check the contents of special data registers<br>DT9131 to DT9137 and locate the abnormal<br>slave station and recover the communication<br>condition.<br>Selection of operation status using system<br>register27:<br>-to continue operation, set K1<br>-to stop operation, set K0||||||A|||
|**E47**|**MEW-NET-**<br>**F **<br>**attribute**<br>**error**|Selec-<br>table|<br>In the unit on the slave station, an<br>abnormality such as:<br>-missing unit<br>-abnormal intelligent unit was detected.<br>FP2, FP2SH, and FP10SH:<br>Check the contents of special data registers<br>DT90131 to DT90137 and locate the<br>abnormal slave station and recover the slave<br>condition.<br>FP3:<br>Check the contents of special data registers<br>DT9131 to DT9137 and locate the abnormal<br>slave station and recover the slave condition.<br>Selection of operation status using system<br>register28:<br>-to continue operation, set 1<br>-to stop operation, set 0||||||A|||
|**E49**|**Expansion**<br>**unit power**<br>**supply**<br>**sequence**<br>**error**|Stops|<br>The power supply for the expansion unit was<br>turned on after the control unit.<br>Turn on the power supply for the expansion<br>unit at the same time or before the control<br>unit is turned on.|||||A||||
|**E50**<br>|<br>**Backup**<br>**battery**<br>**error**|Conti-<br>nues|The voltage of the backup battery lowered or<br>the backup battery of control unit is not<br>installed.<br>⇒ Check the installation of the backup<br>battery and then replace battery if necessary.<br>By setting the system register 4, you can<br>disregard this self-diagnostic error.||||A|||||

15-76

<!-- page: 339 -->
|Error<br>code|Name|Opera-<br>tion<br>status|Description and steps to take|FP-e|FP0|FP0R|FPΣ|FP-X|FP2|FP2SH|FP10SH|
|---|---|---|---|---|---|---|---|---|---|---|---|
|**E51**|**MEWNET-F**<br>**terminal**<br>**station**<br>**error**|Conti-<br>nues|Terminal station setting was not properly<br>performed.<br>Check stations at both ends of the<br>communication path, and set them in the<br>terminal station using the dip switches.||||||A|||
|**E52**|**MEWNET-F**<br>**I/O update**<br>**synchro-**<br>**nous error**<br>|Conti-<br>nues|<br>Set the INITIALIZE/TEST<br>selecto1inmjvbgycfrde892 r to the<br>INITIALIZE position while keeping the mode<br>selector in the RUN position. If the same<br>error occurs after this, please contact your<br>dealer.||||||A|||
|**E53**|**Multi-CPU**<br>**I/O regis-**<br>**tration**<br>**error**<br>**(CPU2**<br>**only)**|Conti-<br>nues|<br>Abnormality was detected when the multi-<br>CPU system was used.<br>Please contact your dealer.||||||||A|
|**E54**|<br>**IC memory**<br>**card back-**<br>**up battery**<br>**error**|Conti-<br>nues|The voltage of the backup battery for the IC<br>memory card lowered. The BATT.LED does<br>not turn on.<br>Charge or replace the backup battery of IC<br>memory card.(The contents of the IC<br>memory card cannot be guaranteed.)|||||||A||
|**E55**|**IC memory**<br>**card back-**<br>**up battery**<br>**error**|Cont-<br>inues|<br>The voltage of the backup battery for IC<br>memory card lowers. The BATT.LED does<br>not turn on.<br>Charge or replace the backup battery of IC<br>memory card.<br>(The contents of the IC memory card cannot<br>be guaranteed.)|||||||A||
|**E56**|**Incompati-**<br>**ble IC**<br>**memory**<br>**card error**|Cont-<br>inues|<br>The IC memory card installed is not<br>compatible.<br>Replace the IC memory card compatible<br>with FP2SH/FP10SH.|||||||A||
|**E57**|<br>**No unit for**<br>**the**<br>**configu-**<br>**ration**|Conti-<br>nues|MEWNET-W2/MCU<br>The MEWNET-W2 link unit or<br>MCU(Multi communication unit) is not<br>installed in the slot specified using the<br>configuration data.<br>Either install a unit in the specified slot or<br>change the parameter.||||||A|||
|**E100**<br>**to**<br>**E199**|**Self-**<br>**diagnostic**<br>**error set**<br>**by F148**<br>**(ERR)/P148**<br>**(PERR)**<br>**instruction**|Stop|<br>The error specified by the F148<br>(ERR)/P148(PERR) instruction is occurred.<br>⇒ Take steps to clear the error condition<br>according to the specification you chose.|A||||||||
|<br>**E200**<br>**to**<br>**E299**||Conti-<br>nues||A||||||||

A :Available

15-77

<!-- page: 340 -->
**15.4.3 Table of MEWTOCOL-COM Communication Error**

|Error<br>code|Name|Description|
|---|---|---|
|**!21**|**NACK error**|Link system error|
|<br>**!22**|<br>**WACK error**|<br>Link system error|
|<br>**!23**|<br>**Unit No. overlap**|<br>Link system error|
|<br>**!24**|<br>**Transmission format**<br>**error**|<br>Link system error|
|**!25**|<br>**Link unit hardware**<br>**error**|Link system error|
|**!26**|<br>**Unit No. setting error**|Link system error|
|<br>**!27**|<br>**No support error**|<br>Link system error|
|<br>**!28**|<br>**No response error**|<br>Link system error|
|<br>**!29**|<br>**Buffer closed error**|<br>Link system error|
|<br>**!30**|<br>**Time-out error**|<br>Link system error|
|<br>**!32**|<br>**Transmission**<br>**impossible error**|<br>Link system error|
|**!33**|<br>**Communication stop**|Link system error|
|<br>**!36**|<br>**No destination error**|<br>Link system error|
|<br>**!38**|<br>**Other communication**<br>**error**|<br>Link system error|
|**!40**|<br>**BCC error**|A transfer error occurred in the received data.|
|<br>**!41**|<br>**Format error**|<br>A command was received that does not fit the format.|
|<br>**!42**|<br>**No support error**|<br>A command was received that is not supported.|
|<br>**!43**|<br>**Multiple frames**<br>**procedure error**|<br>A different command was received when processing multiple<br>frames.|
|**!50**|<br>**Link setting error**|<br>A route number that does not exist was specified. Verify the route<br>number by designating the transmission station.|
|**!51**|**Transmission**<br>**time-out error**|<br>Transmission to another device not possible because transmission<br>buffer is congested.|
|**!52**|<br>**Transmit disable**<br>**error**|<br>Transmission processing to another device is not possible.(Link<br>unit runaway, etc.)|
|**!53**|<br>**Busy error**|<br>Command process cannot be received because of multiple frame<br>processing. Or, cannot be received because command being<br>processed is congested.|
|**!60**|**Parameter error**|<br>Content of specified parameter does not exist or cannot be used.|
|<br>**!61**|<br>**Data error**|<br>There was a mistake in the contact, data area, data number<br>designation, size designation, range, or format designation.|
|**!62**|**Registration over**<br>**error**|<br>Operation was does when number of registrations was exceeded<br>or when there was no registration.|
|**!63**<br>|<br>**PC mode error**|<br>PC command that cannot be processed was executed during RUN<br>mode.|

15-78

<!-- page: 341 -->
|Error<br>code|Name|Description|
|---|---|---|
|**!64**|**External memory**<br>**error**|An abnormality occurred when loading RAM to ROM/IC memory<br>card. There may be a problem with the ROM or IC memory card.<br>-When loading, the specified contents exceeded the capacity.<br>-Write error occurs.<br>-ROM or IC memory card is not installed.<br>-ROM or IC memory card does not conform to specifications<br>-ROM or IC memory card board is not installed.|
|**!65**|**Protect error**|<br>A program or system register write operation was executed when<br>the protect mode (password setting or DIP switch, etc.)or ROM<br>operation mode was being used.|
|**!66**|**Address error**|<br>There was an error in the code format of the address data.<br>Also. when exceeded or insufficient of address data, there was a<br>mistake in the range designation.|
|**!67**|**No program error**<br>**and No data error**|<br>Cannot be read because there is no program in the program<br>area or the memory contains an error. Or, reading was attempted<br>of data that was not registered.|
|**!68**|**Rewrite during RUN**<br>**error**|<br>When inputting with programming tool software, editing of an<br>instruction (ED, SUB, RET, INT, IRET, SSTP, and STPE) that<br>cannot perform a rewrite during RUN is being attempted.<br>Nothing is written to the CPU.|
|**!70**|**SIM over error**|<br>Program area was exceeded during a program write process.|
|<br>**!71**<br>|<br>**Exclusive access**<br>**control error**|<br>A command that cannot be processed was executed at the same<br>time as a command being processed.|

15-79

<!-- page: 342 -->
### **15.5 MEWTOCOL-COM Communication Commands**

|Command name|Code|Description|
|---|---|---|
|<br>**Read contact area**|<br>RC<br>(RCS)<br>(RCP)<br>(RCC)<br>|<br>Reads the on and off status of contact.<br>- Specifies only one point.<br>- Specifies multiple contacts.<br>- Specifies a range in word units.|
|**Write contact area**|<br>WC<br>(WCS)<br>(WCP)<br>(WCC)|<br>Turns contacts on and off.<br>- Specifies only one point.<br>- Specifies multiple contacts.<br>- Specifies a range in word units.|
|**Read data area**|<br>RD|<br>Reads the contents of a data area.|
|<br>**Write data area**|<br>WD|<br>Writes data to a data area.|
|<br>**Read timer/counter set value area**|<br>RS|<br>Reads the value set for a timer/counter.|
|<br>**Write timer/counter set value area**|<br>WS|<br>Writes a timer/counter setting value.|
|<br>**Read timer/counter elapsed value area**|<br>RK|<br>Reads the timer/counter elapsed value.|
|<br>**Write timer/counter elapsed value area**|<br>WK|<br>Writes the timer/counter elapsed value.|
|<br>**Register or Reset contacts monitored**|<br>MC|<br>Registers the contact to be monitored.|
|<br>**Register or Reset data monitored**|<br>MD|<br>Registers the data to be monitored.|
|<br>**Monitoring start**|<br>MG|<br>Monitors a registered contact or data using the<br>code “MC or MD”.|
|**Preset contact area (fill command)**|SC|<br>Embeds the area of a specified range in a 16-<br>point on and off pattern.|
|**Preset data area (fill command)**|SD|<br>Writes the same contents to the data area of a<br>specified range.|
|**Read system register**|RR|<br>Reads the contents of a system register.|
|<br>**Write system register**|<br>WR|<br>Specifies the contents of a system register.|
|<br>**Read the status of PLC**|<br>RT|<br>Reads the specifications of the programmable<br>controller and error codes if an error occurs.|
|**Remote control**|RM|<br>Switches the operation mode of the<br>programmable controller.|
|**Abort**<br>|AB|<br>Aborts communication.|

15-80

<!-- page: 343 -->
### **15.6 Hexadecimal/Binary/BCD**

|Decimal|Hexadecimal|Binary data|BCD data<br>(Binary Coded Decimal)|
|---|---|---|---|
|**0 **<br>**1 **<br>**2 **<br>**3 **<br>**4 **<br>**5 **<br>**6 **<br>**7 **|0000<br>0001<br>0002<br>0003<br>0004<br>0005<br>0006<br>0007|00000000  00000000<br>00000000  00000001<br>00000000  00000010<br>00000000  00000011<br>00000000  00000100<br>00000000  00000101<br>00000000  00000110<br>00000000  00000111|<br>0000  0000  0000  0000<br>0000  0000  0000  0001<br>0000  0000  0000  0010<br>0000  0000  0000  0011<br>0000  0000  0000  0100<br>0000  0000  0000  0101<br>0000  0000  0000  0110<br>0000  0000  0000  0111|
|<br>**8 **<br>**9 **<br>**10**<br>**11**<br>**12**<br>**13**<br>**14**<br>**15**|<br>0008<br>0009<br>000A<br>000B<br>000C<br>000D<br>000E<br>000F|<br>00000000  00001000<br>00000000  00001001<br>00000000  00001010<br>00000000  00001011<br>00000000  00001100<br>00000000  00001101<br>00000000  00001110<br>00000000  00001111|<br>0000  0000  0000  1000<br>0000  0000  0000  1001<br>0000  0000  0001  0000<br>0000  0000  0001  0001<br>0000  0000  0001  0010<br>0000  0000  0001  0011<br>0000  0000  0001 0100<br>0000  0000  0001  0101|
|<br>**16**<br>**17**<br>**18**<br>**19**<br>**20**<br>**21**<br>**22**<br>**23**|<br>0010<br>0011<br>0012<br>0013<br>0014<br>0015<br>0016<br>0017|<br>00000000  00010000<br>00000000  00010001<br>00000000  00010010<br>00000000  00010011<br>00000000  00010100<br>00000000  00010101<br>00000000  00010110<br>00000000  00010111|<br>0000  0000  0001  0110<br>0000  0000  0001  0111<br>0000  0000  0001  1000<br>0000  0000  0001  1001<br>0000  0000  0010  0000<br>0000  0000  0010  0001<br>0000  0000  0010  0010<br>0000  0000  0010  0011|
|<br>**24**<br>**25**<br>**26**<br>**27**<br>**28**<br>**29**<br>**30**<br>**31**|<br>0018<br>0019<br>001A<br>001B<br>001C<br>001D<br>001E<br>001F|<br>00000000  00011000<br>00000000  00011001<br>00000000  00011010<br>00000000  00011011<br>00000000 00011100<br>00000000  00011101<br>00000000  00011110<br>00000000  00011111|<br>0000  0000  0010  0100<br>0000  0000  0010  0101<br>0000  0000  0010  0110<br>0000  0000  0010  0111<br>0000  0000  0010  1000<br>0000  0000  0010  1001<br>0000  0000  0011  0000<br>0000  0000  0011  0001|
|<br>**. **<br>**. **<br>**. **<br>**63**<br>**. **<br>**. **<br>**. **<br>**255**<br>**. **<br>**. **<br>**. **<br>**9999**|<br>**. **<br>**. **<br>**.** <br>003F<br>**. **<br>**. **<br>**.** <br>00FF<br>**. **<br>**. **<br>**.** <br>270F|<br>**. **<br>**. **<br>**.** <br>00000000  00111111<br>**. **<br>**. **<br>**.** <br>00000000  11111111<br>**. **<br>**. **<br>**.** <br>00100111  00001111|<br>**. **<br>**. **<br>**.** <br>0000  0000  0110  0011<br>**. **<br>**. **<br>**.** <br>0000 0010  0101  0101<br>**. **<br>**. **<br>**.** <br>1001  1001  1001  1001|

15-81

<!-- page: 344 -->
### **15.7 ASCII Codes**

15-82

<!-- page: 345 -->
**Record of changes**

|Manual No.|Date|Desceiption of changes|
|---|---|---|
|ARCT1F475E<br>ARCT1F475E-1<br>ARCT1F475E-2<br> <br> <br> <br> <br> <br>ARCT1F475E-3<br> <br>|May.2009<br>Sep.2009<br>Aug.2011<br> <br> <br> <br> <br> <br>Jul.2013|First Edition<br>2nd Edition<br>3rd Edition<br>Addition<br>-FP0R Control Unit(RS485 Type)<br>-FP0R Expansion Unit<br>Error correction<br>4th Edition|

<!-- page: 346 -->


<!-- page: 347 -->


<!-- page: 348 -->

