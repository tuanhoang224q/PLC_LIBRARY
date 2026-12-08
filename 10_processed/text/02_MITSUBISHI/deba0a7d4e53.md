---
doc_id: deba0a7d4e53
source: 00_raw/02_MITSUBISHI/sh080041x_c9ec0c5c706d.pdf
pages: 210
---

<!-- page: 1 -->
### MELSEC-Q/L/QnA Programming Manual (SFC)

<!-- page: 2 -->


<!-- page: 3 -->
#### **SAFETY PRECAUTIONS**

Before using MELSEC-Q, -L, or -QnA series programmable controllers, please read the manuals included with each product

and the relevant manuals introduced in those manuals carefully, and pay full attention to safety to handle the product correctly.

Make sure that the end users read the manuals included with each product, and keep the manuals in a safe place for future

reference.
#### **CONDITIONS OF USE FOR THE PRODUCT**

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

Notwithstanding the above, restrictions Mitsubishi may in its sole discretion, authorize use of the PRODUCT in one or

more of the Prohibited Applications, provided that the usage of the PRODUCT is limited only for the specific

applications agreed to by Mitsubishi and provided further that no special quality assurance or fail-safe, redundant or

other safety features which exceed the general specifications of the PRODUCTs are required. For details, please

contact the Mitsubishi representative in your region.
#### **INTRODUCTION**

Thank you for purchasing the Mitsubishi MELSEC-Q/L/QnA series programmable controllers.

Before using the product, please read this manual carefully and develop familiarity with the functions and performance of the

MELSEC-Q/L/QnA series programmable controllers to handle the product correctly.

When applying the program examples provided in this manual to an actual system, ensure the applicability and confirm that it

will not cause system control problems.

Please make sure that the end users read this manual.

###### **1**

<!-- page: 4 -->
2
CONTENTS
SAFETY PRECAUTIONS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .1
CONDITIONS OF USE FOR THE PRODUCT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .1
INTRODUCTION. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .1
RELEVANT MANUALS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .5
TERMS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .6
CHAPTER 1 GENERAL DESCRIPTION
7
1.1
Description of SFC Program . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
1.2
SFC (MELSAP3) Features. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
CHAPTER 2 SYSTEM CONFIGURATION
18
2.1
Applicable CPU modules . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
2.2
Peripheral devices for SFC programs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
CHAPTER 3 SPECIFICATIONS
20
3.1
Performance Specifications Related to SFC Programs. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
3.2
Device List . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
3.3
Processing Time . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
Processing time for SFC program . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
Processing time for S(P).SFCSCOMR instruction and S(P).SFCTCOMR instruction. . . . . . . . . . . . . . . . . . . . . 39
3.4
Calculating the SFC Program Capacity. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
Method for calculating the SFC program capacity. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
Number of steps required for expressing the SFC diagram as SFC dedicated instructions . . . . . . . . . . . . . . . . 42
CHAPTER 4 SFC PROGRAM CONFIGURATION
43
4.1
List of SFC Diagram Symbols . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
4.2
Steps. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
Step (without step attribute). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
Initial step . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 50
Dummy step . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
Coil HOLD step . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
Operation HOLD step (without transition check) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 53
Operation HOLD step (with transition check) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 54
Reset step . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
Block START step (with END check). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57
Block START step (without END check) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58
End step . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
Instructions that cannot be used with operation outputs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 62
4.3
Transition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
Serial transition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
Selection transition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 66
Parallel transition. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 69
Jump transition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 73
Precautions when creating sequence programs for operation outputs (steps) and transition conditions . . . . . . 74
4.4
Controlling SFC Programs by Instructions (SFC Control Instructions). . . . . . . . . . . . . . . . . . . . . . . . . . . . 77
Step operation status check instruction (LD, LDI, AND, ANI, OR, ORI) [Sn/BLm\Sn]. . . . . . . . . . . . . . . . . . . . . 81
Forced transition check instruction (LD, LDI, AND, ANI, OR, ORI) [TRn/BLm\TRn] . . . . . . . . . . . . . . . . . . . . . . 83
Block operation status check instruction (LD, LDI, AND, ANI, OR, ORI) [BLm] . . . . . . . . . . . . . . . . . . . . . . . . . 85

<!-- page: 5 -->
3
CONTENTS
Active step batch readout (MOV and DMOV) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 87
Active step batch readout (BMOV) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90
Block START & END instructions (SET, RST) [BLm]. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 94
 Block STOP and RESTART instructions (PAUSE, RSTART) [BLm]. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96
Step START and END instructions (SET, RST) [Sn/BLm\Sn] . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 99
 Forced transition EXECUTE & CANCEL instructions (SET, RST) [TRn/BLm\TRn] . . . . . . . . . . . . . . . . . . . . . 103
Active step change instruction (SCHG). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 105
Block switching instruction (BRSET) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
4.5
SFC Information Devices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108
Block START/END bit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
Step transition bit. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
Block STOP/RESTART bit. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
Block STOP mode bit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115
Continuous transition bit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 117
Number of active steps register. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 119
4.6
Step Transition Watchdog Timer . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 120
4.7
SFC Operation Mode Setting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 122
SFC program start mode. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 123
Block 0 START condition. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125
Output mode at block STOP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126
Periodic execution block setting . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 128
Operation mode at double block START . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129
Operation mode at transition to active step (double step START) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 130
4.8
SFC Comment Readout Instruction. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133
SFC comment readout instruction (S(P). SFCSCOMR) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 134
SFC transition comment readout instruction (S(P). SFCTCOMR) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .140
CHAPTER 5 SFC PROGRAM PROCESSING SEQUENCE
147
5.1
Whole Program Processing of Basic Model QCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147
Whole program processing sequence. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 147
5.2
QCPU (except Basic model QCPU), LCPU, QnACPU. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 148
Whole program processing sequence. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 148
Execution type designation by instructions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 150
SFC program for program execution management. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 152
5.3
SFC Program Processing Sequence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
SFC program execution. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
Block execution sequence. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 156
Step execution sequence . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 157
Continuous transition ON/OFF operation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 158
CHAPTER 6 SFC PROGRAM EXECUTION
161
6.1
SFC Program START and STOP. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 161
SFC program resumptive START procedure. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 162
6.2
Block START and END . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163
Block START methods. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 163
Block END methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 164
6.3
Block Temporary Stop and Restart Methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 165
Block STOP methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 165
Restarting a stopped block . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 167

<!-- page: 6 -->
4
6.4
Step START (Activate) and END (Deactivate) Methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168
Step START (activate) methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168
Step END (deactivate) methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 168
Changing an active step status
(Not available for Basic model QCPU, Universal model QCPU, and LCPU) . . . . . . . . . . . . . . . . . . . . . . . . . . 169
6.5
Operation Methods for Continuous Transition. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 170
6.6
Operation at Program Change . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 171
Operation at program change made by write to PLC . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 172
Program change by online change . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 172
Online change (inactive block) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 173
APPENDICES
178
Appendix 1 Special Relay and Special Register List . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 178
Special Relay (SM) List . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 179
Special Register (SD) List . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 183
Appendix 2 MELSAP-II and MELSAP3 Comparison . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 184
SFC Diagram Symbols . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 185
SFC Control Instructions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 186
Block/Step START, END, and STOP Methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 187
Basic model QCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 188
High Performance model QCPU, Process CPU, Redundant CPU and QnACPU. . . . . . . . . . . . . . . . . . . . . . . 189
Universal model QCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 190
LCPU. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 193
Appendix 3 Restrictions on Basic Model QCPU, Universal Model QCPU,
and LCPU and Alternative Methods . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 195
Step Transition Watchdog Timer Replacement Method . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 196
Periodic Execution Block Replacement Method . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 197
Forced Transition Bit (TRn) Replacement Method . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 198
Active Step Change Instruction (SCHG) Replacement Method . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 199
INDEX
200
INSTRUCTION INDEX
202
REVISIONS. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .204
WARRANTY . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .205
TRADEMARKS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .206

<!-- page: 7 -->
#### **RELEVANT MANUALS**

|Manual name [manual number]|Description|Available<br>form|
|---|---|---|
|GX Developer Version 8 Operating Manual (SFC)<br>[SH-080374E]|Describes how to create SFC programs using the software package for<br>creating SFC programs.|Print book|
|GX Developer Version 8 Operating Manual (SFC)<br>[SH-080374E]|Describes how to create SFC programs using the software package for<br>creating SFC programs.|PDF|
|GX Works2 Version1 Operating Manual (Common)<br>[SH-080779ENG]|Describes system configurations, parameter settings, online operations<br>(common to Simple project and Structured project) of GX Works2.|Print book|
|GX Works2 Version1 Operating Manual (Common)<br>[SH-080779ENG]|Describes system configurations, parameter settings, online operations<br>(common to Simple project and Structured project) of GX Works2.|PDF|
|TYPE SW2IVD/NX-GPPQ GPP Software package Operating<br>Manual (SFC)<br>[IB-66776]|Describes how to create SFC programs using the software package for<br>creating SFC programs.|Print book|
|TYPE SW2IVD/NX-GPPQ GPP Software package Operating<br>Manual (SFC)<br>[IB-66776]|Describes how to create SFC programs using the software package for<br>creating SFC programs.|PDF|
|QnUCPU User's Manual (Function Explanation, Program<br>Fundamentals)<br>[SH-080807ENG]|Describes the functions, programming procedures, devices, etc.<br>necessary to create programs using the QCPU.|Print book|
|QnUCPU User's Manual (Function Explanation, Program<br>Fundamentals)<br>[SH-080807ENG]|Describes the functions, programming procedures, devices, etc.<br>necessary to create programs using the QCPU.|PDF|
|Qn(H)/QnPH/QnPRHCPU User's Manual(Function<br>Explanation, Program Fundamentals)<br>[SH-080808ENG]|Describes the functions, programming procedures, devices, etc.<br>necessary to create programs using the QCPU.|Print book|
|Qn(H)/QnPH/QnPRHCPU User's Manual(Function<br>Explanation, Program Fundamentals)<br>[SH-080808ENG]|Describes the functions, programming procedures, devices, etc.<br>necessary to create programs using the QCPU.|PDF|
|MELSEC-L CPU Module User's Manual (Function Explanation,<br>Program Fundamentals)<br>[SH-080889ENG]|Describes the functions required for programming, programming<br>methods, and devices.|Print book|
|MELSEC-L CPU Module User's Manual (Function Explanation,<br>Program Fundamentals)<br>[SH-080889ENG]|Describes the functions required for programming, programming<br>methods, and devices.|e-Manual<br>PDF|
|MELSEC-Q/L Programming Manual (Common Instruction)<br>[SH-080809ENG]|Describes how to use sequence instructions, basic instructions, and<br>application instructions.|Print book|
|MELSEC-Q/L Programming Manual (Common Instruction)<br>[SH-080809ENG]|Describes how to use sequence instructions, basic instructions, and<br>application instructions.|e-Manual<br>PDF|
|QnACPU Programming Manual (Common Instructions)<br>[SH-080810ENG]|Describes how to use sequence instructions, basic instructions, and<br>application instructions.|Print book|
|QnACPU Programming Manual (Common Instructions)<br>[SH-080810ENG]|Describes how to use sequence instructions, basic instructions, and<br>application instructions.|PDF|
|QnACPU Programming Manual (Fundamentals)<br>[IB-66614]|Describes the programming procedures, device names, parameters,<br>program types, etc. necessary to create programs.|Print book|
|QnACPU Programming Manual (Fundamentals)<br>[IB-66614]|Describes the programming procedures, device names, parameters,<br>program types, etc. necessary to create programs.|PDF|

e-Manual refers to the Mitsubishi FA electronic book manuals that can be browsed using a dedicated tool.

e-Manual has the following features:

- Required information can be cross-searched in multiple manuals.

- Other manuals can be accessed from the links in the manual.

- The hardware specifications of each part can be found from the product figures.

- Pages that users often browse can be bookmarked.

###### **5**

<!-- page: 8 -->
#### **TERMS**

Unless otherwise specified, this manual uses the following generic terms and abbreviations.

|Generic term|Description|
|---|---|
|Basic|A generic term for the Q00JCPU, Q00CPU, and Q01CPU|
|Basic model QCPU||
|High Performance|A generic term for the Q02CPU, Q02HCPU, Q06HCPU, Q12HCPU, and Q25HCPU|
|High Performance model QCPU||
|High-speed Universal model<br>QCPU|A generic term for the Q03UDVCPU, Q04UDVCPU, Q06UDVCPU, Q13UDVCPU, and Q26UDVCPU|
|LCPU|A generic term for the L02SCPU, L02SCPU-P, L02CPU, L02CPU-P, L06CPU, L06CPU-P, L26CPU, L26CPU-P, L26CPU-<br>BT, and L26CPU-PBT|
|Process CPU|A generic term for the Q02PHCPU, Q06PHCPU, Q12PHCPU, and Q25PHCPU|
|QCPU|A generic term for the Basic model QCPU, High Performance model QCPU, Process CPU, Redundant CPU, and<br>Universal model QCPU|
|QnACPU|A generic term for the Q2ASCPU, Q2ASCPU-S1, Q2ASHCPU, Q2ASHCPU-S1, Q2ACPU, Q2ACPU-S1, Q3ACPU,<br>Q4ACPU, and Q4ARCPU|
|QnCPU|A generic term for the Q02CPU|
|QnHCPU|A generic term for the Q02HCPU, Q06HCPU, Q12HCPU, and Q25HCPU|
|QnPHCPU|A generic term for the Q02PHCPU, Q06PHCPU, Q12PHCPU, and Q25PHCPU|
|QnPRHCPU|A generic term for the Q12PRHCPU and Q25PRHCPU|
|QnUD(E)(H)CPU|A generic term for the Q03UDCPU, Q03UDECPU, Q04UDHCPU, Q04UDEHCPU, Q06UDHCPU, Q06UDEHCPU,<br>Q10UDHCPU, Q10UDEHCPU, Q13UDHCPU, Q13UDEHCPU, Q20UDHCPU, Q20UDEHCPU, Q26UDHCPU,<br>Q26UDEHCPU, Q50UDEHCPU, and Q100UDEHCPU|
|QnUDVCPU|A generic term for the Q03UDVCPU, Q04UDVCPU, Q06UDVCPU, Q13UDVCPU, and Q26UDVCPU|
|QnUDPVCPU|A generic term for the Q04UDPVCPU, Q06UDPVCPU, Q13UDPVCPU, and Q26UDPVCPU|
|Redundant CPU|A generic term for the Q12PRHCPU and Q25PRHCPU|
|Universal|A generic term for the Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, Q03UDCPU, Q03UDVCPU, Q03UDECPU,<br>Q04UDHCPU, Q04UDVCPU, Q04UDPVCPU, Q04UDEHCPU, Q06UDHCPU, Q06UDVCPU, Q06UDPVCPU,<br>Q06UDEHCPU, Q10UDHCPU, Q10UDEHCPU, Q13UDHCPU, Q13UDVCPU, Q13UDPVCPU, Q13UDEHCPU,<br>Q20UDHCPU, Q20UDEHCPU, Q26UDHCPU, Q26UDVCPU, Q26UDPVCPU, Q26UDEHCPU, Q50UDEHCPU, and<br>Q100UDEHCPU|
|Universal model QCPU||
|Universal model Process CPU|A generic term for the Q04UDPVCPU, Q06UDPVCPU, Q13UDPVCPU, and Q26UDPVCPU|

###### **6**

<!-- page: 9 -->
#### **GENERAL DESCRIPTION**
# **1**
###### **1**

SFC, an abbreviation for "Sequential Function Chart", is a control specification description format in which a sequence of

control operations is split into a series of steps to enable a clear expression of the program execution sequence and execution

conditions.

This manual describes the specifications, functions, instructions, programming procedures, etc. used to perform programming

with an SFC program using MELSAP3.

MELSAP3 can be used with the following CPU modules.

MELSAP3 conforms to the IEC Standard for SFC.

- Basic model QCPU whose serial number (first five digits) is 04122 or later

- High Performance model QCPU

- Process CPU

- Redundant CPU

- Universal model QCPU

- LCPU

- QnACPU

In this manual, MELSAP3 is referred to as SFC (program, diagram).

           - The following functions cannot be executed if a parameter that sets the "high speed interrupt cyclic interval"

is loaded into a High Performance model QCPU of which the first 5 digits of the serial number are "04012"

or later. ( Step Transition Watchdog Timer,  Periodic execution block setting)

           - The Qn(H)CPU-A (A mode) cannot use MELSAP3 described in this manual. The SFC function that can be

used by the Qn(H)CPU-A (A mode) is "MELSAP-II". For MELSAP-II, refer to the "MELSAP-II (SFC)

Programming Manual".

###### 1 GENERAL DESCRIPTION 7

<!-- page: 10 -->
## **1.1 Description of SFC Program**

The SFC program consists of steps that represent units of operations in a series of machine operations. In each step, the

actual detailed control is programmed by using a ladder circuit.

The SFC program performs a series of operations, beginning from the initial step, proceeding to execute each subsequent

step as the transition conditions are satisfied, and ending with the END step.

    - When the SFC program is started, the "initial" step is executed first.

    - Execution of the initial step continues until transition condition 1 is satisfied. When this transition condition is satisfied,

execution of the initial step is stopped, and processing proceeds to the step which follows the initial step.

Processing of the SFC program continues from step to step in this manner until the END step has been executed.

1 GENERAL DESCRIPTION
###### 8 1.1 Description of SFC Program

<!-- page: 11 -->
## **1.2 SFC (MELSAP3) Features**
###### **1**

This section describes the SFC (MELSAP3) features.

**Easy to design and maintain systems**

It is possible to correspond the controls of the entire facility, mechanical devices of each station, and all machines to the

blocks and steps of the SFC program on a one-to-one basis. Because of this capability, systems can be designed and

maintained with ease even by those with relatively little knowledge of sequence programs.

Moreover, programs designed by other programmers using this format are much easier to decode than sequence programs.

1 GENERAL DESCRIPTION
###### 1.2 SFC (MELSAP3) Features 9

<!-- page: 12 -->
**Requires no complex interlock circuitry**

Interlock circuits are used only in the operation output program for each step. Because no interlocks are required between

steps in the SFC program, it is not necessary to consider interlocks with regard to the entire system.

1 GENERAL DESCRIPTION
###### 10 1.2 SFC (MELSAP3) Features

<!-- page: 13 -->
**Block and step configurations can easily be changed for new control applications**

- A total of 320 blocks [*1] can be created in an SFC program.

- Up to 512 steps [*1] can be created per block.

- Up to 2k sequence steps can be created for all blocks for operation outputs.

- Each transition condition can be created in only one ladder block.

Reduced tact times, as well as easier debugging and trial run operations are possible by dividing blocks and steps as follows:

- Divide blocks properly according to the operation units of machines.

- Divide steps in each block properly.

*1 For the following CPU modules, 128 blocks and 128 steps can be created.
 Basic model QCPU
 Universal model QCPU (Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU)
 LCPU (L02SCPU, L02SCPU-P, L02CPU, L02CPU-P)

1 GENERAL DESCRIPTION
###### 1.2 SFC (MELSAP3) Features 11

###### **1**

<!-- page: 14 -->
**Creation of multiple initial steps is possible**

Multiple processes can easily be executed and combined. Initial steps are linked using a "selection coupling" format. When

multiple initial steps (S0 to S3) are active, the step where the transition condition (t4 to t7) immediately prior to the selected

coupling is satisfied becomes inactive, and a transition to the next step occurs.

Moreover, when the transition condition immediately prior to an active step is satisfied, the next step is executed in

accordance with the parameter settings.

Basic model QCPU, Universal model QCPU, and LCPU cannot be selected in the parameter setting. It

operates in the default "Transfer" mode.

               - Wait: Transition to the next step occurs after waiting for the next step to become inactive.

               - Transfer: Transition to the next step occurs even if the next step is active. (Default)

               - Pause: An error occurs if the next step is active.

Linked steps can also be changed at each initial step.

1 GENERAL DESCRIPTION
###### 12 1.2 SFC (MELSAP3) Features

<!-- page: 15 -->
**Program design is easy due to a wealth of step attributes**

A variety of step attributes can be assigned to each step. Used singly for a given control operation, or in combination, these

attributes greatly simplify program design procedures.

- **Types of HOLD steps, and their operations**
- Coil HOLD step

                                   - After a transition, operation output processing continues (is maintained), and the coil output status at the
time when the transition condition is satisfied is maintained regardless of the ON/OFF status of the
interlock condition (X0).

                                   - Transition will not occur even if the transition condition is satisfied again.

                                   - Convenient for maintaining an output until the block in question is completed (hydraulic motor output,
pass confirmation signal, etc.).

- Operation HOLD step (no transition check)

                                   - Even after a transition, operation output processing continues (is maintained), and when the interlock
condition (X0) turns ON/OFF, the coil output (Y10) also turns ON/OFF.

                                   - Transition will not occur if the transition condition is satisfied again.

                                   - Convenient for repeating the same operation (cylinder advance/retract, etc.) while the relevant block is
active.

- Operation HOLD step (with transition check)

                                   - Even after a transition, operation output processing continues (is maintained), and when the interlock
condition (X0) turns ON/OFF, the coil output (Y10) also turns ON/OFF.

                                   - When the transition condition is again satisfied, the transition is executed, and the next step is activated.

                                   - Operation output processing is executed at the reactivated next step. When the transition condition is
satisfied, transition occurs, and the step is deactivated.

                                   - Convenient for outputs where there is an interlock with the next operation, for example where machining
is started on completion of a repeated operation (workpiece transport, etc.).

1 GENERAL DESCRIPTION
###### 1.2 SFC (MELSAP3) Features 13

###### **1**

<!-- page: 16 -->
- **Reset step**

When a HOLD status becomes unnecessary for machine control, or on selective branching to a manual
ladder occurs after an error detection, etc., a reset request can be designated for the HOLD step, deactivating
the step in question.

  - **Types of block START steps, and their operations**
    - Block START step (with END check)

                                     - In the same manner as for a subroutine CALL-RET, a START source block transition will not occur until the
end of the START destination block is reached.

                                     - Convenient for starting the same block several times, or to use several blocks together, etc.

                                     - A convenient way to return to the START source block and proceed to the next process block when a given
process is completed in a processing line, for example.

    - Block START step (Without END check)

                                     - Even if the START destination block is active, a START source block transition occurs when the transition
condition associated with the block START step is satisfied. At this time, the processing of the START
destination block will be continued unchanged until the end step is reached.

                                     - By starting another block at a given step, the START destination block can be controlled independently and
asynchronously with the START source block until processing of the current block is completed.

1 GENERAL DESCRIPTION
###### 14 1.2 SFC (MELSAP3) Features

<!-- page: 17 -->
**A given function can be controlled in a variety of ways according to the application**

Block functions such as START, END, temporary stop, restart, and forced activation and ending of specified steps can be

controlled by SFC diagram symbols, SFC control instructions, or by SFC information registers.

Functions which can be controlled by these 3 methods are shown below.

###### **1**

|Function|Control Method|||
|---|---|---|---|
|**Function**|**SFC Diagram**|**SFC Control Instructions**|**SFC Information Registers**|
|Block START (with END wait)|m|||
|Block START (without END wait)|m|SET BLm|Block START/END bit  ON|
|Block END||RST BLm|Block START/END bit  OFF|
|Block STOP||PAUSE BLm|Block STOP/RESTART bit  ON|
|Restart stopped block||RSTART BLm|Block STOP/RESTART bit  OFF|
|Forced step activation||• SET Sn<br>• SET BLm\Sn||
|Forced step END|m|• RST SnRST BLm\Sn||

In cases where the same function can be executed by a number of methods, the first control method which has been

designated by the request output to the block or step in question will be the effective control method. Functions controlled by

a given control method can be canceled by another control method.

**Ex.**
For block START, the active block started by the SFC diagram can be forcibly ended by executing the SFC control instruction

before the END step or by turning OFF the block START/END bit of the SFC information devices.

**A sophisticated edit function simplifies editing operations**

A same-screen SFC diagram, operation output, and transition condition ladder display features a zoom function which can

split the screen 4 ways (right/left/upper/lower) to simplify program cut-and-paste operations. Moreover, advanced program

edit functions such as the SFC diagram or device search function, etc., make program creation and editing operations quick

and easy.

1 GENERAL DESCRIPTION
###### 1.2 SFC (MELSAP3) Features 15

<!-- page: 18 -->
**Displays with comments for easy understanding**

Comments can be entered at each step and transition condition item. Up to 32 characters can be entered.

MELSAP3

**Automatic scrolling function enables quick identification of machine system troubles**

Active (execution) blocks and steps, as well as the execution of operation output/transition condition ladders can be monitored

by a peripheral device (with automatic scrolling function). This monitor function enables even those with little knowledge of

sequence programs to easily identify trouble spots.

1 GENERAL DESCRIPTION
###### 16 1.2 SFC (MELSAP3) Features

<!-- page: 19 -->
**Convenient trace function (when using GPPQ with QnACPU)**

Blocks can be synchronized and traced, enabling the user to check the operation timing of multiple blocks. Moreover, the

trace results display screen can be switched to display the trace result details for each block.

###### **1**

Active step numbers are
displayed (from smallest
number) for each block

trace occurred

Active step number
display

The trace function can be used during using GPPQ with QnACPU.

1 GENERAL DESCRIPTION
###### 1.2 SFC (MELSAP3) Features 17

<!-- page: 20 -->
18
2  SYSTEM CONFIGURATION
2.1  Applicable CPU modules
2
SYSTEM CONFIGURATION
This chapter describes the system configuration of the SFC program.
2.1
Applicable CPU modules
MELSAP-3 (SFC programs) runs on the following CPU modules.
*1
Modules whose serial number (first five digits) is 04122 or later
CPU module type
Model name
Basic model QCPU*1
Q00JCPU, Q00CPU, Q01CPU
High Performance model QCPU
Q02CPU, Q02HCPU, Q06HCPU, Q12HCPU, Q25HCPU
Process CPU
Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU
Redundant CPU
Q12PRHCPU, Q25PRHCPU
Universal model QCPU
Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, Q03UDCPU, Q03UDVCPU, Q03UDECPU, Q04UDHCPU,
Q04UDEHCPU, Q04UDVCPU, Q04UDPVCPU, Q06UDHCPU, Q06UDVCPU, Q06UDPVCPU, Q06UDEHCPU,
Q10UDHCPU, Q10UDEHCPU, Q13UDHCPU, Q13UDVCPU, Q13UDPVCPU, Q13UDEHCPU, Q20UDHCPU,
Q20UDEHCPU,Q26UDHCPU, Q26UDVCPU, Q26UDPVCPU, Q26UDEHCPU, Q50UDEHCPU, Q100UDEHCPU
LCPU
L02SCPU, L02SCPU-P, L02CPU, L02CPU-P, L06CPU, L06CPU-P, L26CPU, L26CPU-P, L26CPU-BT, L26CPU-PBT
QnACPU
Q2ASCPU, Q2ASCPU-S1, Q2ASHCPU, Q2ASHCPU-S1, Q2ACPU, Q2ACPU-S1, Q3ACPU, Q4ACPU, Q4ARCPU

<!-- page: 21 -->
## **2.2 Peripheral devices for SFC programs**

The following peripheral devices can be used to create, edit and monitor SFC programs. The numbers in the following table

mean (1): Basic model QCPU, (2): High Performance model QCPU, (3): Process CPU, (4): Redundant CPU, (5): Universal

model QCPU, (6): LCPU,. and (7): QnACPU.

: Available, : Not available, : Partly available

###### **2**

|Peripheral<br>device|Software package to be installed in a personal<br>computer|CPU module|||||||
|---|---|---|---|---|---|---|---|---|
|**Peripheral**<br>**device**|**Software package to be installed in a personal**<br>**computer**|**(1)**|**(2)**|**(3)**|**(4)**|**(5)**|**(6)**|**(7)**|
|Personal computer<br>(Windows <br>compatible)|SW3D5C/F-GPPW-E||||||||
|Personal computer<br>(Windows <br>compatible)|SW4D5C-GPPW-E or later||||||||
|Personal computer<br>(Windows <br>compatible)|GX Developer Version 7.10L (SW7D5C-GPPW-E) or<br>later|||*2|||||
|Personal computer<br>(Windows <br>compatible)|GX Developer Version 8 (SW8D5C-GPPW-E) or later|||*2|||||
|Personal computer<br>(Windows <br>compatible)|GX Developer Version 8.18U (SW8D5C-GPPW-E) or<br>later|||*2|||||
|Personal computer<br>(Windows <br>compatible)|GX Developer Version 8.48A (SW8D5C-GPPW-E) or<br>later|||*2||*1|||
|Personal computer<br>(Windows <br>compatible)|GX Developer Version 8.62Q (SW8D5C-GPPW-E) or<br>later|||*2||*3|||
|Personal computer<br>(Windows <br>compatible)|GX Developer Version 8.68W (SW8D5C-GPPW-E) or<br>later|||||*4|||
|Personal computer<br>(Windows <br>compatible)|GX Developer Version 8.78G (SW8D5C-GPPW-E) or<br>later|||||*5|||
|Personal computer<br>(Windows <br>compatible)|GX Developer Version 8.89T (SW8D5C-GPPW-E) or<br>later|||||*5|*8||
|Personal computer<br>(Windows <br>compatible)|GX Works2 Version 1.24A (SW1DNC-GXW2-E) or later|||||*5|*8||
|Personal computer<br>(Windows <br>compatible)|GX Works2 Version 1.25B (SW1DNC-GXW2-E) or later|||||*6|*8||
|Personal computer<br>(Windows <br>compatible)|GX Works2 Version 1.56J (SW1DNC-GXW2-E) or later|||||*6|*7||
|Personal computer<br>(Windows <br>compatible)|GX Works2 Version 1.98C (SW1DNC-GXW2-E) or later|||||*9|*10||
|Personal computer<br>(Windows <br>compatible)|GX Works2 Version 1.492N (SW1DNC-GXW2-E) or later||||||||
|PC/AT compatible<br>personal computer|SW2IVD-GPPQ-E||||||||
|Q6PU||||||||*11|

*1 Available only with the Q02UCPU, Q03UDCPU, Q04UDHCPU, and Q06UDHCPU
*2 Available only with the Q12PHCPU and Q25PHCPU
*3 Available only with the Q02UCPU, Q03UDCPU, Q04UDHCPU, Q06UDHCPU, Q13UDHCPU, and Q26UDHCPU
*4 Available only with the Q02UCPU, Q03UD(E)CPU, Q04UD(E)HCPU, Q06UD(E)HCPU, Q13UD(E)HCPU, and Q26UD(E)HCPU
*5 Available only with the Q00U(J)CPU, Q01UCPU, Q02UCPU, Q03UD(E)CPU, Q04UD(E)HCPU, Q06UD(E)HCPU, Q10UD(E)HCPU,
Q13UD(E)HCPU, Q20UD(E)HCPU, and Q26UD(E)HCPU
*6 Available only with the Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, Q03UDCPU, Q03UDECPU, Q04UDHCPU, Q04UDEHCPU,
Q06UDHCPU, Q06UDEHCPU, Q10UDHCPU, Q10UDEHCPU, Q13UDHCPU, Q13UDEHCPU, Q20UDHCPU, Q20UDEHCPU,
Q26UDHCPU, Q26UDEHCPU, Q50UDEHCPU, and Q100UDEHCPU
*7 Available only with the L02CPU, L02CPU-P, L26CPU-BT, and L26CPU-PBT
*8 Available only with the L02CPU and L26CPU-BT
*9 Available only with the Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, Q03UDCPU, Q03UDVCPU, Q03UDECPU, Q04UDHCPU,
Q04UDVCPU, Q04UDEHCPU, Q06UDHCPU, Q06UDVCPU, Q06UDEHCPU, Q10UDHCPU, Q10UDEHCPU, Q13UDHCPU,
Q13UDVCPU, Q13UDEHCPU, Q20UDHCPU, Q20UDEHCPU, Q26UDHCPU, Q26UDVCPU, Q26UDEHCPU, Q50UDEHCPU, and
Q100UDEHCPU
*10 Available only with the L02SCPU, L02CPU, L02CPU-P, L06CPU, L26CPU, L26CPU-BT, and L26CPU-PBT
*11 Display is provided in list representation where an SFC diagram has been replaced by instructions. SFC diagrams cannot be created or
edited. Only creation and correction of ladders associated with operation outputs and transition conditions are allowed.

2 SYSTEM CONFIGURATION
###### 2.2 Peripheral devices for SFC programs 19

<!-- page: 22 -->
#### **SPECIFICATIONS**
# **3**

This chapter describes the specifications of SFC programs.
## **3.1 Performance Specifications Related to SFC**
##### **Programs**

This section describes the performance specifications of SFC programs.

**Basic model QCPU**

- **Performance specifications**

|Item||Q00JCPU|Q00CPU|Q01CPU|
|---|---|---|---|---|
|SFC program|Capacity|Max. 8k steps||Max. 14k steps|
|SFC program|Number of files|Scannable SFC program: 1 file*1|||
|SFC program|Number of blocks|Max. 128 blocks (0 to 127)|||
|SFC program|Number of SFC steps|Max. 1024 steps for all blocks, max. 128 steps for one block|||
|SFC program|Number of branches|Max. of 32|||
|SFC program|Number of concurrently active steps<br>(including HOLD steps)|Max. 1024 steps for all blocks, max. 128 steps for one block|||
|SFC program|Number of operation output sequence steps|Max. 2k steps for all blocks*2, no restriction on one step|||
|SFC program|Number of transition condition sequence<br>steps|One ladder block only|||

*1 SFC program for program management cannot be created.
*2 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

  - **Precautions for creating SFC programs**
    - Only one SFC program can be created. The created SFC program is a "scan execution type program".

    - The Basic model QCPU allows creation of a total of two program files: one SFC program and one sequence program. (Two

sequence programs or two SFC programs cannot be created.)

               - The created sequence program and SFC program names are MAIN.QPG and MAIN-SFC.QPG. (The file

names cannot be changed.)

               - The SFC program and sequence program are processed in order of "sequence program" and "SFC

program". (The processing order of the SFC program and sequence program cannot be changed.)

3 SPECIFICATIONS
###### 20 3.1 Performance Specifications Related to SFC Programs

<!-- page: 23 -->
**QCPU (except Basic model QCPU), LCPU**

- **Performance specifications**

###### **3**

|Item||Q02CPU,<br>Q02HCPU,<br>Q02PHCPU|Q06HCPU,<br>Q06PHCPU|Q12HCPU,<br>Q12PHCPU,<br>Q12PRHCPU|Q25HCPU,<br>Q25PHCPU,<br>Q25PRHCPU|
|---|---|---|---|---|---|
|SFC<br>program|Capacity|Max. 28k steps|Max. 60k steps|Max. 124k steps|Max. 252k steps|
|SFC<br>program|Number of files|Scannable SFC program: 2 files (1 normal SFC program and 1 program execution management<br>SFC program)*1||||
|SFC<br>program|Number of blocks|Max. 320 blocks (0 to 319)||||
|SFC<br>program|Number of SFC steps|Max. 8192 steps for all blocks, max. 512 steps for one block||||
|SFC<br>program|Number of branches|Max. of 32||||
|SFC<br>program|Number of concurrently active steps<br>(including HOLD steps)|Max. 1280 steps for all blocks, max. 256 steps for one block||||
|SFC<br>program|Number of operation output sequence<br>steps|Max. 2k steps for all blocks*2, no restriction on one step||||
|SFC<br>program|Number of transition condition sequence<br>steps|One ladder block only||||
|Step transition watchdog timer function||Function exists (10 timers)||||

|Item||Q00UJCPU|Q00UCPU|Q01UCPU|Q02UCPU|
|---|---|---|---|---|---|
|SFC<br>program|Capacity|Max. 10k steps||Max. 15k steps|Max. 20k steps|
|SFC<br>program|Number of files|Scannable SFC program: 1 (normal SFC program only)||||
|SFC<br>program|Number of blocks|Max. 128 blocks (0 to 127)||||
|SFC<br>program|Number of SFC steps|Max. 1024 steps for all blocks, max. 128 steps for one block||||
|SFC<br>program|Number of branches|Max. of 32||||
|SFC<br>program|Number of concurrently active steps<br>(including HOLD steps)|Max. 1024 steps for all blocks, max. 128 steps for one block||||
|SFC<br>program|Number of operation output sequence<br>steps|Max. 2k steps for all blocks*2, no restriction on one step||||
|SFC<br>program|Number of transition condition sequence<br>steps|One ladder block only||||
|Step transition watchdog timer function||None||||

|Item||Q03UDCPU,<br>Q03UDVCPU,<br>Q03UDECPU|Q04UDHCPU,<br>Q04UDVCPU,<br>Q04UDPVCPU,<br>Q04UDEHCPU|Q06UDHCPU,<br>Q06UDVCPU,<br>Q06UDPVCPU,<br>Q06UDEHCPU|Q10UDHCPU,<br>Q10UDEHCPU|Q13UDHCPU,<br>Q13UDVCPU,<br>Q13UDPVCPU,<br>Q13UDEHCPU|
|---|---|---|---|---|---|---|
|SFC<br>program|Capacity|Max. 30k steps|Max. 40k steps|Max. 60k steps|Max. 100k steps|Max. 130k steps|
|SFC<br>program|Number of files|Scannable SFC program: 1 (normal SFC program only)|||||
|SFC<br>program|Number of blocks|Max. 320 blocks (0 to 319)|||||
|SFC<br>program|Number of SFC steps|Max. 16384 steps for all blocks*3*4, max. 512 steps for one block|||||
|SFC<br>program|Number of branches|Max. of 32|||||
|SFC<br>program|Number of concurrently active steps<br>(including HOLD steps)|Max. 1280 steps for all blocks, max. 256 steps for one block|||||
|SFC<br>program|Number of operation output sequence<br>steps|Max. 2k steps for all blocks*2, no restriction on one step|||||
|SFC<br>program|Number of transition condition sequence<br>steps|One ladder block only|||||
|Step transition watchdog timer function||None|||||

3 SPECIFICATIONS
###### 3.1 Performance Specifications Related to SFC Programs 21

<!-- page: 24 -->
SFC
program

||Q20UDHCPU,<br>Q20UDEHCPU|Q26UDHCPU,<br>Q26UDVCPU,<br>Q26UDPVCPU,<br>Q26UDEHCPU|Q50UDEHCPU|
|---|---|---|---|
|Capacity|Max. 200k steps|Max. 260k steps|Max. 500k steps|
|Number of files||||
|Number of blocks||||
|Number of SFC steps||||
|Number of branches||||
|Number of concurrently active steps<br>(including HOLD steps)||||
|Number of operation output sequence<br>steps||||
|Number of transition condition sequence<br>steps||||

Step transition watchdog timer function None

3 SPECIFICATIONS
###### 22 3.1 Performance Specifications Related to SFC Programs

<!-- page: 25 -->
**L26CPU-BT, L26CPU-PBT**

SFC
program

###### **3**

||L02SCPU, L02SCPU-P,<br>L02CPU, L02CPU-P|L06CPU, L06CPU-P|
|---|---|---|
|Capacity|Max. 20k steps|Max. 60k steps|
|Number of files|||
|Number of blocks|Max. 128 blocks (0 to 127)||
|Number of SFC steps|Max. 1024 steps for all blocks,<br>max. 128 steps for one block||
|Number of branches|||
|Number of concurrently active steps<br>(including HOLD steps)|Max. 1024 steps for all blocks,<br>max. 128 steps for one block||
|Number of operation output sequence<br>steps|||
|Number of transition condition sequence<br>steps|||

Step transition watchdog timer function None

*1 Refer to Page 152 SFC program for program execution management for the program execution management SFC program.
*2 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.
*3 For the Universal model QCPU whose serial number (first five digits) is "12051" or earlier, the maximum number of SFC steps is 8192
for all blocks.
*4 For the Universal model QCPU whose serial number (first five digits) is "12052" or later, the maximum number of SFC steps can be
changed by changing the step relay (S) points in the Device tab of the PLC parameter dialog box. For settings, refer to the QnUCPU
User's Manual (Function Explanation, Program Fundamentals).
*5 For the modules whose serial number (first five digits) is "15101" or earlier, the maximum number of steps is 8,192.

3 SPECIFICATIONS
###### 3.1 Performance Specifications Related to SFC Programs 23

<!-- page: 26 -->
- **Precautions for creating SFC programs**
- The SFC programs that can be created are "scan execution type program" and "stand-by type program".

- Two SFC programs (one normal SFC program and one program execution management SFC program) can be set as a

scan execution type program. [*2]

- More than one SFC program can be set as a stand-by type program.

- The stand-by type SFC program is executed in the following procedure.
_**1.**_ The currently executed scan execution type program is switched to the stand-by type program by using the POFF

instruction.
_**2.**_ The stand-by type program to be executed is switched to the scan execution type program by using the PSCAN

instruction. Use the PSCAN instruction to switch the execution type of the program.

For details on the PSCAN and POFF instructions, refer to the Programming Manual (Common Instructions) for the CPU

module used.

*1 The Redundant CPU, Universal model QCPU, and LCPU cannot execute the low-speed execution type program.
*2 The program execution management cannot set on the Universal model QCPU and LCPU.

3 SPECIFICATIONS
###### 24 3.1 Performance Specifications Related to SFC Programs

<!-- page: 27 -->
**QnACPU**

- **Performance specifications**

###### **3**

|Item|||Q2ACPU,<br>Q2ASCPU,<br>Q2ASHCPU|Q2ACPU-S1,<br>Q2ASCPU-S1,<br>Q2ASHCPU-S1|Q3ACPU|Q4ACPU,<br>Q4ARCPU|
|---|---|---|---|---|---|---|
|SFC program||Capacity|Max. 28k steps|Max. 60k steps|Max. 92k steps|Max. 124k steps|
|SFC program||Number of files|Scannable SFC program: 2 files (1 normal SFC program and 1 program execution<br>management SFC program)*1||||
|SFC program||Number of blocks|Max. 320 blocks (0 to 319)||||
|SFC program||Number of SFC steps|Max. 8192 steps for all blocks, max. 512 steps for one block||||
|SFC program||Number of branches|Max. of 32||||
|SFC program||Number of concurrently active steps<br>(including HOLD steps)|Max. 1280 steps for all blocks, max. 256 steps for one block||||
|SFC program||Number of operation output sequence<br>steps|Max. 2k steps for all blocks*3, no restriction on one step||||
|SFC program||Number of transition condition<br>sequence steps|One ladder block only||||
|STEP-<br>RUN<br>operation<br>function|Break|All-block break|Batch break setting for all blocks||||
|STEP-<br>RUN<br>operation<br>function|Break|Designated block break|Up to 64 blocks can be set for the designated blocks.||||
|STEP-<br>RUN<br>operation<br>function|Break|Designated step break/number of<br>cycles|Up to 64 points can be set for the designated steps./1 to 255 times||||
|STEP-<br>RUN<br>operation<br>function|Continue|Designated block continue|1 block is set for the designated block.||||
|STEP-<br>RUN<br>operation<br>function|Continue|Designated step continue|1 point is set for the designated step.||||
|STEP-<br>RUN<br>operation<br>function|Continue|Continue from designated step|1 point is set for the designated step.||||
|STEP-<br>RUN<br>operation<br>function|Forced<br>execution|Forced block execution|1 block is set for the designated block.||||
|STEP-<br>RUN<br>operation<br>function|Forced<br>execution|Forced 1 step execution for<br>designated step|1 point is set for the designated step.||||
|STEP-<br>RUN<br>operation<br>function|Forced<br>execution|Forced block end|1 block is set for the designated block.||||
|STEP-<br>RUN<br>operation<br>function|Forced<br>execution|Forced step end|1 point is set for the designated step.||||
|Step trace function*2<br>(A memory card is<br>required.)||Trace memory capacity|Max. 48k bytes for all blocks, 1 to 48k bytes for one block (1k byte units)||||
|Step trace function*2<br>(A memory card is<br>required.)||Trace memory capacity after trigger|128 bytes to capacity setting of each block||||
|Step trace function*2<br>(A memory card is<br>required.)||Block designation|Max. 12 blocks||||
|Step trace function*2<br>(A memory card is<br>required.)||Trigger step|1 step per block||||
|Step trace function*2<br>(A memory card is<br>required.)||Execution condition|Per designated time or per scan||||
|Step transition watchdog timer function|||Function exists (10 timers)||||

*1 Refer to Page 152 SFC program for program execution management for the program execution management SFC program.
*2 This function can be executed only when the software package for personal computer is SW2IVD-GPPW/SW2NX-GPPW.
*3 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

3 SPECIFICATIONS
###### 3.1 Performance Specifications Related to SFC Programs 25

<!-- page: 28 -->
- **Precautions for creating SFC programs**
    - The SFC programs that can be created are "scan execution type program" and "stand-by type program".

    - Two SFC programs (one normal SFC program and one program execution management SFC program) can be set as a

scan execution type program.

    - More than one SFC program can be set as a stand-by type program.

    - The stand-by type SFC program is executed in the following procedure.
_**1.**_ The currently executed scan execution type program is switched to the stand-by type program. Use the POFF instruction

to switch the execution type of the program. (Refer to the Programming Manual (Common Instructions) for the CPU

module used.)
_**2.**_ The stand-by type program to be executed is switched to the scan execution type program. Use the PSCAN instruction

to switch the execution type of the program. (Refer to the Programming Manual (Common Instructions) for the CPU

module used.)

3 SPECIFICATIONS
###### 26 3.1 Performance Specifications Related to SFC Programs

<!-- page: 29 -->
## **3.2 Device List**

This section describes the transition conditions of SFC programs and devices used for operation output.

**Device list of Basic model QCPU**

###### **3**

|Classification|Type|Device name||Default|||Parameter setting<br>range|
|---|---|---|---|---|---|---|---|
|**Classification**|**Type**|**Device name**||**Point**|**Range**|||
|Internal user<br>device|Bit device|Input||2048 points|X0 to X7FF|Hexadecimal|Can be changed within<br>16.4k words.*3|
|Internal user<br>device|Bit device|Output||2048 points|Y0 to Y7FF|Hexadecimal||
|Internal user<br>device|Bit device|Internal relay||8192 points|M0 to M8191|Decimal||
|Internal user<br>device|Bit device|Latch relay||2048 points|L0 to L2047|Decimal||
|Internal user<br>device|Bit device|Annunciator||1024 points|F0 to F1023|Decimal||
|Internal user<br>device|Bit device|Edge relay||1024 points|V0 to V1023|Decimal||
|Internal user<br>device|Bit device|Step relay||2048 points|S0 to S127/block|Decimal||
|Internal user<br>device|Bit device|Link relay||2048 points|B0 to B7FF|Hexadecimal||
|Internal user<br>device|Bit device|Link special relay||1024 points|SB0 to SB3FF|Hexadecimal||
|Internal user<br>device|Word<br>device|Timer*1||512 points|T0 to T511|Decimal||
|Internal user<br>device|Word<br>device|Retentive timer*1||0 point|(ST0 to ST511)|Decimal||
|Internal user<br>device|Word<br>device|Counter*1||512 points|C0 to C511|Decimal||
|Internal user<br>device|Word<br>device|Data register||11136 points|D0 to D1135|Hexadecimal||
|Internal user<br>device|Word<br>device|Link register||2048 points|W0 to W7FF|Hexadecimal||
|Internal user<br>device|Word<br>device|Link special register||1024 points|SW0 to SW3FF|Hexadecimal||
|Internal system<br>device|Bit device|Function input||16 points|FX0 to FXF|Hexadecimal|N/A|
|Internal system<br>device|Bit device|Function output||16 points|FY0 to FYF|Hexadecimal||
|Internal system<br>device|Bit device|Special relay||1024 points|SM0 to SM1023|Decimal||
|Internal system<br>device|Word<br>device|Function register||5 points|FD0 to FD4|Decimal||
|Internal system<br>device|Word<br>device|Special register||1024 points|SD0 to SD1023|Decimal||
|Link direct<br>device|Bit device|Link input||8192 points|Jn\X0 to Jn\X1FFF|Hexadecimal|N/A|
|Link direct<br>device|Bit device|Link output||8192 points|Jn\Y0 to Jn\Y1FFF|Hexadecimal||
|Link direct<br>device|Bit device|Link relay||16384 points|Jn\B0 to Jn\B3FFF|Hexadecimal||
|Link direct<br>device|Bit device|Link special relay||512 points|Jn\SB0 to Jn\SB1FF|Hexadecimal||
|Link direct<br>device|Word<br>device|Link register||16384 points|Jn\W0 to Jn\W3FFF|Hexadecimal||
|Link direct<br>device|Word<br>device|Link special register||512 points|Jn\SW0 to Jn\SW1FF|Hexadecimal||
|Module access<br>device|Word<br>device|Intelligent function module device||65536 points|Un\G0 to<br>Un\G65535*2|Decimal|N/A|
|Index register|Word<br>device|Index register||10 points|Z0 to Z9|Decimal|N/A|
|File register*5|Word<br>device|File register||64K points|• R0 to R32767<br>• ZR0 to 65535|Decimal|N/A|
|Nesting||Nesting||15 points|N0 to N14|Decimal|N/A|
|Pointer||Pointer||300 points|P0 to P299|Decimal|N/A|
|Pointer||Interrupt pointer||128 points|I0 to I27|Decimal|N/A|
|Others|Bit device|SFC block device||128 points|BL0 to BL127|Decimal|N/A|
|Others||Network No. specification device||239 points|J1 to J239|Decimal|N/A|
|Others||I/O No. specification<br>device|Q00JCPU||U0 to UF|Hexadecimal|N/A|
|Others||I/O No. specification<br>device|Q00CPU,<br>Q01CPU||U0 to U3F|||
|Others||Macro instruction argument device|||VD0 to VD|Decimal|N/A|
|Constant||Decimal constant||K-2147483648 to K2147483647||||
|Constant||Hexadecimal constant||H0 to HFFFFFFFF||||
|Constant||Real constant||E1.17550-38 to E3.40282+38||||
|Constant||Character string constant||"ABC", "123"*4||||

3 SPECIFICATIONS
###### 3.2 Device List 27

<!-- page: 30 -->
*1 For the timer, retentive timer, and counter, contact/coil values are stored in bit devices, and current values are stored in word devices.
*2 The number of points that can be actually used varies depending on the intelligent function module. For the points in the buffer memory,
refer to the manual for the intelligent function module used.
*3 The value can be changed in the Device setting of the PLC parameter dialog box. (Except for input, output, step relay, link special relay,
and link special register) Refer to the User's Manual (Function Description/Program Fundamentals) of the CPU module used.
*4 Character strings can be used only for the $MOV, STR, DSTR, VAL, DVAL, ESTR, and EVAL instructions. They cannot be used for the
other instructions.
*5 Because the Q00JCPU does not have the standard RAM, the file register cannot be used.

3 SPECIFICATIONS
###### 28 3.2 Device List

<!-- page: 31 -->
**Device list of High Performance model QCPU, Process CPU, and Redundant CPU**

###### **3**

|Classification|Type|Device name|Default|||Parameter setting<br>range|
|---|---|---|---|---|---|---|
|**Classification**|**Type**|**Device name**|**Point**|**Range**|||
|Internal user<br>device|Bit device|Input|8192 points|X0 to X1FFF|Hexadecimal|Can be changed within<br>29k words.*3|
|Internal user<br>device|Bit device|Output|8192 points|Y0 to Y1FFF|Hexadecimal||
|Internal user<br>device|Bit device|Internal relay|8192 points|M0 to M8191|Decimal||
|Internal user<br>device|Bit device|Latch relay|8192 points|L0 to L8191|Decimal||
|Internal user<br>device|Bit device|Annunciator|2048 points|F0 to F2047|Decimal||
|Internal user<br>device|Bit device|Edge relay|2048 points|V0 to V2047|Decimal||
|Internal user<br>device|Bit device|Step relay|8192 points|S0 to S511/block|Decimal||
|Internal user<br>device|Bit device|Link relay|8192 points|B0 to B1FFF|Hexadecimal||
|Internal user<br>device|Bit device|Link special relay|2048 points|SB0 to SB7FF|Hexadecimal||
|Internal user<br>device|Word<br>device|Timer*1|2048 points|T0 to T2047|Decimal||
|Internal user<br>device|Word<br>device|Retentive timer*1|0 point|(ST0 to ST2047)|Decimal||
|Internal user<br>device|Word<br>device|Counter*1|1024 points|C0 to C1023|Decimal||
|Internal user<br>device|Word<br>device|Data register|12288 points|D0 to D12287|Hexadecimal||
|Internal user<br>device|Word<br>device|Link register|8192 points|W0 to W1FFF|Hexadecimal||
|Internal user<br>device|Word<br>device|Link special register|2048 points|SW0 to SW7FF|Hexadecimal||
|Internal system<br>device|Bit device|Function input|16 points|FX0 to FXF|Hexadecimal|N/A|
|Internal system<br>device|Bit device|Function output|16 points|FY0 to FYF|Hexadecimal||
|Internal system<br>device|Bit device|Special relay|2048 points|SM0 to SM2047|Decimal||
|Internal system<br>device|Word<br>device|Function register|5 points|FD0 to FD4|Decimal||
|Internal system<br>device|Word<br>device|Special register|2048 points|SD0 to SD2047|Decimal||
|Link direct<br>device|Bit device|Link input|8192 points|Jn\X0 to Jn\X1FFF|Hexadecimal|N/A|
|Link direct<br>device|Bit device|Link output|8192 points|Jn\Y0 to Jn\Y1FFF|Hexadecimal||
|Link direct<br>device|Bit device|Link relay|16384 points|Jn\B0 to Jn\B3FFF|Hexadecimal||
|Link direct<br>device|Bit device|Link special relay|512 points|Jn\SB0 to Jn\SB1FF|Hexadecimal||
|Link direct<br>device|Word<br>device|Link register|16384 points|Jn\W0 to Jn\W3FFF|Hexadecimal||
|Link direct<br>device|Word<br>device|Link special register|512 points|Jn\SW0 to Jn\SW1FF|Hexadecimal||
|Module access<br>device|Word<br>device|Intelligent function module device|65536 points|Un\G0 to<br>Un\G65535*2|Decimal|N/A|
|Module access<br>device|Word<br>device|Cyclic transmission area device*4|4096 points|U3En\G0 to<br>U3En\G4095|Decimal|Setting available|
|Index register|Word<br>device|Index register|16 points|Z0 to Z15|Decimal|N/A|
|File register|Word<br>device|File register|0 point|||0 to 1018K points|
|Nesting||Nesting|15 points|N0 to N14|Decimal|N/A|
|Pointer||Pointer|4096 points|P0 to P4095|Decimal|N/A|
|Pointer||Interrupt pointer|256 points|I0 to I255|Decimal|N/A|
|Others|Bit device|SFC block device|320 points|BL0 to BL319|Decimal|N/A|
|Others|Bit device|SFC transition device|512 points|TR0 to TR511|Decimal|N/A|
|Others||Network No. specification device|255 points|J1 to J255|Decimal|N/A|
|Others||I/O No. specification device||U0 to UFF|Hexadecimal|N/A|
|Others||Macro instruction argument device||VD0 to VD|Decimal|N/A|
|Constant||Decimal constant|K-2147483648 to K2147483647||||
|Constant||Hexadecimal constant|H0 to HFFFFFFFF||||
|Constant||Real constant|• Single-precision floating-point data: E1.17549435-38 to E3.40282347+38<br>• Double-precision floating-point data: E2.2250738585072014-308 to<br>E1.7976931348623157+308||||
|Constant||Character string constant|"ABC", "123"||||

3 SPECIFICATIONS
###### 3.2 Device List 29

<!-- page: 32 -->
*1 For the timer, retentive timer, and counter, contact/coil values are stored in bit devices, and current values are stored in word devices.
*2 The number of points that can be actually used varies depending on the intelligent function module. For the points in the buffer memory,
refer to the manual for the intelligent function module used.
*3 The value can be changed in the Device setting of the PLC parameter dialog box. (Except for input, output, step relay, link special relay,
and link special register) Refer to the User's Manual (Function Description/Program Fundamentals) of the CPU module used.
*4 Available only in a multiple CPU system configuration.

3 SPECIFICATIONS
###### 30 3.2 Device List

<!-- page: 33 -->
**Device list of Universal model QCPU**

###### **3**

|Classification|Type|Device name|Default|||Parameter setting<br>range|
|---|---|---|---|---|---|---|
|**Classification**|**Type**|**Device name**|**Point**|**Range**|||
|Internal user<br>device|Bit device|Input|8192 points|X0 to X1FFF|Hexadecimal|Can be changed within<br>29k words.*3*19|
|Internal user<br>device|Bit device|Output|8192 points|Y0 to Y1FFF|Hexadecimal||
|Internal user<br>device|Bit device|Internal relay|8192 points*20|M0 to M8191*21|Decimal||
|Internal user<br>device|Bit device|Latch relay|8192 points|L0 to L8191|Decimal||
|Internal user<br>device|Bit device|Annunciator|2048 points|F0 to F2047|Decimal||
|Internal user<br>device|Bit device|Edge relay|2048 points|V0 to V2047|Decimal||
|Internal user<br>device|Bit device|Step relay|8192 points|S0 to S511/block|Decimal||
|Internal user<br>device|Bit device|Link relay|8192 points|B0 to B1FFF|Hexadecimal||
|Internal user<br>device|Bit device|Link special relay|2048 points|SB0 to SB7FF|Hexadecimal||
|Internal user<br>device|Word<br>device|Timer*1|2048 points|T0 to T2047|Decimal||
|Internal user<br>device|Word<br>device|Retentive timer*1|0 point|(ST0 to ST2047)|Decimal||
|Internal user<br>device|Word<br>device|Counter*1|1024 points|C0 to C1023|Decimal||
|Internal user<br>device|Word<br>device|Data register|12288 points*22|D0 to D12287*23|Hexadecimal||
|Internal user<br>device|Word<br>device|Link register|8192 points|W0 to W1FFF|Hexadecimal||
|Internal user<br>device|Word<br>device|Link special register|2048 points|SW0 to SW7FF|Hexadecimal||
|Internal system<br>device|Bit device|Function input|16 points|FX0 to FXF|Hexadecimal|N/A|
|Internal system<br>device|Bit device|Function output|16 points|FY0 to FYF|Hexadecimal||
|Internal system<br>device|Bit device|Special relay|2048 points|SM0 to SM2047|Decimal||
|Internal system<br>device|Word<br>device|Function register|5 points|FD0 to FD4|Decimal||
|Internal system<br>device|Word<br>device|Special register|2048 points|SD0 to SD2047|Decimal||
|Link direct<br>device|Bit device|Link input|16384 points*14|Jn\X0 to Jn\X3FFF*15|Hexadecimal|N/A|
|Link direct<br>device|Bit device|Link output|16384 points*14|Jn\Y0 to Jn\Y3FFF*15|Hexadecimal||
|Link direct<br>device|Bit device|Link relay|32768 points|Jn\B0 to Jn\B7FFF|Hexadecimal||
|Link direct<br>device|Bit device|Link special relay|512 points|Jn\SB0 to Jn\SB1FF|Hexadecimal||
|Link direct<br>device|Word<br>device|Link register|131072 points|Jn\W0 to Jn\W1FFFF|Hexadecimal||
|Link direct<br>device|Word<br>device|Link special register|512 points|Jn\SW0 to Jn\SW1FF|Hexadecimal||
|Module access<br>device|Word<br>device|Intelligent function module device|65536 points|Un\G0 to<br>Un\G65535*2|Decimal|N/A|
|Module access<br>device|Word<br>device|Cyclic transmission area device*4|4096 points|U3En\G0 to<br>U3En\G4095|Decimal|N/A|
|Module access<br>device|Word<br>device|Cyclic transmission area device*4|14336 points|U3En\G10000 to<br>U3En\G24335|Decimal|Setting available|
|Index register/<br>standard device<br>register|Word<br>device|Index register/standard device register|20 points|Z0 to Z19|Decimal|N/A|
|File register*7|Word<br>device|File register|0 point|||0 to 4086K points*6|
|Extended data<br>register*7|Word<br>device|Extended data register|0 point*16||||
|Extended link<br>register*7|Word<br>device|Extended link register|0 point||||
|Nesting||Nesting|15 points|N0 to N14|Decimal|N/A|
|Pointer||Pointer|4096<br>points*8*17|P0 to P4095*9*18|Decimal|N/A|
|Pointer||Interrupt pointer|256 points*10|I0 to I255*11|Decimal|N/A|
|Others|Bit device|SFC block device|320 points*25|BL0 to BL319*12|Decimal|N/A|
|Others||Network No. specification device|255 points|J1 to J255|Decimal|N/A|
|Others||I/O No. specification device|516 points|U0 to FF, U3E0 to<br>U3E3*13|Hexadecimal|N/A|
|Others||Macro instruction argument device|10 points|VD0 to VD9|Decimal|N/A|

3 SPECIFICATIONS
###### 3.2 Device List 31

<!-- page: 34 -->
**range**

|Type|Device name|Default||
|---|---|---|---|
|**Type**|**Device name**|**Point**|**Range**|
||Decimal constant|||
||Hexadecimal constant|||
||Real constant|||
||Character string constant|||

*1 For the timer, retentive timer, and counter, contact/coil values are stored in bit devices, and current values are stored in word devices.
*2 The number of points that can be actually used varies depending on the intelligent function module. For the points in the buffer memory,
refer to the manual for the intelligent function module used.
*3 The number of points can be changed (except for input, output, and step relay) in the Device tab of the PLC parameter dialog box. Note
that the step relay points can be changed to 0 point for the Universal model QCPU whose serial number (first five digits) is "10042" or
later. For the Universal model QCPU whose serial number (first five digits) is "12052" or later, the step relay points can be set in
increments of 1k points and up to the following points.
 Q00UJCPU, Q00UCPU, Q01UCPU, and Q02UCPU: 8192 points
 Universal model QCPUs other than the Q00UJCPU, Q00UCPU, Q01UCPU, and Q02UCPU: 16384 points
*4 Available only in a multiple CPU system configuration.
*5 Up to 15 digits can be entered in GX Developer.
*6 The total of the points for the file register, extended data register (D), and extended link register (W)
*7 The device cannot be used on the Q00UJCPU.
*8 For the Q00UJCPU, Q00UCPU, and Q01UCPU, the number of points is 512.
*9 For the Q00UJCPU, Q00UCPU, and Q01UCPU, the range is P0 to P511.
*10 For the Q00UJCPU, Q00UCPU, and Q01UCPU, the number of points is 128.
*11 For the Q00UJCPU, Q00UCPU, and Q01UCPU, the range is I0 to I127.
*12 For the Q00UJCPU, Q00UCPU, Q01UCPU, and Q02UCPU, the range is BL0 to BL127.
*13 The range differs depending on the CPU module: U0 to UF for the Q00UJCPU; U0 to U3F and U3E0 to 3E2 for the Q00UCPU and
Q01UCPU; and U0 to U7F and U3E0 to U3E2 for the Q02UCPU.
*14 For the Universal model QCPU whose serial number (first five digits) is "12011" or earlier, the number of points is 8192.
*15 For the Universal model QCPU whose serial number (first five digits) is "12011" or earlier, the range is Jn\X/Y0 to Jn\1FFF.
*16 For the Q50UDEHCPU and Q100UDEHCPU, the number of points is 128k.
*17 For the Q50UDEHCPU and Q100UDEHCPU, the number of points is 8192.
*18 For the Q50UDEHCPU and Q100UDEHCPU, the range is P0 to P8191.
*19 The changeable range differs depending on the CPU module: within 30k words for the Q03UDVCPU; within 40k words for the
Q04UDVCPU, Q04UDPVCPU, Q06UDVCPU, and Q06UDPVCPU; and within 60k words for the Q13UDVCPU, Q13UDPVCPU,
Q26UDVCPU, and Q26UDPVCPU.
*20 The number of points differs depending on the CPU module: 9216 for the Q03UDVCPU; 15360 for the Q04UDVCPU, Q04UDPVCPU,
Q06UDVCPU, and Q06UDPVCPU; and 28672 for the Q13UDVCPU, Q13UDPVCPU, Q26UDVCPU, and Q26UDPVCPU.
*21 The range differs depending on the CPU module: M0 to M9215 for the Q03UDVCPU; M0 to M15359 for the Q04UDVCPU,
Q04UDPVCPU, Q06UDVCPU, and Q06UDPVCPU; and M0 to M28671 for the Q13UDVCPU, Q13UDPVCPU, Q26UDVCPU, and
Q26UDPVCPU.
*22 The number of points differs depending on the CPU module: 13312 for the Q03UDVCPU; 22528 for the Q04UDVCPU, Q04UDPVCPU,
Q06UDVCPU, and Q06UDPVCPU; and 41984 for the Q13UDVCPU, Q13UDPVCPU, Q26UDVCPU, and Q26UDPVCPU.
*23 The range differs depending on the CPU module: D0 to D13311 for the Q03UDVCPU; D0 to D22527 for the Q04UDVCPU,
Q04UDPVCPU, Q06UDVCPU, and Q06UDPVCPU; and D0 to D41983 for the Q13UDVCPU, Q13UDPVCPU, Q26UDVCPU, and
Q26UDPVCPU.
*24 The setting range differs depending on the CPU module: 0 to 4192k points for the Q03UDVCPU, 0 to 4224k points for the Q04UDVCPU
and Q04UDPVCPU, 0 to 4480k points for Q06UDVCPU and Q06UDPVCPU, 0 to 4608k points for the Q13UDVCPU and
Q13UDPVCPU, and 0 to 4736k points for the Q26UDVCPU and Q26UDPVCPU.
*25 For the Q00UJCPU, Q00UCPU, Q01UCPU, and Q02UCPU, the number of points is 128.

3 SPECIFICATIONS
###### 32 3.2 Device List

<!-- page: 35 -->
**Device list of LCPU**

###### **3**

|Classification|Type|Device name|Default|||Parameter setting<br>range|
|---|---|---|---|---|---|---|
|**Classification**|**Type**|**Device name**|**Point**|**Range**|||
|Internal user<br>device|Bit device|Input|8192 points|X0 to X1FFF|Hexadecimal|Setting available (Up to<br>29K words for the<br>internal user device)*6|
|Internal user<br>device|Bit device|Output|8192 points|Y0 to Y1FFF|Hexadecimal||
|Internal user<br>device|Bit device|Internal relay|8192 points|M0 to M8191|Decimal||
|Internal user<br>device|Bit device|Latch relay|8192 points|L0 to L8191|Decimal||
|Internal user<br>device|Bit device|Link relay|8192 points|B0 to B1FFF|Hexadecimal||
|Internal user<br>device|Bit device|Annunciator|2048 points|F0 to F2047|Decimal||
|Internal user<br>device|Bit device|Link special relay|2048 points|SB0 to SB7FF|Hexadecimal||
|Internal user<br>device|Bit device|Edge relay|2048 points|V0 to V2047|Decimal||
|Internal user<br>device|Bit device|Step relay|8192 points|S0 to S8191|Decimal||
|Internal user<br>device|Word<br>device|Timer*8|2048 points|T0 to T2047|Decimal||
|Internal user<br>device|Word<br>device|Retentive timer*8|0 point|(ST0 to ST2047)|Decimal||
|Internal user<br>device|Word<br>device|Counter*8|1024 points|C0 to C1023|Decimal||
|Internal user<br>device|Word<br>device|Data register|12288 points|D0 to D12287|Hexadecimal||
|Internal user<br>device|Word<br>device|Link register|8192 points|W0 to W1FFF|Hexadecimal||
|Internal user<br>device|Word<br>device|Link special register|2048 points|SW0 to SW7FF|Hexadecimal||
|Internal system<br>device|Bit device|Function input|16 points|FX0 to FXF|Hexadecimal|N/A|
|Internal system<br>device|Bit device|Function output|16 points|FY0 to FYF|Hexadecimal||
|Internal system<br>device|Bit device|Special relay|2048 points|SM0 to SM2047|Decimal||
|Internal system<br>device|Word<br>device|Function register|5 points|FD0 to FD4|Decimal||
|Internal system<br>device|Word<br>device|Special register|2048 points|SD0 to SD2047|Decimal||
|Module access<br>device|Word<br>device|Intelligent function module device|65536 points|Un\G0 to<br>Un\G65535*2|Decimal|N/A|
|Index register/<br>standard device<br>register|Word<br>device|Index register/standard device register|20 points|Z0 to Z19|Decimal|N/A|
|File register|Word<br>device|File register|0 point||Decimal|0 to 384K points in<br>total*3 (in 1K units)|
|Extended data<br>register|Word<br>device|Extended data register|128K points|D12288 to D143359*1|Decimal||
|Extended link<br>register|Word<br>device|Extended link register|0 point||Hexadecimal||
|Nesting||Nesting|15 points|N0 to N14|Decimal|N/A|
|Pointer||Pointer|4096 points*7|P0 to P4095*7|Decimal|N/A*7|
|Pointer||Interrupt pointer|256 points|I0 to I255|Decimal|N/A|
|Others|Bit device|SFC block device|320 points|BL0 to BL319*4|Decimal|N/A|
|Others||I/O No. specification device||U0 to FF*5|Hexadecimal|N/A|
|Others||Macro instruction argument device|10 points|VD0 to VD9|Decimal|N/A|

*1 For the L02SCPU, L02SCPU-P, L02CPU, and L02CPU-P, the number of points is 32K (D12288 to D45055).
*2 The number of points that can be actually used varies depending on the intelligent function module. Refer to the manual for each
intelligent function module.
*3 For the L02SCPU, L02SCPU-P, L02CPU, and L02CPU-P, the total number of points is 0 to 64K.
*4 For the L02SCPU, L02SCPU-P, L02CPU, and L02CPU-P, the number of points is 128 (BL0 to B127).
*5 For the L02SCPU, L02SCPU-P, L02CPU, and L02CPU-P, the range is U0 to U3F.
*6 For the LCPU whose serial number (first five digits) is "15101" or earlier, either 0K point or 8K point can be set for the step relay. For the
LCPU whose serial number (first five digits) is "15102" or later, the step relay points can be set up to the following points.
 L02(S)CPU, L02(S)CPU-P: 8192 points
 Other models: 16384 points
*7 For the L06CPU, L06CPU-P, L26CPU, L26CPU-P, L26CPU-BT, and L26CPU-PBT whose serial number (first five digits) is "16042" or
later, the pointer for automatic-assign device is extended up to 32768 points in the Device tab of the PLC parameter dialog box. For
details, refer to the MELSEC-L CPU Module User's Manual (Function Explanation, Program Fundamentals).
*8 For the timer, retentive timer, and counter, contact/coil values are stored in bit devices, and current values are stored in word devices.

3 SPECIFICATIONS
###### 3.2 Device List 33

<!-- page: 36 -->
**Device list of QnACPU**

|Classification|Type|Device name|Default|||Parameter setting<br>range|
|---|---|---|---|---|---|---|
|**Classification**|**Type**|**Device name**|**Point**|**Range**|||
|Internal user<br>device|Bit device|Input*3|8192 points|X0 to X1FFF|Hexadecimal|Setting available (Up to<br>29K words for the<br>internal user device)*3|
|Internal user<br>device|Bit device|Output*3|8192 points|Y0 to Y1FFF|Hexadecimal||
|Internal user<br>device|Bit device|Internal relay|8192 points|M0 to M8191|Decimal||
|Internal user<br>device|Bit device|Latch relay|8192 points|L0 to L8191|Decimal||
|Internal user<br>device|Bit device|Annunciator|2048 points|F0 to F2047|Decimal||
|Internal user<br>device|Bit device|Edge relay|2048 points|V0 to V2047|Decimal||
|Internal user<br>device|Bit device|Step relay*3|8192 points|S0 to S8191|Decimal||
|Internal user<br>device|Bit device|Link relay|8192 points|B0 to B1FFF|Hexadecimal||
|Internal user<br>device|Bit device|Link special relay*3|2048 points|SB0 to SB7FF|Hexadecimal||
|Internal user<br>device|Word<br>device|Timer*1|2048 points|T0 to T2047|Decimal||
|Internal user<br>device|Word<br>device|Retentive timer*1|0 point|(ST0 to ST2047)|Decimal||
|Internal user<br>device|Word<br>device|Counter*1|1024 points|C0 to C1023|Decimal||
|Internal user<br>device|Word<br>device|Data register|12288 points|D0 to D12287|Hexadecimal||
|Internal user<br>device|Word<br>device|Link register|8192 points|W0 to W1FFF|Hexadecimal||
|Internal user<br>device|Word<br>device|Link special register*3|2048 points|SW0 to SW7FF|Hexadecimal||
|Internal system<br>device|Bit device|Function input|16 points|FX0 to FXF|Hexadecimal|N/A|
|Internal system<br>device|Bit device|Function output|16 points|FY0 to FYF|Hexadecimal||
|Internal system<br>device|Bit device|Special relay|2048 points|SM0 to SM2047|Decimal||
|Internal system<br>device|Word<br>device|Function register|5 points|FD0 to FD4|Decimal||
|Internal system<br>device|Word<br>device|Special register|2048 points|SD0 to SD2047|Decimal||
|Link direct<br>device|Bit device|Link input|8192 points|Jn\X0 to Jn\X1FFF|Hexadecimal|N/A|
|Link direct<br>device|Bit device|Link output|8192 points|Jn\Y0 to Jn\Y1FFF|Hexadecimal||
|Link direct<br>device|Bit device|Link relay|8192 points|Jn\B0 to Jn\B1FFF|Hexadecimal||
|Link direct<br>device|Bit device|Link special relay|512 points|Jn\SB0 to Jn\SB1FF|Hexadecimal||
|Link direct<br>device|Word<br>device|Link register|8192 points|Jn\W0 to Jn\W1FFF|Hexadecimal||
|Link direct<br>device|Word<br>device|Link special register|512 points|Jn\SW0 to Jn\SW1FF|Hexadecimal||
|Special function<br>module device|Word<br>device|Buffer register|16384 points|Un\G0 to<br>Un\G16383*2|Decimal|N/A|
|Index register|Word<br>device|Index register/standard device register|16 points|Z0 to Z15|Decimal|N/A|
|File register|Word<br>device|File register|0 point||Decimal|0 to 1024K points|
|Nesting||Nesting|15 points|N0 to N14|Decimal|N/A|
|Pointer||Pointer|4096 points|P0 to P4095|Decimal|N/A|
|Pointer||Interrupt pointer|48 points|I0 to I47|Decimal|N/A|
|Others|Bit device|SFC block device|320 points|BL0 to BL319|Decimal|N/A|
|Others|Bit device|SFC transition device|512 points|TR0 to TR511|Decimal||
|Others||Network No. specification device|255 points|J1 to J255|Decimal||
|Others||I/O No. specification device||U0 to FF|Hexadecimal||
|Constant||Decimal constant|K-2147483648 to K2147483647||||
|Constant||Hexadecimal constant|H0 to HFFFFFFFF||||
|Constant||Real constant|E1.17549435-38 to E3.40282347+38||||
|Constant||Character string constant|"ABC", "123"||||

*1 For the timer, retentive timer, and counter, contact/coil values are stored in bit devices, and current values are stored in word devices.
*2 The number of points that can be actually used varies depending on the intelligent function module. Refer to the manual for each
intelligent function module.
*3 The values of the input, output, step relay, link special relay, and link special register are fixed to the default values, and cannot be
changed.

3 SPECIFICATIONS
###### 34 3.2 Device List

<!-- page: 37 -->
## **3.3 Processing Time**

This section describes the processing time for SFC programs.

###### **Processing time for SFC program**

Calculate the SFC program processing time with the following expression

- Processing time for SFC program = (A) + (B) + (C)

###### **3**

|Item||Description|
|---|---|---|
|(A)|Processing time of operation<br>outputs in all steps|Total sum of the processing times of the instructions used for the operation outputs of all steps that are active|
|(B)|Processing time of all transition<br>conditions|Total sum of the processing times of the instructions used for the transition conditions associated with all steps<br>that are active|
|(C)|SFC system processing time|Total sum of the processing times described in Page 35 Processing time for SFC program.|

**Processing time of operation outputs in all steps**

Indicates the total sum of the processing times of the instructions used for the operation outputs of all steps that are active.

For the processing time of the instructions, refer to the Programming Manual (Common Instructions) for the CPU module

used.

**Processing time of all transition conditions**

Indicates the total sum of the processing times of the instructions used for the transition conditions associated with all steps

that are active. For the processing time of the instructions, refer to the Programming Manual (Common Instructions) for the

CPU module used.

**SFC system processing time**

Calculate the SFC system processing time with the following expression.

- SFC system processing time (C) = (a) + (b) + (c) + (d) + (e) + (f) + (g)

|Item||Calculation of Processing Time (Unit: s)|
|---|---|---|
|(a)|Active block processing time|(Active block processing time) = (active block processing time coefficient) (number of active blocks)<br>• Active block processing time: System processing time required to execute active blocks<br>• Number of active blocks: Number of blocks that are active|
|(b)|Inactive block processing time|(Inactive block processing time) = (inactive block processing time coefficient) (number of inactive blocks)<br>• Inactive block processing time: System processing time required to execute inactive blocks<br>• Number of inactive blocks: Number of blocks that are inactive|
|(c)|Nonexistent block processing<br>time|(Nonexistent block processing time) = (nonexistent block processing time coefficient) (number of nonexistent<br>blocks)<br>• Nonexistent block processing time: System processing time required to execute blocks that have not been<br>created<br>• Number of nonexistent blocks: Number of blocks where programs have not been created within the number of<br>blocks set in the parameter|
|(d)|Active step processing time|(Active step processing time) = (active step processing time coefficient) (number of active steps)<br>• Active step processing time: Time required to execute active steps<br>• Number of active steps: Number of steps that are active in all blocks|
|(e)|Active transition processing time|(Active transition processing time) = (active transition processing time coefficient) (number of active<br>transitions)<br>• Active transition processing time: System processing time required to execute active transitions<br>• Number of active transitions: Number of transition conditions associated with all steps that are active in all<br>blocks|
|(f)|Transition condition-satisfied step<br>processing time|(Transition condition-satisfied step processing time) = (transition condition-satisfied step processing time<br>coefficient) (number of transition condition-satisfied steps)<br>• Transition condition-satisfied step processing time: Time required to perform OFF execution of active steps<br>• Number of transition condition-satisfied steps: Number of steps where operation outputs are turned OFF since<br>transition conditions were satisfied in all blocks|
|(g)|SFC end processing time|(SFC end processing time) = (SFC end processing time)<br>• SFC end processing time: System processing time required to perform the end processing of SFC program.|

3 SPECIFICATIONS
###### 3.3 Processing Time 35

<!-- page: 38 -->
- **System processing times for different CPU module models**
This section describes the system processing time for each CPU module.

- When Basic model QCPU is used

|Item||Q00JCPU|Q00CPU|Q01CPU|
|---|---|---|---|---|
|Active block processing time coefficient||41.9s|35.5s|27.3s|
|Inactive block processing time coefficient||10.5s|8.8s|6.8s|
|Nonexistent block processing time coefficient||1.1s|0.9s|0.7s|
|Active step processing time coefficient||31.6s|26.7s|20.5s|
|Active transition processing time coefficient||10.2s|8.7s|6.7s|
|Transition condition-<br>satisfied step processing<br>time coefficient|With HOLD step<br>designation*1|216.0s|182.8s|140.6s|
|Transition condition-<br>satisfied step processing<br>time coefficient|Normal step designation|263.5s|222.9s|171.5s|
|SFC end processing time||66.8s|56.5s|43.5s|

- When High Performance model QCPU, Process CPU or Redundant CPU is used

|Item||QnCPU|QnHCPU|QnPHCPU|QnPRHCPU|
|---|---|---|---|---|---|
|Active block processing time coefficient||33.7s|14.5s|||
|Inactive block processing time coefficient||12.0s|5.2s|||
|Nonexistent block processing time coefficient||4.1s|1.8s|||
|Active step processing time coefficient||24.5s|10.6s|||
|Active transition processing time coefficient||10.0s|4.3s|||
|Transition condition-<br>satisfied step processing<br>time coefficient|With HOLD step<br>designation*1|130.4s|56.2s|||
|Transition condition-<br>satisfied step processing<br>time coefficient|Normal step designation|119.4s|51.5s|||
|SFC end processing time||108.2s|46.6s|||

- When Universal model QCPU is used

|Item||Q00UJCPU,<br>Q00UCPU,<br>Q01UCPU|Q02UCPU|Q03UDCPU,<br>Q03UDECPU|Q04UDHCPU, Q06UDHCPU,<br>Q10UDHCPU, Q13UDHCPU,<br>Q20UDHCPU, Q26UDHCPU,<br>Q04UDEHCPU, Q06UDEHCPU,<br>Q10UDEHCPU, Q13UDEHCPU,<br>Q20UDEHCPU, Q26UDEHCPU,<br>Q50UDEHCPU, Q100UDEHCPU|
|---|---|---|---|---|---|
|Active block processing time coefficient||12.7s|8.4s|8.3s|7.0s|
|Inactive block processing time coefficient||5.3s|3.9s|3.8s|3.4s|
|Nonexistent block processing time coefficient||0.9s|0.8s|0.7s|0.6s|
|Active step processing time coefficient||11.9s|8.6s|8.2s|6.4s|
|Active transition processing time coefficient||3.4s|2.1s|2.0s|1.6s|
|Transition condition-<br>satisfied step processing<br>time coefficient|With HOLD step<br>designation*1|86.7s|69.6s|60.3s|42.7s|
|Transition condition-<br>satisfied step processing<br>time coefficient|Normal step designation|106.9s|83.2s|73.7s|52.0s|
|SFC end processing time||67.5s|38.4s|36.6s|26.9s|

|Item||Q03UDVCPU|Q04UDVCPU, Q04UDPVCPU, Q06UDVCPU, Q06UDPVCPU,<br>Q13UDVCPU, Q13UDPVCPU, Q26UDVCPU, Q26UDPVCPU|
|---|---|---|---|
|Active block processing time coefficient||5.0s|4.8s|
|Inactive block processing time coefficient||2.5s|2.3s|
|Nonexistent block processing time coefficient||0.60s|0.33s|
|Active step processing time coefficient||5.8s|5.5s|
|Active transition processing time coefficient||1.3s||
|Transition condition-<br>satisfied step processing<br>time coefficient|With HOLD step<br>designation*1|38s|34s|
|Transition condition-<br>satisfied step processing<br>time coefficient|Normal step designation|50s|41s|
|SFC end processing time||25.5s||

3 SPECIFICATIONS
###### 36 3.3 Processing Time

<!-- page: 39 -->
- LCPU

###### **3**

|Item||L02SCPU,<br>L02SCPU-P|L02CPU,<br>L02CPU-P|L06CPU, L06CPU-P, L26CPU, L26CPU-P,<br>L26CPU-BT, L26CPU-PBT|
|---|---|---|---|---|
|Active block processing time coefficient||12.7s|8.5s|7.0s|
|Inactive block processing time coefficient||5.3s|3.8s|3.4s|
|Nonexistent block processing time coefficient||0.9s|1.2s|0.6s|
|Active step processing time coefficient||11.9s|8.7s|6.4s|
|Active transition processing time coefficient||3.4s|2.0s|1.6s|
|Transition condition-<br>satisfied step processing<br>time coefficient|With HOLD step<br>designation*1|86.7s|66.1s|42.7s|
|Transition condition-<br>satisfied step processing<br>time coefficient|Normal step designation|106.9s|79.4s|52.0s|
|SFC end processing time||67.5s|44.7s|26.9s|

- QnACPU

|Item||Q4ACPU, Q4ARCPU,<br>Q2ASHCPU(S1)|Q3ACPU|Q2ACPU(S1),<br>Q2ASCPU(S1)|
|---|---|---|---|---|
|Active block processing time coefficient||30.6s|61.2s|32.6s|
|Inactive block processing time coefficient||10.7s|21.3s|28.8s|
|Nonexistent block processing time coefficient||4.6s|9.2s|12.5s|
|Active step processing time coefficient||23.2s|46.4s|62.7s|
|Active transition processing time coefficient||9.4s|18.7s|25.2s|
|Transition condition-<br>satisfied step processing<br>time coefficient|With HOLD step<br>designation*1|137.2s|274.3s|370.4s|
|Transition condition-<br>satisfied step processing<br>time coefficient|Normal step designation|122.5s|245.1s|330.9s|
|SFC end processing time||89.7s|179.3s|242.1s|

*1 The HOLD step includes all of the coil hold steps and operation hold steps (with or without transition check). The Normal step represents
steps other than the above.

**Ex.**

[SFC system processing time calculation example]

Using the Q25HCPU as an example, the processing time for the SFC system is calculated as shown below, given the

following conditions.

- Designated at initial START

- Number of active blocks: 30 (active blocks at SFC program)

- Number of inactive blocks: 70 (inactive blocks at SFC program)

- Number of nonexistent blocks: 50 (number of blocks between 0 and the max. created block No. which have no SFC

program)

- Number of active steps: 60 (active steps within active blocks)

- Active step transition conditions: 60

- Steps with satisfied transition conditions: 10 (active steps (no HOLD steps) with satisfied transition conditions)

SFC system process time = (14.5  30) + (5.2  70) + (1.8  50)+ (10.6  60) + (4.3  60) + (56.2  10) + 46.6 =

2391.6s  2.40 ms

In this case, calculation using the equation shown above results in an SFC system processing time of 2.40 ms.

With the Q4ACPU, given the same conditions, the processing time would be 5.32 ms. The scan time is the total of the

following times: SFC system processing time, main sequence program processing time, processing time of ladder circuit

having transition conditions associated with SFC's active steps, and CPU module's END processing time.

The number of active steps, the number of transition conditions, and the number of steps with satisfied transition conditions

varies according to the conditions shown below.

- When transition condition is unsatisfied

- When transition condition is satisfied (without continuous transition)

- When transition condition is satisfied (with continuous transition)

3 SPECIFICATIONS
###### 3.3 Processing Time 37

<!-- page: 40 -->
The method for determining the number of the above items is illustrated in the SFC diagram below.

The following table indicates the number of active steps, number of active transitions, and number of transition condition
satisfied steps when Step 2 and Step 6 are active.

|Whether Transition<br>Conditions Are Satisfied<br>or Not|Presence/Absence of<br>Continuous<br>Transition|Number of Active Steps|Number of Active<br>Transitions|Number of Transition<br>Condition-Satisfied<br>Steps|
|---|---|---|---|---|
|Transition conditions not<br>satisfied||2 (Steps 2, 6)|2 (Transition conditions 2, 5)|0|
|• Transition conditions 2, 5<br>satisfied<br>• Transition conditions 3, 6 not<br>satisfied|Absence|2 (Steps 2, 6)|2 (Transition conditions 2, 5)|2 (Steps 2, 6)|
|• Transition conditions 2, 5<br>satisfied<br>• Transition conditions 3, 6 not<br>satisfied|Presence|4 (Steps 2, 3, 6, 7)|4 (Transition conditions 2, 3,<br>5, 6)|2 (Steps 2, 6)|
|Transition conditions 2, 3, 5, 6<br>satisfied|Absence|2 (Steps 2, 6)|2 (Transition conditions 2, 5)|2 (Steps 2, 6)|
|Transition conditions 2, 3, 5, 6<br>satisfied|Presence|6 (Steps 2 to 4, 6 to 8)|6 (Transition conditions 2 to<br>7)|4 (Steps 2, 3, 6, 7)|

3 SPECIFICATIONS
###### 38 3.3 Processing Time

<!-- page: 41 -->
###### **Processing time for S(P).SFCSCOMR instruction and** **S(P).SFCTCOMR instruction**

Processing time for S(P).SFCSCOMR instruction and S(P).SFCTCOMR instruction is shown below.

[Condition]

- The number of comments to be stored in the comment file: 1000

- Sequence steps in the SFC step in the SFC program: 1000 sequence steps

- The number of active steps: 40

###### **3**

|Instruction|Condition|||High Performance model QCPU||Process CPU|Redundant<br>CPU|
|---|---|---|---|---|---|---|---|
|**Instruction**|**Condition**|||**QnCPU**|**QnHCPU**|||
|S(P).SFCSCOMR|At instruction execution|||280s|120s|||
|S(P).SFCSCOMR|At END processing (read 1 comment)|||780s|350s|||
|S(P).SFCTCOMR|At instruction execution|||300s|130s|||
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|• Transition condition for serial<br>transition<br>• Transition condition after<br>selection branching||2.5ms|1.1ms|||
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition<br>condition after<br>parallel<br>coupling|Number of<br>parallel<br>couplings: 2|4.5ms|2.0ms|||
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition<br>condition after<br>parallel<br>coupling|Number of<br>parallel<br>couplings: 32|60.5ms*1|26.2ms|||

*1 Indicates that the sequence steps in SFC steps consist of 800 sequence steps.

|Instruction|Condition|Universal model QCPU||||
|---|---|---|---|---|---|
|**Instruction**|**Condition**|**Q03UD(E)CPU**||**Q04UD(E)HCPU, Q06UD(E)HCPU,**<br>**Q10UD(E)HCPU, Q13UD(E)HCPU,**<br>**Q20UD(E)HCPU, Q26UD(E)HCPU,**<br>**Q50UDEHCPU, Q100UDEHCPU**||
|**Instruction**|**Condition**|**Min.**|**Max.**|**Min.**|**Max.**|
|S(P).SFCSCOMR|At instruction execution|190s|193s|176s|177s|
|S(P).SFCTCOMR||190s|193s|176s|177s|

|S(P).SFCTCOMR||||190s 193s 176s 177s||||
|---|---|---|---|---|---|---|---|
|**Instruction**|**Condition**|||**Universal model QCPU**||||
|**Instruction**|**Condition**|||**Q03UD(E)CPU**||**Q04UD(E)HCPU, Q06UD(E)HCPU,**<br>**Q10UD(E)HCPU, Q13UD(E)HCPU,**<br>**Q20UD(E)HCPU, Q26UD(E)HCPU,**<br>**Q50UDEHCPU, Q100UDEHCPU**||
|**Instruction**|**Condition**|||**SRAM card**|**Flash card**|**SRAM card**|**Flash card**|
|S(P).SFCSCOMR|At END processing (read 1 comment)|||3.3ms|4.5ms|2.5ms|4.0ms|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition condition for serial<br>transition||3.7ms|5.3ms|3.3ms|5.0ms|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition condition after<br>selection branching||3.2ms|4.9ms|2.9ms|4.4ms|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition<br>condition after<br>parallel<br>coupling|Number of<br>parallel<br>couplings: 2|4.0ms|5.7ms|3.6ms|5.1ms|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition<br>condition after<br>parallel<br>coupling|Number of<br>parallel<br>couplings: 32|18.7ms|21.0ms|13.8ms|14.0ms|

3 SPECIFICATIONS
###### 3.3 Processing Time 39

<!-- page: 42 -->
|Condition||||
|---|---|---|---|
|**Condition**|**Q03UDVCPU**|||
|**Condition**|**Min.**|**Max.**|**Min.**|
|At instruction execution|54.7s|60.0s|51.8s|
|At instruction execution|55.3s|60.2s|52.6s|

|S(P).SFCTCOMR||||55.3s 60.2s 52.6s 57.1s||
|---|---|---|---|---|---|
|**Instruction**|**Condition**|||**Universal model QCPU**||
|**Instruction**|**Condition**|||**Q03UDVCPU**|**Q04UDVCPU, Q04UDPVCPU, Q06UDVCPU,**<br>**Q06UDPVCPU, Q13UDVCPU, Q13UDPVCPU,**<br>**Q26UDVCPU, Q26UDPVCPU**|
|**Instruction**|**Condition**|||**Standard RAM**||
|S(P).SFCSCOMR|At END processing (read 1 comment)|||0.26ms|0.25ms|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition condition for serial<br>transition||0.66ms|0.44ms|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition condition after<br>selection branching||0.66ms|0.35ms|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition<br>condition after<br>parallel<br>coupling|Number of<br>parallel<br>couplings: 2|0.87ms|0.55ms|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition<br>condition after<br>parallel<br>coupling|Number of<br>parallel<br>couplings: 32|1.28ms|0.75ms|

|Instruction|Condition|LCPU||
|---|---|---|---|
|**Instruction**|**Condition**|**L06CPU, L06CPU-P, L26CPU, L26CPU-P, L26CPU-BT, L26CPU-PBT**||
|**Instruction**|**Condition**|**Min.**|**Max.**|
|S(P).SFCSCOMR|At instruction execution|97.4s|99.0s|
|S(P).SFCTCOMR||97.7s|98.9s|

|Instruction|Condition|||LCPU|
|---|---|---|---|---|
|**Instruction**|**Condition**|||**L06CPU, L06CPU-P, L26CPU, L26CPU-P, L26CPU-BT, L26CPU-PBT**|
|**Instruction**|**Condition**|||**Standard ROM**|
|S(P).SFCSCOMR|At END processing (read 1 comment)|||1.5ms*2|
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition condition for serial<br>transition|||
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition condition after<br>selection branching|||
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition<br>condition after<br>parallel<br>coupling|Number of<br>parallel<br>couplings: 2||
|S(P).SFCTCOMR|At END<br>processing<br>(read 1<br>comment)|Transition<br>condition after<br>parallel<br>coupling|Number of<br>parallel<br>couplings: 32||

*2 Processing time for the program shown in the condition (scan time: 15ms). The processing time varies depending on the number of files
in standard ROM and the SFC program (transition conditions and the number of active steps).

3 SPECIFICATIONS
###### 40 3.3 Processing Time

<!-- page: 43 -->
## **3.4 Calculating the SFC Program Capacity**

In order to express the SFC diagram using instructions, the memory capacity shown below is required. The method for

calculating the SFC program capacity and the number of steps when the SFC diagram is expressed by SFC dedicated

instructions is described in this section.

###### **Method for calculating the SFC program capacity**

(Step)

*1 Number of steps where SFC diagram is expressed by SFC dedicated instructions.

###### **3**

(1)

(2)

(2)

(2)

(3)

(1) Step
3 sequence steps for step START and END instructions
(2) Transition condition
: For serial transition or selective branching coupling
4 sequence steps for transition START instruction and transition destination instruction
: For parallel branching
Total number of steps for the transition START instruction, and transition destination instructions for the number of parallel
branches in question
: For parallel coupling
Total number of steps for the transition START instruction, and the transition destination instructions and coupling check
instructions for the number of parallel branchings in question -1.
(2) Jump, end step
Calculated as step 0 because it is included in the previous transition condition.

- Operation outputs for each step: The capacity per step is total number of sequence steps for all instructions.

For details regarding the number of sequence steps for each instruction, refer to the Programming Manual

(Common Instructions) for the CPU module used.

- Transition conditions: The capacity per transition condition is total number of sequence steps for all

instructions. For details regarding the number of sequence steps for each instruction, refer to the

Programming Manual (Common Instructions) for the CPU module used.

3 SPECIFICATIONS
###### 3.4 Calculating the SFC Program Capacity 41

<!-- page: 44 -->
###### **Number of steps required for expressing the SFC diagram as SFC** **dedicated instructions**

The following table shows the number of steps required for expressing the SFC diagram as SFC dedicated instructions.

Transition START
instruction

Coupling check
instruction

Transition designation
instruction

transitions, 1 per transition condition;
for parallel branching transitions, the
number of steps is the same as the
number of parallel couplings

1 per step

1 per transition condition

"[Number of parallel couplings] - [1]"
per parallel coupling

|Ladder<br>Expression|Number of<br>Steps|Description|
|---|---|---|
|[SFCP]|1|Indicates the SFC program START|
|[SFCPEND]|1|Indicates the SFC program END|
|[BLOCK BLm]|1|Indicates the block START|
|[BEND]|1|Indicates the block END|
|[STEP Si]|2|Indicates the step START (" " varies<br>according to the step attribute)|
|[TRAN TRj]|2|Indicates the transition START (" " varies<br>according to the step attribute)|
|[TAND Si]|2|"Coupling completed" check occurs at parallel<br>coupling|
|[TSET Si]|2|Designates the transition destination step|
|[SEND]|1|Indicates the step / transition END|

3 SPECIFICATIONS
###### 42 3.4 Calculating the SFC Program Capacity

<!-- page: 45 -->
#### **SFC PROGRAM CONFIGURATION**
# **4**

This chapter describes the SFC program symbols, SFC control instructions and SFC information devices that comprise an

SFC program.

When applying the program examples introduced in this manual to an actual system, ensure the applicability and confirm that

it will not cause system control problems.

As shown below, an SFC program consists of an initial step, transition conditions, intermediate steps, and an END step. The

data beginning from the initial step and ending at the END step is referred to as a block.

An SFC program starts at an initial step, executes a step following a transition condition in due order every time that transition

condition is satisfied, and ends a series of operations at an end step.

- When the SFC program is started, the initial step is executed first. While the initial step is being executed, whether the

transition condition following the initial step (transition condition 0 (t0) in the figure) has been satisfied or not is checked.

- Only the initial step is executed until transition condition 0 (t0) is satisfied. When transition condition 0 (t0) is satisfied, the

execution of the initial step is stopped, and the step following the initial step (step 1 (S1) in the figure) is executed. While

step 1 (S1) is being executed, whether the transition condition following step 1 (transition condition 1 (t1) in the figure) has

been satisfied or not is checked.

- When transition condition 1 (t1) is satisfied, the execution of step 1 (S1) is stopped, and the next step (step 2 (S2) in the

figure) is executed.

- Every time the transition condition is satisfied in order, the next step is executed, and the block ends when the end step is

executed.

###### 4 SFC PROGRAM CONFIGURATION 43

###### **4**

<!-- page: 46 -->
## **4.1 List of SFC Diagram Symbols**

The symbols used in the SFC program are listed below.

|Class|Name||SFC Diagram Symbol|Remarks|
|---|---|---|---|---|
|Step|Initial step|When step No. is<br>"0"|0|Any of these steps in 1 block<br>Initial step at top left (column 1) of<br>SFC diagram is fixed to No.0. n =<br>reset destination step No.|
|Step|Dummy initial step||0||
|Step|Coil HOLD initial step||0||
|Step|Operation HOLD step (without transition check)<br>initial step||0||
|Step|Operation HOLD step (with transition check)<br>initial step||0||
|Step|Reset initial step||0 Sn||
|Step|Initial step|When initial step<br>No. is other than "0"|i|Up to 31 steps in 1 block.<br>i = step No. (1 to 511)<br>n = reset destination step No.|
|Step|Dummy initial step||i||
|Step|Coil HOLD initial step||i||
|Step|Operation HOLD step (without transition check)<br>initial step||i||
|Step|Operation HOLD step (with transition check)<br>initial step||i||
|Step|Reset initial step||i Sn||
|Step||Steps other than<br>"initial" step|i|Up to 512 steps in 1 block,<br>including initial step (128 steps for<br>Basic model QCPU)<br>i = step No. (1 to 511)<br>n = reset destination step No.<br>m = movement destination block<br>No.|
|Step|Dummy step||i||
|Step|Coil HOLD step||i||
|Step|Operation HOLD step (without transition check)||i||
|Step|Operation HOLD step (with transition check)||i||
|Step|Reset step||i Sn||
|Step|Block START step (with END check)||i BLm||
|Step|Block START step (without END check)||i BLm||
|Step|End step|||More than one step can be used<br>in 1 block.|

4 SFC PROGRAM CONFIGURATION
###### 44 4.1 List of SFC Diagram Symbols

<!-- page: 47 -->
|Class|Name|SFC Diagram Symbol|Remarks|
|---|---|---|---|
|Transition|Serial transition||a, b = Transition condition No.|
|Transition|Selection branching<br>|||
|Transition|Selection coupling|||
|Transition|Selection coupling - parallel branching|||
|Transition|Parallel branching|||
|Transition|Parallel coupling|||
|Transition|Parallel coupling - parallel branching|||
|Transition|Parallel coupling - selection branching|||
|Transition|Selection branching - parallel branching|||
|Transition|Parallel coupling - selection coupling|||
|Transition|Selection branching - parallel branching|||
|Transition|Parallel coupling - selection coupling|||
|Transition|Jump transition||a = Transition condition No.<br>j = jump destination step No.|

4 SFC PROGRAM CONFIGURATION
###### 4.1 List of SFC Diagram Symbols 45

###### **4**

<!-- page: 48 -->
j = jump destination step No.

|Name|SFC Diagram Symbol|
|---|---|
|End step transition||
|Selection coupling - Jump||
|Selection coupling - Selection branching -Jump||
|Selection coupling - Selection coupling - Jump||
|Selection branching - Jump||
|Selection coupling - Jump||

4 SFC PROGRAM CONFIGURATION
###### 46 4.1 List of SFC Diagram Symbols

<!-- page: 49 -->
## **4.2 Steps**

Steps are the basic units for comprising a block, and each step consists of operation outputs.

- The following table indicates the number of steps that can be used in one block.

###### **4**

|CPU module type||Maximum number of steps in<br>one block|Maximum number of steps<br>for all blocks|
|---|---|---|---|
|Basic model QCPU||128 steps|1024 steps|
|High Performance model QCPU||512 steps|8192 steps|
|Process CPU||||
|Redundant CPU||||
|Universal model QCPU|Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU|128 steps|1024 steps|
|Universal model QCPU|Q03UDCPU, Q03UDVCPU, Q03UDECPU,<br>Q04UDHCPU, Q04UDVCPU, Q04UDPVCPU,<br>Q04UDEHCPU, Q06UDHCPU, Q06UDVCPU,<br>Q06UDPVCPU, Q06UDEHCPU, Q10UDHCPU,<br>Q10UDEHCPU, Q13UDHCPU, Q13UDVCPU,<br>Q13UDPVCPU, Q13UDEHCPU, Q20UDHCPU,<br>Q20UDEHCPU, Q26UDHCPU, Q26UDVCPU,<br>Q26UDPVCPU, Q26UDEHCPU,<br>Q50UDEHCPU, Q100UDEHCPU|512 steps|16384 steps*1|
|LCPU|L02SCPU, L02SCPU-P, L02CPU, L02CPU-P|128 steps|1024 steps|
|LCPU|L06CPU, L06CPU-P, L26CPU, L26CPU-P,<br>L26CPU-BT, L26CPU-PBT|512 steps|16384 steps*2|
|QnACPU||512 steps|8192 steps|

*1 For the Universal model QCPU whose serial number (first five digits) is "12051" or earlier, the maximum number of steps for all blocks is
8192.
*2 For the modules whose serial number (first five digits) is "15101" or earlier, the maximum number of steps is 8192 for all blocks.
- Serial step numbers are assigned to the steps in creation order at the time of SFC program creation. The user can specify

the step numbers to change them within the range of the maximum number of steps in one block. The step numbers are

used for monitoring the executed step and for making a forced start or end with the SFC control instruction.

###### **Step (without step attribute)**

During processing of steps without attributes, the next transition condition is constantly monitored, with transition to the next

step occurring when the condition is satisfied.

**Output status after a transition to the next step**

The operation output status of each step (n) varies after a transition to the next step (n + 1), depending on the instruction

used.

- **When the OUT instruction is used (excluding OUT C**  **)**
When a transition to the next step occurs and the corresponding step becomes inactive, the output turned ON by the OUT

instruction turns OFF automatically. The timer also turns OFF its coil and contact and also clears its present value.

When transition condition "n" becomes satisfied at the step "n" operation output where Y0 is ON
(in accordance with the OUT instruction), Y0 is automatically switched OFF.

4 SFC PROGRAM CONFIGURATION
###### 4.2 Steps 47

<!-- page: 50 -->
- **When the SET, basic or application instruction is used**
If a transition to the next step occurs and the corresponding step becomes inactive, the device remains ON or the data stored

in the device is held. To turn OFF the ON device or clear the data stored in the device, use the RST instruction, etc. at another

step.

When transition condition "n" becomes satisfied at the step "n" operation output where
Y0 is ON (by SET instruction), the Y0 ON status will be maintained even after the
transition to step "n + 1".

  - **When the OUT C**  **instruction is used:**
    - If the execution conditions for the counter at step "n" are already ON when transition condition "n" is satisfied, the counter's

count will increase by 1 when step "n" becomes active.

If X10 at step n is already ON while step (n-1) is active, counter C0 counts once when
execution proceeds to step n after transition condition n is satisfied.

    - When a transition to the next step occurs before the reset instruction of the counter is executed, the present value of the

counter and the ON/OFF status of the contact are held if the corresponding step becomes inactive. To reset the counter,

use the RST instruction, etc. at another step.

When the counter (C0) is reset at step "n+1" (or subsequent step), the present value
will be cleared, and the contact will be switched OFF.

4 SFC PROGRAM CONFIGURATION
###### 48 4.2 Steps

<!-- page: 51 -->
**PLS or**  **P instruction used for the operation output of any step**

The PLS or  P instruction used for the operation output of any step is executed every time the corresponding step turns from

an inactive to an active status if the execution condition contact is always ON.

The ladder shown above is actually executed as shown below. Because the step conditions contact is ON when the step is

active and OFF when the step is inactive, the PLS or  P instruction will be executed when the step becomes active, even

though the execution condition contact is always ON.

4 SFC PROGRAM CONFIGURATION
###### 4.2 Steps 49

###### **4**

<!-- page: 52 -->
###### **Initial step**

The initial step represents the beginning of a block. Up to 32 initial steps per block can be designated. When there are more

than one initial step, the coupling enabled is only a selective coupling. Execute the initial steps in the same way as executing

the steps other than the initial step.

**Active steps at block START**

When the block that has more than one initial step is started, the active steps change depending on the starting method as

described below.

  - **All initial steps become active.**
    - When a start is made using the block START step

    - When a start is made using the block START instruction (SET BLm) of the SFC control instructions

    - When a forced start is made using the block START/END bit of the SFC information devices

  - **Only the specified step becomes active.**
    - When any of the initial steps is specified using the step control instruction (SET BLm\Sn, SET Sn) of the SFC control

instructions

**Transition processing performed when multiple initial steps become active**

If steps are selectively coupled in the block that has more than one active initial steps, the step immediately after the coupling

becomes active if any of the transition conditions immediately before the coupling is satisfied. In the above program example,

step 8 (S8) becomes active when any of transition conditions t4 to t7 is satisfied. When, after the step immediately after the

coupling (S8 in the above program example) becomes active, another transition condition immediately before the coupling

(any of t4 to t7 in the above program example) is satisfied, reactivation processing is performed as a follow-up function. The

processing, which will be performed when another transition condition is satisfied with the step immediately after coupling

being active, can be selected between STOP, WAIT and TRANSFER in the "Operation mode at transition to active step

(double step START)" in the block parameter setting of the SFC setting dialog box in the Tools menu. ( Page 130

Operation mode at transition to active step (double step START))

For the Basic model QCPU, Universal model QCPU, and LCPU, setting of "Operation mode at transition to

active step (double step START)" is not allowed. It operates in the default "TRANSFER" mode.

4 SFC PROGRAM CONFIGURATION
###### 50 4.2 Steps

<!-- page: 53 -->
**Operation of the initial steps with step attributes**

The operation of the initial steps with step attributes is the same as that of the other steps. Refer to Page 51 Coil HOLD step

to Page 56 Reset step.

###### **Dummy step**

A dummy step is a waiting step, etc., which contains no operation output program.

- The transition condition following the corresponding step is always checked during execution of a dummy step, and

execution proceeds to the next step when the transition condition is satisfied.

- The dummy step changes to a step (without step attribute, indication: ) when an operation output program is created.

###### **Coil HOLD step**

A coil HOLD step is a step where the coil output status is maintained in the transition to the next step. (The coil output is

switched ON by the OUT instruction when the transition condition is satisfied.)

**Coil switched ON by the OUT instruction when the transition condition is satisfied**

During normal SFC program operation, the coil ON status (switched ON by OUT instruction when transition condition is

satisfied) is automatically switched OFF before proceeding to the next step. By designating an operation output step as a "coil

HOLD step", the coil ON status will remain in effect when proceeding to the next step.

 - When designated as a coil HOLD step  - When not designated as a coil HOLD step

###### **4**

1. When step n is executed

2. When a transition to step (n+1) occurs

At a designated coil HOLD step, "Y10" (switched ON by OUT instruction) will
remain ON even when the transition condition is satisfied.

1. When step n is executed

2. When a transition to step (n+1) occurs

At steps not designated as coil HOLD steps, "Y10" (switched ON by OUT
instruction) is automatically switched OFF when the transition condition is
satisfied.

4 SFC PROGRAM CONFIGURATION
###### 4.2 Steps 51

<!-- page: 54 -->
**Ladder processing occurred after a transition to the next step**

No ladder processing occurs following a transition to the next step. Therefore, the coil output status will remain unchanged

even if the input conditions are changed.

**Timing at coil is turned off when coil at coil HOLD step has been turned on to next step**

When a coil ON status (at coil HOLD step) has been maintained to the next step, the coil will be switched OFF at any of the

following times:

    - When the end step of the corresponding block is executed. (Except when SM327 is ON)

    - When an SFC control instruction (RST, BLm) designates a forced END at the block in question.

    - When an SFC control instruction (RST, BLm\Sn, RST Sn) designates a reset at the block in question.

    - When a reset occurs at the device designated as the SFC information register's block START/END device.

    - When a reset step for resetting the step in question becomes active.

    - When the SFC START/STOP command (SM321) is switched OFF.

    - When the coil in question is reset by the program.

    - When the STOP instruction is executed with the stop-time output mode OFF.

    - When S999 is designated at the reset step in the corresponding block.

**Block STOP processing**

Make a block STOP using the STOP/RESTART bit of the SFC information devices or the block STOP instruction of the SFC

control instructions. The processing of the active step in the block where a block STOP was made is as described below.

  - **When the "block STOP-time operation output flag (SM325)" is OFF (coil output OFF)**
    - The step becomes inactive when the processing of the corresponding block is performed first after a block STOP request.

    - All coil outputs turn OFF. However, the coils turned ON by the SET instruction remain ON.

  - **When the "block STOP-time operation output flag (SM325)" is ON (coil output held)**
The coil outputs remain ON during a block STOP and after a block RESTART.

**Precautions when designating coil HOLD steps**

    - When the execution condition of the PLS instruction is satisfied and the transition condition is satisfied at the same scan

where the PLS instruction was executed, the device turned ON by the PLS instruction remains ON until the OFF condition

in above (3) is satisfied.

    - When the execution condition of the PLF instruction is satisfied and the transition condition is satisfied at the same scan

where the PLF instruction was executed, the device turned ON by the PLF instruction remains ON until the OFF condition

in above (3) is satisfied.

    - If the count input condition turns ON/OFF after a transition to the next step, the counter does not start counting.

    - When a step transition occurs after the transition condition is satisfied with the coil of the timer ON, the timer stops timing

and holds the then present value.

4 SFC PROGRAM CONFIGURATION
###### 52 4.2 Steps

<!-- page: 55 -->
###### **Operation HOLD step (without transition check)**

An operation HOLD step (without transition check) is a step where the operation output processing of the corresponding step

continues after a transition to the next step. However, transition processing to the next step is not executed if the transition

condition is satisfied again at the corresponding step.

**Coil switched ON by the OUT instruction when the transition condition is satisfied**

During normal SFC program operation, the coil ON status (switched ON by OUT instruction when transition condition is

satisfied) is automatically switched OFF before proceeding to the next step. When an operation output step is designated as

an operation HOLD step (without transition check), the corresponding step will remain active after a transition to the next step,

and operation output processing will continue. Therefore, when the input condition changes, the coil status also changes.

**Transition condition check after the next step becomes active**

The transition conditions have been satisfied, so no transition condition check is performed after the next step becomes

active. Therefore, no step transition (subsequent transition) will occur even if the transition conditions for the relevant step are

satisfied again.

4 SFC PROGRAM CONFIGURATION
###### 4.2 Steps 53

###### **4**

<!-- page: 56 -->
**Timing when an operation HOLD step becomes inactive**

An operation HOLD step (without transition check) becomes inactive when any of the following occur:

    - When the END step of the block in question is executed.

    - When an SFC control instruction (RST BLm) designates a forced END at the block in question.

    - When the corresponding step is reset by the SFC control instruction (RST BLm\Sn, RST Sn). (Except when SM327 is ON)

    - When the device designated as the block START/END device of the SFC information devices is reset.

    - When a reset step for resetting the step in question becomes active.

    - When "S999" is designated at the reset step in the same block.

    - When the SFC START/STOP command (SM321) is switched OFF.

**Block STOP processing**

The following processing is performed when a block STOP request is issued to the corresponding block using the STOP/

RESTART bit of the SFC information devices or the block STOP instruction of the SFC control instructions.

  - **STOP status timing**
A STOP status is established after the block STOP request output occurs, and processing returns to the beginning of the

block in question.

  - **Coil output**
A coil output OFF or HOLD status will be established, depending on the output mode setting at the time of the block STOP

designated in the SFC operation mode. ( Page 126 Output mode at block STOP)

However, an ON status will be maintained for coil outputs which were switched ON by the SET instruction.

               - When the transition condition immediately before the corresponding step is satisfied or when the step is

reactivated by a JUMP transition, a transition will occur again when the transition condition is satisfied.

               - Double STARTs do not apply to reactivated steps.

###### **Operation HOLD step (with transition check)**

An operation HOLD step (with transition check) is a step where the operation output processing of the corresponding step

continues after a transition to the next step. When the transition condition is satisfied again at the corresponding step,

transition processing to the next step (reactivation) is executed.

**Coil switched ON by the OUT instruction when the transition condition is satisfied**

During normal SFC program operation, the coil ON status (switched ON by OUT instruction when transition condition is

satisfied) is automatically switched OFF before proceeding to the next step. When an operation output step is designated as

an operation HOLD step (with transition check), the corresponding step will remain active after a transition to the next step,

and operation output processing will continue. Therefore, when the input condition changes, the coil status also changes.

4 SFC PROGRAM CONFIGURATION
###### 54 4.2 Steps

<!-- page: 57 -->
**Transition condition check after the next step becomes active**

The transition condition will be checked after the transition condition is satisfied and the next step is activated. Hence, when

the transition condition of the corresponding step is satisfied again, a transition to the next step (subsequent transition) occurs

to activate it. At this time, the current step remains active.

           - Convert the transition conditions into pulses. If they are not pulsed, transition processing to the next step is

performed every scan while the condition is satisfied.

           - When a double START occurs as the transition condition was satisfied with the transition destination step

being active, the processing changes depending on the parameter setting. The Basic model QCPU does

not allow the parameters to be selected. It operates in the default "Transfer" mode. Refer to  Page 130

Operation mode at transition to active step (double step START) for the parameter setting and the

processing performed for each setting.

           - The difference between the operation HOLD step (with transition check) and the operation HOLD step

(without transition check) is whether the next step will be activated or not as a follow-up when the transition

condition is satisfied again.

**Timing when an operation HOLD step becomes inactive**

An operation HOLD step (with transition check) becomes inactive when any of the following occur:

- When the end step of the corresponding block is executed.

- When an SFC control instruction (RST BLm) designates a forced END at the block in question.

- When an SFC control instruction (RST BLm\Sn, RST Sn) designates a reset at the block in question.

- When a reset occurs at the device designated as the SFC information register's block START/END device.

- When a reset step for resetting the step in question becomes active.

- When "S999" is designated at the reset step in the same block.

- When the SFC START/STOP command (SM321) is switched OFF.

**Block STOP processing**

Make a block STOP using the STOP/RESTART bit of the SFC information devices or the block STOP instruction of the SFC

control instructions. The processing of the active step in the block where a block STOP was made is as described below.

- **When the "block STOP-time operation output flag (SM325)" is OFF (coil output OFF)**
- The step becomes inactive when the processing of the corresponding block is performed first after a block STOP request.

- All coil outputs turn OFF. However, the coils turned ON by the SET instruction remain ON.

- **When the "block STOP-time operation output flag (SM325)" is ON (coil output held)**
The coil outputs remain ON during a block STOP and after a block RESTART.

4 SFC PROGRAM CONFIGURATION
###### 4.2 Steps 55

###### **4**

<!-- page: 58 -->
###### **Reset step**

A reset step is a step which designates a forced deactivation of another specified step (operation output). The reset step

deactivates the designated step in the current block before execution of the operation output every scan. Except the

deactivation of the specified step, the reset step execute the operation output with the same functions as a normal step

(without step attributes).

**When deactivating only the designated step**

Set the step number to be deactivated to the specified step number Sn.

**When deactivating all the held steps**

Set "999" to the specified step number Sn. When the number of the specified step is "999", the following are batch
deactivated.

    - Coil HOLD steps in the current block

    - Operation HOLD steps (without transition check)

    - Operation HOLD step (with transition check)

               - Only held steps can be deactivated by the reset step. HOLD steps that are active but not held and steps that

are not specified as the HOLD steps are not the targets of the reset step.

               - For the Basic model QCPU, Universal model QCPU, and LCPU, a step of the CPU itself cannot be specified

as a reset step.

4 SFC PROGRAM CONFIGURATION
###### 56 4.2 Steps

<!-- page: 59 -->
###### **Block START step (with END check)**

A block START step (with END check) is the step where the specified block is started, and when the START destination block

is then deactivated, the check of the transition condition to the next step is started.

**The operation of the block START step (with END check) is described below.**

- When activated, the block START step (with END check) starts the specified block.

- No processing is performed until the START destination block is deactivated after its execution has ended.

- When the START destination block is deactivated after its execution has ended, only the transition condition check is

performed.

- When the transition condition is satisfied, a transition to the next step occurs.

**Start for a single block**

A simultaneous start cannot be made for a single block. The block that has already started cannot be started, either. If either

of the above starts is made, the following processing is performed depending on the setting of the operation mode at block

double START.

- **When the setting of the operation mode at block double START is "STOP"**
A "BLOCK EXE. ERROR" (error code: 4620) occurs and the CPU module stops processing.

- **When the setting of the operation mode at block double START is the default setting of**

**"WAIT"**
Processing is not performed and waits until the START destination block ends its execution.

For the following CPU modules, the operation mode at double block START cannot be set. The operation

mode at double block START is limited to the "WAIT" mode.

           - Basic model QCPU

           - Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCP

           - Universal model QCPU whose serial number (first five digits) is "12051" or earlier

           - L02SCPU, L02SCPU-P, L02CPU, L02CPU-P

           - LCPU whose serial number (first five digits) is "15101" or earlier

**Block START request**

A block START request can start multiple blocks simultaneously by performing a parallel transition The steps in the

simultaneously started blocks are processed in parallel.

4 SFC PROGRAM CONFIGURATION
###### 4.2 Steps 57

###### **4**

<!-- page: 60 -->
**Number of concurrently active steps**

The following table indicates the number of steps that can be executed simultaneously in all blocks and the maximum number

of active steps in a single block.

|CPU module type||Number of steps that can be<br>executed simultaneously in<br>all blocks|Maximum number of active<br>steps in one block|
|---|---|---|---|
|Basic model QCPU||1024 steps|128 steps|
|High Performance model QCPU||1280 steps|256 steps|
|Process CPU||||
|Redundant CPU||||
|Universal model QCPU|Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU|1024 steps|128 steps|
|Universal model QCPU|Q03UDCPU, Q03UDVCPU, Q03UDECPU,<br>Q04UDHCPU, Q04UDVCPU, Q04UDPVCPU,<br>Q04UDEHCPU, Q06UDHCPU, Q06UDVCPU,<br>Q06UDPVCPU, Q06UDEHCPU, Q10UDHCPU,<br>Q10UDEHCPU, Q13UDHCPU, Q13UDVCPU,<br>Q13UDPVCPU, Q13UDEHCPU, Q20UDHCPU,<br>Q20UDEHCPU, Q26UDHCPU, Q26UDVCPU,<br>Q26UDPVCPU, Q26UDEHCPU,<br>Q50UDEHCPU, Q100UDEHCPU|1280 steps|256 steps|
|LCPU|L02SCPU, L02SCPU-P, L02CPU, L02CPU-P|1024 steps|128 steps|
|LCPU|L06CPU, L06CPU-P, L26CPU, L26CPU-P,<br>L26CPU-BT, L26CPU-PBT|1280 steps|256 steps|
|QnACPU||1280 steps|256 steps|

               - The block START step (with END check) cannot be described immediately before the coupling of a parallel

coupling. (The block START step (with END check) cannot be used for a wait.) The block START step

(without END check) can be described immediately before the coupling of a parallel coupling.

               - The execution status of each block can be checked at another block using the block START/END bit of the

SFC information devices or the block activation check instruction of the SFC control instructions.

###### **Block START step (without END check)**

A block START step (without END check) is the step where the specified block is started, and if the START destination block

is active, the check of the transition condition to the next step is performed.

**Operation of block START step (without END check)**

    - When activated, the block START step (without END check) starts the specified block.

    - After starting the specified block, the step performs only the check of the transition condition.

    - When the transition condition is satisfied, execution proceeds to the next step without waiting for the START destination

block to end.

4 SFC PROGRAM CONFIGURATION
###### 58 4.2 Steps

<!-- page: 61 -->
**Start for a single block**

A simultaneous start cannot be made for a single block. The block that has already started cannot be started, either. If either

of the above starts is made, the following processing is performed depending on the setting of the operation mode at block

double START.

- **When the setting of the operation mode at block double START is "STOP"**
A "BLOCK EXE. ERROR" (error code: 4620) occurs and the CPU module stops processing.

- **When the setting of the operation mode at block double START is the default setting of**

**"WAIT"**
Processing is not performed and waits until the START destination block ends its execution.

For the following CPU modules, the operation mode at double block START cannot be set. The operation

mode at double block START is limited to the "WAIT" mode.

           - Basic model QCPU

           - Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCP

           - Universal model QCPU whose serial number (first five digits) is "12051" or earlier

           - L02SCPU, L02SCPU-P, L02CPU, L02CPU-P

           - LCPU whose serial number (first five digits) is "15101" or earlier

**Block START request**

A block START request can start multiple blocks simultaneously by performing a parallel transition The steps in the

simultaneously started blocks are processed in parallel.

**Number of steps that can be executed simultaneously**

The following table indicates the number of steps that can be executed simultaneously and the maximum number of HOLD

steps in a single block.

###### **4**

|CPU module type||Number of steps that<br>can be executed<br>simultaneously|Maximum number of HOLD steps<br>in one block|
|---|---|---|---|
|Basic model QCPU||1024 steps|128 steps|
|High Performance model QCPU||1280 steps|256 steps|
|Process CPU||||
|Redundant CPU||||
|Universal<br>model QCPU|Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU|1024 steps|128 steps|
|Universal<br>model QCPU|Q03UDCPU, Q03UDVCPU, Q03UDECPU, Q04UDHCPU,<br>Q04UDVCPU, Q04UDPVCPU, Q04UDEHCPU, Q06UDHCPU,<br>Q06UDVCPU, Q06UDPVCPU, Q06UDEHCPU, Q10UDHCPU,<br>Q10UDEHCPU, Q13UDHCPU, Q13UDVCPU, Q13UDPVCPU,<br>Q13UDEHCPU, Q20UDHCPU, Q20UDEHCPU, Q26UDHCPU,<br>Q26UDVCPU, Q26UDPVCPU, Q26UDEHCPU,<br>Q50UDEHCPU, Q100UDEHCPU|1280 steps|256 steps|
|LCPU|L02SCPU, L02SCPU-P, L02CPU, L02CPU-P|1024 steps|128 steps|
|LCPU|L06CPU, L06CPU-P, L26CPU, L26CPU-P, L26CPU-BT,<br>L26CPU-PBT|1280 steps|256 steps|
|QnACPU||1280 steps|256 steps|

The execution status of each block can be checked at another block using the block START/END bit or the

block activation check instruction of the SFC control instructions.

4 SFC PROGRAM CONFIGURATION
###### 4.2 Steps 59

<!-- page: 62 -->
###### **End step**

An end step indicates that a series of processings in the corresponding block is all ended.

**Operation of end step**

When the end step is reached, the following processing is performed to end the block.

    - All steps in the block are deactivated. (The held step are also deactivated.)

    - The coil outputs turned ON by the OUT instruction are all turned OFF. When the special relay for output mode at end step

execution (SM327) is ON, however, the coil outputs of the held steps all remain ON.

               - SM327 is valid only when the end step is reached. When a forced end is made by the block END instruction,

etc., the coil outputs of all steps are turned OFF.

               - SM327 is valid for only the HOLD steps being held. The outputs of the HOLD steps that are not held as the

transition conditions are not satisfied are all turned OFF.

**Continuing execution of active step**

When the special relay for clear processing mode at arrival at end step (SM328) is turned ON, the execution of the active step

other than the one held in the block can be continued when the end step is reached. (The block is not ended if the end step is

executed.) However, when there is only the held step left in the block at arrival at the end step, the held step is deactivated

and the block ends if SM328 is ON.

For the Basic model QCPU, Universal model QCPU, and LCPU, SM328 can be used to continue execution of

active steps other than the one held in the block.

4 SFC PROGRAM CONFIGURATION
###### 60 4.2 Steps

<!-- page: 63 -->
**Precautions to be taken when SM328 is turned ON**

The following gives the precautions to be taken when SM328 is turned ON

- When there is only the held step left at arrival at the end step, that held step is deactivated if SM328 is ON. When the user

does not want to turn OFF the coil output of the held step suddenly, it can be prevented by turning ON SM327.

- If a block is started at the block START step when SM328 is ON, execution returns to the source as soon as there are no

non-held active steps in the block.

- Do not describe an always satisfied transition condition immediately after the operation HOLD step (with transition check).

(1) Since the transition condition is always satisfied, step (m+1) remains an active step
(non-held active status).
(2) If M0 turns ON and the transition condition is satisfied, block m cannot be ended.
(3) Since block m is not ended, execution cannot proceed to step (n+1).

           - When the transition condition immediately after the operation HOLD step (with transition check) is always

satisfied, the next step is kept in a "non-held active status". Therefore, the block cannot be ended when

SM328 is ON. Further, if this block has been started at the block START step (with END check), processing

cannot be returned to the START source step.

           - When it is desired to describe an always satisfied transition condition immediately after the operation HOLD

step (with transition check), make provision so that the block can be forcibly ended from outside.

**Restart after end step execution**

After end step execution, a restart is performed as described below.

###### **4**

|Block No.||Restarting Method|
|---|---|---|
|Block 0<br>STA<br>STA<br>para<br>STA<br>STA<br>para|RT condition of block 0 is set to "Auto<br>RT ON" in the SFC setting of the PLC<br>meter dialog box|Execution automatically returns to the initial step again, and processing is executed<br>repeatedly.|
|Block 0<br>STA<br>STA<br>para<br>STA<br>STA<br>para|RT condition of block 0 is set to "Auto<br>RT OFF" in the SFC setting of the PLC<br>meter dialog box|A restart is made when any of the following is executed.<br>• When another START request is received from another block (when the block START step<br>is activated)<br>• When the block START instruction of the SFC control instructions is executed<br>• When the block START/END bit of the block information devices is forcibly turned ON|
|All blocks other than block 0|||

4 SFC PROGRAM CONFIGURATION
###### 4.2 Steps 61

<!-- page: 64 -->
###### **Instructions that cannot be used with operation outputs**

The following table lists instructions that cannot be used with operation outputs.

|Class|Instruction Code|Symbol|Function|
|---|---|---|---|
|Master control|MC|MC N No.1_D|Master control set|
|Master control|MCR|MCR N|Master control reset|
|End|FEND||Main routine program end|
|End|END||Sequence program end|
|Program branch|CJ|CJ P|Conditional jump*3|
|Program branch|SCJ|SCJ P|Delayed jump*3|
|Program branch|JMP|JMP P|Unconditional jump*3|
|Program branch|GOEND||Jump to END|
|Program control|IRET||Return from interrupt program*4|
|Structuring|BREAK|BREAK (d) P|Repetitive forced end|
|Structuring|RET||Return from subroutine|
|Debugging troubleshooting (The Basic<br>model QCPU, Universal model QCPU,<br>and LCPU do not support the<br>function.)|CHKST||CHK instruction start|
|Debugging troubleshooting (The Basic<br>model QCPU, Universal model QCPU,<br>and LCPU do not support the<br>function.)|CHK||Specific format error check|
|Debugging troubleshooting (The Basic<br>model QCPU, Universal model QCPU,<br>and LCPU do not support the<br>function.)|CHKCIR||Check pattern change start|
|Debugging troubleshooting (The Basic<br>model QCPU, Universal model QCPU,<br>and LCPU do not support the<br>function.)|CHKEND||Check pattern change end|
|SFC dedicated instruction|SFCP||SFC program start|
|SFC dedicated instruction|SFCPEND||SFC program end|
|SFC dedicated instruction|BLOCK|BLOCK (s)|SFC block start|
|SFC dedicated instruction|BEND||SFC block end|
|SFC dedicated instruction|STEP?*1|STEP? (s)*1|SFC step start|
|SFC dedicated instruction|TRAN?*2|TRAN? (s)*2|SFC transition start|
|SFC dedicated instruction|TAND|TAND (s)|SFC coupling check|
|SFC dedicated instruction|TSET|TSET (s)|SFC transition destination designation|
|SFC dedicated instruction|SEND||SFC step end|

*1 ? = N, D, SC, SE, ST, R, C, G, I, ID, ISC, ISE, IST, IR
*2 ? = L, O, OA, OC, OCA, A, C, CA, CO, COC
*3 Label P cannot be used, either.
*4 Label I cannot be used, either.

4 SFC PROGRAM CONFIGURATION
###### 62 4.2 Steps

<!-- page: 65 -->
## **4.3 Transition**

A transition is the basic unit for comprising a block, and is used by specifying a transition condition. A transition condition is a

condition for execution to proceed to the next step, and execution proceeds to the next step when the condition is satisfied.

###### **Serial transition**

"Serial transition" is the transition format in which processing proceeds to the step immediately below the current step when

the transition condition is satisfied.

When transition condition "b" becomes satisfied at step "n" (operation output [A]) execution, operation output [A]
will be deactivated, and processing will proceed to step "n+1" (operation output [B]).

A maximum of 512 serial transition steps can be described in each block. [*1] Therefore, a maximum of 512 serial transitions (+)

can be described. However, there is a restriction on the number of lines as indicated below depending on the SFC display

column setting.

*1 128 for the Basic model QCPU, Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, L02SCPU, L02SCPU-P, L02CPU, and L02CPU-P.

4 SFC PROGRAM CONFIGURATION
###### 4.3 Transition 63

###### **4**

<!-- page: 66 -->
4 SFC PROGRAM CONFIGURATION
###### 64 4.3 Transition

<!-- page: 67 -->
The following flow chart describes the operating status of the series sequence.

###### **4**

4 SFC PROGRAM CONFIGURATION
###### 4.3 Transition 65

<!-- page: 68 -->
###### **Selection transition**

A "selection transition" is the transition format in which several steps are coupled in a parallel manner, with processing

occurring only at the step where the transition condition is satisfied first.

|Item|SFC diagram|Description|
|---|---|---|
|Branch||• From step "n", processing will proceed to either step "n+1" or step<br>"n+2", depending on which transition condition ("b" or "c") is satisfied<br>first.<br>• If both transition conditions are satisfied simultaneously, the<br>condition to the left will take precedence. Step "n" will then be<br>deactivated.<br>• Subsequent processing will proceed from step to step in the selected<br>column until another parallel coupling selection occurs.|
|Coupling||When the transition condition ("b" or "c") at the executed branch is<br>satisfied, the executed step ([A] or [B]) will be deactivated, and<br>processing will proceed to step "n+2".|

Up to 32 steps can be available for selection in the selection transition format.

When two or more selection step transition conditions are satisfied simultaneously, the left-most condition will take

precedence.

If transition conditions "c" and "d" are satisfied simultaneously, the step "n+2"
operation output will be executed.

4 SFC PROGRAM CONFIGURATION
###### 66 4.3 Transition

<!-- page: 69 -->
In a selection transition, a coupling can be omitted by a jump transition or end transition.

When transition condition "b" is satisfied at the step "n" operation output, processing will proceed in
order through steps "n+1", "n+2" and "n+3". When transition condition "d" is satisfied, processing will
jump to step "n". ( Page 73 Jump transition)

In a selective transition, the number of branches and the number of couplings may be different. However, a

selection branch and parallel coupling or a parallel branch and selection coupling cannot be combined.

4 SFC PROGRAM CONFIGURATION
###### 4.3 Transition 67

###### **4**

<!-- page: 70 -->
The following flow chart describes the operating status of the selective sequence.

4 SFC PROGRAM CONFIGURATION
###### 68 4.3 Transition

<!-- page: 71 -->
4  SFC PROGRAM CONFIGURATION
4.3  Transition
69
4
Parallel transition
"Parallel transition" is the transition format in which several steps linked in parallel are processed simultaneously when the
relevant transition condition is satisfied.
Item
SFC diagram
Description
Branch
• From step "n", processing will proceed simultaneously to steps
"n+1" and "n+3" when transition condition "b" is satisfied.
• Processing will proceed to step "n+4" when transition condition "c"
is satisfied, and to step "n+4" when transition condition "d" is
satisfied.
Coupling
• When transition conditions "b" and "c" are satisfied at step "n" and
step "n+1" execution, steps "n" and "n+1" will be deactivated, and
processing will proceed to the waiting steps.
• Waiting steps are used to synchronize parallel processing
operations. Parallel processing steps always proceed to a waiting
step. When condition "d" is satisfied at the waiting steps, processing
will proceed to step "n+2".
• Waiting steps are dummy steps which require no operation output
ladder.

<!-- page: 72 -->
Up to 32 steps can processed simultaneously with the parallel transition format.

If another block is started by the parallel processing operation, the START source block and START destination block will be

executed simultaneously. (In the example below, processing from step "n+1" will be executed simultaneously with block 1.)

When condition "b" is satisfied at step "n" execution, processing will proceed to step "n+1" and block 1
will be started. Blocks "0" and "1" will then be processed simultaneously.

4 SFC PROGRAM CONFIGURATION
###### 70 4.3 Transition

<!-- page: 73 -->
The following table indicates the number of steps that can be executed simultaneously in all blocks and the maximum number

of active steps in a single block. If the number of simultaneously processed steps exceeds the value in the following table, an

error occurs and the CPU module stops processing.

###### **4**

|CPU module type||Number of steps<br>that are processed<br>simultaneously|Maximum number of active steps<br>in one block|
|---|---|---|---|
|Basic model QCPU||1024 steps|128 steps|
|High Performance model QCPU||1280 steps|256 steps|
|Process CPU||||
|Redundant CPU||||
|Universal<br>model QCPU|Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU|1024 steps|128 steps|
|Universal<br>model QCPU|Q03UDCPU, Q03UDVCPU, Q03UDECPU, Q04UDHCPU,<br>Q04UDVCPU, Q04UDPVCPU, Q04UDEHCPU, Q06UDHCPU,<br>Q06UDVCPU, Q06UDPVCPU, Q06UDEHCPU, Q10UDHCPU,<br>Q10UDEHCPU, Q13UDHCPU, Q13UDVCPU, Q13UDPVCPU,<br>Q13UDEHCPU, Q20UDHCPU, Q20UDEHCPU, Q26UDHCPU,<br>Q26UDVCPU, Q26UDPVCPU, Q26UDEHCPU, Q50UDEHCPU,<br>Q100UDEHCPU|1280 steps|256 steps|
|LCPU|L02SCPU, L02SCPU-P, L02CPU, L02CPU-P|1024 steps|128 steps|
|LCPU|L06CPU, L06CPU-P, L26CPU, L26CPU-P, L26CPU-BT, L26CPU-<br>PBT|1280 steps|256 steps|
|QnACPU||1280 steps|256 steps|

Couplings must be provided when the parallel transition format is used. Program creation is impossible without couplings.

**Ex.**
Program without couplings (Cannot be designated)

As a rule, a waiting step must be created prior to the coupling. However, in cases such as the example below where each of

the parallel transition columns consist of only 1 step (program without a transition condition between the parallel transition

branch and the coupling), a waiting step is not required.

4 SFC PROGRAM CONFIGURATION
###### 4.3 Transition 71

<!-- page: 74 -->
The following flow chart describes the operating status of the simultaneous sequence.

4 SFC PROGRAM CONFIGURATION
###### 72 4.3 Transition

<!-- page: 75 -->
###### **Jump transition**

A "jump transition" is a jump to a specified step within the same block which occurs when the transition condition is satisfied.

|SFC diagram|Description|
|---|---|
||When condition "b" is satisfied at step "n" execution, step "n" (operation output [A]) is<br>deactivated, and processing proceeds to step "m".|

There are no restrictions regarding the number of jump transitions within a single block.

In the parallel transition format, only jumps in the vertical direction are possible at each of the branches.

**Ex.**
Jump transition program in vertical direction from branch to coupling

A program of a jump transition to another vertically branched ladder, a jump transition for exiting from a parallel branch, or a

jump transition to a parallel branch from outside a parallel branch cannot be created.

**Ex.**
Program for exiting from parallel branch (cannot be designated)

Do not specify a jump transition to the current step when the transition condition is satisfied as shown below.

4 SFC PROGRAM CONFIGURATION
###### 4.3 Transition 73

###### **4**

<!-- page: 76 -->
###### **Precautions when creating sequence programs for operation** **outputs (steps) and transition conditions**

The points to consider when creating operation output (step) and transition condition sequence programs are described

below.

**Sequence program for operation outputs (steps)**

  - **Step sequence program expression format**
A step sequence program using the ladder expression format is shown below.

The lack of a sequence program at a given step will not result in an error. In such cases, no processing will

occur until the transition condition immediately following the step in question is satisfied.

**Sequence program for transition condition**

  - **Transition condition sequence program expression format**
A transition condition sequence program using the ladder expression format is shown below.

4 SFC PROGRAM CONFIGURATION
###### 74 4.3 Transition

<!-- page: 77 -->
- **Instructions used**
Instructions which can be used in a transition condition sequence program are listed below.

: Usable, : Unusable

###### **4**

|Class|Instructi<br>on Code|Symbol|Function|CPU Module Type|||
|---|---|---|---|---|---|---|
|**Class**|**Instructi**<br>**on Code**|**Symbol**|**Function**|**Basic model**<br>**QCPU**|**High**<br>**Performance**<br>**Model QCPU,**<br>**Process CPU,**<br>**QnACPU**|**Universal**<br>**model QCPU,**<br>**LCPU**|
|Contacts|LD<br>AND<br>OR||Operation START (N/O contact)<br>Serial connection (N/O contact)<br>Parallel connection (N/O<br>contact)||||
|Contacts|LDI<br>ANI<br>ORI||Operation START (N/C contact)<br>Serial connection (N/C contact)<br>Parallel connection (N/C<br>contact)||||
|Contacts|LDP<br>ANDP<br>ORP||Leading edge pulse operation<br>START<br>Leading edge pulse serial<br>connection<br>Leading edge pulse parallel<br>connection||||
|Contacts|LDF<br>ANDF<br>ORF||Trailing edge pulse operation<br>START<br>Trailing edge pulse serial<br>connection<br>Trailing edge pulse parallel<br>connection||||
|Coupling|ANB<br>ORB||Ladder block serial connection<br>Ladder block parallel connection||||
|Coupling|INV||Operation result inversion||||
|Coupling|MEP<br>MEF||Operation results converted to<br>leading edge pulse<br>(step memory)<br>Operation results converted to<br>trailing edge pulse<br>(step memory)||||
|Coupling|EGP<br>EGF||Operation results converted to<br>leading edge pulse<br>(memory)<br>Operation results converted to<br>trailing edge pulse<br>(memory)||||

4 SFC PROGRAM CONFIGURATION
###### 4.3 Transition 75

<!-- page: 78 -->
|Class|Instructi<br>on Code|Symbol|Function|CPU Module Type|||
|---|---|---|---|---|---|---|
|**Class**|**Instructi**<br>**on Code**|**Symbol**|**Function**|**Basic model**<br>**QCPU**|**High**<br>**Performance**<br>**Model QCPU,**<br>**Process CPU,**<br>**QnACPU**|**Universal**<br>**model QCPU,**<br>**LCPU**|
|Comparison<br>operation|LD<br>AND<br>OR|LD (s1) (s2)<br>AND (s1) (s2)<br>OR (s1) (s2)<br> (=, <>, >, >=, <, <=)|BIN16 bit data comparison||||
|Comparison<br>operation|LDD<br>ANDD<br>ORD|LDD (s1) (s2)<br>ANDD (s1) (s2)<br>ORD (s1) (s2)<br> (=, <>, >, >=, <, <=)|BIN32 bit data comparison||||
|Comparison<br>operation|LDE<br>ANDE<br>ORE|LDE (s1) (s2)<br>ANDE (s1) (s2)<br>ORE (s1) (s2)<br> (=, <>, >, >=, <, <=)|Floating decimal point data<br>comparison||||
|Comparison<br>operation|LDED<br>ANDED<br>ORED|LDED (s1) (s2)<br>ANDED (s1) (s2)<br>ORED (s1) (s2)<br> (=, <>, >, >=, <, <=)|Floating decimal point data<br>comparison||||
|Comparison<br>operation|LD$<br>AND$<br>OR$|LD$ (s1) (s2)<br>AND$ (s1) (s2)<br>OR$ (s1) (s2)<br> (=, <>, >, >=, <, <=)|Character string data<br>comparison||||

               - When using the leading edge pulse instructions mentioned below for the execution condition (<a> on the

right) of "Tran" instruction on the transition condition, the "Tran" instruction becomes conductive only when

the condition of the leading edge pulse instruction turns from OFF to ON after the step (<b> on the right)

that is associated with the transition condition becomes active. As described in the following time chart,

"Tran" instruction is executed and the active step moves to the next step. (Leading edge pulse instruction:

LDP, ANDP, ORP, MEP, and EGP)

               - When the execution condition (<a> on the right) of "Tran" instruction on the transition condition has been

turned ON before the step (<b> on the right) becomes active, the "Tran" instruction does not become

conductive and the active step does not move to the next step.

               - When using the leading edge pulse instruction mentioned above for the execution condition (<a> on the

right) of "Tran" instruction, specify a device whose condition turns from OFF to ON after the step (<b> on the

right) becomes active.

4 SFC PROGRAM CONFIGURATION
###### 76 4.3 Transition

<!-- page: 79 -->
## **4.4 Controlling SFC Programs by Instructions (SFC**
##### **Control Instructions)**

SFC control instructions can be used to check a block or step operation status (active/inactive), or to execute a forced START

or END, etc.

An normal SFC program can be controlled by SFC control instructions in a sequence program and SFC program.

(A program execution management SFC program cannot be controlled by using SFC control instructions.)

The types and functions of the SFC control instructions will be described.

###### **4**

|Name|Ladder Expression||Function|CPU Module Type|||
|---|---|---|---|---|---|---|
|**Name**|**Ladder Expression**||**Function**|**Basic**<br>**model**<br>**QCPU**|**High**<br>**Performance**<br>**Model QCPU,**<br>**Process CPU,**<br>**Redundant**<br>**CPU, QnACPU**|**Universal**<br>**model**<br>**QCPU,**<br>**LCPU**|
|Step operation<br>status check<br>instruction 0|LD, AND, OR,<br>LDI, ANI, ORI|Sn*1|Checks a specified step in a<br>specified block to determine if the<br>step is active or inactive.||||
|Step operation<br>status check<br>instruction 0|LD, AND, OR,<br>LDI, ANI, ORI|BLm\Sn|||||
|Forced transition<br>check instruction|LD, AND, OR,<br>LDI, ANI, ORI|TRn*1|Checks a specified step in a<br>specified block to determine if the<br>transition condition (by transition<br>control instruction) for that step was<br>satisfied forcibly or not.||||
|Forced transition<br>check instruction|LD, AND, OR,<br>LDI, ANI, ORI|BLn\TRn|||||
|Block operation<br>status check<br>instruction|LD, AND, OR,<br>LDI, ANI, ORI|BLm|Checks a specified block to<br>determine if it is active or inactive.||||
|Active steps batch<br>readout instruction|MOV(P) K4Sn (d)*1||Active steps in a specified block are<br>read to a specified device as bit<br>information.||||
|Active steps batch<br>readout instruction|MOV(P) BLm\K4Sn (d)||||||
|Active steps batch<br>readout instruction|DMOV(P) K8Sn (d)*1||||||
|Active steps batch<br>readout instruction|DMOV(P) BLm\K8Sn (d)||||||
|Active steps batch<br>readout instruction|BMOV(P) K4Sn (d) Kn*1||||||
|Active steps batch<br>readout instruction|BMOV(P) BLm\K4Sn(d) Kn||||||
|Block START<br>instruction|SET BLm||A specified block is forcibly started<br>(activated) independently and is<br>executed from an initial step.||||
|Block END<br>instruction|RST BLm||A specified block is forcibly ended<br>(deactivated).||||
|Block STOP<br>instruction|PAUSE BLm||A specified block is temporarily<br>stopped.||||
|Block restart<br>instruction|RSTART BLm||The temporary stop status at a<br>specified block is canceled, with<br>operation resuming from the STOP<br>step.||||
|Step START<br>instruction|SET Sn*1||A specified block is forcibly started<br>(activated) independently and is<br>executed from a specified step.||||
|Step START<br>instruction|SET BLm\Sn||||||

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 77

<!-- page: 80 -->
|Name|Ladder Expression|Function|CPU Module Type|||
|---|---|---|---|---|---|
|**Name**|**Ladder Expression**|**Function**|**Basic**<br>**model**<br>**QCPU**|**High**<br>**Performance**<br>**Model QCPU,**<br>**Process CPU,**<br>**Redundant**<br>**CPU, QnACPU**|**Universal**<br>**model**<br>**QCPU,**<br>**LCPU**|
|Step END<br>instruction|RST Sn*1|A specified step in a specified block<br>is forcibly ended (deactivated).||||
|Step END<br>instruction|RST BLm\Sn|||||
|Step END<br>instruction|SCHG (d)*2|The instruction execution step is<br>deactivated, and a specified step is<br>activated.||||
|Transition control<br>instruction|SET TRn*1|A specified transition condition at a<br>specified block is forcibly satisfied.||||
|Transition control<br>instruction|SET BLm\TRn|||||
|Transition control<br>instruction|RST TRn*1|The forced transition at a specified<br>transition condition in a specified<br>block is canceled.||||
|Transition control<br>instruction|RST BLm\TRn|||||
|Block switching<br>instruction|BRSET (s)|Blocks subject to the "*1" SFC<br>control instruction are designated.|||*3|

: Usable, : Unusable

*1 In a sequence program, block 0 is the instruction execution target block.
In an SFC program, the current block is the instruction execution target block.
The instruction execution target block can be changed with the block switching instruction (BRSET).
Note, however, that the following CPU modules cannot use the BRSET instruction.
Basic model QCPU
Universal model QCPU whose serial number (first five digits) is "13101" or earlier
LCPU
*2 Can be used at the step of an SFC program.
An error occurs if it is executed in a sequence program other than an SFC program.
*3 The Universal model QCPU whose serial number (first five digits) is "13102" or later can execute this instruction.

               - Either of the following errors occurs if the SFC control instruction is executed from the sequence program

when the special relay for SFC program start/stop (SM321) is OFF.

Instruction that specifies a block: BLOCK EXE. ERROR (error No.: 4621)

Instruction that specifies a step: STEP EXE. ERROR (error No.: 4631)

               - Do not use the SFC control instructions in interrupt programs or fixed scan execution type programs. If

used, operation of the SFC program cannot be guaranteed.

**Index modification of SFC block (BL) and step relay (S)**

The SFC block (BL) and step relay (S) in the High-speed Universal model QCPU and Universal model Process CPU can be

index-modified within the following range. Note that the range will be S0 to S511 when the step relay (S) in SFC blocks is

index-modified.

    - BL0 to BL319 for the SFC block (BL)

    - Range that is set in the Device tab of the PLC parameter dialog box for the step relay (S)

4 SFC PROGRAM CONFIGURATION
###### 78 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 81 -->
**How to read tables for the instructions**

The following table is used in the explanations of the various instructions. The table contents are described below.

 Ladder symbols are indicated in this area.

Destination: Indicates where data will be sent after operation.

Source: Stores data prior to operation.

 Usable devices are indicated at this area.

- Devices indicated by a circle mark () can be used with the instruction in question.

The device application classifications are shown below.

###### **4**

**Device**
**Class**

Usable
devices

P, I, J, U, DX,
DY, N, BL,
TR, BL\S

|Internal<br>(System, User)||File<br>Register R|Link Direct J\||Intelligent<br>Function<br>Module<br>U\G|Index Z|Expansion<br>SFC|Constant|
|---|---|---|---|---|---|---|---|---|
|**Bit**|**Word**||**Bit**|**Word**|||||
|FX, FY,<br>S, SM, X,<br>Y, M, L,<br>F, V, B, T,<br>C, SB|A, VD,<br>SD, T, C,<br>D, W,<br>SW, FD,<br>ST|R, ZR|J\X<br>J\Y<br>J\B<br>J\SB|J\W<br>J\SW|U\G|Z|BLm\Sn<br>BLm\TRn|Decimal<br>hexadecimal<br>real number<br>constant<br>character<br>string<br>constant|

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 79

<!-- page: 82 -->
- When a device name is indicated in the "constant", "expansion SFC", or the "other" column, only that device may be used.

**Ex.**
If "K, H" is indicated in the "constant" column

Only a decimal (K) or hexadecimal (H) constant may be used.

Real number constants (E) and character string constants ($) may not be used.

 The data type for the designated device is indicated here.

    - Bit: Indicates a bit data operation.

    - BIN16: Indicates 16-bit binary value processing (1 word used).

    - BIN32: Indicates 16-bit binary value processing (2 words used).

    - Character string: Indicates character string processing (Variable number of words).

    - Device: Indicates device name and first device processing (Variable number of words).

 The type of program which can be used with the instruction in question is indicated here.

 The request destination for the instruction in question is indicated here.

4 SFC PROGRAM CONFIGURATION
###### 80 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 83 -->
###### **Step operation status check instruction (LD, LDI, AND, ANI, OR,** **ORI) [Sn/BLm\Sn]**

|QCPU|||||LCPU|QnA|Q4AR|
|---|---|---|---|---|---|---|---|
|**Programmable controller CPU**|||**Process CPU**|**Redundant**<br>**CPU**||||
|**Basic**|**High Performance**|**Universal**||||||
|*1||||||||

*1 The serial number (first five digits) shall be 04122 or later.

###### **4**

||Usable Devices||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function**<br>**Module U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**<br>**BLm\Sn**|**Others**|
||**Bit**|**Word**||**Bit**|**Word**||||||
|<br>(s)|*2||||||||||

(s)

**Condition**

|Data Type|Programs Using Instructions|||||
|---|---|---|---|---|---|
|**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|
|**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**|||
|Device name||||||

*2 Only step relay (S) can be used

**Function**

- Checks a specified step in a specified block to determine if the step is active or inactive.

- The contact status changes as described below depending on whether the specified step is inactive or active.

||Contact of N/O Contact Instruction|Contact of N/C Contact Instruction|
|---|---|---|
|Inactive|OFF|ON|
|Active|ON|OFF|

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 81

<!-- page: 84 -->
- Specify the step as described below.

*1 Note that the following CPU modules cannot use the BRSET instruction. When no block number is specified, the block 0 is set.
 Basic model QCPU
 Universal model QCPU whose serial number (first five digits) is "13101" or earlier
 LCPU
    - If the step does not exist in the SFC program is specified, the contact remains OFF.

               - As the "Sn" device is treated as a virtual device, the contact on the monitor of a peripheral device does not

turn ON/OFF. If the internal device is ON, the coil instruction is switched ON for operations.

               - In the High-speed Universal model QCPU and Universal model Process CPU, the number of steps in the

step activation check instruction increases by one step from that in the QnUDE(H)CPU.

**Program example**

    - The following program checks the status of step 5 in block 3 and turns ON Y20 when step 5 becomes active.

When step is designated by operation output of block 3

When step is designated by operation output of other than block 3 or sequence program

    - The following program executes a step synchronously with another step of a parallel branch.

  - **Related Instructions**
SFC control instructions

    - Block switching instruction (BRSET): See Page 106 Block switching instruction (BRSET).

    - Step control instruction (SCHG): See Page 105 Active step change instruction (SCHG).

    - Active step batch readout instruction (MOV(P), DMOV(P), BMOV(P)): See Page 87 Active step batch readout (MOV and

DMOV) and Page 90 Active step batch readout (BMOV).

4 SFC PROGRAM CONFIGURATION
###### 82 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 85 -->
###### **Forced transition check instruction (LD, LDI, AND, ANI, OR, ORI)** **[TRn/BLm\TRn]**

|QCPU|||||LCPU|QnA|Q4AR|
|---|---|---|---|---|---|---|---|
|**Programmable controller CPU**|||**Process CPU**|**Redundant**<br>**CPU**||||
|**Basic**|**High Performance**|**Universal**||||||
|||||||||

###### **4**

||      ||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Usable Devices**||||||||||
||**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function**<br>**Module U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC BLm/**<br>**TRn**|**Other**<br>**TRn**|
||**Bit**|**Word**||**Bit**|**Word**||||||
|(s)|||||||||||

**Condition**

|Data Type|Programs Using Instructions|||||
|---|---|---|---|---|---|
|**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|
|**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**|||
|Device name||||||

**Function**

- Checks whether or not the specified transition condition of the specified block is specified for forced transition by the forced

transition EXECUTE instruction (SET BLm\TRn).

- The contact status changes as described below depending on whether the specified transition condition is specified for a

forced transition or not.

||Contact of N/O Contact Instruction|Contact of N/C Contact Instruction|
|---|---|---|
|When specified for forced transition|ON|OFF|
|When not specified for forced transition|OFF|ON|

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 83

<!-- page: 86 -->
- Specify the transition as described below.

    - If the transition condition in question does not exist in the SFC program, it will remain OFF.

**Program Examples**

    - The following program turns ON Y20 when transition condition 5 of block 3 is specified for a forced transition.

When transition condition is designated by operation output of block 3

When transition condition is designated by operation output of other than block 3 or sequence program

  - **Related Instructions**
SFC control instructions

    - Transition control instructions (SET TRn, SET BLm\TRn): See Page 103 Forced transition EXECUTE & CANCEL

instructions (SET, RST) [TRn/BLm\TRn].

    - Transition control instructions (RST TRn, RST BLm\TRn): See Page 103 Forced transition EXECUTE & CANCEL

instructions (SET, RST) [TRn/BLm\TRn].

    - Block switching instruction (BRSET): See Page 106 Block switching instruction (BRSET).

This instruction checks, from the first sequence step of the specified block in series, whether or not the

specified transition condition number is existed.

Because of this, processing time of the instruction differs depending on the program capacity of the specified

block (number of sequence steps), a maximum of hundred and several tens ms may be taken.

In case of occurring WDT error (error code: 5001), change the WDT setting value with the PLC RAS setting in

the PLC parameter.

4 SFC PROGRAM CONFIGURATION
###### 84 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 87 -->
###### **Block operation status check instruction (LD, LDI, AND, ANI, OR,** **ORI) [BLm]**

|||||LCPU|QnA|
|---|---|---|---|---|---|
|||**Process CPU**|**Redundant**<br>**CPU**|||
|**High Performance**|**Universal**|||||
|||||||

###### **4**

|*1|The serial number (first five digits) shall be 04122 or later.||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Usable Devices**||||||||||
||**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function**<br>**Module U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**|**Other**<br>**BLm**|
||**Bit**|**Word**||**Bit**|**Word**||||||
|(s)|||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(s)|Device name|||||||

**Function**

- Checks whether the specified block is active or inactive.

- The contact status changes as described below depending on whether the specified block is active or inactive.

|Block Status|Contact of N/O Contact Instruction|Contact of N/C Contact Instruction|
|---|---|---|
|Active|ON|OFF|
|Inactive|OFF|ON|

- The contact is always OFF if the block that does not exist in the SFC program is specified.

           - As the "BLm" device is treated as a virtual device, the contact on the monitor of a peripheral device does not

turn ON/OFF. If the internal device is ON, the coil instruction is switched ON for operations.

           - In the High-speed Universal model QCPU and Universal model Process CPU, the number of steps in the

step activation check instruction increases by one step from that in the QnUDE(H)CPU.

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 85

<!-- page: 88 -->
**Program example**

    - The following program turns ON Y20 when block 3 is active.

  - **Related Instructions**
SFC control instructions

    - Block START instruction (SET BLm), block END instruction (RST BLm): See Page 94 Block START & END instructions

(SET, RST) [BLm].

SFC diagram symbols

(without END check).

SFC information device

    - Block START/END bit: See Page 109 Block START/END bit.

4 SFC PROGRAM CONFIGURATION
###### 86 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 89 -->
###### **Active step batch readout (MOV and DMOV)**

|||||LCPU|QnA|
|---|---|---|---|---|---|
|||**Process CPU**|**Redundant**<br>**CPU**|||
|**High Performance**|**Universal**|||||
|||||||

*1 The serial number (first five digits) shall be 04122 or later.

###### **4**

|Internal device<br>(System, User)||File Register R|Link Direct J\||Intelligent<br>Function Module<br>U\G|Index Z|Constant<br>K, H|Expansion<br>SFC<br>BLm\Sn|
|---|---|---|---|---|---|---|---|---|
|**Bit**|**Word**||**Bit**|**Word**|||||
|*2|||||||||
||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(s)|BIN16/BIN32|||||||
|(d)||||||||

*2 Only step relay (S) can be used

**Function**

- Executes a batch readout of the operation statuses (active/inactive) of steps in a specified block.

- The readout results are stored at the "(d)" device as shown below.

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 87

<!-- page: 90 -->
- The bit corresponding to the unassigned step No. (nonexistent step No.) in the read data turns to "0". When step 5 and step

8 do not exist in the read block, b5 and b8 turn to "0".

- When the block is not specified, specify the step number with which the read data range does not exceed the maximum

step No. in the block.

|Item|Description|
|---|---|
|If the maximum number of steps<br>is exceeded|data will be undefined. For example, when the last step of the block to be read is step 10 (S10), data in b11 to 15 will be<br>undefined.|
|When the block has been<br>specified|"0" is stored into the remaining bits. When block 1 is specified, "0" is stored into B11 - 15 if the last step of block 1 is step<br>10 (S10).|

    - In the activation step batch read instruction, do not specify a nonexistent block/step. An error will not occur if a nonexistent

block/step is specified. However, the read data are undefined. The OPERATION ERROR (error code: 4101) will occur in

the Universal model QCPU and LCPU if a nonexistent step is specified when the block specification is not performed.

    - Specify the step as described below.

|Item|Description|
|---|---|
|In the case of SFC program|Use "K4Sn" when specifying the step in the current block.|
|In the case of SFC program|Use "BLm\K4Sn" when specifying the step in the SFC program.|
|In the case of sequence program|Use "BLm\K4Sn" when executing the step activation check instruction.|
|In the case of sequence program|When the block number is not specified, specify the block number with the BRSET instruction.*1|

*1 Note that the following CPU modules cannot use the BRSET instruction. When no block number is specified, the block 0 is set.
 Basic model QCPU
 Universal model QCPU whose serial number (first five digits) is "13101" or earlier
 LCPU

               - Note that the following CPU modules cannot use the BRSET instruction. When no block number is

specified, the block 0 is set.

Basic model QCPU

Universal model QCPU whose serial number (first five digits) is "13101" or earlier

LCPU

               - In the High-speed Universal model QCPU and Universal model Process CPU, the number of steps in the

step activation check instruction increases by one step from that in the QnUDE(H)CPU.

4 SFC PROGRAM CONFIGURATION
###### 88 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 91 -->
**Operation Error**

**Program Examples**

- The following program reads 32 active steps, starting from step 0 of block 3, to D0 and D1 when X0 turns ON.

When step is designated by operation output of block 3

When step is designated by operation output of other than block 3 or sequence program

- **Related Instructions**
SFC control instructions

- Block switching instruction (BRSET): See Page 106 Block switching instruction (BRSET).

- Step operation status check instruction (LD, LDI, AND, ANI, OR, ORI): See Page 81 Step operation status check instruction

(LD, LDI, AND, ANI, OR, ORI) [Sn/BLm\Sn].

- Active step batch readout instruction (BMOV): See Page 90 Active step batch readout (BMOV).

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 89

###### **4**

<!-- page: 92 -->
###### **Active step batch readout (BMOV)**

|||||LCPU|QnA|
|---|---|---|---|---|---|
|||**Process CPU**|**Redundant**<br>**CPU**|||
|**High Performance**|**Universal**|||||
|||||||

*1 The serial number (first five digits) shall be 04122 or later.

**Usable Devices**

**Other**
**s**

|Internal device<br>(System, User)||File Register R|Link Direct J\||Intelligent<br>Function Module<br>U\G|Index Z|Constant<br>K, H|Expansion<br>SFC<br>BLm\Sn|
|---|---|---|---|---|---|---|---|---|
|**Bit**|**Word**||**Bit**|**Word**|||||
|*2|||||||||
||||||||||
||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(s)|BIN16|||||||
|(d)||||||||
|(n)||||||||

*2 Only step relay (S) can be used

**Function**

    - A batch readout (designated number of words) of step operation statuses is executed at the specified block.

    - The readout results are stored at the "(d)" device as shown below.

4 SFC PROGRAM CONFIGURATION
###### 90 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 93 -->
- The bit corresponding to the unassigned step No. (nonexistent step No.) in the read data turns to "0".

- If the read data range exceeds the maximum step No. in the block, the data of the next block No. are read. When there are

no blocks in and after the block to be read, "0" is stored into the remaining bits.

**Ex.**
When "BMOV BL1\S2 D0 K2" is executed in the following case,

- Block 1: The maximum step No. is 10 (S10) and step 5 (S5) and step 8 (S8) do not exist

- Block 2: The maximum step No. is 12 (S12) and step 3 (S3) does not exist

- Block 3 and later: Do not exist

data are stored as shown below.

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 91

###### **4**

<!-- page: 94 -->
- If there is a nonexistent block in the data to be read, the nonexistent block is omitted and the data of the next existing block

are read.

**Ex.**
When "BMOV BL1\S2 D0 K2" is executed in the following case,

    - Block 1: The maximum step No. is 10 (S10)

    - Block 2: Nonexistent

    - Block 3: The maximum step No. is 12 (S12)

    - Block 4: The maximum step No. is 15 (S15)

data are stored as shown below.

    - In the activation step batch read instruction, do not specify a nonexistent block/step. An error will not occur if a nonexistent

block/step is specified. However, the read data are undefined.

    - Specify the step as described below.

|Item|Description|
|---|---|
|In the case of SFC program|Use "K4Sn" when specifying the step in the current block.|
|In the case of SFC program|Use "BLm\K4Sn" when specifying the step in the SFC program.|
|In the case of sequence program|Use "BLm\K4Sn" when executing the step activation check instruction.|
|In the case of sequence program|When the block number is not specified, specify the block number with the BRSET instruction. Note, however, that the<br>following CPU modules cannot use the BRSET instruction. When no block number is specified, the block 0 is set.<br>• Basic model QCPU<br>• Universal model QCPU whose serial number (first five digits) is "13101" or earlier<br>• LCPU|

**Operation Error**

4 SFC PROGRAM CONFIGURATION
###### 92 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 95 -->
**Program Examples**

- The following program reads the active step status of 48 steps (3 words), starting from step 0 of block 3, to D0 - D2 when

X0 turns ON.

When step is designated by operation output of block 3

When step is designated by operation output of other than block 3 or sequence program

- **Related Instructions**
SFC control instructions

- Block switching instruction (BRSET): See Page 106 Block switching instruction (BRSET).

- Step operation status check instruction (LD, LDI, AND, ANI, OR, ORI): See Page 81 Step operation status check instruction

(LD, LDI, AND, ANI, OR, ORI) [Sn/BLm\Sn].

- Active step batch readout instruction (MOV, DMOV): See Page 87 Active step batch readout (MOV and DMOV).

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 93

###### **4**

<!-- page: 96 -->
###### **Block START & END instructions (SET, RST) [BLm]**

|||||LCPU|QnA|
|---|---|---|---|---|---|
|||**Process CPU**|**Redundant**<br>**CPU**|||
|**High Performance**|**Universal**|||||
|||||||

|*1|The serial number (first five digits) shall be 04122 or later.||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Usable Devices**||||||||||
||**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function Module**<br>**U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**|**Other**<br>**BLm**|
||**Bit**|**Word**||**Bit**|**Word**||||||
|(d)|||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(d)|Device name|||||||

**Function**

  - **Block START instruction (SET BLm)**
    - A specified block is forcibly activated independently and is executed from its initial step. When there are multiple initial

steps, all initial steps become active. When the bock START/END bit of the SFC information devices has been set, the

corresponding bit device changes from OFF to ON.

    - If the specified block is already active when this instruction is executed, the instruction will be ignored (equivalent to the

NOP instruction), and processing will continue.

    - While online change (inactive block) is executed to the specified block when this instruction is executed, the instruction will

be ignored (equivalent to the NOP instruction), and the online change processing will continue. (Universal model QCPU

whose serial number (first five digits) is "12052" or later, and the LCPU whose serial number (first five digits) is "15102" or

later only)

  - **Block END instruction (RST BLm)**
    - A specified block is forcibly deactivated independently. When there are active steps, all are deactivated and the coil outputs

are turned OFF. When the bock START/END bit of the SFC information devices has been set, the corresponding bit device

changes from ON to OFF.

    - If the specified block is already inactive when this instruction is executed, the instruction will be ignored (equivalent to the

NOP instruction) and processing will continue.

4 SFC PROGRAM CONFIGURATION
###### 94 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 97 -->
**Operation Error**

**Program Examples**

- When X1 switches ON, the following program forcibly activates block1. When X2 switches ON, it ends and forcibly

deactivates block1.

- **Related Instructions**
SFC diagram symbols

(without END check).

SFC information device

- Block START/END bit: See Page 109 Block START/END bit.

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 95

###### **4**

<!-- page: 98 -->
###### **Block STOP and RESTART instructions (PAUSE, RSTART) [BLm]**

|QCPU|||||LCPU|QnA|Q4AR|
|---|---|---|---|---|---|---|---|
|**Programmable controller CPU**|||**Process CPU**|**Redundant**<br>**CPU**||||
|**Basic**|**High Performance**|**Universal**||||||
|*1||||||||

|*1|The serial number (first five digits) shall be 04122 or later.||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Usable Devices**||||||||||
||**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function Module**<br>**U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**|**Other**<br>**BLm**|
||**Bit**|**Word**||**Bit**|**Word**||||||
|(d)|||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(d)|Device name|||||||

**Function**

- **Block STOP instruction (PAUSE)**
- Executes a temporary stop at the specified block.

- As shown below, processing varies, depending on when the stop occurs and on the coil output status setting (designated

by OUT instruction).

|Setting of<br>Output Mode<br>at Block Stop<br>in PLC<br>Parameter|Operation<br>Output at<br>Block Stop<br>(SM325)|Status of<br>STOP-time<br>Mode Bit|Operation||||
|---|---|---|---|---|---|---|
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step whose**<br>**transition condition is**<br>**not satisfied)**|**Held step*1**|||
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step whose**<br>**transition condition is**<br>**not satisfied)**|**Coil HOLD step**<br>**(SC)**|**Operation HOLD**<br>**step (without**<br>**transition check)**<br>**(SE)**|**Operation HOLD**<br>**step (with**<br>**transition check)**<br>**(ST)**|
|Turns OFF<br>(coil output OFF)<br>Remains ON<br>(coil output held)|OFF<br>(coil output OFF)|OFF or no<br>setting<br>(immediate<br>stop)|• Immediately after a STOP<br>request is made, the coil<br>output of the operation<br>output is turned OFF and the<br>block is stopped.<br>• The status remains active.|• Immediately after<br>a STOP request is<br>made, the coil<br>output of the<br>operation output<br>is turned OFF and<br>the block is<br>stopped.<br>• The status<br>becomes inactive.|• Immediately after a STOP request is<br>made, the coil output of the operation<br>output is turned OFF and the block is<br>stopped.<br>• The status remains active.||
|Turns OFF<br>(coil output OFF)<br>Remains ON<br>(coil output held)|OFF<br>(coil output OFF)|ON<br>(STOP after<br>transition)|• Normal operation is<br>performed until the transition<br>condition is satisfied.<br>• When the transition<br>condition is satisfied, the<br>end processing of the<br>corresponding step is<br>performed. At the same<br>time, the transition<br>destination step becomes<br>active and the block is<br>stopped before execution of<br>the operation output.||||

4 SFC PROGRAM CONFIGURATION
###### 96 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 99 -->
###### **4**

|Setting of<br>Output Mode<br>at Block Stop<br>in PLC<br>Parameter|Operation<br>Output at<br>Block Stop<br>(SM325)|Status of<br>STOP-time<br>Mode Bit|Operation||||
|---|---|---|---|---|---|---|
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step whose**<br>**transition condition is**<br>**not satisfied)**|**Held step*1**|||
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step whose**<br>**transition condition is**<br>**not satisfied)**|**Coil HOLD step**<br>**(SC)**|**Operation HOLD**<br>**step (without**<br>**transition check)**<br>**(SE)**|**Operation HOLD**<br>**step (with**<br>**transition check)**<br>**(ST)**|
|Remains ON<br>(coil output held)|ON<br>(coil output held)|OFF or no<br>setting<br>(immediate<br>stop)|• Immediately after a STOP<br>request is made, the block is<br>stopped with the coil output<br>of the operation output being<br>held.<br>• The status remains active.|• Immediately after a STOP request is made, the block is stopped<br>with the coil output of the operation output being held.<br>• The status remains active.|||
|Remains ON<br>(coil output held)|ON<br>(coil output held)|ON<br>(STOP after<br>transition)|• Normal operation is<br>performed until the transition<br>condition is satisfied.<br>• When the transition<br>condition is satisfied, the<br>end processing of the<br>corresponding step is<br>performed. At the same<br>time, the transition<br>destination step becomes<br>active and the block is<br>stopped before execution of<br>the operation output.||||

*1 The held step indicates the step whose attribute has been set to the HOLD step (SC, SE, ST) and which is being held with the transition
condition satisfied.

The operation of SM325 differs depending on the CPU module.

           - For the Basic model QCPU, High Performance model QCPU, Process CPU, and QnACPU

SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) at STOP to RUN

of the CPU module.

           - For the Universal model QCPU and LCPU

SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) when the CPU

module is powered ON or is reset.

Turning OFF the output mode setting at block stop (coil output OFF): SM325 is OFF.

Turning ON the output mode setting at block stop (coil output held): SM325 is ON.

Note that the output mode at block stop can be changed regardless of the parameter setting by turning ON/

OFF SM325 in the user program.

- The STOP/RESTART bit switches ON when the SFC control "block STOP" instruction (PAUSE BLm) is executed.

- **Block RESTART instruction (RSTART)**
- The block in question is restarted from the step where a STOP occurred. An "operation HOLD status" step (with transition

check or without transition check) which has been stopped will be restarted with the operation HOLD status in effect. A "coil

output HOLD" step cannot be restarted after being stopped as it becomes deactivated at that time.

- Depending on the ON/OFF status of the "block STOP-time operation output flag (SM325)", the operations of the PLS

instruction and P instruction after block STOP cancellation change.

When SM325 is ON (coil output held): Not executed

When SM325 is OFF (coil output OFF): Executed again

- When the block STOP/RESTART bit of the SFC information devices has been set, the block STOP/RESTART bit also turns

OFF.

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 97

<!-- page: 100 -->
**Operation Error**

**Program Examples**

    - Block 1 is stopped when X1 switches ON, and is restarted when X2 switches ON.

  - **Related Instructions**
SFC information device

    - Block STOP/RESTART bit: See Page 112 Block STOP/RESTART bit.

4 SFC PROGRAM CONFIGURATION
###### 98 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 101 -->
###### **Step START and END instructions (SET, RST) [Sn/BLm\Sn]**

|||||LCPU|QnA|
|---|---|---|---|---|---|
|||**Process CPU**|**Redundant**<br>**CPU**|||
|**High Performance**|**Universal**|||||
|||||||

###### **4**

|*1|The serial number (first five digits) shall be 04122 or later.||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Usable Devices**||||||||||
||**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function Module**<br>**U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**<br>**BLm\Sn**|**Other**<br>**Sn**|
||**Bit**|**Word**||**Bit**|**Word**||||||
|(d)|*2||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(d)|Device name|||||||

*2 Only step relay (S) can be used

**Function**

- **Step START instruction (SET)**
- A specified step at a specified block is activated forcibly. Operation at the block in question varies as follows, depending on

whether the block is active or inactive.

|Item|Description|
|---|---|
|When the specified block is<br>inactive:|The specified block is activated when the instruction is executed, and processing starts from the specified step.<br>Processing is performed as shown below when step 1 in block 1 is started in the sequence program.<br>When the block START/END bit of the SFC information devices has been set, the corresponding bit device changes from OFF<br>to ON.|

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 99

<!-- page: 102 -->
- When multiple initial steps exist, an initial step selection START will occur when a given step is specified and activated.

    - When designating a step located in a parallel branch, all the parallel steps should be activated. An inactive parallel branch

ladder at such a time will prevent the parallel coupling condition from being satisfied.

    - If a specified step is already active when this instruction is executed, the instruction will be ignored (equivalent to the NOP

instruction), and processing will continue. To hold a specified step with the HOLD step, the processing is "Transition to

HOLD step by double START". For details, refer to Page 130 Operation mode at transition to active step (double step

START).

    - When the operation output is used to start the step, do not specify the current step number as the specified step number. If

the current step is designated as the specified step number, normal operation will not be performed.

S0

S2

    - Specify the step as described below.

|Item|Description|
|---|---|
|In the case of SFC program|Use "Sn" when specifying the step in the current block.|
|In the case of SFC program|Use "BLm\Sn" when specifying the step in another block.|
|In the case of sequence program|Use "BLm\Sn" when executing the step START instruction in the sequence program.|
|In the case of sequence program|When the block number is not specified, specify the block number with the BRSET instruction. Note, however, that the<br>following CPU modules cannot use the BRSET instruction. When no block number is specified, the block 0 is set.<br>• Basic model QCPU<br>• Universal model QCPU whose serial number (first five digits) is "13101" or earlier<br>• LCPU|

4 SFC PROGRAM CONFIGURATION
###### 100 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 103 -->
- While online change (inactive block) is executed to the specified block when this instruction is executed, the instruction will

be ignored (equivalent to the NOP instruction), and the online change processing will continue. (Universal model QCPU

whose serial number (first five digits) is "12052" or later, and the LCPU whose serial number (first five digits) is "15102" or

later only)

- **Step END instruction (RST)**
- A specified step at a specified block is forcibly deactivated. "Coil HOLD" and "operation HOLD" steps are subject to this

instruction.

- When the number of active steps in the corresponding block reaches 0 due to the execution of this instruction, END step

processing is performed and the block becomes inactive. When the bock START/END bit of the SFC information devices

has been set, the corresponding bit device changes from ON to OFF.

- If the RST instruction is executed at a step located in a parallel branch, the parallel coupling condition will remain

unsatisfied.

- If a specified step is already inactive when this instruction is executed, the instruction will be ignored (equivalent to the NOP

instruction).

- When the operation output is used to end the step, do not specify the current step as the specified step number. If the

current step is designated as the specified step number, normal operation will not be performed.

S0

S2

- Specify the step as described below.

|Item|Description|
|---|---|
|In the case of SFC program|Use "Sn" when specifying the step in the current block.|
|In the case of SFC program|Use "BLm\Sn" when specifying the step in another block.|
|In the case of sequence program|Use "BLm\Sn" when executing the step END instruction in the sequence program.|
|In the case of sequence program|When the block number is not specified, specify the block number with the BRSET instruction. Note, however, that the<br>following CPU modules cannot use the BRSET instruction. When no block number is specified, the block 0 is set.<br>• Basic model QCPU<br>• Universal model QCPU whose serial number (first five digits) is "13101" or earlier<br>• LCPU|

**Operation Error**

|Error code|Description|
|---|---|
|4631|When no specified step is present or the SFC program is in stand-by mode|
|4505|If using the own step as the specification step No. (Basic model QCPU, Universal model QCPU, and LCPU)|

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 101

###### **4**

<!-- page: 104 -->
**Program Examples**

    - When X1 switches ON, the following program will select and start step 2 of block 1 which contains multiple initial steps.

(Block 1)

When step is designated by operation output of block 1

When step is designated by operation output of other than block 3 or sequence
program

    - The following program deactivates held step 5 when step 10 is activated.

4 SFC PROGRAM CONFIGURATION
###### 102 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 105 -->
###### **Forced transition EXECUTE & CANCEL instructions (SET, RST)** **[TRn/BLm\TRn]**

|QCPU|||||LCPU|QnA|Q4AR|
|---|---|---|---|---|---|---|---|
|**Programmable controller CPU**|||**Process CPU**|**Redundant**<br>**CPU**||||
|**Basic**|**High Performance**|**Universal**||||||
|||||||||

###### **4**

||Usable Devices||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function**<br>**Module U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**<br>**BLm\TRn**|**Other**<br>**TRn**|
||**Bit**|**Word**||**Bit**|**Word**||||||
|(d)|||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(d)|Device name|||||||

**Function**

- **Forced transition EXECUTE instruction (SET)**
- A specified transition condition in a specified block is forcibly satisfied, and an unconditional transition is executed at the

step which precedes the condition.

- After execution of the instruction, the forced transition status remains effective until a reset instruction is executed.

- **Forced transition CANCEL instruction (RST)**
- Cancels the forced transition setting (designated by SET instruction) at a transition condition, and restores the transition

condition ladder created by the user.

- **Specify the transition condition as described below.**

|Item|Description|
|---|---|
|In the case of SFC program|Use "TRn" when specifying the transition condition in the current block.<br>Use "BLm \TRn" when specifying the transition condition in another block.|
|In the case of sequence program|Use "BLm \TRn" when executing the forced transition EXECUTE/CANCEL instruction in the sequence program.<br>When the block number is not specified, specify the block number with the BRSET instruction.|

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 103

<!-- page: 106 -->
**Operation Error**

**Program Examples**

    - When X1 switches ON, the following program executes a forced transition at transition condition 1 of block 1. The forced

transition setting is canceled when X2 switches ON.

When step is designated by operation output of block 1

When step is designated by operation output of other than block 1 or sequence program

This instruction checks, from the first sequence step of the specified block in series, whether or not the

specified transition condition number is existed.

Because of this, processing time of the instruction differs depending on the program capacity of the specified

block (number of sequence steps), a maximum of hundred and several tens ms may be taken.

In case of occurring WDT error (error code: 5001), change the WDT setting value with the PLC RAS setting in

the PLC parameter.

4 SFC PROGRAM CONFIGURATION
###### 104 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 107 -->
###### **Active step change instruction (SCHG)**

|||||LCPU|QnA|
|---|---|---|---|---|---|
|||**Process CPU**|**Redundant**<br>**CPU**|||
|**High Performance**|**Universal**|||||
|||||||

###### **4**

|Usable Devices|||||||||
|---|---|---|---|---|---|---|---|---|
|**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function Module**<br>**U****\G**|**Index Z**|**Constant**|**Expansion**<br>**SFC**|
|**Bit**|**Word**||**Bit**|**Word**|||||
||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(d)|BIN16|||||||

**Function**

- Deactivates the step that executed an instruction, and forcibly activates the specified step (set with the device designated

by (d)) in the same block.

- When the destination step is already active, the step that executed the SCHG instruction is deactivated and the destination

step continues processing as-is.

- The step where this instruction is executed is deactivated when processing proceeds to the transition condition status

check following the completion of that step's program operation.

- This instruction can only be used at SFC program steps.

**Operation Error**

**Program Examples**

- When X1 switches ON, the following program deactivates step 5, and activates step 6.

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 105

<!-- page: 108 -->
###### **Block switching instruction (BRSET)**

|||||LCPU|QnA|
|---|---|---|---|---|---|
|||**Process CPU**|**Redundant**<br>**CPU**|||
|**High Performance**|**Universal**|||||
||*1|||||

|*1|The serial number (first five digits) shall be 13102 or later.||||||||||
|---|---|---|---|---|---|---|---|---|---|---|
||**Usable Devices**||||||||||
||**Internal device**<br>**(System, User)**||**File Register R**|**Link Direct J****\**||**Intelligent**<br>**Function**<br>**Module U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**|**Other**|
||**Bit**|**Word**||**Bit**|**Word**||||||
|(s)|||||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|(s)|BIN16|||||||

**Function**

    - Switches the target block number of the SFC control instruction that specifies only a step (Sn) and transition condition

(TRn) to the number set for the device designated by (s).

    - Although "BLm\Sn" or "BLm/TRn" may be used as the instruction device when designating the destination block number,

only a constant (K, H) may be designated at the "m" of "BLm", thereby fixing the designation destination. When block

switching is executed by this BRSET instruction, a word device can be used for indirect designation, index modification, etc.

    - The effective operation range when block switching occurs (by BRSET instruction) varies according to the program being

run at the time, as shown below.

When this instruction is executed in a sequence program, target block switching is valid from instruction execution to SFC

execution.

At the next scan, the target block is block 0 as the default until the instruction is executed again.

If the BRSET instruction is executed at an SFC program, block switching will be effective only for the step currently being

executed.

Even if the step in question is the same step, the BRSET instruction must be executed at each block where the Sn and TRn

instructions are used.

Moreover, within a single step, block switching will be effective from the point where the BRSET instruction is executed to that

step's processing END point.

When processing is repeated at the next scan following the processing END for that step, the block in question will be

designated as the "current block" until the point when the BRSET instruction is executed again.

4 SFC PROGRAM CONFIGURATION
###### 106 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions)

<!-- page: 109 -->
###### **4**

**Operation Error**

**Program Examples**

- When X1 switches ON, the following program switches the Sn or TRn block number to the block number stored at the D0

data register.

- When X2 switches ON, the following program switches the Sn or TRn block number according to the constant at the Z1

index register.

4 SFC PROGRAM CONFIGURATION
###### 4.4 Controlling SFC Programs by Instructions (SFC Control Instructions) 107

<!-- page: 110 -->
## **4.5 SFC Information Devices**

This section describes the SFC information devices set in each block.

The following table lists the SFC information device types and usable devices.

SFC information device list

|SFC<br>information<br>device|Function Outline|Usable<br>Device|CPU Module Type|||
|---|---|---|---|---|---|
|**SFC**<br>**information**<br>**device**|**Function Outline**|**Usable**<br>**Device**|**Basic**<br>**model**<br>**QCPU**|**High**<br>**Performance**<br>**Model QCPU,**<br>**Process CPU,**<br>**Redundant**<br>**CPU,**<br>**QnACPU**|**Universal**<br>**model**<br>**QCPU,**<br>**LCPU**|
|Block START/END<br>bit|• Device designed to forcibly start or forcibly end the specified block by<br>a sequence program or the test operation of the peripheral device.<br>• Can also be used to confirm the active status of the specified block.|Y, M, L, F,<br>V, B||||
|Step transition bit|• Device that checks whether or not a step transition occurred in the<br>corresponding scan in the specified block.|||||
|Block STOP/<br>RESTART bit|• Device designed to stop temporarily or restart the corresponding<br>block that is active.|||||
|Block STOP mode<br>bit|• Device used to specify whether all steps will be immediately stopped<br>or the block will be stopped after the transition of the corresponding<br>step when the block is stopped temporarily.|||||
|Continuous<br>transition bit|• Device used to specify whether the operation output of the next step<br>will be executed within the same scan or not when the transition<br>condition is satisfied.|||||
|"Number of active<br>steps" register|• Device that stores the number of steps currently active in the<br>specified block.|D, W, R,<br>ZR||||

: Usable

For settings to use SFC information devices, refer to the manual for the programming tool used.

The following cannot be specified for the SFC information devices.

               - Indirect designation (@)

               - Digit designation (K)

               - Index modification (Z)

               - Word device bit designation (.)

4 SFC PROGRAM CONFIGURATION
###### 108 4.5 SFC Information Devices

<!-- page: 111 -->
###### **Block START/END bit**

The block START/END bit is used to confirm the active status of the specified block by a sequence program or the test

operation of the peripheral device.

It can also be used as a device to forcibly start or forcibly end the specified block.

- Operation of block START/END bit

The block START/END bit turns ON when the corresponding block starts.

The block START/END bit remains ON while the corresponding block is active.

The block START/END bit turns OFF when the corresponding block becomes inactive.

The block START/END bit remains OFF while the corresponding block is inactive.

- When the corresponding block is inactive, it can be started independently by forcibly turning ON the block START/END bit.

While the corresponding block is active, the processing of the corresponding block can be forcibly ended by forcibly turning

OFF the block START/END bit. The block START/END bit can also be turned ON/OFF in the test mode of the peripheral

device.

- When a forced OFF is executed by the block START/END bit, and the block in question becomes inactive, processing will

occur as follows:

Execution of the block in question will stop together with all outputs from the step which was being executed.

(Devices switched ON by the SET instruction will not switch OFF.)

If another block is being started by the block START step in the corresponding block, the corresponding block stops.

However, the start destination block remains active and continues processing.

To also end the start destination block simultaneously, the block START/END bit of the start destination must also be turned

OFF.

- A block which has been forcibly deactivated is restarted as shown below.

###### **4**

4 SFC PROGRAM CONFIGURATION
###### 4.5 SFC Information Devices 109

<!-- page: 112 -->
**Program example**

Use the contact of the "block START/END bit" when a transition occurs after block 1 ends.

  - **Related Instructions**
SFC control instructions

    - Block START instruction (SET BLm), block END instruction (RST BLm): See Page 94 Block START & END instructions

(SET, RST) [BLm].

SFC diagram symbols

(without END check).

4 SFC PROGRAM CONFIGURATION
###### 110 4.5 SFC Information Devices

<!-- page: 113 -->
###### **Step transition bit**

The step transition bit is designed to check whether the transition condition of the step in execution has been satisfied or not.

- After the operation output at each step is completed, the step transition bit automatically switches ON when the transition

condition (for transition to the next step) is satisfied.

- A transition bit which is ON will automatically switch OFF when processing of the block in question occurs again.

**Ex.**
Step transition bit = M1

- If a continuous transition is designated (continuous transition bit ON), the transition bit will remain ON during the next step's

operation output after the transition condition is satisfied. It will also remain ON following the execution of multiple steps,

even if the transition condition is unsatisfied. In these cases, the transition bit will switch OFF when block execution occurs

at the next scan.

**Ex.**
Step transition bit = M1

4 SFC PROGRAM CONFIGURATION
###### 4.5 SFC Information Devices 111

###### **4**

<!-- page: 114 -->
- At active parallel branch steps, the transition bit will switch ON when any of the transition conditions are satisfied.

###### **Block STOP/RESTART bit**

The block STOP/RESTART bit is used to temporarily stop processing while the corresponding block is active.

- When the designated block STOP/RESTART bit is switched ON by the sequence program or peripheral device, processing

will be stopped at the current step of the block in question. If a START status is in effect at another block, the STOP will still

occur, but the START destination block will remain active and processing will continue. To stop the START destination block

at the same time, the START destination's block STOP/RESTART bit must also be switched OFF.

- When a block is stopped by switching the block STOP/RESTART bit ON, the STOP timing will be as shown below.

|Setting of<br>Output Mode<br>at Block Stop<br>in PLC<br>Parameter|Operation<br>Output at<br>Block Stop<br>(SM325)|Status of<br>STOP-time<br>Mode Bit|Operation||||
|---|---|---|---|---|---|---|
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step whose**<br>**transition condition is**<br>**not satisfied)**|**Held step*1**|||
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step whose**<br>**transition condition is**<br>**not satisfied)**|**Coil HOLD step**<br>**(SC)**|**Operation HOLD**<br>**step (without**<br>**transition check)**<br>**(SE)**|**Operation HOLD**<br>**step (with**<br>**transition check)**<br>**(ST)**|
|Turns OFF<br>(coil output OFF)<br>Remains ON<br>(coil output held)|OFF<br>(coil output OFF)|OFF or no<br>setting<br>(immediate<br>stop)|• Immediately after a STOP<br>request is made, the coil<br>output of the operation<br>output is turned OFF and the<br>block is stopped.<br>• The status remains active.|• Immediately after<br>a STOP request is<br>made, the coil<br>output of the<br>operation output<br>is turned OFF and<br>the block is<br>stopped.<br>• The status<br>becomes inactive.|• Immediately after a STOP request is<br>made, the coil output of the operation<br>output is turned OFF and the block is<br>stopped.<br>• The status remains active.||
|Turns OFF<br>(coil output OFF)<br>Remains ON<br>(coil output held)|OFF<br>(coil output OFF)|ON<br>(STOP after<br>transition)|• Normal operation is<br>performed until the transition<br>condition is satisfied.<br>• When the transition<br>condition is satisfied, the<br>end processing of the<br>corresponding step is<br>performed. At the same<br>time, the transition<br>destination step becomes<br>active and the block stops<br>immediately.||||

4 SFC PROGRAM CONFIGURATION
###### 112 4.5 SFC Information Devices

<!-- page: 115 -->
###### **4**

|Setting of<br>Output Mode<br>at Block Stop<br>in PLC<br>Parameter|Operation<br>Output at<br>Block Stop<br>(SM325)|Status of<br>STOP-time<br>Mode Bit|Operation||||
|---|---|---|---|---|---|---|
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step whose**<br>**transition condition is**<br>**not satisfied)**|**Held step*1**|||
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step whose**<br>**transition condition is**<br>**not satisfied)**|**Coil HOLD step**<br>**(SC)**|**Operation HOLD**<br>**step (without**<br>**transition check)**<br>**(SE)**|**Operation HOLD**<br>**step (with**<br>**transition check)**<br>**(ST)**|
|Remains ON<br>(coil output held)|ON<br>(coil output held)|OFF or no<br>setting<br>(immediate<br>stop)|• Immediately after a STOP<br>request is made, the block is<br>stopped with the coil output<br>of the operation output being<br>held.<br>• The status remains active.|• Immediately after a STOP request is made, the block is stopped<br>with the coil output of the operation output being held.<br>• The status remains active.|||
|Remains ON<br>(coil output held)|ON<br>(coil output held)|ON<br>(STOP after<br>transition)|• Normal operation is<br>performed until the transition<br>condition is satisfied.<br>• When the transition<br>condition is satisfied, the<br>end processing of the<br>corresponding step is<br>performed. At the same<br>time, the transition<br>destination step becomes<br>active and the block stops<br>immediately.||||

*1 The held step indicates the step whose attribute has been set to the HOLD step (SC, SE, ST) and which is being held with the transition
condition satisfied.

The operation of SM325 differs depending on the CPU module.

           - For the Basic model QCPU, High Performance model QCPU, Process CPU, and QnACPU

SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) at STOP to RUN

of the CPU module.

           - For the Universal model QCPU and LCPU

SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) when the CPU

module is powered ON or is reset.

Turning OFF the parameter (coil output OFF): SM325 is OFF.

Remaining ON the parameter (coil output held): SM325 is ON.

Note that the output mode at block stop can be changed regardless of the parameter setting by turning ON/

OFF SM325 in the user program.

- The execution of the corresponding block is restarted from the step where it had stopped when the "block STOP/RESTART

bit" is turned OFF in the sequence program, SFC program or peripheral device. An "operation HOLD status" step (with

transition check or without transition check) which has been stopped will be restarted with the operation HOLD status in

effect. A coil output HOLD step cannot be restarted after being stopped as it is deactivated at that time.

- When a block STOP is canceled, the PLS or P instruction is executed. When the special relay for operation output

selection at block STOP (SM325) is turned ON, the PLS or P instruction is not executed if a block STOP is canceled.

- When the SFC control "block STOP" instruction (PAUSE BLm) is executed, the block in question is stopped, and the block

STOP/RESTART bit switches ON. When the "block RESTART" instruction (RSTART BLm) is executed while the block is

stopped, the block in question is restarted, and the block STOP/RESTART bit switches OFF.

           - Stopping of program processing by a block STOP/RESTART bit being switched ON, or by a block STOP

instruction, applies only to the specified block.

           - Even if a block stop is executed for the START destination block, the START source block will not be

stopped.

           - Even if a block stop is executed for the START source block, the START destination block will not be

stopped.

4 SFC PROGRAM CONFIGURATION
###### 4.5 SFC Information Devices 113

<!-- page: 116 -->
**Related Instructions**

SFC information device

    - Block STOP mode bit: See Page 115 Block STOP mode bit.

SFC control instructions

    - Block STOP instruction (PAUSE BLm) and block RESTART instruction (RSTART BLm): See Page 96 Block STOP and

RESTART instructions (PAUSE, RSTART) [BLm].

4 SFC PROGRAM CONFIGURATION
###### 114 4.5 SFC Information Devices

<!-- page: 117 -->
###### **Block STOP mode bit**

The block STOP mode bit setting determines when the specified block is stopped after the block STOP/RESTART bit

switches ON, or after a stop designation by the block STOP instruction (PAUSE BLm).

- The stop timing for a block where a STOP request has occurred varies according to the ON/OFF setting of the block STOP

mode bit, as shown below.

|Block STOP mode bit|Stop timing|
|---|---|
|OFF|• The block is stopped immediately when the block STOP/RESTART bit switches from OFF to ON, or when<br>a block STOP instruction is executed.<br>However, if the block STOP/RESTART bit is switched ON within the current block, the STOP will occur when<br>that block is processed at the next scan, or when the instruction is executed.|
|ON|• The block is stopped at the step transition which occurs when the transition condition for the current step<br>(active step) is satisfied.<br>However, the operation output will not be executed for the step following the transition.<br>• When multiple steps are active in a parallel branch, the STOP will occur sequentially at each of the steps<br>as their transition conditions are satisfied.<br>However, the held step stops immediately after a STOP request independently of the block STOP mode.|

- When the corresponding block is stopped, the stop timing is as described below.

###### **4**

|Setting of<br>Output Mode<br>at Block Stop<br>in PLC<br>Parameter|Operation<br>Output at<br>Block<br>Stop<br>(SM325)|Status of<br>STOP-time<br>Mode Bit|Operation||||
|---|---|---|---|---|---|---|
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block**<br>**Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than held step**<br>**(including HOLD step whose**<br>**transition condition is not**<br>**satisfied)**|**Held step*1**|||
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block**<br>**Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than held step**<br>**(including HOLD step whose**<br>**transition condition is not**<br>**satisfied)**|**Coil HOLD step**<br>**(SC)**|**Operation**<br>**HOLD step**<br>**(without**<br>**transition**<br>**check) (SE)**|**Operation**<br>**HOLD step**<br>**(with transition**<br>**check) (ST)**|
|Turns OFF<br>(coil output OFF)<br>Remains ON<br>(coil output held)|OFF<br>(coil output<br>OFF)|OFF or no<br>setting<br>(immediate<br>stop)|• Immediately after a STOP request is<br>made, the coil output of the operation<br>output is turned OFF and the block is<br>stopped.<br>• The status remains active.|• Immediately<br>after a STOP<br>request is made,<br>the coil output of<br>the operation<br>output is turned<br>OFF and the<br>block is stopped.<br>• The status<br>becomes<br>inactive.|• Immediately after a STOP request is<br>made, the coil output of the operation<br>output is turned OFF and the block is<br>stopped.<br>• The status remains active.||
|Turns OFF<br>(coil output OFF)<br>Remains ON<br>(coil output held)|OFF<br>(coil output<br>OFF)|ON<br>(STOP after<br>transition)|• Normal operation is performed until<br>the transition condition is satisfied.<br>• When the transition condition is<br>satisfied, the end processing of the<br>corresponding step is performed. At<br>the same time, the transition<br>destination step becomes active and<br>the block is stopped before execution<br>of the operation output.||||
|Remains ON<br>(coil output held)|ON<br>(coil output<br>held)|OFF or no<br>setting<br>(immediate<br>stop)|• Immediately after a STOP request is<br>made, the block is stopped with the<br>coil output of the operation output<br>being held.<br>• The status remains active.|• Immediately after a STOP request is made, the block is<br>stopped with the coil output of the operation output being<br>held.<br>• The status remains active.|||
|Remains ON<br>(coil output held)|ON<br>(coil output<br>held)|ON<br>(STOP after<br>transition)|• Normal operation is performed until<br>the transition condition is satisfied.<br>• When the transition condition is<br>satisfied, the end processing of the<br>corresponding step is performed. At<br>the same time, the transition<br>destination step becomes active and<br>the block is stopped before execution<br>of the operation output.||||

*1 The held step indicates the step whose attribute has been set to the HOLD step (SC, SE, ST) and which is being held with the transition
condition satisfied.

4 SFC PROGRAM CONFIGURATION
###### 4.5 SFC Information Devices 115

<!-- page: 118 -->
SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) at STOP to RUN

of the CPU module.

Turning OFF the output mode setting at block stop (coil output OFF): SM325 is OFF.

Remaining ON the output mode setting at block stop (coil output held): SM325 is ON.

Note that the output mode at block stop can be changed regardless of the parameter setting by turning ON/

OFF SM325 in the user program.

**Related Instructions**

SFC information device

    - Block STOP/RESTART bit: See Page 112 Block STOP/RESTART bit.

SFC control instruction

    - Block STOP instruction (PAUSE BLm): See Page 96 Block STOP and RESTART instructions (PAUSE, RSTART) [BLm].

4 SFC PROGRAM CONFIGURATION
###### 116 4.5 SFC Information Devices

<!-- page: 119 -->
###### **Continuous transition bit**

The continuous transition bit specifies whether the operation output of the next step will be executed in the same scan or not

when the transition condition is satisfied.

- There are two types of SFC program transition processing: "with continuous transition" and "without continuous transition".

The user specifies either of them by turning ON/OFF the continuous transition bit.

**Ex.**
Sample program processing

###### **4**

                      - Continuous transition ON
When the corresponding block becomes active, the processings of all steps are executed in the same scan, and end step
processing is performed to deactivate the block.

                      - Continuous transition OFF
When the corresponding block becomes active, steps are executed in a 1-step-per-scan format, and end step processing is
performed in the third scan to deactivate the block.

- A continuous transition can be designated for individual blocks by the continuous transition bit ON/OFF setting, or for all

blocks using the batch setting special relay. As indicated below, whether a continuous transition is executed or not changes

depending on the combination of the continuous transition bit and the special relay that sets "whether continuous transition

of all blocks is executed or not" (SM323).

|SM323 status|Continuous Transition Bit Status|SFC Program Operation|
|---|---|---|
|ON|Continuous transition bit OFF|Operation occurs without continuous transition|
|ON|No continuous transition bit setting|Operation occurs with continuous transition|
|ON|Continuous transition bit ON||
|OFF|Continuous transition bit OFF|Operation occurs without continuous transition|
|OFF|No continuous transition bit setting||
|OFF|Continuous transition bit ON|Operation occurs with continuous transition|

The tact time can be shortened by setting "with continuous transition".

This resolves the problem of waiting time from when the transition condition is satisfied until the operation

output of the transition destination step is executed.

However, when "with continuous transition" is set, the operations of the other blocks and sequence program

may become slower.

4 SFC PROGRAM CONFIGURATION
###### 4.5 SFC Information Devices 117

<!-- page: 120 -->
- The continuous transition disable flag (SM324) is always ON (turned ON automatically by the system at SFC program

execution) normally, but is OFF during continuous transition. Use of SM324 under the AND condition in a transition

condition disables a continuous transition.

**Ex.**

[SFC program]

[Operation]
_**1.**_ When M0 is ON, step 1 to step 4 are the targets of continuous transition.
_**2.**_ Since SM324 is added as the AND condition to the transition condition following step 3, the transition condition following

step 3 is not satisfied after execution of step 3.
_**3.**_ When step 3 is executed in the next scan, execution proceeds to step 4 in the same scan since SM324 is ON.

               - When a jump transition or selection coupling causes a transition from multiple steps to one step, the

operation output of one step may be executed twice in a single scan. When the setting is "with continuous

transition" in the case as shown above, execution passes through step 3 twice in a single scan.

               - In the case of "with continuous transition", a step start/end is made within one scan. Since the END

processing is not executed in this case, the coil output turned on by the OUT instruction in the operation

output is not reflected on the device. When the coil output is the Y output, actual output is not provided. In

addition, ON of the step relay cannot be detected.

               - In the case of a program that uses a jump transition for looping, care must be taken when the transition

conditions in the loop are all satisfied during execution at the "with continuous transition" setting, since an

endless loop will occur within one scan, resulting in WDT Err. (No. 5001).

4 SFC PROGRAM CONFIGURATION
###### 118 4.5 SFC Information Devices

<!-- page: 121 -->
###### **Number of active steps register**

The "number of active steps" value for a given block is stored at this register.

- The "number of active steps" value for a given block is stored.

- The number of active steps applies to the following steps.

 - Normal active steps

 - Coil HOLD steps

 - Operation HOLD steps (without transition check)

 - Operation HOLD steps (with transition check)

 - Stopping steps

 - Step double START waiting steps

###### **4**

4 SFC PROGRAM CONFIGURATION
###### 4.5 SFC Information Devices 119

<!-- page: 122 -->
## **4.6 Step Transition Watchdog Timer**

The step transition watch dog timers are timers that measure the time from the point when the relevant step is placed in the

execution status until the point when a transition to the next step occurs.

If a transition from the relevant step to the next step fails to occur within the designated time period, the preset annunciator (F)

will be turned ON.

- When using the step transition watchdog timer, set the "set time" and the "device number of annunciator (F) that will turn

ON at time-out" to the special register for step transition watchdog timer setting (SD90 to SD99). The step transition

watchdog timer starts timing when the special relay for step transition watchdog timer start (SM90 to SM99) is turned ON in

the operation output of the step that performs a time check. When any corresponding one of SM90 to SM99 is turned OFF

during timing, the step transition watchdog timer stops timing and is reset.

- There are 10 step transition watchdog timers, watchdog timer 1 to watchdog timer 10, in the whole SFC program. The

special relay for step transition watchdog timer start and the special register for step transition watchdog timer setting are

assigned to each watchdog timer as indicated below.

||Watchdog<br>Timer 1|Watchdog<br>Timer 2|Watchdog<br>Timer 3|Watchdog<br>Timer 4|Watchdog<br>Timer 5|Watchdog<br>Timer 6|Watchdog<br>Timer 7|Watchdog<br>Timer 8|Watchdog<br>Timer 9|Watchdog<br>Timer 10|
|---|---|---|---|---|---|---|---|---|---|---|
|Special<br>relay|SM90|SM91|SM92|SM93|SM94|SM95|SM96|SM97|SM98|SM99|
|Special<br>register|SD90|SD91|SD92|SD93|SD94|SD95|SD96|SD97|SD98|SD99|

    - The method of setting to SD90 - SD99 is as shown below.

               - When the parameter where the "High speed interrupt I49 fixed scan interval" has been set is written to the

High Performance model QCPU whose first five digits of serial No. are "04012" or later, the step transition

watchdog timers cannot be used. No processing is performed if the step transition watchdog timers are

executed.

               - The step transition watchdog timers are not available for the Basic model QCPU, Universal model QCPU,

and LCPU.

4 SFC PROGRAM CONFIGURATION
###### 120 4.6 Step Transition Watchdog Timer

<!-- page: 123 -->
- The method for using a step transition watch dog timer is shown below.

When SM90 is turned ON in the operation output of the step that performs a time check as shown below, the step transition

watchdog timer starts timing.

If transition condition a is not satisfied within the set time (10s) after SM90 has turned ON, annunciator F1 turns ON.

(However, the SFC program continues operation.)

When transition condition a is satisfied within the set time and SM90 turns OFF, the step transition watchdog timer stops

timing and is reset.

- If the annunciators (F0 to F255) turn ON, the number of detected annunciators that turned ON and the annunciator

numbers are not stored into SD62, SD63 and SD64 - SD79.

- The step transition watchdog timers of the same number can be used at different steps if they do not become active

simultaneously.

**Ex.**
As there is no chance that steps 5 and 6 will be concurrently active, the same watch dog timer can be used at both steps.

4 SFC PROGRAM CONFIGURATION
###### 4.6 Step Transition Watchdog Timer 121

###### **4**

<!-- page: 124 -->
## **4.7 SFC Operation Mode Setting**

The SFC operation mode setting is used to designate SFC program START conditions, or to designate the processing

method at a double START.

Some settings can be made in "SFC setting of PLC parameter dialog box" in the system common setting and the others can

be made in "block parameter" of the SFC program.

The SFC operation mode setting items and the resulting operations are shown below.

|Item|Description|Setting Range|Default Value|Basic Model<br>QCPU|High<br>Performance<br>Model QCPU,<br>Process CPU,<br>Redundant<br>CPU, QnACPU|Universal<br>model<br>QCPU, LCPU|
|---|---|---|---|---|---|---|
|SFC program start<br>mode|Designates an "Initial<br>start" or "Resume start"<br>when the SFC program<br>is started.|Initial start/Resume start|Initial start||||
|Start conditions|Designates whether<br>block 0 is to be started<br>automatically.|Autostart block 0/<br>Do not autostart block 0|Autostart block 0||||
|Output mode when the<br>block is stopped|Designates the coil<br>output mode at a block<br>STOP.|Turn OFF/Keep ON|OFF||||
|Periodic execution<br>block setting|Designates the first<br>block No. of the periodic<br>execution blocks.|0 to 319|No setting||||
|Periodic execution<br>block setting|Designates the time<br>interval for execution of<br>the periodic execution<br>blocks.|1 to 65535 ms|||||
|Act at block multi-<br>activated|Designates the<br>operation which occurs<br>when a START request<br>is made for a block<br>which is already active.|Stop blocks<br>(A block range can be<br>designated for the stop<br>blocks setting.)|Waiting blocks|<br>(Wait only)||*1|
|Act at step multi-<br>activated|Designates the<br>operation which occurs<br>when a transition<br>(follow-up) is executed<br>to a step which is<br>already active, or when<br>an active step is started.|Waiting blocks/stop<br>blocks<br>(A step range can be<br>designated for the stop<br>blocks or "Waiting blocks"<br>setting.)|Transfer|<br>(Transfer only)||<br>(Transfer only)|

: Can be set, : Cannot be set.

*1 For the following CPU modules, this item cannot be set. For these models, this operation is performed only in the "WAIT" mode.
 Universal model QCPU (Q00UJCPU, Q00UCPU, Q01UCPU, and Q02UCPU)
 Universal model QCPU whose serial number (first five digits) is "12051" or earlier
 L02(S)CPU and L02(S)CPU-P
LCPU whose serial number (first five digits) is "15101" or earlier

4 SFC PROGRAM CONFIGURATION
###### 122 4.7 SFC Operation Mode Setting

<!-- page: 125 -->
###### **SFC program start mode**

The SFC program start mode setting determines whether an SFC program START (SM321 OFF  ON) is executed by an

"Initial start", or by a Resume start from the preceding execution status.

**Settings and corresponding operations**

Set whether "initial start" or "resume start" will be selected for the SFC program.

- **Initial start**
The program is started after the active status at a previous stop is cleared.

The operation after a start is performed according to the setting of block 0 START condition.

- **Resume start**
The program is started with the active status at a previous stop (ON to OFF of SM321 or RUN to STOP of CPU module) held.

The SFC program start mode changes depending on the combination of the setting of the "SFC program start mode" in the

PLC parameter dialog box and the ON/OFF status of the "special relay for setting SFC program start status (SM322)" as

indicated below.

###### **4**

|SFC Program Start Mode Operation<br>Start Mode<br>Operation|Initial Start||Resume Start||
|---|---|---|---|---|
|**SFC Program Start Mode Operation**<br>**Start Mode**<br>**Operation**|**SM322: OFF**<br>**(Initial status)*1**|**SM322: ON**<br>**(When changed by**<br>**user)**|**SM322: ON**<br>**(Initial status)*1**|**SM322: OFF**<br>**(When changed**<br>**by user)**|
|SM321: Turned ON|Initial||Resume|Initial|
|Programmable controller: Powered ON|||Resume/Initial*3|Initial|
|Programmable controller: Powered OFF and then ON<br>after SM321 is switched from ON to OFF or the CPU<br>module is switched from RUN to STOP|||Resume*2|Initial|
|CPU module: Reset and RUN|||Resume/Initial*6|Initial|
|CPU module: Reset and RUN after SM321 is switched<br>from ON to OFF or the CPU module is switched from<br>RUN to STOP|||Resume*2|Initial|
|STOPRUN|Resume*7||||
|CPU module: STOP, write a program, and then RUN|Initial*4*5||||

Initial: Initial start, Resume: Resume start

4 SFC PROGRAM CONFIGURATION
###### 4.7 SFC Operation Mode Setting 123

<!-- page: 126 -->
*1 SM322 is turned ON/OFF by the system according to the setting of the "SFC program start mode" in the PLC parameter dialog box
when the CPU module switches from STOP to RUN.
 At initial start setting: OFF
 At resume start setting: ON
*2 Operation at resume start
At a resume start, the SFC program stop position is held but the status of each device used for the operation output is not held.
Therefore, make latch setting for the devices whose statuses must be held in making a resume start.
The held coil HOLD step SC becomes inactive, and is not kept held. In the Basic model QCPU, Universal model QCPU, and LCPU, the
held coil HOLD step SC restarts in the held status under conditions other than those that turns OFF the coil HOLD step, such as turning
ON and OFF of SM321 or operating status change (RUN to STOP) of the CPU module.
*3 Depending on the timing, a resume start is disabled and an initial start may be made.
To perform a resume start, turn ON and then OFF SM321 or switch the CPU module from RUN to STOP, and power OFF and then ON
the programmable controller.
Note that the Basic model QCPU and the Universal model QCPU with serial number "11042" (first five digits) or earlier always perform
an initial start.
*4 A resume start may be made depending on the SFC program change.
If a resume start is made as-is, a start is made from the old step number, leading to a malfunction of the mechanical system.
When any SFC program change (SFC diagram correction such as step addition and deletion) has been made, make an initial start once
and then return it to a resume start.
An initial start is always performed in the Basic model QCPU and the Universal model QCPU with serial number (first five digits) "11042"
or earlier.
*5 In the Universal model QCPU and LCPU, a resume start is performed if data other than SFC programs are changed.
*6 The Basic model QCPU and Universal model QCPU of which the first 5 digits of the serial number are "11042" always makes an initial
start.
*7 The status (ON/OFF) of the output is determined according to the "Output Mode at STOP to RUN" setting in PLC parameter.

               - When the programmable controller is powered OFF or the CPU module is reset, the intelligent function

modules and special function modules are initialized. When making a resume start, create an initial program

for the intelligent function module/special function module in the block that is always active or in the

sequence program.

               - When the programmable controller is powered OFF or the CPU module is reset, values in the devices

without a latch setting are cleared. To hold the values in the SFC information devices, set a latch range.

4 SFC PROGRAM CONFIGURATION
###### 124 4.7 SFC Operation Mode Setting

<!-- page: 127 -->
###### **Block 0 START condition**

The block 0 START condition is designed to set whether block 0 will be automatically activated or not at SFC program START

(when SM321 turns from OFF to ON).

Use the block 0 START condition when it is desired to specify the START block at SFC program START according to the

product type, etc.

"Auto START ON" is useful when block 0 is used as described below.

- Used as a control block

- Used as a preprocessing block

- Used as an always watched block

**Settings and corresponding operations**

Set block 0 to "Auto START ON" or "Auto START OFF".

At SFC program START and END step execution, operations are performed as described below.

###### **4**

4 SFC PROGRAM CONFIGURATION
###### 4.7 SFC Operation Mode Setting 125

<!-- page: 128 -->
###### **Output mode at block STOP**

The "output mode at block STOP" is designed to set whether the coil outputs turned ON by the OUT instruction will be held at

the time of a stop (coil output held) or all coil outputs will be forcibly turned OFF (coil output OFF) when the corresponding

block is stopped temporarily.

Stop the corresponding block temporarily using the "stop RESTART bit" of the SFC information devices or the "block STOP

instruction (PAUSE BLm)" of the SFC control instructions.

**Settings and corresponding operations**

Set the output mode at block STOP in the "output mode at block STOP in PLC parameter dialog box" or the "special register

for setting operation output at block STOP (SM325)".

The operation of the SFC program changes depending on the combination of the "output mode at block STOP in PLC

parameter dialog box" setting and the SM325 setting.

|Setting of<br>Output Mode<br>at Block Stop<br>in PLC<br>Parameter|Operation<br>Output at<br>Block Stop<br>(SM325)|Status of<br>STOP-time<br>Mode Bit|Operation||||
|---|---|---|---|---|---|---|
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step (SC, SE, ST)**<br>**whose transition**<br>**condition is not**<br>**satisfied)**|**Held step*1**|||
|**Setting of**<br>**Output Mode**<br>**at Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than**<br>**held step (including**<br>**HOLD step (SC, SE, ST)**<br>**whose transition**<br>**condition is not**<br>**satisfied)**|**Coil HOLD step**<br>**(SC)**|**Operation HOLD**<br>**step (without**<br>**transition check)**<br>**(SE)**|**Operation HOLD**<br>**step (with**<br>**transition check)**<br>**(ST)**|
|Turns OFF<br>(coil output OFF)<br>Remains ON<br>(coil output held)|OFF<br>(coil output OFF)|OFF or no<br>setting<br>(immediate<br>stop)|• Immediately after a STOP<br>request is made, the coil<br>output of the operation<br>output is turned OFF and the<br>block is stopped.<br>• The status remains active.|• Immediately after<br>a STOP request is<br>made, the coil<br>output of the<br>operation output<br>is turned OFF and<br>the block is<br>stopped.<br>• The status<br>becomes inactive.|• Immediately after a STOP request is<br>made, the coil output of the operation<br>output is turned OFF and the block is<br>stopped.<br>• The status remains active.||
|Turns OFF<br>(coil output OFF)<br>Remains ON<br>(coil output held)|OFF<br>(coil output OFF)|ON<br>(STOP after<br>transition)|• Normal operation is<br>performed until the transition<br>condition is satisfied.<br>• When the transition<br>condition is satisfied, the<br>end processing of the<br>corresponding step is<br>performed. At the same<br>time, the transition<br>destination step becomes<br>active and the block stops<br>immediately.||||
|Remains ON<br>(coil output held)|ON<br>(coil output held)|OFF or no<br>setting<br>(immediate<br>stop)|• Immediately after a STOP<br>request is made, the block is<br>stopped with the coil output<br>of the operation output being<br>held.<br>• The status remains active.|• Immediately after a STOP request is made, the block is stopped<br>with the coil output of the operation output being held.<br>• The status remains active.|||
|Remains ON<br>(coil output held)|ON<br>(coil output held)|ON<br>(STOP after<br>transition)|• Normal operation is<br>performed until the transition<br>condition is satisfied.<br>• When the transition<br>condition is satisfied, the<br>end processing of the<br>corresponding step is<br>performed. At the same<br>time, the transition<br>destination step becomes<br>active and the block stops<br>immediately.||||

*1 The held step indicates the step whose attribute has been set to the HOLD step (SC, SE, ST) and which is being held with the transition
condition satisfied.

4 SFC PROGRAM CONFIGURATION
###### 126 4.7 SFC Operation Mode Setting

<!-- page: 129 -->
- **Output mode at block STOP in PLC parameter dialog box**
Set the status of the output mode at block STOP when the programmable controller is powered ON or the CPU module is

reset.

- **SM325**
The operation of SM325 differs depending on the CPU module.

- For the Basic model QCPU, High Performance model QCPU, Process CPU, and QnACPU

SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) at STOP to RUN of the CPU

module.

- For the Universal model QCPU and LCPU

SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) when the CPU module is

powered ON or is reset.

The output mode at block stop can be changed by turning ON/OFF SM325 during the operation of the SFC program.

(During the operation of the SFC program, the parameter setting is ignored.)

4 SFC PROGRAM CONFIGURATION
###### 4.7 SFC Operation Mode Setting 127

###### **4**

<!-- page: 130 -->
###### **Periodic execution block setting**

The periodic execution block setting designates the execution of a given block at specified time intervals rather than at each

scan.

**Setting items**

Designate the first block number and the time of execution for the periodic execution blocks.

When these settings are designated, the "first block" and all subsequent blocks will become periodic execution blocks.

The execution time interval setting can be designated in 1 ms units within a 1 to 65535 ms range.

**Periodic execution block operation method**

Periodic execution block operation occurs as shown below.

    - Until the specified time interval elapses, only the sequence programs and blocks designated for execution at each scan will

be executed.

    - When the specified time interval elapses, the periodic execution blocks will be executed following execution of blocks

designated for execution at each scan. If the specified time interval is shorter than the scan time, the periodic execution

blocks will be executed at each scan in the same manner as the other blocks.

    - The specified time interval countdown is executed in a continuous manner.

               - When the parameter where the "High speed interrupt I49 fixed scan interval" has been set is written to the

High Performance model QCPU whose first five digits of serial No. are "04012" or later, the fixed-cycle

execution block setting cannot be used. If the fixed-cycle execution block setting is made, no processing is

performed and the block remains unchanged from the every scan execution block.

               - To execute the periodic execution block, the block to be executed periodically must be activated.

               - The fixed-cycle execution block setting is not available for the Basic model QCPU, Universal model QCPU,

and LCPU.

4 SFC PROGRAM CONFIGURATION
###### 128 4.7 SFC Operation Mode Setting

<!-- page: 131 -->
###### **Operation mode at double block START**

This mode setting designates the operation mode which is to be effective when a block START request occurs (by block

**Settings and corresponding operations**

Set the operation mode at block double START to either STOP or WAIT in the "block parameter" of the SFC setting dialog box

in the Tools menu.

The operations resulting from these settings are shown below.

###### **4**

|Setting|Operation|Remarks|
|---|---|---|
|STOP|• A CPU module operation error (BLOCK EXE.ERROR) occurs, and CPU module operation<br>is stopped.<br>• All "Y" outputs switch OFF.|A block range can be designated for the<br>STOP setting.|
|WAIT<br>(default)|• CPU module operation continues, and a WAIT status is established when the transition<br>condition is satisfied. The WAIT status continues until the START destination block is<br>deactivated.<br>• A step transition occurs when the START destination block is deactivated, and that block is<br>then reactivated.<br>• If a transition WAIT occurs, the previous step is deactivated, the output is switched OFF,<br>and the operation output will not be executed.||

- When a START request is issued to the block that is already active by execution of the following, the START

request is ignored and the processing of the SFC program is continued as is.

Block START instruction (SET BLm) of SFC control instructions

ON of Block START/END bit of SFC information devices

- For the following CPU modules, the operation mode at double block START cannot be set. The operation

mode at double block START is limited to the "WAIT" mode.

Basic model QCPU

Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCP

Universal model QCPU whose serial number (first five digits) is "12051" or earlier

L02(S)CPU, L02(S)CPU-P

LCPU whose serial number (first five digits) is "15101" or earlier

- When changing a setting for the operation mode at double block START, write both SFC programs and

parameters to PLC. If both SFC programs and parameters are not written, the changed setting content may

not be reflected.

4 SFC PROGRAM CONFIGURATION
###### 4.7 SFC Operation Mode Setting 129

<!-- page: 132 -->
###### **Operation mode at transition to active step (double step START)**

This mode setting designates the operation mode which is to be effective when a follow-up function such as an operation

HOLD step (with transition check) is used to execute a transition to a step which is already active.

**Settings and corresponding operations**

For a transition to an active step, set any of STOP, WAIT and TRANSFER in the "block parameter" of the FC setting dialog

box in the Tools menu.

The operations resulting from these settings are shown below.

|Setting|Operation|Remarks|
|---|---|---|
|STOP|• A CPU module operation error (BLOCK EXE.ERROR) occurs, and CPU module<br>operation is stopped.<br>• All "Y" outputs switch OFF.|A step range can be designated for the<br>STOP setting.|
|WAIT|• CPU module operation continues, and a WAIT status is established when the<br>transition condition is satisfied. The WAIT status continues until the START<br>destination step is deactivated.<br>• If a transition WAIT occurs, the previous step is deactivated, the output is switched<br>OFF, and the operation output will not be executed.|A step range can be designated for the<br>WAIT setting.|
|TRANSFER<br>(default)|• CPU module operation continues, the transition occurs, and the previous step is<br>deactivated and absorbed by the transition destination step.||

**Transition to HOLD step by double START**

The following table shows the transition procedure for transitions to coil HOLD steps, operation HOLD steps (with transition

check), and operation HOLD steps (without transition check) which occur when the double START condition is satisfied.

These transitions occur without regard to the settings described at item (1) above.

|Setting|Operation|Remarks|
|---|---|---|
|STOP<br>WAIT<br>TRANSFER (default)|• The TRANSFER setting applies to all operations, regardless of the setting.<br>• At coil HOLD steps<br>The operation output is restarted, and a transition condition check begins.<br>The PLS instruction for which the input conditions have already been established is<br>non-executable until the input conditions are turned on again.<br>• At operation HOLD steps (without transition check)<br>A transition condition check begins.<br>• At operation HOLD steps (with transition check)<br>Operation continues as is.|Following the double START, execution of<br>all subsequent steps where transition<br>conditions are satisfied will occur according<br>to the step attributes.|

4 SFC PROGRAM CONFIGURATION
###### 130 4.7 SFC Operation Mode Setting

<!-- page: 133 -->
**Operation at double START**

- **When transition destination is serial transition**
- When setting is "STOP": If the transition destination is active, an error occurs and the processing of the CPU module stops.

- When setting is "WAIT": Execution waits until the transition destination step becomes inactive. When the transition

destination step becomes inactive, a transition is executed and the transition destination step becomes active. In a WAIT

status, the previous step is deactivated.

- When setting is "TRANSFER": A transition is executed and the previous step becomes inactive.

4 SFC PROGRAM CONFIGURATION
###### 4.7 SFC Operation Mode Setting 131

###### **4**

<!-- page: 134 -->
- **When transition destination is parallel branch**
   - When setting is "STOP": If any one of the transition destinations of the parallel branch is active, an error occurs and the

processing of the CPU module stops.

   - When setting is "WAIT": Execution waits until all the transition destination steps of the parallel branch become inactive.

When the transition destination steps all become inactive, a transition is executed and all the first steps of the parallel

branch become active. In a WAIT status, the previous step is deactivated.

   - When setting is "TRANSFER": When any one of the transition destination steps of the parallel branch is active, a transition

is executed and the previous step becomes inactive.

               - When the transition destination steps are all inactive, normal transition processing is performed and all the

transition destination steps become active.

               - The operation mode for transition to active step (at step double START) applies to a transition to be

executed when a transition condition is satisfied or to a forced transition set using the transition control

instruction (SET TRn) of the SFC control instructions. When the step control instruction (SET Sn) of the

SFC control instructions is used to issue a START request to the step that is already active, the request is

ignored and the processing continues.

               - For the Basic model QCPU, Universal model QCPU, and LCPU, setting of the transition to active step (at

step double START) is not allowed. The transition to active step (at step double start) is fixed to "Transition"

or them.

4 SFC PROGRAM CONFIGURATION
###### 132 4.7 SFC Operation Mode Setting

<!-- page: 135 -->
## **4.8 SFC Comment Readout Instruction**

SFC comment readout instruction can read comments of steps being activated in the specified blocks or those of the

transition condition associated with active steps.

The instructions to read SFC comment are listed below.

4 SFC PROGRAM CONFIGURATION
###### 4.8 SFC Comment Readout Instruction 133

###### **4**

<!-- page: 136 -->
###### **SFC comment readout instruction (S(P). SFCSCOMR)**

|QCPU|||||LCPU|QnA|Q4AR|
|---|---|---|---|---|---|---|---|
|**Programmable controller CPU**|||**Process CPU**|**Redundant**<br>**CPU**||||
|**Basic**|**High Performance**|**Universal**||||||
||*1|*3|*2||*4|||

*1 The serial number (first five digits) shall be 07012 or later.
*2 The serial number (first five digits) shall be 07032 or later.
*3 The serial number (first five digits) shall be 12052 or later except for the Q00U(J)/Q01U/Q02UCPU.
*4 The serial number (first five digits) shall be 15102 or later except for the L02(S)CPU(-P).

||Usable Devices|||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|
||**Internal device**<br>**(System, User)**||**File Register R**||**Link Direct J****\**||**Intelligent**<br>**Function**<br>**Module**<br>**U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**<br>**BLm\Sn**|**Others**|
||**Bit**|**Word**|**Bit**|**Word**|**Bit**|**Word**||||||
|n1||||||||||||
|(d1)||*6||||||||||
|n2||||||||||||
|n3||||||||||||
|(d2)|*6||*5|||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|n1|BIN16|||||||
|(d1)||||||||
|n2||||||||
|n3||||||||
|(d2)|Bit|||||||

*5 This item cannot be set when "Use the same file name as the program" has been selected in "File Register" in the PLC File tab of the
PLC parameter dialog box.
*6 Local device cannot be used.

**Set Data**

|Set Data|Meaning|Range|
|---|---|---|
|n1|Indicates block No. of an SFC program that read comments or device number where block No. is stored.|0 to 319|
|(d1)|Indicates the first number of device that stores comment read.*3||
|n2|Indicates the device number where the number of comments to read or the number of comments is stored.|0 to 256*1|
|n3|Indicates the number of comments to read in a single scan or device number where the number of comments is<br>stored.|0 to 256*2|
|(d2)|Indicates a device that turns ON for 1 scan at completion of the instruction.||

*1 when specifying 0, it is processed as 256.
*2 when specifying 0, it is processed as 1.

4 SFC PROGRAM CONFIGURATION
###### 134 4.8 SFC Comment Readout Instruction

<!-- page: 137 -->
*3 Comments to be read are stored as follows.

###### **4**

|Area name|Data to be stored|
|---|---|
|Total number of steps|• 0000H is stored at S(P). SFCSCOMR instruction, and the total number of steps are stored at completion of<br>comment readout.|
|Number of steps that have read<br>comments (N)|• 0000H is stored at S(P). SFCSCOMR instruction, and the total number of steps that have actually read<br>comments are stored.|
|Step No.<br>|• Active step No. that has read comment is stored.<br>|
|Comment|• Comments that have been read are stored.<br>• Comment area is fixed by a maximum of 32 characters.<br>• In case the word length to be set for 1 comment*4 at the comment range setting is set by 32 or less, 0000H is<br>stored to the area after the number of characters for 1 comment.|
|End of comment|• 0000H is stored.|
|Empty|• Not used area (0000H is stored.)|

*4 The number of characters for each comment in the comment range setting is set in the programming tool.
For details, refer to the manual for the programming tool.

With S(P) .SFCSCOMR instruction, the points calculated by the following formula are occupied from the device No. specified

at (d1).

(Points to be used for storing a comment) = 2 + 20  (number of comment to read (n2))

For (d1), make sure to set device No. that can store the above points successively.

4 SFC PROGRAM CONFIGURATION
###### 4.8 SFC Comment Readout Instruction 135

<!-- page: 138 -->
**Functions**

    - This function reads step comments being activated in the SFC block specified at n1, by the number of comment specified at

n2, and stores those to the device number of after specified at (d1).

    - Executing S(P).SFCSCOMR instruction, SM735 of the special relay (SFC comment readout instruction executing flag)

turns ON. Confirms whether or not S(P).SFCSCOMR instruction is executed by SM735.

    - In case comments are not set into active steps, "2DH()" is stored to the comment area (word length of 32 characters).

    - Read comments are stored in ascending order of the step No.

    - Comments are read from the comment file specified when S(P). SFCSCOMR instruction is executed.

    - Comments to be read with S(P). SFCSCOMR instruction are those of steps [*1] being activated when executing

S(P).SFCSCOMR instruction.

*1 As steps retaining coil outputs are not active steps, reading comments is not enabled.

4 SFC PROGRAM CONFIGURATION
###### 136 4.8 SFC Comment Readout Instruction

<!-- page: 139 -->
- Reading comment is performed at END processing for a scan that has executed S(P).SFCSCOMR instruction. With per

END processing, this function reads the number of comments specified at the number of comments in a single 1 scan (n3).

Comments that are not read in per END processing are followed to the next scan. Reading comments for active steps

(maximum: the number specified at n2) is completed, the device specified at (d2) turns ON for 1 scan.

For the Universal model QCPU and LCPU, when the standard ROM is selected in corresponding memory in

"Comment File Used in a Command" in the PLC File tab of the PLC parameter dialog box, the number of

comments read at END processing is determined by the system.

- The operation when a command of S(P).SFCSCOMR instruction is in ON status at S(P).SFCSCOMR instruction execution

completed is as follows.

S.SFCSCOMR instruction re-executes when a command for S.SFCSCOMR instruction is in ON status.

4 SFC PROGRAM CONFIGURATION
###### 4.8 SFC Comment Readout Instruction 137

###### **4**

<!-- page: 140 -->
Even if a command for SP.SFCSCOMR instruction turns ON, SP.SFCSCOMR instruction is not executed.

    - For the comment files to be used with S(P).SFCSCOMR, set them in the PLC File tab of the PLC parameter dialog box or

at "file set instruction (QCDSET(P)) for comments". Executing S(P). SFCSCOMR without setting the comment file to use, 0

is stored to "the total number of steps ((d1) +0)" and "the number of steps that have read comments ((d1) +1)" At this time,

the device specified in (d2) turns ON for 1 scan. When the comment file setting is configured in the PLC File tab of the PLC

parameter dialog box but the file does not exist at power-on or reset, "FILE SET ERROR" (error code: 2400) will occur.

    - The following table lists the availability of reading comments stored in the memories by the S(P).SFCSCOMR instruction.

 Readable,  Not readable

|Memory type|Availability of reading comments|
|---|---|
|SRAM card (drive 1)||
|Flash card (drive 2)||
|Standard ROM (drive 4)||
|ATA card|*2|
|SD memory card|*2|

*2 If the S(P).SFCSCOMR instruction is executed to the ATA card or SD memory card where the comments are stored, an operation error
(error code: 4130) occurs.
    - While SFC program is not executed, reading comments is not performed even if executing S(P).SFCSCOMR instruction.

Executing S(P).SFCSCOMR instruction at a status without SFC program being executed, 0 is stored to "the total number of

steps ((d1) +0)" and "the number of steps that have read comments ((d1) +1)". At this time, the device specified in (d2)

turns ON for 1 scan.

    - With S(P). SFCSCOMR instruction, comments for the normal SFC program can be read. Comments of a SFC program to

control program execution are not read. Executing S(P).SFCSCOMR instruction specifying a SFC program for program

execution control, 0 is stored to "the total number of transit conditions ((d1) +0)" and "the number of steps that have read

comments ((d1) +1)". At this time, the device specified in (d2) turns ON for 1 scan.

    - S(P).SFCSCOMR instruction cannot be executed simultaneously with S(P).SFCSCOMR instruction or S(P).SFCTCOMR

instruction. Executing S(P).SFCSOMR, and if S(P).SFCSCOMR instruction or S(P).SFCTCOMR instruction is executed

before reading comments completed, the 2nd instruction will be de-activated.

    - When the S(P).SFCSCOMR instruction is attempted to be executed while SM721 is on, the instruction will not be executed.

However, when the execution condition is met, the instruction will be executed in the next scan. SM721 turns on in the

following operations:

**Function**

The S(P).SFCSCOMR instruction or the S(P).SFCTCOMR instruction is executed.

The COMRD(P), S(P).FWRITE, S(P).FREAD, or SP.DEVST instruction is executed.

A file in the ATA card, SD memory card, or standard ROM is accessed by the read from PLC or write to PLC function, or by other file access operations. [*3]

*3 Effective only with the Universal model QCPU and LCPU.
    - For the Universal model QCPU and LCPU, when the S(P).SFCSCOMR instruction is attempted to be executed while online

change (inactive block) is executed to the SFC block of comment read target, the instruction will not be executed. However,

when the execution condition is met, the S(P).SFCSCOMR instruction will be executed in the next scan.

4 SFC PROGRAM CONFIGURATION
###### 138 4.8 SFC Comment Readout Instruction

<!-- page: 141 -->
**Precautions**

- Make sure to use comments to be read with S(P).SFCSCOMR after the device specified at (d2) turns ON. Comments to be

read before the device specified at (d2) turns ON become an indefinite value.

- If the number of steps is larger than that of comments (n3) read in a single scan, the active step comments are divided into

the number to be read in a single scan. Counting the total number of steps is also performed with the same comment

number (n3) for 1 scan. In case transition conditions are remained without being counted when reading comments

completed, the counting will be continued for the remained. Because of this, the number of scans calculated in the following

formula is required. (Comments to be actually stored are the same points stored in ((d1)+1)

*: It becomes a round-up below the decimal point.

- Execute "batch write of SFC program in RUN status", "online change (inactive block)", or "write of comment file in RUN

status" while the S(P).SFCSCOMR instruction is not executed. Also, execute the S(P).SFCSCOMR instruction while these

operations are not executed.

**Operation Errors**

|Error code|Description|
|---|---|
|2410|When a comment file specified at execution of S(P).SFCSCOMR instruction does not existed|
|4100|• When SFC block No. specified at n1 is other than 0 to 319<br>• When the number of readout comment specified at n2 is other than 0 to 256<br>• When the number of readout comments in a single scan specified at n3 is other than 0 to 256|
|4101|When the number of readout comments specified at n2 exceeds the device range of D1|
|4130|When the S(P).SFCSCOMR instruction is executed to the comment file in the ATA card or SD memory card|

**Program Example**

- This program reads 2 comments being activated at the SFC block No.1 when X1 is turned ON, and stores those to the

storage device after D0. (The number of comment to be read in a single scan is also set in 2.) An interlock ladder to execute

"batch write of SFC program in RUN status", "online change (inactive block)", and "write of comment file in RUN status" is

included in the following program.

- Procedure for "batch writes of SFC program in RUN status", "online change (inactive block)", or "write of comment file in

RUN status"
_**1.**_ Turns ON the X0 (write execution command in RUN status).
_**2.**_ M0 (write enable flag in RUN status) is turned ON when SP.SFCSCOMR instruction is deactivated.
_**3.**_ Turns OFF the X0 (write execution command in RUN status).
_**4.**_ Performs "batch write of SFC program in RUN status", "online change (inactive block)", or "write of comment file in RUN

status".
_**5.**_ Turns OFF the M0 (write enable flag in RUN status) in the device test of the programming tool.
_**6.**_ SP.SFCTCOMR instruction is executed again when M0 (write enable flag in RUN status) is turned OFF.

4 SFC PROGRAM CONFIGURATION
###### 4.8 SFC Comment Readout Instruction 139

###### **4**

<!-- page: 142 -->
###### **SFC transition comment readout instruction (S(P). SFCTCOMR)**

|QCPU|||||LCPU|QnA|Q4AR|
|---|---|---|---|---|---|---|---|
|**Programmable controller CPU**|||**Process CPU**|**Redundant**<br>**CPU**||||
|**Basic**|**High Performance**|**Universal**||||||
||*1|*3|*2||*4|||

*1 The serial number (first five digits) shall be 07012 or later.
*2 The serial number (first five digits) shall be 07032 or later.
*3 The serial number (first five digits) shall be 12052 or later except for the Q00U(J)/Q01U/Q02UCPU.
*4 The serial number (first five digits) shall be 15102 or later except for the L02(S)CPU(-P).

||Usable Devices|||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|
||**Internal device**<br>**(System, User)**||**File Register R**||**Link Direct J****\**||**Intelligent**<br>**Function**<br>**Module**<br>**U****\G**|**Index Z**|**Constant**<br>**K, H**|**Expansion**<br>**SFC**<br>**BLm\Sn**|**Others**|
||**Bit**|**Word**|**Bit**|**Word**|**Bit**|**Word**||||||
|n1||||||||||||
|(d1)||*6||||||||||
|n2||||||||||||
|n3||||||||||||
|(d2)|*6||*5|||||||||

||Data Type|Programs Using Instructions|||Execution Site|||
|---|---|---|---|---|---|---|---|
||**Data Type**|**Sequence**<br>**Program**|**SFC Program**||**Block**|**Step**|**Transition**<br>**Condition**|
||**Data Type**|**Sequence**<br>**Program**|**Step**|**Transition**<br>**Condition**||||
|n1|BIN16|||||||
|(d1)||||||||
|n2||||||||
|n3||||||||
|(d2)|Bit|||||||

*5 This item cannot be set when "Use the same file name as the program" has been selected in "File Register" in the PLC File tab of the
PLC parameter dialog box.
*6 Local device cannot be used.

**Set Data**

|Set Data|Meaning|Range|
|---|---|---|
|n1|Indicates block No. of an SFC program that read comments or device number where block No. is stored.|0 to 319|
|(d1)|Indicates the first number of device that stores comment read.*3||
|n2|Indicates the device number where the number of comments to read or the number of comments is stored.|0 to 256*1|
|n3|Indicates the number of comments to read in a single scan or device number where the number of comments is<br>stored.|0 to 256*2|
|(d2)|Indicates a device that turns ON for 1 scan at completion of the instruction.||

*1 when specifying 0, it is processed as 256.
*2 when specifying 0, it is processed as 1.

4 SFC PROGRAM CONFIGURATION
###### 140 4.8 SFC Comment Readout Instruction

<!-- page: 143 -->
*3 Comments to be read are stored as follows.

###### **4**

|Area name|Data to be stored|
|---|---|
|Total number of transition conditions|• 0000H is stored at S(P).SFCTCOMR instruction, and the total number of transition conditions associated with the<br>steps activated when reading comments completed are stored. (Maximum of up to 256 detected)|
|Number of transition conditions that have<br>read comments (N)|• 0000H is stored at S(P).SFCTCOMR instruction, and the total number of transition condition associated with the<br>active steps that have actually when reading comments completed are stored.|
|Step No.|• Transition condition step No. that has read comment is stored.|
|Transition condition No.|• Transition condition No. that has read comment is stored.|
|Comment|• Comments that have been read are stored.<br>• Comment area is fixed by a maximum of 32 characters.<br>•  In case the word length to be set for 1 comment*4 at the comment range setting is set by 32 or less, 0000H is<br>stored to the area after the number of characters for 1 comment.|
|End of comment|• 0000H is stored.|
|Empty|• Not used area (0000H is stored.)|

*4 The number of characters for each comment in the comment range setting is set in the programming tool.
For details, refer to the manual for the programming tool.

With S(P) .SFCTCOMR instruction, the points calculated by the following formula are occupied from the device No. specified

at (d1).

(Points to be used for storing a comment) = 2 + 20  (number of comment to read (n2))

For (d1), make sure to set device No. that can store the above points successively.

4 SFC PROGRAM CONFIGURATION
###### 4.8 SFC Comment Readout Instruction 141

<!-- page: 144 -->
**Functions**

    - This function reads comments of the transition condition [*1] associated with steps activated in the SFC block specified at n1

with the number of comments specified at n2, and stores those to the device number of after specified at (d1).

*1 Transition condition associated with active steps is shown below.
    - Serial transition is a transition condition for right under a step.

    - Selection branching is a transition condition for all branches. Comment of transition condition is read from left to right in the

SFC diagram.

    - Parallel coupling is a transition condition for after parallel coupling. Comments are read only when steps with parallel
coupled are all activated Step No. described at the most right edge is stored for transit condition to be read.

: Indicates a transition condition associated with to steps.

4 SFC PROGRAM CONFIGURATION
###### 142 4.8 SFC Comment Readout Instruction

<!-- page: 145 -->
- Executing S(P).SFCTCOMR instruction, SM735 of the special relay (SFC comment readout instruction executing flag)

turns ON. Confirms whether or not S(P).SFCTCOMR instruction is executed by SM735.

- In case comments are not set into active steps, "2DH()" is stored to the comment area (word length of 32 characters).

- Read comments are stored in ascending order of the step No.

- Comments are read from the comment file specified when S(P).SFCTCOMR is executed.

- Comments to read with S(P).SFCTCOMR, comments of transition condition associated with active steps of [*2] with when

S(P).SFCTCOMR instruction is executed. Because of this, step comments to be activated after S(P).SFCTCOMR

execution can not be read.

*2 As coil retention step at a status of retaining coil output or operation retention step retaining operation condition (without transition
check) is not active step, a comment cannot be read.
- Reading comment is performed at END processing for a scan that has executed S(P).SFCTCOMR instruction. The number

of comments specified at n3 is read per END processing. Comments that are not read per END processing are followed to

the next END processing. Reading comments for transition conditions (maximum: the number specified at n2) associated

with active steps is completed, the device specified at (d2) turns ON for 1 scan.

For the Universal model QCPU, when the standard ROM is selected in "Corresponding Memory" in

"Comment File Used in a Command" in the PLC File tab of the PLC parameter dialog box, the number of

comments read at END processing is determined by the system.

4 SFC PROGRAM CONFIGURATION
###### 4.8 SFC Comment Readout Instruction 143

###### **4**

<!-- page: 146 -->
- The operation when a command of S(P).SFCTCOMR instruction is in ON status at S(P).SFCTCOMR instruction execution

completed is as follows.

S.SFCTCOMR instruction re-executes when a command for S.SFCTCOMR instruction is in ON status.

Even if a command for SP.SFCTCOMR instruction turns ON, SP.SFCTCOMR instruction is not executed.

    - For the comment files to be used with S(P).SFCTCOMR, set them in the PLC File tab of the PLC parameter dialog box or

at "file set instruction (QCDSET(P)) for comments". Executing S(P).SFCTCOMR without setting of comment file to use, 0 is

stored to "the total number of transition conditions ((d1) +0)" and "the number of transit condition that have read

comments((d1) +1)". At this time, the device specified in (d2) turns ON for 1 scan. When the comment file setting is

configured in the PLC File tab of the PLC parameter dialog box but the file does not exist at power-on or reset, "FILE SET

ERROR" (error code: 2400) will occur.

    - The following table lists the availability of reading comments stored in the memories by the S(P).SFCTCOMR instruction.

 Readable,  Not readable

*3 If the S(P).SFCSCOMR instruction is executed to the ATA card or SD memory card where the comments are stored, an operation error
(error code: 4130) occurs.

4 SFC PROGRAM CONFIGURATION
###### 144 4.8 SFC Comment Readout Instruction

<!-- page: 147 -->
- While SFC program is not executed, reading comments is not performed even if executing S(P).SFCTCOMR instruction.

Executing S(P).SFCTCOMR at a status of SFC program not being activated, 0 is stored to "total number of transition

conditions ((d1) +0)" and "the number of transition condition that have read comments ((d1) +1)". At this time, the device

specified in (d2) turns ON for 1 scan.

- With S(P). SFCTCOMR instruction, comments for the normal SFC program can be read. Comments of a SFC program to

control program execution are not read. Executing S(P). SFCTCOMR instruction specifying the SFC program to control

execution, 0 is stored to "the total number of transit conditions ((d1) + 0)" and "the number of transient conditions ((d1) +1)

". At this time, the device specified in (d2) turns ON for 1 scan.

- S(P).SFCTCOMR instruction cannot be executed simultaneously with S(P).SFCTCOMR instruction or S(P).SFCTCOMR

instruction. Executing S(P).SFCTOMR, and if S(P).SFCSCOMR instruction or S(P).SFCTCOMR instruction is executed

before reading comments completed, the 2nd instruction will be de-activated.

- When the S(P).SFCTCOMR instruction is attempted to be executed while SM721 is on, the instruction will not be executed.

However, when the execution condition is met, the instruction will be executed in the next scan. SM721 turns on in the

following operations:

**Function**

The S(P).SFCSCOMR instruction or the S(P).SFCTCOMR instruction is executed.

The COMRD(P), S(P).FWRITE, S(P).FREAD, or SP.DEVST instruction is executed.

A file in the ATA card, SD memory card, or standard ROM is accessed by the read from PLC or write to PLC function, or by other file access operations. [*4]

*4 Effective only with the Universal model QCPU and LCPU.
- For the Universal model QCPU, when the S(P).SFCTCOMR instruction is attempted to be executed while online change

(inactive block) is executed to the SFC block of comment read target, the instruction will not be executed. However, when

the execution condition is met, the instruction will be executed in the next scan.

**Precautions**

- Make sure to use comments to be read with S(P).SFCTCOMR after the device specified at (d2) turns ON. Comments to be

read before the device specified at (d2) turns ON become an indefinite value.

- If the number of transition conditions associated with active steps is larger than that of comments to be read in a single (n3),

the active step comments are divided into the number to be read in a single scan. Counting the total number of steps is also

performed with the same comment number (n3) for 1 scan. In case transition conditions are remained without being

counted when reading comments completed, the counting will be continued for the remained. Because of this, the number

of scans calculated in the following formula is required. (Comments to be actually stored are the same points stored in (d1)

+1)

*: It becomes a round-up below the decimal point.

- Execute "batch write of SFC program in RUN status", "online change (inactive block)", or "write of comment file in RUN

status" while the S(P).SFCTCOMR instruction is not executed. Also, execute the S(P).SFCTCOMR instruction while these

operations are not executed.

**Operation Errors**

|Error code|Description|
|---|---|
|2410|When a comment file specified at execution of S(P).SFCSCOMR instruction does not existed|
|4100|• When SFC block No. specified at n1 is other than 0 to 319<br>• When the number of readout comment specified at n2 is other than 0 to 256<br>• When the number of readout comments in a single scan specified at n3 is other than 0 to 256|
|4101|When the number of readout comments specified at n2 exceeds the device range of D1|
|4130|When the S(P).SFCSCOMR instruction is executed to the comment file in the ATA card or SD memory card|

4 SFC PROGRAM CONFIGURATION
###### 4.8 SFC Comment Readout Instruction 145

###### **4**

<!-- page: 148 -->
**Program Example**

    - This program reads 2 comments associated with steps being activated at the SFC block No.1 when X1 is turned ON, and

stores those to the storage device after D0. (The number of comment to be read in a single scan is also set in 2.) An

interlock ladder to execute "batch write of SFC program in RUN status", "online change (inactive block)", and "write of

comment file in RUN status" is included in the following program.

    - Procedure for "batch writes of SFC program in RUN status", "online change (inactive block)", or "write of comment file in

RUN status"
_**1.**_ Turns ON the X0 (write execution command in RUN status).
_**2.**_ M0 (write enable flag in RUN status) is turned ON when SP.SFCTCOMR instruction is deactivated.
_**3.**_ Turns OFF the X0 (write execution command in RUN status).
_**4.**_ Performs "batch write of SFC program in RUN status", "online change (inactive block)", or "write of comment file in RUN

status".
_**5.**_ Turns OFF the M0 (write enable flag in RUN status) in the device test of the programming tool.
_**6.**_ SP.SFCTCOMR instruction is executed again when M0 (write enable flag in RUN status) is turned OFF.

4 SFC PROGRAM CONFIGURATION
###### 146 4.8 SFC Comment Readout Instruction

<!-- page: 149 -->
#### **SFC PROGRAM PROCESSING SEQUENCE**
# **5**

This chapter describes the processing sequence of the SFC programs.
## **5.1 Whole Program Processing of Basic Model QCPU**

This section describes the program processing of the Basic model QCPU. Since this manual describes only the outline, refer

to the QCPU User's Manual (Function Explanation, Programming Fundamentals) for details.

###### **Whole program processing sequence**

The Basic model QCPU can create and execute two programs, "sequence program" and "SFC program", in the program

memory. (Two sequence programs or two SFC programs cannot be created. A SFC program for program execution

management cannot be created either.)

- The execution types of the sequence program and SFC program are fixed to the "scan execution type". (The execution

types of the sequence program and SFC program are fixed.)

- The Basic model QCPU executes the SFC program after execution of the sequence program. (The execution order of the

sequence program and SFC program is fixed.)

- The file name of the sequence program is fixed to "MAIN". Also, the file name of the SFC program is fixed to "MAIN-SFC".

When both the "sequence program" and "SFC program" exist in the program memory, both programs are

executed. Delete the programs, which will not be executed, from the program memory. When ROM operation

is performed, delete the programs, which will not be executed, from the standard ROM.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 5.1 Whole Program Processing of Basic Model QCPU 147

###### **5**

<!-- page: 150 -->
## **5.2 QCPU (except Basic model QCPU), LCPU,**
##### **QnACPU**

This section describes the whole program processing of the High Performance model QCPU, Process CPU, Redundant CPU,

Universal model QCPU, LCPU, and QnACPU. Since this manual describes only the outline, refer to the QCPU User's Manual

(Function Explanation, Programming Fundamentals) for details.

###### **Whole program processing sequence**

The High Performance model QCPU, Process CPU, Redundant CPU, Universal model QCPU, LCPU, and QnACPU can

store multiple programs in the program memory as files, and can execute multiple files concurrently or the specified file only.

The whole operation image is as shown below.

|No.|Execution Type|Description|SFC Compatibility|
|---|---|---|---|
||Initial execution type program (Initial)|• Executed only in one scan when the<br>programmable controller is powered ON or the<br>CPU module is switched from STOP to RUN.<br>• After that switches to a stand-by program.||
||Scan execution type program (Scan)|Program executed every scan.|Max. 124 programs (changes depending on the CPU<br>module type)<br>SFC program: Max. 2 programs*2<br>• Normal SFC program: 1 program<br>• SFC program for program execution management:<br>1 program*3|
||Low speed execution type program<br>(Low speed)|Program executed in the extra time of the constant<br>scan time, or program executed only during preset<br>time.||

5 SFC PROGRAM PROCESSING SEQUENCE
###### 148 5.2 QCPU (except Basic model QCPU), LCPU, QnACPU

<!-- page: 151 -->
Max. 124 programs (changes depending on the CPU
module type)
SFC program

 - Normal SFC program: Multiple programs can be set

 - SFC program for program execution management:
Cannot be set

|Execution Type|Description|
|---|---|
|Stand-by type program (wait)|• Programs such as a subroutine program and<br>interrupt program.<br>• Started by the program START instruction for<br>execution.|
|Fixed scan execution type program<br>(Fixed scan)|Program executed in a fixed cycle.|

*1 The low-speed execution type program execution is not available for the Redundant CPU, Universal model QCPU, and LCPU.
*2 Only one program is allowed for the Universal model QCPU and LCPU.
*3 The Universal model QCPU and LCPU do not support SFC programs for program execution management.

           - When the SFC program set as a stand-by type program is to be started, the SFC program in execution must

be switched to a stand-by type program before it is started. Refer to Page 150 Execution type designation

by instructions for the method of switching between the scan execution type program and stand-by type

program.

           - Specify the execution type of each program file in "Program" of the PLC parameter dialog box.

           - In the "Program" of the PLC parameter dialog box, set the normal SFC program to the number higher than

that of the SFC program for program execution management. If the normal SFC program is set to the

number lower than that of the SFC program for program execution management, an error may occur when

the SFC program set as a stand-by type program is started.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 5.2 QCPU (except Basic model QCPU), LCPU, QnACPU 149

###### **5**

<!-- page: 152 -->
###### **Execution type designation by instructions**

The "execution designation by instruction" function enables the execution type set in the program setting of the PLC

parameter dialog box to be changed by the instruction. This function can be applied to normal SFC programs only.

(Inapplicable to the SFC programs for program execution management.)

**Instructions and corresponding operations**

The following shows instructions and corresponding operations.

: Compatible, : Incompatible

The following conditions will result in an operation error:

           - When the specified program does not exist. (error No. 2410).

           - When the PSTOP or PLOW instruction is executed (error No. 2412)

               - When an scan execution type SFC program already exists when changing another SFC program to a scan

execution type using the PSCAN instruction. (error No.2504)

               - The scan execution status of the specified SFC program can be checked using the PCHK instruction. (For

the Basic model QCPU, Universal model QCPU, and LCPU, the PCHK instruction is not available.) For

details on the PCHK instruction, refer to the Programming Manual (Common Instructions) for the CPU

module used.

**Instruction format**

The following shows how to create an instruction.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 150 5.2 QCPU (except Basic model QCPU), LCPU, QnACPU

<!-- page: 153 -->
**Processing time required to switch SFC program from WAIT status to scan status**

The processing time required to switch an SFC program from a WAIT status to a scan status is shown below. Although the

scanning time is extended by the amount of the processing time, this will not result in a watch dog timer error detection. No

system processing time is required when switching from a scan status to a WAIT status.

Switching time = (number of created programs  Km) + (number of created steps  Kn) + (SFC program capacity  Kp)

**Con-**
**stant**

**Q10UDHCPU,**
**Q13UDHCPU,**
**Q20UDHCPU,**
**Q26UDHCPU,**
**Q10UDEHCPU,**
**Q13UDEHCPU,**
**Q20UDEHCPU,**
**Q26UDEHCPU,**
**Q50UDEHCPU,**
**Q100UDEHCPU**

###### **5**

|High Performance<br>Model QCPU||Process<br>CPU|Redundant<br>CPU|||||
|---|---|---|---|---|---|---|---|
|**Q02CPU**|**QnHCPU**|**QnPHCPU**|**QnPRHCPU**|**Q00UJCPU,**<br>**Q00UCPU,**<br>**Q01UCPU**|**Q02UCPU**|**Q03UDCPU,**<br>**Q03UDECPU**|**Q04UDHCPU,**<br>**Q06UDHCPU,**<br>**Q04UDEHCPU,**<br>**Q06UDEHCPU**|
|451.9s|194.7s|||11.8s|11.2s|10.6s|4.4s|
|19.1s|8.2s|||3.8s|3.6s|0.7s|0.5s|
|6.2s|2.7s|||0.9s|0.8s||0.7s|
|||||8893.5s|8470s|13970s|8070s|

|Constant|Universal model QCPU||LCPU||||
|---|---|---|---|---|---|---|
|**Constant**|**Q03UDVCPU**|**Q04UDVCPU, Q04UDPVCPU,**<br>**Q06UDVCPU, Q06UDPVCPU,**<br>**Q13UDVCPU, Q13UDPVCPU,**<br>**Q26UDVCPU, Q26UDPVCPU**|**L02SCPU,**<br>**L02SCPU-P**|**L02CPU,**<br>**L02CPU-P**|**L06CPU,**<br>**L06CPU-P**|**L26CPU,**<br>**L26CPU-P,**<br>**L26CPU-BT,**<br>**L26CPU-PBT**|
|Km|9.6s|6.3s|11.8s|11.6s|4.4s|7.3s|
|Kn|0.6s|1.0s|3.8s|2.8s|0.5s|1.1s|
|Kp|0.7s|0.6s|0.9s|0.8s|0.7s||
|Kq|8920s|5400s|8893.5s|8460.0s|8070.0s|8100.0s|

5 SFC PROGRAM PROCESSING SEQUENCE
###### 5.2 QCPU (except Basic model QCPU), LCPU, QnACPU 151

<!-- page: 154 -->
###### **SFC program for program execution management**

This SFC program can be used to manage the program execution sequence when multiple program file switching is required.

In addition to a normal SFC program, only one block can be created and executed for a single file of an SFC program for

program execution management.

**How to create SFC program for program execution management**

This section describes how to create SFC program for program execution management.

  - **Number of files and blocks**
In addition to a normal SFC program, only one file of an SFC program for program execution management can be created as

a scan execution type program. Only one block of the SFC program for program execution management can be created.

  - **Usable instructions**
The SFC diagram symbols (except the block START steps) and steps that can be used in an SFC program and the sequence

instructions that can be used in transition conditions can all be used.

If block start steps are described, a "BLOCK EXE. ERROR" error (error No. 4621) will occur during SFC

program execution and the CPU module will stop the execution.

**Execution procedure**

The program is started automatically when registered as a scan execution type program. At end step processing, the initial

step is reactivated and processing is repeated.

               - Use the peripheral device to select between the SFC program for program execution management and the

normal SFC program. For details regarding the setting procedure, refer to the GX Developer Operating

Manual (SFC).

               - Periodic execution block settings cannot be defined the SFC programs for program execution control. If a

SFC program for program execution control is set in a periodic execution block, the execution of the SFC

program will not be performed.

               - The Basic model QCPU, Universal model QCPU, and LCPU do not support SFC programs for program

execution management.

               - The SFC program for program execution management cannot be set as a stand-by type program. In

addition, execution designation by POFF or PSCAN instruction cannot be applied to the program.

          - The SFC control instructions cannot be executed for the SFC program for program execution management.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 152 5.2 QCPU (except Basic model QCPU), LCPU, QnACPU

<!-- page: 155 -->
**Example of program execution management SFC programs**

SFC1, SFC2 and SFC3 are assumed to be SFC program files and SQ is assumed to be a program file for a program other

than an SFC program.

The processing sequence when transition condition t4 is satisfied is the same as that shown above except for

a different "product type".

5 SFC PROGRAM PROCESSING SEQUENCE
###### 5.2 QCPU (except Basic model QCPU), LCPU, QnACPU 153

###### **5**

<!-- page: 156 -->
## **5.3 SFC Program Processing Sequence**

This section describes the SFC program processing sequence.

###### **SFC program execution**

The SFC program is executed once per scan.

**Basic model QCPU**

The Basic model QCPU executes a sequence program and then executes a SFC program. The program execution status is

shown below under the following condition.

[Condition]

    - SFC program: Set to Auto START ON

[Program execution]

5 SFC PROGRAM PROCESSING SEQUENCE
###### 154 5.3 SFC Program Processing Sequence

<!-- page: 157 -->
**QCPU (except Basic model QCPU), LCPU, QnACPU**

The High Performance model QCPU, Process CPU, Redundant CPU, Universal model QCPU, LCPU, and QnACPU can

store multiple programs in the program memory and execute them. (Scan execution is enabled for two SFC programs (one

SFC program for program execution management and one normal SFC program). [*1] Multiple programs are executed in the

order of the program setting in the PLC parameter dialog box.

[Condition]

- Program setting in PLC parameter dialog box

1: ABC (sequence) <scan>

2: DEF (SFC) <scan>

3: XYZ (sequence) <low speed>

- Low speed program time setting in parameter: 5ms

- SFC program: Set to Auto START ON

[Program execution]

*1 For the Universal model QCPU and LCPU, only one SFC program (one normal SFC program) can be scanned.

Refer to Page 161 SFC Program START and STOP for the SFC program start/stop method.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 5.3 SFC Program Processing Sequence 155

###### **5**

<!-- page: 158 -->
###### **Block execution sequence**

In the SFC program, the step in the active block is executed every scan. When there are multiple blocks, the blocks are

processed in order of lower to higher block numbers.

    - In the active block, the active step in that block is executed.

    - The inactive block is checked for a START request, and if there is a START request, the block is activated and the step in

that block is executed.

The SFC program is executed in order of  to .

: Whether block 0 is active or inactive is checked.

: Since block 0 is active, the active step (S2) is executed.

: Whether block 1 is active or inactive is checked.

: Since block 1 is active, the active step (S0) is executed.

: Whether block 2 is active or inactive is checked.

: Since block 2 is inactive, whether the next block is active or inactive is checked.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 156 5.3 SFC Program Processing Sequence

<!-- page: 159 -->
###### **Step execution sequence**

In the SFC program, the operation outputs of all active steps are processed within one scan.

At the end of the operation output execution at each step, whether the transition condition to the next step is satisfied or not is

checked.

- When the transition condition is not yet satisfied, the operation output of the same step is also executed in the next scan.

- When the transition condition is satisfied, the outputs turned ON by the OUT instruction at the executed steps are all turned

OFF. When the next scan is executed, the operation output of the next step is executed. At this time, the operation output of

the step executed previously is deactivated (unexecuted).

The CPU module processes only the program of the operation output of the currently active step and the transition condition

to the next step.

**Ex.**
The execution sequence from a program start till a transition from the initial step to step 1 is as shown below.

The step whose attribute has been set to a HOLD step is not deactivated (unexecuted). Processing continues

according to the set attribute.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 5.3 SFC Program Processing Sequence 157

###### **5**

<!-- page: 160 -->
###### **Continuous transition ON/OFF operation**

There are two types of SFC program transition processing: "with continuous transition" and "without continuous transition".

Set "with continuous transition" or "without continuous transition" using the continuous transition bit of the SFC information

devices. When the device set to the continuous transition bit is turned ON/OFF by the user, operation is performed as

described below.

**Continuous**
**Transition Bit**

When the transition condition is satisfied, the operation output of the transition destination
step is executed in the next scan.

When the transition condition is satisfied, the operation output of the transition destination
step is executed within the same scan. When the transition conditions of the steps are
satisfied continuously, the operation outputs are executed within the same scan until the
transition condition is not satisfied or the end step is reached.

When the transition condition is satisfied, the operation output of the transition destination
step is executed in the next scan.

When the transition condition is satisfied, the operation output of the transition destination
step is executed within the same scan. When the transition conditions of the steps are
satisfied continuously, the operation outputs are executed within the same scan until the
transition condition is not satisfied or the end step is reached.

|SM323||
|---|---|
|OFF|Without continuous<br>transition|
|ON|With continuous<br>transition|
|ON/OFF|Without continuous<br>transition|
|ON/OFF|With continuous<br>transition|

The tact time can be shortened by setting "with continuous transition". This resolves the problem of waiting

time from when the transition condition is satisfied until the operation output of the transition destination step

is executed. However, when "with continuous transition" is set, the operations of the other blocks and

sequence program may become slower.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 158 5.3 SFC Program Processing Sequence

<!-- page: 161 -->
**Transition processing for continuous transition OFF setting**

The SFC program processing procedure without continuous transition will be described.

END processing is performed after all the program files set to the "scan execution type" in the program setting

of the PLC parameter dialog box have been executed. Refer to the QCPU User's Manual (Function

Explanation, Programming Fundamentals) for the detailed processing order of the programs other than the

SFC program and their processings.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 5.3 SFC Program Processing Sequence 159

###### **5**

<!-- page: 162 -->
**Transition processing for "continuous transition ON" setting**

The SFC program processing procedure with continuous transition will be described.

END processing is performed after all the program files set to the "scan execution type" in the program setting

of the PLC parameter dialog box have been executed. Refer to the QCPU User's Manual (Function

Explanation, Programming Fundamentals) for the detailed processing order of the programs other than the

SFC program and their processings.

5 SFC PROGRAM PROCESSING SEQUENCE
###### 160 5.3 SFC Program Processing Sequence

<!-- page: 163 -->
#### **SFC PROGRAM EXECUTION**
# **6**

This chapter describes the SFC program execution.
## **6.1 SFC Program START and STOP**

There are the following four types of SFC program start and stop methods.

- Auto START using PLC parameter

- Start and stop using the special relay for SFC program start/stop (SM321)

- Start and stop using the PSCAN/POFF instruction (except the Basic model QCPU)

- Start and stop using the programming tool (except the Basic model QCPU, Universal model QCPU, and LCPU)

**Auto START using PLC parameter**

Set the start condition in the "SFC setting" of the PLC parameter dialog box to "Block 0 Auto START". The SFC program is

started when the CPU module switches from STOP to RUN. (When the SFC program starts, block 0 also starts.)

**Start and stop using the special relay for SFC program start/stop (SM321)**

SM321 turns ON when an Auto START is made using the PLC parameter.

- Turn OFF SM321 to stop the SFC program execution.

- Turn ON SM321 to start the SFC program.

**Start and stop using the PSCAN/POFF instruction (except the Basic model QCPU)**

- When the POFF instruction is executed, the SFC program in execution turns off the output and then stops. The execution

type changes to the "stand-by type".

- When the PSCAN instruction is executed, the stand-by type SFC program can be started. However, when the SFC

program has not been set to the "scan execution type" (SM321 is OFF) in the program setting of the PLC parameter dialog

box, the SFC program is started by turning ON Sm321. The execution type changes to the "scan execution type".

6 SFC PROGRAM EXECUTION
###### 6.1 SFC Program START and STOP 161

###### **6**

<!-- page: 164 -->
###### **SFC program resumptive START procedure**

The SFC program START format can be designated as "initial START" or "resumptive START". The "resumptive START"

setting procedure as well as some precautions regarding the "resumptive START" format are described below.

**Resumptive START setting procedure**

Make the resume START setting of the SFC program in the "SFC program start mode" of the SFC setting in the PLC

parameter dialog box.

**Block operation status resulting from "SFC program START mode" setting**

At an SFC program start, whether an initial start or resume start will be made is determined by the combination of the setting

of the "SFC program start mode" in the PLC parameter dialog box and the ON/OFF status of the "special relay for setting SFC

program start status (SM322)".

|Operation|SFC Program Start Mode||||
|---|---|---|---|---|
|**Operation**|**Initial Start**||**Resume Start**||
|**Operation**|**SM322: OFF**<br>**(Initial status)*1**|**SM322: ON**<br>**(When changed by**<br>**user)**|**SM322: ON**<br>**(Initial status)*1**|**SM322: OFF**<br>**(When changed**<br>**by user)**|
|SM321: Turned ON|Initial||Resume|Initial|
|Programmable controller: Powered ON|||Resume/Initial*3||
|Programmable controller: Powered OFF and then<br>ON after SM321 is switched from ON to OFF or the<br>CPU module is switched from RUN to STOP|||Resume*2||
|CPU module: Reset and RUN|||Resume/Initial*6||
|CPU module: Reset and RUN after SM321 is<br>switched from ON to OFF or the CPU module is<br>switched from RUN to STOP|||Resume*2||
|CPU module: Switched from STOP to RUN|Resume||||
|CPU module: STOP, write a program, and then RUN|Initial*4*5||||

*1 SM322 is turned ON/OFF by the system according to the setting of the "SFC program start mode" in the PLC parameter dialog box
when the CPU module switches from STOP  RUN.
 At initial start setting: OFF
 At resume start setting: ON
*2 Operation at resume start
At a resume start, the SFC program stop position is held but the status of each device used for the operation output is not held.
Therefore, make latch setting for the devices whose statuses must be held in making a resume start.
The held coil HOLD step SC becomes inactive, and is not kept held. In the Basic model QCPU, Universal model QCPU, and LCPU, the
held coil HOLD step SC restarts in the held status. However, the output is not held. To hold the output, make latch setting for the devices
desired to be held.
*3 Depending on the timing, a resume start is disabled and an initial start may be made. To perform a resume start, turn ON and then OFF
SM321 or switch the CPU module from RUN to STOP, and power OFF and then ON the programmable controller. Note that the Basic
model QCPU and the Universal model QCPU with serial number "11042" (first five digits) or earlier always perform an initial start.
*4 A resume start may be made depending on the SFC program change. If a resume start is made as-is, a start is made from the old step
number, leading to a malfunction of the mechanical system. When any SFC program change (SFC diagram correction such as step
addition and deletion) has been made, make an initial start once and then return it to a resume start. Note that the Basic model QCPU
and the Universal model QCPU with serial number "11042" (first five digits) or earlier always perform an initial start.
*5 In the Universal model QCPU and LCPU, a resume start is performed if data other than SFC programs are changed.
*6 The Basic model QCPU and Universal model QCPU of which the first 5 digits of the serial number are "11042" always makes an initial
start.

               - When the programmable controller is powered OFF or the CPU module is reset, the intelligent function

modules and special function modules are initialized. When making a resume start, create an initial program

for the intelligent function module/special function module in the block that is always active or in the

sequence program.

               - When the programmable controller is powered OFF or the CPU module is reset, values in the devices

without a latch setting are cleared. To hold the values in the SFC information devices, set a latch range.

6 SFC PROGRAM EXECUTION
###### 162 6.1 SFC Program START and STOP

<!-- page: 165 -->
## **6.2 Block START and END**

This section describes the block START and END.

###### **Block START methods**

The block START methods during SFC program execution are described below. As shown below, there are several block

START methods. Choose the method which is most suitable for the purpose at hand.

: Usable, : Unusable

###### **6**

|START Method|Operation Description|Remarks|Block 0|Other<br>than<br>Block 0|
|---|---|---|---|---|
|Auto START using<br>PLC parameter|By setting the "start condition" to "block 0 Auto START"<br>in the SFC setting of the PLC parameter dialog box,<br>block 0 is automatically started at an SFC program start,<br>and processing is executed from the initial step.|Convenient when block 0 is used as a control<br>block, a preprocessing block, or a constant<br>monitoring block, for example.|||
|Block START by SFC<br>diagram symbol|Another block is started by the block START steps at<br>each of the SFC program blocks.|• Convenient when the sequence control is<br>clear as in automatic operation.<br>• There are 2 types of block START: The<br>START source step remains active until the<br>START destination block is ended. The<br>START source transition occurs without<br>waiting for the START destination block to be<br>ended.|||
|Block START by SFC<br>control instruction|Using an SFC control instruction, a specified block is<br>forcibly started from an SFC program step (operation<br>output), or from another sequence program.<br>• When specified block is executed from its initial step:<br>• When specified block is executed from a specified<br>step:|Convenient when starting an error reset<br>processing block at error detection, etc., and<br>for executing interrupt processing, for example.|||
|Block START by SFC<br>information device|The corresponding block is activated by forcibly turning<br>ON the "block START/END bit", which was set to each<br>block as the SFC information device, in the program or<br>peripheral device.|Convenient for debugging and test operations<br>in 1-block units because the block can be<br>started from a peripheral device without<br>requiring a program.|||

6 SFC PROGRAM EXECUTION
###### 6.2 Block START and END 163

<!-- page: 166 -->
###### **Block END methods**

The methods for ending block operations are described below. As shown below, there are several block END methods.

Choose the method which is most suitable for the purpose at hand.

|END Method|Operation Description|Remarks|
|---|---|---|
|Block END by SFC diagram symbol|Block processing is ended and the block is deactivated<br>when the block's END step is executed.|• Convenient for cycle stops at automatic operations,<br>etc.<br>• Multiple END steps are possible within a single block.|
|Block END by SFC control instruction|Using an SFC control instruction, a specified block is<br>forcibly ended and deactivated from an SFC program<br>step (operation output), or from another sequence<br>program.*1|Convenient for executing a forced STOP (at emergency<br>stops, etc.) without regard to the operation status.|
|Block END by SFC information device|The processing of the corresponding block is ended to<br>deactivate it by forcibly turning OFF the "block START/<br>END bit", which was set to each block as the SFC<br>information device, in the program or peripheral device.|Convenient for debugging and test operations because<br>block processing can be ended from a peripheral device<br>without requiring a program.|

*1 Block processing is also ended when the RST BLm\Sn instruction is used to deactivate all steps at a specified block.

A forced end to block processing is possible using a method which is different from that used to start the

block.

           - A block started by an SFC diagram symbol can be ended by an SFC control instruction (RST BLm).

           - A block started by an SFC control instruction (SET BLm) can be ended by forcibly turning OFF the block

START/END bit of the SFC information devices.

**Restart after block END processing is completed**

After block END processing is completed, the block can be restarted as shown below.

|Block||Description|
|---|---|---|
|Block 0|When the Start conditions is designated as "Autostart<br>block 0"|After block processing is ended, processing is started automatically from the initial<br>step.|
|Block 0|When the Start conditions is designated as "Do not<br>autostart block 0"|After block processing is ended, the block remains inactive until a START request<br>occurs by one of the methods. ( Page 163 Block START methods)|
|Other than block 0|||

6 SFC PROGRAM EXECUTION
###### 164 6.2 Block START and END

<!-- page: 167 -->
## **6.3 Block Temporary Stop and Restart Methods**

This section describes the block temporary stop and restart methods

###### **Block STOP methods**

The temporary block STOP methods which can be used during SFC program execution are described below.

**Block STOP methods**

The methods for temporarily stopping a block during SFC program operation are shown below.

###### **6**

|STOP Method|Operation Description|Remarks|
|---|---|---|
|Block STOP by SFC control instruction|Using an SFC control instruction, a specified block is<br>temporarily stopped from an SFC program step<br>(operation output), or from another sequence program.|Convenient for temporarily stopping operation (at error<br>detection, etc.) in order to correct the error by manual<br>operation. (The manual operation control program can be<br>placed at another block which is forcibly started when the<br>block STOP occurs.)|
|STOP by SFC information device|The execution of the specified block is temporarily<br>stopped by forcibly turning ON the "block STOP/<br>RESTART bit", which was set to each block as the SFC<br>information device, in the program or peripheral device.|Convenient for confirming operation by step control at<br>debugging and test operations, because block<br>processing can be stopped from a peripheral device<br>without requiring a program.|

**Block STOP timing and coil output status when STOP occurs**

The STOP timing in response to a block STOP request, and the coil output status during the STOP are as shown below.

|Setting of<br>Output<br>Mode at<br>Block Stop<br>in PLC<br>Parameter|Operation<br>Output at<br>Block<br>Stop<br>(SM325)|Status of<br>STOP-time<br>Mode Bit|Operation||||
|---|---|---|---|---|---|---|
|**Setting of**<br>**Output**<br>**Mode at**<br>**Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block**<br>**Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than held**<br>**step**<br>**(including HOLD step whose**<br>**transition condition is not**<br>**satisfied)**|**Held step*1**|||
|**Setting of**<br>**Output**<br>**Mode at**<br>**Block Stop**<br>**in PLC**<br>**Parameter**|**Operation**<br>**Output at**<br>**Block**<br>**Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than held**<br>**step**<br>**(including HOLD step whose**<br>**transition condition is not**<br>**satisfied)**|**Coil HOLD step (SC)**|**Operation**<br>**HOLD step**<br>**(without**<br>**transition**<br>**check) (SE)**|**Operation**<br>**HOLD step**<br>**(with**<br>**transition**<br>**check) (ST)**|
|Turns OFF<br>(coil output<br>OFF)<br>Remains ON<br>(coil output<br>held)|OFF<br>(coil output<br>OFF)|OFF<br>No setting<br>(immediate<br>stop)|• Immediately after a STOP request<br>is made, the coil output of the<br>operation output is turned OFF<br>and the block is stopped.<br>• The status remains active.|• Immediately after a<br>STOP request is<br>made, the coil output<br>of the operation output<br>is turned OFF and the<br>block is stopped.<br>• The status becomes<br>inactive.|• Immediately after a STOP request is<br>made, the coil output of the operation<br>output is turned OFF and the block is<br>stopped.<br>• The status remains active.||
|Turns OFF<br>(coil output<br>OFF)<br>Remains ON<br>(coil output<br>held)|OFF<br>(coil output<br>OFF)|ON<br>(STOP after<br>transition)|• Normal operation is performed<br>until the transition condition is<br>satisfied.<br>• When the transition condition is<br>satisfied, the end processing of<br>the corresponding step is<br>performed. At the same time, the<br>transition destination step<br>becomes active and the block<br>stops immediately.||||

6 SFC PROGRAM EXECUTION
###### 6.3 Block Temporary Stop and Restart Methods 165

<!-- page: 168 -->
**Setting of**
**Output**
**Mode at**
**Block Stop**
**in PLC**
**Parameter**

Remains ON
(coil output
held)

**Operation**
**HOLD step**
**(with**
**transition**
**check) (ST)**

|Operation<br>Output at<br>Block<br>Stop<br>(SM325)|Status of<br>STOP-time<br>Mode Bit||||
|---|---|---|---|---|
|**Operation**<br>**Output at**<br>**Block**<br>**Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than held**<br>**step**<br>**(including HOLD step whose**<br>**transition condition is not**<br>**satisfied)**|||
|**Operation**<br>**Output at**<br>**Block**<br>**Stop**<br>**(SM325)**|**Status of**<br>**STOP-time**<br>**Mode Bit**|**Active step other than held**<br>**step**<br>**(including HOLD step whose**<br>**transition condition is not**<br>**satisfied)**|**Coil HOLD step (SC)**|**Operation**<br>**HOLD step**<br>**(without**<br>**transition**<br>**check) (SE)**|
|ON<br>(coil output<br>held)|OFF<br>No setting<br>(immediate<br>stop)|• Immediately after a STOP request<br>is made, the block is stopped with<br>the coil output of the operation<br>output being held.<br>• The status remains active.|||
|ON<br>(coil output<br>held)|ON<br>(STOP after<br>transition)|• Normal operation is performed<br>until the transition condition is<br>satisfied.<br>• When the transition condition is<br>satisfied, the end processing of<br>the corresponding step is<br>performed. At the same time, the<br>transition destination step<br>becomes active and the block<br>stops immediately.|||

*1 The held step indicates the step whose attribute has been set to the HOLD step (SC, SE, ST) and which is being held with the transition
condition satisfied.

**Operation of SM325**

The operation of SM325 differs depending on the CPU module.

  - **For the Basic model QCPU, High Performance model QCPU, Process CPU, and QnACPU**
SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) at STOP RUN of the CPU

module.

  - **For the Universal model QCPU and LCPU**
SM325 turns ON/OFF according to the parameter setting (output mode setting at block stop) when the CPU module is

powered ON or is reset.

|Parameter setting|SM325|
|---|---|
|Turns OFF (coil output OFF)|OFF|
|Remain ON (coil output held)|ON|

Note that the output mode at block stop can be changed regardless of the parameter setting by turning ON/

OFF SM325 in the user program.

6 SFC PROGRAM EXECUTION
###### 166 6.3 Block Temporary Stop and Restart Methods

<!-- page: 169 -->
###### **Restarting a stopped block**

The methods for restarting a block which has been temporarily stopped during SFC program processing are described below.

**Restarting block processing**

The methods for restarting a block which has been temporarily stopped are shown below.

**Active step when restart occurs**

###### **6**

The step which is active when a block is restarted varies according to the status which existed when the STOP occurred, as

shown below.

|Output Mode<br>Setting at Block<br>STOP|Operation Output at Block RESTART||||
|---|---|---|---|---|
|**Output Mode**<br>**Setting at Block**<br>**STOP**|**Active step other than held**<br>**step**<br>**(including HOLD step whose**<br>**transition condition is not**<br>**satisfied)**|**Held step*1**|||
|**Output Mode**<br>**Setting at Block**<br>**STOP**|**Active step other than held**<br>**step**<br>**(including HOLD step whose**<br>**transition condition is not**<br>**satisfied)**|**Coil HOLD step (SC)**|**Operation HOLD step**<br>**(without transition**<br>**check) (SE)**|**Operation HOLD step**<br>**(with transition**<br>**check) (ST)**|
|At coil output OFF|Returns to normal operation.|Restart disabled. (Since the<br>step is deactivated at a block<br>STOP)|Restarts the execution of<br>the operation output in a<br>HOLD status.|• Restarts the operation<br>output in a HOLD<br>status.<br>• Also checks the<br>transition condition.|
|At coil output HOLD||Restarts as held.|||

*1 The held step indicates the step whose attribute has been set to the HOLD step (SC, SE, ST) and which is being held with the transition
condition satisfied.

**Operation of SM325**

The operation of SM325 is the same as one of the block STOP methods. ( Page 166 Operation of SM325)

6 SFC PROGRAM EXECUTION
###### 6.3 Block Temporary Stop and Restart Methods 167

<!-- page: 170 -->
## **6.4 Step START (Activate) and END (Deactivate)**
##### **Methods**

This section describes the step START (Activate) and END (Deactivate) methods.

###### **Step START (activate) methods**

There are the following step START (activation) methods.

|Step START (Activation)<br>Method|Operation|Remarks|
|---|---|---|
|Step START by SFC diagram symbol|The corresponding step is automatically started when the<br>preceding transition condition is satisfied.<br>Condition<br>Started when condition<br>is satisfied.<br>TRAN|Basic operation of SFC program|
|Step START by SFC control instruction|The specified step is forcibly started by the SFC control<br>instruction at the step (operation output) of the SFC<br>program or in another sequence program.|• Jump to other blocks can be made.<br>• When the block of the destination step is inactive, a<br>block forced START is made from the specified step.<br>• When there are initial steps in multiple blocks, a<br>selection START is made.|

###### **Step END (deactivate) methods**

Steps can be ended (deactivated) by the methods shown below.

|END Method|Operation|Remarks|
|---|---|---|
|END by SFC diagram symbol|The step is automatically ended by the system when the<br>transition condition associated with the corresponding<br>step is satisfied.|• Basic operation of SFC program<br>• When the step attribute has been specified, operation<br>is performed according to the attribute.|
|END by SFC diagram symbol|Set the step to a reset step as the step attribute and<br>specify the step number to be ended.|• Convenient for ending the HOLD step when the<br>machine operation condition is satisfied during SFC<br>program execution, when a transition to the error<br>processing step is performed by selection branch, for<br>example.<br>• The step number to be ended can be specified in only<br>the same block.|
|END by SFC control instruction|The specified step is forcibly ended by the SFC control<br>instruction at the step (operation output) of the SFC<br>program or in another sequence program.|• The steps in different blocks can also be ended.<br>• The block is ended when all steps of the corresponding<br>block are deactivated by the RST instruction.|

6 SFC PROGRAM EXECUTION
###### 168 6.4 Step START (Activate) and END (Deactivate) Methods

<!-- page: 171 -->
6  SFC PROGRAM EXECUTION
6.4  Step START (Activate) and END (Deactivate) Methods
169
6
Changing an active step status (Not available for Basic model
QCPU, Universal model QCPU, and LCPU)
This section describes the method for ending (deactivating) an active step and starting (activating) the specified step.
Changing Method
Operation
Remarks
Change by SFC control instruction
At the step (operation output) of the SFC program, the
instruction execution step is ended and the specified step
is forcibly started.
• Convenient when the jump destination changes
depending on the condition.
• The change destination step can be specified within
the current block.
• Indirect designation (D0, K4M0, etc.) can also be used
to specify the change destination step.
• When multiple instructions have been described within
one step, the change destination executed in the same
can will be valid.

<!-- page: 172 -->
## **6.5 Operation Methods for Continuous Transition**

If "with continuous transition" is set, whether a continuous transition will be performed or not can be selected at each step

using the continuous transition disable flag (SM324).

**Processing performed when continuous transition disable flag is not used**

**Processing performed when continuous transition disable flag is used**

|SFC Program|With Continuous Transition|Without Continuous Transition|
|---|---|---|
||• When the corresponding block becomes active,<br>execution proceeds to step 1 since SM324 is ON.<br>When execution proceeds to step 1, the processing of<br>the first scan is ended since SM324 turns OFF.<br>• In the second scan, execution proceeds to step 2 since<br>SM324 turns ON again. When execution proceeds to<br>step 2, SM324 turns OFF. Since the transition<br>condition of step 2 does not have the contact of<br>SM324, a transition occurs and the end step<br>processing is performed to deactivate the block.|• When the corresponding block becomes active, steps<br>are executed in a 1-step-per-scan format<br>independently of whether SM324 is present or absent.<br>• The end step processing is performed in the third scan<br>to deactivate the block.|

6 SFC PROGRAM EXECUTION
###### 170 6.5 Operation Methods for Continuous Transition

<!-- page: 173 -->
## **6.6 Operation at Program Change**

SFC programs of the CPU module can be changed by executing any of the following functions.

- Write to PLC (write in file unit)

- Online change (write in ladder block unit)

- Online change (inactive block) [*1]

The following table lists changes that can be made to the SFC programs by executing each function above.

: Possible, : Impossible

###### **6**

|Change Type|||Program Change by Write<br>to PLC||Program<br>Change by<br>Online Change|Online change<br>(inactive<br>block)|
|---|---|---|---|---|---|---|
|**Change Type**|||**PAUSE/**<br>**STOP status**|**RUN**<br>**status*2*3**|||
|SFC program addition|||||||
|SFC block addition/deletion|||||||
|SFC block<br>change|SFC diagram<br>change|Step/transition addition/deletion||||*4|
|SFC block<br>change|SFC diagram<br>change|Transition destination change||||*4|
|SFC block<br>change|SFC diagram<br>change|Step attribute change||||*4|
|SFC block<br>change|Change in SFC<br>diagram|Operation output sequence program<br>change|||||
|SFC block<br>change|Change in SFC<br>diagram|Transition condition sequence program<br>change|||||
|SFC block<br>change|Block data change||||||

*1 For the L02(S)CPU, L02(S)CPU-P, and the LCPU whose serial number (first five digits) is "15101" or earlier, online change (inactive
block) cannot be performed.
*2 This function can be executed only when a CPU module and programming tool are used in the following combination.

|CPU module|Programming tool|
|---|---|
|High Performance model QCPU (whose first five digits of serial No. are<br>"04122" or later)|GX Developer Version 8 or later, GX Works2|
|Process CPU (whose first five digits of serial No. are "07032" or later)|GX Developer Version 8 or later, GX Works2|
|Redundant CPU|GX Developer Version 8.18U or later, GX Works2|

*3 The Universal model QCPU and LCPU do not support the use of this function in the RUN status.
*4 This function can be executed only when a CPU module and GX Works2 are used in the following combination.

|CPU module|Programming tool|
|---|---|
|Universal model QCPU other than the Q00UJCPU, Q00UCPU, Q01UCPU, and Q02UCPU (serial number (first five digits)<br>is "12052" or later)|GX Works2 Version 1.34L or later|
|LCPU other than the L02(S)CPU and L02(S)CPU-P (serial number (first five digits) is "15102" or later)|GX Works2 Version 1.501X or<br>later|

6 SFC PROGRAM EXECUTION
###### 6.6 Operation at Program Change 171

<!-- page: 174 -->
###### **Operation at program change made by write to PLC**

This section describes the operation at program change made by write to PLC.

**When program was written with CPU module in PAUSE/STOP status**

  - **Program start after write to PLC**
An initial start is performed independently of the SFC start mode setting (initial start/resume start). Depending on the SFC

program change, however, an initial start is not made but a resume start may be made at the resume start setting. Refer to

Page 123 SFC program start mode for details of the SFC program start mode.

  - **Device status at program start**
At a program start after write to PLC, the CPU module devices operate as described in the following table depending on the

setting of the SFC device clear mode setting flag (SM326).

|SM326|Operation||
|---|---|---|
|**SM326**|**Step relay**|**Other than step relay**|
|OFF|Turned ON/OFF by the system.|SFC program is executed after all devices have been cleared.|
|ON||SFC program is executed with all devices held.|

The setting of SM326 is valid only when an SFC program exists after write to PLC. When sequence program

and/or parameter write is performed, the setting of SM326 is also valid. (The setting of SM326 is ignored when

only the data other than the SFC program, sequence program and parameters are written.)

**When program was written with CPU module in RUN status**

  - **Program start after write to PLC**
An initial start is performed independently of the SFC start mode setting (initial start/resume start). Refer to Page 123 SFC

program start mode for details of the SFC program start mode.

  - **Device status at program start**
The SFC program is executed with all devices held.

###### **Program change by online change**

This section describes the program change by online change.

**Program start after write to PLC**

When program change is made by online change, a resume start is performed independently of the SFC start mode setting.

**Device status at program start**

The SFC program is executed with all devices held.

6 SFC PROGRAM EXECUTION
###### 172 6.6 Operation at Program Change

<!-- page: 175 -->
###### **Online change (inactive block)**

An inactive SFC block can be changed in units of blocks.

This function can be executed only when a CPU module and GX Works2 are used in the following

combination.

           - Universal model QCPU other than the Q00UJCPU, Q00UCPU, Q01UCPU, and Q02UCPU (serial number

(first five digits) is "12052" or later): GX Works2 Version 1.34L or later

           - LCPU other than the L02(S)CPU and L02(S)CPU-P (serial number (first five digits) is "15102" or later): GX

Works2 Version 1.501X or later

**Supported program**

This function can be executed to an SFC program registered in the Program tab of the PLC parameter dialog box.

When there are multiple programs in the program memory, this function cannot be executed to a program not

registered in the Program tab.

**Available operations**

The following operations can be executed to an inactive block with GX Works2.

6 SFC PROGRAM EXECUTION
###### 6.6 Operation at Program Change 173

###### **6**

<!-- page: 176 -->
**Area to be overwritten**

This section describes the area to be overwritten.

  - **Area to be changed**
All programs of the target block are overwritten. Multiple blocks cannot be batch-written. In online change (inactive block), a

program (before change) in a programming tool is not verified with the program in the CPU module. Therefore, verifying an

SFC program in the programming tool with that in the CPU module beforehand is recommended.

  - **Change in signal flow memory**
Signal flow memories of the target block all turn off.

  - **SFC information devices**
The following SFC information devices can be added/changed/deleted.

    - Block START/END bit

    - Step transition bit

    - Block PAUSE/RESTART bit

    - Pause mode bit

    - Number of active steps register

    - Continuous transition bit

Before an SFC program is changed, the above devices are checked if they are within the device range. If any

of them are outside the device range, the online change (inactive block) cannot be performed.

  - **Available execution type**
Online change (inactive block) can be executed to a scan execution type program (cannot be executed to a standby type

program).

  - **Changing the execution type of a program during online change (inactive block)**
The execution type of a program being written by online change (inactive block) cannot be changed with Program control

instructions (POFF and PSCAN instructions).

  - **Availability depending on block status**
The following table shows availability of online change (inactive block) depending on the block status at the start of writing.

|Block status|Availability|
|---|---|
|Inactive*1|Online change (inactive block) can be executed.|
|Active|Online change (inactive block) cannot be executed.<br>However, while SM321 (Start/stop SFC program) is off, even when the block is active immediately before the relay turns off,<br>online change (inactive block) can be executed.*2|

*1 For how to end processing of a block and set it to inactive, refer to Page 164 Block END methods.
*2 While SM321 is off, online change (inactive block) can be executed, regardless of the target block status immediately before the relay
turns off. Note when online change (inactive step) is executed while SM321 is off, the SFC program always starts in initial start mode,
regardless of settings configured in "SFC Program Start Mode" in the SFC tab of the PLC parameter dialog box and SM322 (SFC
program start status).

6 SFC PROGRAM EXECUTION
###### 174 6.6 Operation at Program Change

<!-- page: 177 -->
6  SFC PROGRAM EXECUTION
6.6  Operation at Program Change
175
6
■Operation when the target block is attempted to be started while online change (inactive
block) is executed
The target block does not start. The following table shows operations depending on block start method.
In the STOP or PAUSE status, an active step holds the activated status. Therefore, when the CPU module is
set to STOP or PAUSE while the target block is active, online change (inactive block) cannot be executed to
the block.
Ex.
Program example to execute the Block START instruction during online change (inactive block)
Start method (activation method)
Operation at block start
Block START step (without END check)
• The target block does not start until when online change (inactive block) is ended. Even when the
transition condition for the step is met, the processing does not move to the next step.
• The target block starts after online change (inactive block) is ended. When the transition condition is met,
the processing moves to the next step.
Block START step (with END check)
• The target block does not start until when online change (inactive block) is ended.
• The target block starts after online change (inactive block) is ended. When the transition condition for the
step is met, the processing moves to the next step.
SFC control instruction (SET BL , SET S ,
SET BL\S  instructions)
The target block does not start. While an instruction contact remains on, the target block starts after online
change (inactive block) is ended (for a program to execute the Block START instruction, refer to the
following program example.
SFC information device (block START/END bit)
The target block does not start even when the block START/END bit turns on. When the block START/END
bit is on, the target block starts after online change (inactive block) is ended. (The status of the block
START/END bit does not change until when online change (inactive block) is ended).

<!-- page: 178 -->
- **Reserved area for online change**
Secure reserved area for online change by the amount to be added/changed by online change (inactive block).

- Adding/changing an SFC information device

When all SFC information devices are not set for the target block, SFC information device area will not be created in the

program file. The device area will be added to the program file when an SFC information device is added to the block by

online change (inactive block). Then, free area in reserved area for online change will be reduced. (When the target block has

already contained SFC information devices, changing the SFC information device will not reduce free area in reserved area

for online change.)

- Amount used in reserved area for online change by adding an SFC diagram symbol

The following table shows the amount used in reserved area for online change by adding an SFC diagram symbol by online

change (inactive block).

|Description|Before addition|After addition|Amount used in reserved area for<br>online change (unit: step)|
|---|---|---|---|
|Adding an SFC step in serial transition|||7 + Number of steps in step 2 + Number of<br>steps of transition condition 2|
|Increasing the number branches in<br>selection branching|||12 + Number of steps in step 5 + Number<br>of steps of transition condition 6 + Number<br>of steps of transition condition 7|
|Increasing the number of branches in<br>parallel branching|||7 + Number of steps in step 6|
|Adding an SFC block|(No relevant SFC blocks)||10 + Number of steps in step 0 + Number<br>of steps of transition condition 0 (When<br>SFC information device is set, further 9<br>steps are reduced.)|

6 SFC PROGRAM EXECUTION
###### 176 6.6 Operation at Program Change

<!-- page: 179 -->
- **Precautions**
- If GX Works executes online change (inactive block) while another GX Works2 executes online change or program backup,

the online change (inactive block) cannot be performed. The online change (inactive block) cannot be performed, if another

GX works2 executes online change or program backup while GX Works2 executes online change (inactive block).

- After addition of SFC steps, if the number of SFC steps exceeds the number of step relay (S) points set in the Device tab of

the PLC parameter dialog box, the online change (inactive block) cannot be performed.

- When online change (inactive block) is executed during boot operation from a memory card, the original program in the

memory card will not be changed.

- If the CPU module is powered off and then on or is reset before termination of online change (inactive block), the changes

in the target program will not be reflected.

- When the CPU module is set to STOP and an SFC program is written to the CPU module, online change (inactive block)

cannot be executed to the SFC program until when the CPU module is set to RUN.

- When multiple SFC programs of scan execution type are registered and "CAN'T EXE.PRG." (error code: 2504) occurs,

online change (inactive block) cannot be executed.

6 SFC PROGRAM EXECUTION
###### 6.6 Operation at Program Change 177

###### **6**

<!-- page: 180 -->
# **APPENDICES**
## **Appendix 1 Special Relay and Special Register List**

This section lists the special relays and special registers that can be used in SFC programs. For the special relays and special

registers for other programs, refer to the user's manual for the CPU module used.

The heading descriptions in the lists are shown in the table below.

|Item|Function of Item|
|---|---|
|Number|Indicates special relay and special register number.|
|Name|Indicates name of special relay and special register.|
|Meaning|Indicates contents of special relay and special register.|
|Explanation|Discusses contents of special relay and special register in more detail.|
|Set by (When set)|Indicates whether the relay or register is set by the system or user, and, if it is set by the system, when setting is performed.<br>• Set by<br>S: Set by system<br>U: Set by user (sequence programs or test operations from GX Developer)<br>S/U: Set by both system and user<br>• When set<br>Indicated only for relays and registers set by system<br>Initial: Set only during initial processing (when power supply is turned ON, or when going from STOP to RUN)<br>Status change: Set only when there is a change in status<br>Error: Set when error occurs<br>Instruction execution: Set when instruction is executed|
|Corresponding CPU|Indicates the corresponding CPU module type name.<br>(1) Basic model QCPU<br>(2) High Performance model QCPU<br>(3) Process CPU<br>(4) Redundant CPU<br>(5) Universal model QCPU, LCPU<br>(6) QnACPU|

APPX
###### 178 Appendix 1 Special Relay and Special Register List

<!-- page: 181 -->
###### **Special Relay (SM) List**

The following table lists the special relays that can be used in the SFC programs.

###### **A**

|Number|Name|Meaning|Explanation|Set by<br>(When set)|Corresponding CPU||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**Number**|**Name**|**Meaning**|**Explanation**|**Set by**<br>**(When set)**|**(1)**|**(2)**|**(3)**|**(4)**|**(5)**|**(6)**|
|SM90|Step transition watch<br>dog timer START<br>(corresponds to SD90)|OFF: Not started (Watch<br>dog timer reset)<br>ON: Started (Watch dog<br>timer start)|• Switched ON to begin the<br>step transition watch dog<br>timer count.<br>• Watch dog timer is reset<br>when switched OFF.|U|||||||
|SM91|Step transition watch<br>dog timer START<br>(corresponds to SD91)||||||||||
|SM92|Step transition watch<br>dog timer START<br>(corresponds to SD92)||||||||||
|SM93|Step transition watch<br>dog timer START<br>(corresponds to SD93)||||||||||
|SM94|Step transition watch<br>dog timer START<br>(corresponds to SD94)||||||||||
|SM95|Step transition watch<br>dog timer START<br>(corresponds to SD95)||||||||||
|SM96|Step transition watch<br>dog timer START<br>(corresponds to SD96)||||||||||
|SM97|Step transition watch<br>dog timer START<br>(corresponds to SD97)||||||||||
|SM98|Step transition watch<br>dog timer START<br>(corresponds to SD98)||||||||||
|SM99|Step transition watch<br>dog timer START<br>(corresponds to SD99)||||||||||

APPX
###### Appendix 1 Special Relay and Special Register List 179

<!-- page: 182 -->
|Name|Meaning|Explanation|Set by<br>(When set)||||||
|---|---|---|---|---|---|---|---|---|
|**Name**|**Meaning**|**Explanation**|**Set by**<br>**(When set)**|**(1)**|**(2)**|**(3)**|**(4)**|**(5)**|
|SFC program<br>presence/absence|OFF: Not started (Watch<br>dog timer reset)<br>ON: Started (Watch dog<br>timer start)|• Switched ON to begin the<br>step transition watch dog<br>timer count.<br>• Watch dog timer is reset<br>when switched OFF.|S (Initial)|<br>*1|||||
|SFC program START/<br>STOP|OFF: SFC program not<br>executed (stop)<br>ON: SFC program<br>executed (start)|• The same value as in<br>SM320 is set as the<br>default value.<br>(Automatically switches<br>ON when the SFC<br>program exists.)<br>• When this relay is<br>switched from ON to OFF,<br>the SFC program<br>execution is stopped.<br>• When this relay is<br>switched from OFF to ON,<br>the SFC program<br>execution is restarted.|S (Initial), U||||||
|SFC program START<br>status|OFF: Initial START<br>ON: Resumptive START|The SFC program start<br>mode set in the SFC setting<br>of the PLC parameter dialog<br>box is set as the default<br>value.<br>At initial start: OFF<br>At resume start: ON|S (Initial), U||||||
|All-blocks continuous<br>transition status|OFF: Continuous<br>transition enabled<br>ON: Continuous transition<br>disabled|Set whether a continuous<br>transition will be performed<br>or not for the block where<br>the "continuous transition<br>bit" of the SFC information<br>devices has not been set|U||||||

APPX
###### 180 Appendix 1 Special Relay and Special Register List

<!-- page: 183 -->
###### **A**

|Number|Name|Meaning|Explanation|Set by<br>(When set)|Corresponding CPU||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**Number**|**Name**|**Meaning**|**Explanation**|**Set by**<br>**(When set)**|**(1)**|**(2)**|**(3)**|**(4)**|**(5)**|**(6)**|
|SM324|Continuous transition<br>disable flag|OFF: After transition<br>ON: Before transition|• OFF during operation in<br>the "with continuous<br>transition" mode or during<br>continuous transition, and<br>ON when not during<br>continuous transition.<br>• Always ON during<br>operation in the "without<br>continuous transition"<br>mode.|S (Instruction<br>execution)|<br>*1||||||
|SM324|Continuous transition<br>disable flag|OFF: After transition<br>ON: Before transition|• OFF during operation in<br>the "with continuous<br>transition" mode or during<br>continuous transition, and<br>ON when not during<br>continuous transition.<br>• Always ON during<br>operation in the "without<br>continuous transition"<br>mode.|S (Status change)|||||||
|SM325|Operation output at<br>block STOP|OFF: Coil output OFF<br>ON: Coil output ON|Select whether the coil<br>output of the active step will<br>be held or not at a block<br>STOP.<br>• As the default value, OFF<br>when coil output OFF is<br>selected for the output<br>mode at parameter block<br>STOP, and ON when coil<br>output held is selected.<br>• When this relay is OFF,<br>the coil outputs are all<br>turned OFF.<br>• When this relay is ON, the<br>coil outputs are held.|S (Initial), U|||||||
|SM326|SFC device clear<br>mode|OFF: Clear device<br>ON: Preserves device|Select the device status<br>when the CPU is switched<br>from STOP to program write<br>to RUN. (All devices except<br>the step relay)|U|||||||
|SM327|Output mode at end<br>step execution|OFF: HOLD step output<br>OFF<br>ON: HOLD step output<br>held|When this relay is OFF, the<br>SC, SE or ST step that was<br>held when a transition<br>condition had been satisfied<br>turns OFF the coil output<br>when the end step is<br>reached.||||||||
|SM328|Clear processing<br>mode at arrival at end<br>step|OFF: Clear processing is<br>performed<br>ON: Clear processing is<br>not performed|Select whether clear<br>processing will be performed<br>or not when active steps<br>other than those held exist in<br>the block at the time of<br>arrival at the end step.<br>• When this relay is OFF,<br>the active steps are all<br>ended forcibly to end the<br>block.<br>• When this relay is ON, the<br>execution of the block is<br>continued as is.<br>• When no active steps<br>other than those held exist<br>at the time of arrival at the<br>end step, the held steps<br>are all ended to end the<br>block.||<br>*1||||||

APPX
###### Appendix 1 Special Relay and Special Register List 181

<!-- page: 184 -->
|Number|Name|Meaning|Explanation|Set by<br>(When set)|Corresponding CPU||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**Number**|**Name**|**Meaning**|**Explanation**|**Set by**<br>**(When set)**|**(1)**|**(2)**|**(3)**|**(4)**|**(5)**|**(6)**|
|SM329|Online change<br>(inactive block) status<br>flag|OFF: Not executed<br>ON: Being executed|This relay indicates the<br>execution status of online<br>change (inactive block).|S (Status change)|||||<br>*5||
|SM331|Normal SFC program<br>execution status||• Indicates whether the<br>normal SFC program is<br>being executed or not.<br>• Used as an execution<br>interlock of the SFC<br>control instruction.|||<br>*2||<br>*4|||
|SM332|Program execution<br>management SFC<br>program execution<br>status||• Indicates whether the<br>program execution<br>management SFC<br>program is being<br>executed or not.<br>• Used as an execution<br>interlock of the SFC<br>control instruction.||||||||
|SM735|SFC comment readout<br>instruction in execution<br>flag|OFF: SFC comment<br>readout instruction is<br>inactivated.<br>ON: SFC comment<br>readout instruction is<br>activating.|Turns on the instructions,<br>(S(P).SFCSCOMR) to read<br>the SFC step comments and<br>(S(P). SFCTCOMR) to read<br>the SFC transition condition<br>comments.|||<br>*3|<br>*4||<br>*5||
|SM820|Step trace ready status|OFF: Not ready<br>ON: Ready|Switches ON when a<br>"ready" status is established<br>after step trace registration.|S (Status change)|||||||
|SM821|Step trace START|OFF: Trace STOP<br>ON: Trace START|Designates the step trace<br>START/STOP status.<br>When ON: Step trace<br>function is started.<br>When OFF: Step trace<br>function is stopped. If<br>switched OFF during a trace<br>execution, the trace<br>operation is stopped.|U|||||||
|SM822|Step trace execution<br>flag|OFF: Trace inactive<br>ON: Trace active|ON when step trace<br>execution is in progress, and<br>OFF when tracing is<br>completed or stopped.|S (Status change)|||||||
|SM823|Post-trigger step trace|OFF: Trigger unsatisfied<br>ON: Trigger satisfied|Switches ON when a trigger<br>condition is satisfied at any<br>of the blocks where the step<br>trace function is being<br>executed.||||||||
|SM824|Post-trigger step trace|OFF: Block with<br>unsatisfied trigger exists<br>ON: Triggers at all blocks<br>are satisfied|Switches ON when trigger<br>conditions are satisfied at all<br>blocks where the step trace<br>function is being executed.||||||||
|SM825|Step trace END flag|OFF: Trace START<br>ON: Trace END|Switches ON when step<br>tracing is completed at all<br>the specified blocks, and<br>switches OFF when step<br>tracing begins.||||||||

*1 Available with the CPU module whose function version is B or later
*2 Available with the CPU module whose serial number (first five digits) is "04122" or later
*3 Available with the CPU module whose serial number (first five digits) is "07012" or later
*4 Available with the CPU module whose serial number (first five digits) is "07032" or later
*5 Available with the Universal model QCPU other than the Q00U(J), Q01U, Q02UCPU, whose serial number (first five digits) is "12052" or
later. Available with the LCPU other than the L02(S)CPU(-P), whose serial number (first five digits) is "15102" or later.

APPX
###### 182 Appendix 1 Special Relay and Special Register List

<!-- page: 185 -->
###### **Special Register (SD) List**

The following table lists the special registers that can be used in the SFC programs.

|Number|Name|Meaning|Explanation|Set by<br>(When set)|Corresponding CPU||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**Number**|**Name**|**Meaning**|**Explanation**|**Set by**<br>**(When set)**|**(1)**|**(2)**|**(3)**|**(4)**|**(5)**|**(6)**|
|SD90|Corresponding to<br>SM90|Timer set value<br>and F No. at<br>time-out|• Set the set time of the step transition<br>watch dog timer and the annunciator<br>No. (F No.) that will turn ON at time-out<br>of the watch dog timer.<br>• The timer starts when any of SM90 to<br>SM99 is turned ON during an active<br>step, and the set annunciator (F) turns<br>ON if the transition condition following<br>the corresponding step is not satisfied<br>within the timer time limit.|U|||||||
|SD91|Corresponding to<br>SM91||||||||||
|SD92|Corresponding to<br>SM92||||||||||
|SD93|Corresponding to<br>SM93||||||||||
|SD94|Corresponding to<br>SM94||||||||||
|SD95|Corresponding to<br>SM95||||||||||
|SD96|Corresponding to<br>SM96||||||||||
|SD97|Corresponding to<br>SM97||||||||||
|SD98|Corresponding to<br>SM98||||||||||
|SD99|Corresponding to<br>SM99||||||||||
|SD329|Online change<br>(inactive block) target<br>block number|SFC block<br>number|• While online change (inactive block) is<br>executed (SM329 is on.), this register<br>stores the target SFC block number.<br>• In other than the status above, this<br>register stores FFFFH.|S (Status<br>change)|||||<br>*1||

*1 Available with the Universal model QCPU other than the Q00U(J), Q01U, Q02UCPU, whose serial number (first five digits) is "12052" or
later. Available with the LCPU other than the L02(S)CPU(-P), whose serial number (first five digits) is "15102" or later.

The special registers SD90 to SD99 correspond to the following special relays.

APPX
###### Appendix 1 Special Relay and Special Register List 183

###### **A**

|Special register|Special relay|
|---|---|
|SD90|SM90|
|SD91|SM91|
|SD92|SM92|
|SD93|SM93|
|SD94|SM94|
|SD95|SM95|
|SD96|SM96|
|SD97|SM97|
|SD98|SM98|
|SD99|SM99|

<!-- page: 186 -->
## **Appendix 2 MELSAP-II and MELSAP3 Comparison**

Compared to MELSAP-II, the improved MELSAP3 has additional functions which facilitate the use of SFC programs.

MELSAP-II and MELSAP3 are compared below.

**SFC program control by instructions**

Using SFC control instructions at a sequence program, the SFC program status can be checked, and blocks/steps can be

forcibly started and ended.

**Additional step attributes**

MELSAP3 offers many more step attributes, such as the operation HOLD step, reset step, block START step (without END

wait), etc. Moreover, machine control by SFC program has been made easier by improvements such as the step follow-up

function (activates multiple steps in a series within a single block), and a control function which allows transitions (at block

START requests) without waiting for a block END status at the START destination block (asynchronous control of the START

source and destination blocks).

**Expanded memory capacity**

In addition to an increased number of steps and branches per block, the capacity of step and transition condition programs

has been increased to 4k sequence steps in order to make programming easier.

**Substantial block information**

The amount of block information has been increased, permitting operations such as a continuous transition designation in 1
block units, and a STOP timing selection ("immediate STOP" or "STOP when transition condition is satisfied") for block STOP

requests. Furthermore, the additional block information simplifies operation by permitting a block START and END to be

executed from a single device.

**Increased processing speed reduces system processing time**

The SFC program's system processing time has been reduced, resulting in reduced tact times through the efficient

combination of the SFC program functions.

**Improved operability of SFC software package**

Troublesome menu switching operations have been eliminated by permitting SFC comments, steps and transition condition

programs to be created concurrently with SFC ladder creation. Moreover, the SFC diagram cut and paste function, and block

unit registration/utilization have been simplified.

APPX
###### 184 Appendix 2 MELSAP-II and MELSAP3 Comparison

<!-- page: 187 -->
###### **SFC Diagram Symbols**

The following table lists the comparison of the SFC diagram symbols.

|Name|MELSAP-|MELSAP3|
|---|---|---|
|Step|,||
|Coil HOLD step|||
|Operation HOLD step (without transition check)|||
|Operation HOLD step (with transition check)|||
|Reset step|||
|Block START step (with END wait)|||
|Block START step (without END wait)|||
|Coupling and Branch|A dummy step is required when couplings or<br>branches are duplicated at a transition condition.|Coupling and branch duplications are possible at a<br>transition condition.|

APPX
###### Appendix 2 MELSAP-II and MELSAP3 Comparison 185

###### **A**

<!-- page: 188 -->
###### **SFC Control Instructions**

The SFC control instruction shown below are available at MELSAP3. MELSAP-II has no SFC control instructions.

|Name|Ladder Expression|Function|Corresponding CPU*1||||||
|---|---|---|---|---|---|---|---|---|
|**Name**|**Ladder Expression**|**Function**|**(1)**|**(2)**|**(3)**|**(4)**|**(5)**|**(6)**|
|Step status (active/<br>inactive) check<br>instruction|[LD, AND, OR, LDI, ANI, ORI] Sn|Executes a check to determine if a specified<br>step at a specified block is active or inactive.|||||||
|Step status (active/<br>inactive) check<br>instruction|[LD, AND, OR, LDI, ANI, ORI] BLmSn||||||||
|Forced transition<br>check instruction|[LD, AND, OR, LDI, ANI, ORI] TRn|Checks a specified step in a specified block<br>to determine if the transition condition (by<br>transition control instruction) for that step<br>was satisfied forcibly or not.|||||||
|Forced transition<br>check instruction|[LD, AND, OR, LDI, ANI, ORI] BLmTRn||||||||
|Block operation status<br>check instruction|[LD, AND, OR, LDI, ANI, ORI] BLm|Checks a specified block to determine if it is<br>active or inactive.|||||||
|Active steps batch<br>readout instruction|MOV(P) K4Sn (d)|Active steps in a specified block are read to a<br>specified device as bit information.|||||||
|Active steps batch<br>readout instruction|MOV(P) BLm\K4Sn (d)||||||||
|Active steps batch<br>readout instruction|DMOV(P) K8Sn (d)||||||||
|Active steps batch<br>readout instruction|DMOV(P) BLm\K8Sn (d)||||||||
|Active steps batch<br>readout instruction|BMOV(P) K4Sn (d) Kn||||||||
|Active steps batch<br>readout instruction|BMOV(P) BLm\K4Sn (d) Kn||||||||
|Block START<br>instruction|SET BLm|A specified block is forcibly started<br>(activated) independently, and is executed<br>from its initial step.|||||||
|Block END instruction|RST BLm|A specified block is forcibly ended<br>(deactivated).|||||||
|Block STOP instruction|PAUSE BLm|A specified block is temporarily stopped.|||||||
|Block restart<br>instruction|RSTART BLm|The temporary stop status at a specified<br>block is canceled, with operation resuming<br>from the STOP step.|||||||
|Step control instruction|SET Sn|A specified block is forcibly started<br>(activated) independently, and is executed<br>from a specified step.|||||||
|Step control instruction|SET BLm\Sn||||||||
|Step control instruction|RST Sn|A specified step in a specified block is<br>forcibly ended (deactivated).|||||||
|Step control instruction|RST BLm\Sn||||||||
|Step control instruction|SCHG (d)|The instruction execution step is deactivated,<br>and a specified step is activated.|||||||
|Transition control<br>instruction|SET TRn|A specified transition condition at a specified<br>block is forcibly satisfied.|||||||
|Transition control<br>instruction|SET BLm\TRn||||||||
|Transition control<br>instruction|RST TRn|The forced transition at a specified transition<br>condition in a specified block is canceled.|||||||
|Transition control<br>instruction|RST BLm\TRn||||||||
|Block switching<br>instruction|BRSET (s)|Blocks subject to the "*1" SFC control<br>instruction are designated.|||||*2||

*1 Indicates the corresponding CPU module type name.
(1) Basic model QCPU
(2) High Performance model QCPU
(3) Process CPU
(4) Redundant CPU
(5) Universal model QCPU, LCPU
(6) QnACPU
*2 Available with the Universal model QCPU whose serial number (first five digits) is "13102" or later.

APPX
###### 186 Appendix 2 MELSAP-II and MELSAP3 Comparison

<!-- page: 189 -->
###### **Block/Step START, END, and STOP Methods**

The following table lists the comparison of the block/step START, END, and STOP methods.

###### **A**

|Item|MELSAP-||MELSAP3|||
|---|---|---|---|---|---|
|**Item**|**By SFC Diagram**<br>**Symbol**|**By Block**<br>**Information**|**By SFC Diagram**<br>**Symbol**|**By Block**<br>**Information**|**By SFC**<br>**control**<br>**Instruction**|
|Block START (with END check)|m||m|||
|Block START (without END check)||Block active bit ON|m|Block START/END bit<br>ON|SET BLm<br>SET BLm\Sn|
|Block END||Block clear bit ON <br>OFF||Block START/END bit<br>OFF|RST BLm|
|Block STOP||Block STOP bit ON||Block STOP/RESTART<br>bit ON|PAUSE BLm|
|Block restart (STOP cancel)||Block STOP bit OFF||Block STOP/RESTART<br>bit OFF|RSTART BLm|
|Step START||Block active No.<br>register(at block STOP<br>only)|||SET Sn<br>SET BLm\Sn|
|Step END|||<br> Sn||RST Sn<br>RST BLm\Sn|
|Active step change*1|||||SCHG Sn|
|Active step forced transition*1|||||SET TRn<br>SET BLm\TRn|
|Forced transition cancel*1|||||RST TRn<br>RST BLm\TRn|
|STOP timing at block STOP request||Not specified (immediate<br>STOP)||Specified by block STOP<br>mode bit ("immediate<br>STOP" or "STOP after<br>transition condition is<br>satisfied")||

*1 The Basic model QCPU cannot use active step change, active step forced transition, and forced transition cancel.

APPX
###### Appendix 2 MELSAP-II and MELSAP3 Comparison 187

<!-- page: 190 -->
###### **Basic model QCPU**

The following table lists the comparison between MELSAP- and MELSAP3 when the Basic model QCPU is used.

**SFC Program Specifications**

|Item||MELSAP-|MELSAP3|
|---|---|---|---|
|SFC program|Capacity|Max. 14k bytes (A1SHCPU)|Max. 14k steps (Q01CPU)|
|SFC program|Number of blocks|Max. 256 blocks|Max. 128 blocks|
|SFC program|Number of SFC steps|Max. of 255 steps per block|Max. of 1024 steps (total for all blocks)<br>Max. of 128 steps per block|
|SFC program|Number of branches|Max. of 22|Max. of 32|
|SFC program|Number of concurrently active steps|Max. of 1024 steps (total for all blocks)<br>Max. of 22 steps per block|Max. of 1024 steps (total for all blocks)<br>Max. of 128 steps per block<br>(including HOLD steps)|
|SFC program|Number of operation output sequence<br>steps|Max. of 255 sequence steps|Max. of 255 sequence steps<br>Max. of 2k steps per block*1<br>No limit per step|
|SFC program|Number of transition condition<br>sequence steps|One ladder block only<br>Max. of 255 sequence steps|One ladder block only|
|Step transition watchdog timer function||Function exists (8 timers)|None|

*1 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

**System processing times**

|Item||MELSAP-||MELSAP3|||
|---|---|---|---|---|---|---|
|**Item**||**MELSAP-**||**Basic model QCPU**|||
|**Item**||**A1S(J)H**|**A2SH**|**Q00JCPU**|**Q00CPU**|**Q01CPU**|
|Active block processing||63.6s|48.2s|41.9s|35.5s|27.3s|
|Inactive block processing||3.2s|2.4s|10.5s|8.8s|6.8s|
|Nonexistent block processing||3.0s|2.3s|1.1s|0.9s|0.7s|
|Active step processing||91.5s|69.3s|31.6s|26.7s|20.5s|
|Transition condition processing associated<br>with active step||26.9s|20.4s|10.2s|8.7s|6.7s|
|Transition<br>condition-<br>satisfied step<br>processing|With HOLD step<br>designation|9.9s|7.5s|216.0s|182.8s|140.6s|
|Transition<br>condition-<br>satisfied step<br>processing|Normal step|35.9s|27.2s|263.5s|222.9s|171.5s|
|SFC END processing||200.8s|152.1s|66.8s|56.5s|43.5s|

APPX
###### 188 Appendix 2 MELSAP-II and MELSAP3 Comparison

<!-- page: 191 -->
###### **High Performance model QCPU, Process CPU, Redundant CPU** **and QnACPU**

The following table lists the comparison between MELSAP- and MELSAP3 when the High Performance model QCPU,

Process CPU, Redundant CPU, or QnACPU is used.

**SFC Program Specifications**

|Item||MELSAP-|MELSAP3|
|---|---|---|---|
|SFC program|Capacity|Max. 58k bytes<br>(A3NCPU, A3ACPU, A3UCPU,<br>A4UCPU)<br>(main program only)|Max. 124k steps (Q4ACPU)<br>Max. 252k steps (Q25HCPU, Q25PHCPU,<br>Q25PRHCPU)|
|SFC program|Number of blocks|Max. 256 blocks|Max. 320 blocks|
|SFC program|Number of SFC steps|Max. of 255 steps per block|Max. of 8192 steps (total for all blocks)<br>Max. of 512 steps per block|
|SFC program|Number of branches|Max. of 22|Max. of 32|
|SFC program|Number of concurrently active steps|Max. of 1024 steps (total for all blocks)<br>Max. of 22 steps per block|Max. of 1280 steps (total for all blocks)<br>Max. of 256 steps per block<br>(including HOLD steps)|
|SFC program|Number of operation output sequence<br>steps|Max. of 255 sequence steps|Max. of 2k steps per block*1<br>No limit per step|
|SFC program|Number of transition condition<br>sequence steps|One ladder block only<br>Max. of 255 sequence steps|One ladder block only|
|Step transition watchdog timer function||Function exists (8 timers)|Function exists(10 timers)|

*1 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

**System processing times**

###### **A**

|Item||MELSAP-||MELSAP3|||||
|---|---|---|---|---|---|---|---|---|
|**Item**||**A3ACPU(F),**<br>**A3UCPU,**<br>**A4UCPU**|**AnNCPU-F,**<br>**A1SCPU**|**Q4ACPU,**<br>**Q2ASHCPU**|**High Performance**<br>**Model QCPU**||**Process**<br>**CPU**|**Redundant**<br>**CPU**|
|**Item**||**A3ACPU(F),**<br>**A3UCPU,**<br>**A4UCPU**|**AnNCPU-F,**<br>**A1SCPU**|**Q4ACPU,**<br>**Q2ASHCPU**|**QnCPU**|**QnHCPU**|**QnPHCPU**|**QnPRHCPU**|
|Active block processing||57.0s|260.0s|30.6s|33.7s|14.5s|||
|Inactive block processing||14.0s|45.0s|10.7s|12.0s|5.2s|||
|Nonexistent block processing||4.0s|25.0s|4.6s|4.1s|1.8s|||
|Active step processing||49.5s|355.0s|23.2s|24.5s|10.6s|||
|Transition condition processing<br>associated with active step||29.5s|100.0s|9.4s|10.0s|4.3s|||
|Transition<br>condition-<br>satisfied step<br>processing|With HOLD step<br>designation|2.4s|13.5s|137.2s|130.4s|56.2s|||
|Transition<br>condition-<br>satisfied step<br>processing|Normal step|17.0s|60.0s|122.5s|119.4s|51.5s|||
|SFC END processing||195.0s|285.0s|89.7s|108.2s|46.6s|||

APPX
###### Appendix 2 MELSAP-II and MELSAP3 Comparison 189

<!-- page: 192 -->
###### **Universal model QCPU**

The following table lists the comparison between MELSAP- and MELSAP3 when the Universal model QCPU is used.

- Q00U(J)CPU, Q01UCPU, Q02UCPU

**SFC Program Specifications**

|Item||MELSAP-|MELSAP3|
|---|---|---|---|
|SFC program|Capacity|Max. 14k bytes (A1SHCPU)|Max. 20k steps (Q02UCPU)|
|SFC program|Number of blocks|Max. 256 blocks|Max. 128 blocks|
|SFC program|Number of SFC steps|Max. of 255 steps per block|Max. of 1024 steps (total for all blocks)<br>Max. of 128 steps per block|
|SFC program|Number of branches|Max. of 22|Max. of 32|
|SFC program|Number of concurrently active steps|Max. of 1024 steps (total for all blocks)<br>Max. of 22 steps per block|Max. of 1024 steps (total for all blocks)<br>Max. of 128 steps per block<br>(including HOLD steps)|
|SFC program|Number of operation output sequence<br>steps|Max. of 255 sequence steps|Max. of 2k steps per block*1<br>No limit per step|
|SFC program|Number of transition condition<br>sequence steps|One ladder block only<br>Max. of 255 sequence steps|One ladder block only|
|Step transition watchdog timer function||Function exists (8 timers)|None|

*1 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

**System processing times**

|Item||MELSAP-||MELSAP3|
|---|---|---|---|---|
|**Item**||**A1S(J)H**|**A2SH**|**Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU**|
|Active block processing||63.6s|48.2s|8.4s|
|Inactive block processing||3.2s|2.4s|3.9s|
|Nonexistent block processing||3.0s|2.3s|0.8s|
|Active step processing||91.5s|69.3s|8.6s|
|Transition condition processing associated<br>with active step||26.9s|20.4s|2.1s|
|Transition<br>condition-<br>satisfied step<br>processing|With HOLD step<br>designation|9.9s|7.5s|69.6s|
|Transition<br>condition-<br>satisfied step<br>processing|Normal step|35.9s|27.2s|83.2s|
|SFC END processing||200.8s|152.1s|38.4s|

APPX
###### 190 Appendix 2 MELSAP-II and MELSAP3 Comparison

<!-- page: 193 -->
- QnUD(E)(H)CPU

**SFC Program Specifications**

|Item||MELSAP-|MELSAP3|
|---|---|---|---|
|SFC program|Capacity|Max. 58k bytes<br>(A3NCPU, A3ACPU, A3UCPU,<br>A4UCPU)<br>(main program only)|Max. 100k steps (Q100UDEHCPU)|
|SFC program|Number of blocks|Max. 256 blocks|Max. 320 blocks|
|SFC program|Number of SFC steps|Max. of 255 steps per block|Max. of 8192 steps (total for all blocks)<br>Max. of 512 steps per block|
|SFC program|Number of branches|Max. of 22|Max. of 32|
|SFC program|Number of concurrently active steps|Max. of 1024 steps (total for all blocks)<br>Max. of 22 steps per block|Max. of 1280 steps (total for all blocks)<br>Max. of 256 steps per block<br>(including HOLD steps)|
|SFC program|Number of operation output sequence<br>steps|Max. of 255 sequence steps|Max. of 2k steps per block*1<br>No limit per step|
|SFC program|Number of transition condition<br>sequence steps|One ladder block only<br>Max. of 255 sequence steps|One ladder block only|
|Step transition watchdog timer function||Function exists (8 timers)|None|

*1 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

**System processing times**

###### **A**

|Item||MELSAP-||MELSAP3||
|---|---|---|---|---|---|
|**Item**||**A3ACPU(F),**<br>**A3UCPU,**<br>**A4UCPU**|**AnNCPU-F,**<br>**A1SCPU**|**Q03UDCPU,**<br>**Q03UDECPU**|**Q04UDHCPU, Q06UDHCPU, Q10UDHCPU,**<br>**Q13UDHCPU, Q20UDHCPU, Q26UDHCPU,**<br>**Q04UDEHCPU, Q06UDEHCPU, Q10UDEHCPU,**<br>**Q13UDEHCPU, Q20UDEHCPU, Q26UDEHCPU,**<br>**Q50UDEHCPU, Q100UDEHCPU**|
|Active block processing||57.0s|260.0s|8.3s|7.0s|
|Inactive block processing||14.0s|45.0s|3.8s|3.4s|
|Nonexistent block processing||4.0s|25.0s|0.7s|0.6s|
|Active step processing||49.5s|355.0s|8.2s|6.4s|
|Transition condition processing<br>associated with active step||29.5s|100.0s|2.0s|1.6s|
|Transition<br>condition-<br>satisfied step<br>processing|With HOLD step<br>designation|2.4s|13.5s|60.3s|42.7s|
|Transition<br>condition-<br>satisfied step<br>processing|Normal step|17.0s|60.0s|73.7s|52.0s|
|SFC END processing||195.0s|285.0s|36.6s|26.9s|

APPX
###### Appendix 2 MELSAP-II and MELSAP3 Comparison 191

<!-- page: 194 -->
- QnUDVCPU, QnUDPVCPU

**SFC Program Specifications**

|Item||MELSAP-|MELSAP3|
|---|---|---|---|
|SFC program|Capacity|Max. 58k bytes<br>(A3NCPU, A3ACPU, A3UCPU,<br>A4UCPU)<br>(main program only)|Max. 260k steps (Q26UDVCPU, Q26UDPVCPU)|
|SFC program|Number of blocks|Max. 256 blocks|Max. 320 blocks|
|SFC program|Number of SFC steps|Max. of 255 steps per block|Max. of 8192 steps (total for all blocks)<br>Max. of 512 steps per block|
|SFC program|Number of branches|Max. of 22|Max. of 32|
|SFC program|Number of concurrently active steps|Max. of 1024 steps (total for all blocks)<br>Max. of 22 steps per block|Max. of 1280 steps (total for all blocks)<br>Max. of 256 steps per block<br>(including HOLD steps)|
|SFC program|Number of operation output sequence<br>steps|Max. of 255 sequence steps|Max. of 2k steps per block*1<br>No limit per step|
|SFC program|Number of transition condition<br>sequence steps|One ladder block only<br>Max. of 255 sequence steps|One ladder block only|
|Step transition watchdog timer function||Function exists (8 timers)|None|

*1 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

**System processing times**

|Item||MELSAP-||MELSAP3|||
|---|---|---|---|---|---|---|
|**Item**||**A3ACPU(F),**<br>**A3UCPU,**<br>**A4UCPU**|**AnNCPU-F,**<br>**A1SCPU**|**Q03UDVCPU**|**Q04UDVCPU,**<br>**Q04UDPVCPU**|**Q06UDVCPU, Q06UDPVCPU,**<br>**Q13UDVCPU, Q13UDPVCPU,**<br>**Q26UDVCPU, Q26UDPVCPU**|
|Active block processing||57.0s|260.0s|5.0s|4.8s||
|Inactive block processing||14.0s|45.0s|2.5s|2.3s||
|Nonexistent block processing||4.0s|25.0s|0.60s|0.33s||
|Active step processing||49.5s|355.0s|5.8s|5.5s||
|Transition condition processing associated<br>with active step||29.5s|100.0s|1.3s|||
|Transition<br>condition-<br>satisfied step<br>processing|With HOLD step<br>designation|2.4s|13.5s|38s|34s||
|Transition<br>condition-<br>satisfied step<br>processing|Normal step|17.0s|60.0s|50s|41s||
|SFC END processing||195.0s|285.0s|25.5s|||

APPX
###### 192 Appendix 2 MELSAP-II and MELSAP3 Comparison

<!-- page: 195 -->
###### **LCPU**

The following table lists the comparison between MELSAP- and MELSAP3 when the LCPU is used.

- L02SCPU, L02SCPU-P, L02CPU, L02CPU-P

**SFC Program Specifications**

|Item||MELSAP-|MELSAP3|
|---|---|---|---|
|SFC program|Capacity|Max. 14k bytes (A1SHCPU)|Max. 20k steps|
|SFC program|Number of blocks|Max. 256 blocks|Max. 128 blocks|
|SFC program|Number of SFC steps|Max. of 255 steps per block|Max. of 1024 steps (total for all blocks)<br>Max. of 128 steps per block|
|SFC program|Number of branches|Max. of 22|Max. of 32|
|SFC program|Number of concurrently active steps|Max. of 1024 steps (total for all blocks)<br>Max. of 22 steps per block|Max. of 1024 steps (total for all blocks)<br>Max. of 128 steps per block<br>(including HOLD steps)|
|SFC program|Number of operation output sequence<br>steps|Max. of 255 sequence steps|Max. of 2k steps per block*1<br>No limit per step|
|SFC program|Number of transition condition<br>sequence steps|One ladder block only<br>Max. of 255 sequence steps|One ladder block only|
|Step transition watchdog timer function||Function exists (8 timers)|None|

*1 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

**System processing times**

###### **A**

|Item||MELSAP-||MELSAP3||
|---|---|---|---|---|---|
|**Item**||**A1S(J)H**|**A2SH**|**L02SCPU, L02SCPU-P**|**L02CPU, L02CPU-P**|
|Active block processing||63.6s|48.2s|12.7s|8.5s|
|Inactive block processing||3.2s|2.4s|5.3s|3.8s|
|Nonexistent block processing||3.0s|2.3s|0.9s|1.2s|
|Active step processing||91.5s|69.3s|11.9s|8.7s|
|Transition condition processing associated<br>with active step||26.9s|20.4s|3.4s|2.0s|
|Transition<br>condition-<br>satisfied step<br>processing|With HOLD step<br>designation|9.9s|7.5s|86.7s|66.1s|
|Transition<br>condition-<br>satisfied step<br>processing|Normal step|35.9s|27.2s|106.9s|79.4s|
|SFC END processing||200.8s|152.1s|67.5s|44.7s|

APPX
###### Appendix 2 MELSAP-II and MELSAP3 Comparison 193

<!-- page: 196 -->
- L06CPU, L06CPU-P, L26CPU, L26CPU-P, L26CPU-BT, L26CPU-PBT

**SFC Program Specifications**

|Item||MELSAP-|MELSAP3|
|---|---|---|---|
|SFC program|Capacity|Max. 58k bytes<br>(A3NCPU, A3ACPU, A3UCPU,<br>A4UCPU)<br>(main program only)|Max. 260k steps<br>(L26CPU, L26CPU-P, L26CPU-BT, L26CPU-PBT)|
|SFC program|Number of blocks|Max. 256 blocks|Max. 320 blocks|
|SFC program|Number of SFC steps|Max. of 255 steps per block|Max. of 8192 steps (total for all blocks)<br>Max. of 512 steps per block|
|SFC program|Number of branches|Max. of 22|Max. of 32|
|SFC program|Number of concurrently active steps|Max. of 1024 steps (total for all blocks)<br>Max. of 22 steps per block|Max. of 1280 steps (total for all blocks)<br>Max. of 256 steps per block<br>(including HOLD steps)|
|SFC program|Number of operation output sequence<br>steps|Max. of 255 sequence steps|Max. of 2k steps per block*1<br>No limit per step|
|SFC program|Number of transition condition<br>sequence steps|One ladder block only<br>Max. of 255 sequence steps|One ladder block only|
|Step transition watchdog timer function||Function exists (8 timers)|None|

*1 The maximum number of sequence steps per block depends on the instruction used for operation output or a note editing setting. The
number of steps (2k steps) indicated in the table applies when "Unite (United Note)" is selected for note editing. Note that 2k sequence
steps per block may not be secured when "Peripheral (Peripheral Note)" is selected. If note editing is not set, 2k sequence steps or more
per block may be secured depending on an instruction used.

**System processing times**

|Item||MELSAP-||MELSAP3|
|---|---|---|---|---|
|**Item**||**A3ACPU(F),**<br>**A3UCPU,**<br>**A4UCPU**|**AnNCPU-F,**<br>**A1SCPU**|**L06CPU, L06CPU-P, L26CPU, L26CPU-P,**<br>**L26CPU-BT, L26CPU-PBT**|
|Active block processing||57.0s|260.0s|7.0s|
|Inactive block processing||14.0s|45.0s|3.4s|
|Nonexistent block processing||4.0s|25.0s|0.6s|
|Active step processing||49.5s|355.0s|6.4s|
|Transition condition processing associated<br>with active step||29.5s|100.0s|1.6s|
|Transition<br>condition-<br>satisfied step<br>processing|With HOLD step<br>designation|2.4s|13.5s|42.7s|
|Transition<br>condition-<br>satisfied step<br>processing|Normal step|17.0s|60.0s|52.0s|
|SFC END processing||195.0s|285.0s|26.9s|

APPX
###### 194 Appendix 2 MELSAP-II and MELSAP3 Comparison

<!-- page: 197 -->
## **Appendix 3 Restrictions on Basic Model QCPU,**
##### **Universal Model QCPU, and LCPU and** **Alternative Methods**

This section describes the restrictions on use of SFC programs for the Basic model QCPU, Universal model QCPU, and

LCPU.

**Function comparison**

###### **A**

|Item|||Basic Model QCPU,<br>Universal model QCPU,<br>LCPU|High Performance Model<br>QCPU, Process CPU,<br>Redundant CPU, QnACPU|Alternative<br>Method|
|---|---|---|---|---|---|
|Step transition watchdog timer|||Not provided|Provided|Page 196 Step<br>Transition<br>Watchdog Timer<br>Replacement<br>Method|
|SFC operation mode<br>setting|Operation mode at block double START||Not provided*2<br>(Fixed to "WAIT")|Provided||
|SFC operation mode<br>setting|Operation mode for transition to active<br>step (at step double START)||Not provided<br>(Fixed to "TRANSFER")|Provided||
|SFC operation mode<br>setting|Fixed scan execution block setting||Not provided|Provided|Page 197 Periodic<br>Execution Block<br>Replacement<br>Method|
|SFC control<br>instruction|Forced transition<br>check instruction|LD TRn|Not provided|Provided||
|SFC control<br>instruction|Forced transition<br>check instruction|AND TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|OR TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|LDI TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|ANI TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|ORI TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|LD BLm\TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|AND BLm\TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|AR BLm\TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|LDI BLm\TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|ANI BLm\TRn||||
|SFC control<br>instruction|Forced transition<br>check instruction|ORI BLm\TRn||||
|SFC control<br>instruction|Active step change<br>instruction|SCHG (d)|Not provided|Provided|Page 199 Active<br>Step Change<br>Instruction (SCHG)<br>Replacement<br>Method|
|SFC control<br>instruction|Transition control<br>instruction|SET TRn|Not provided|Provided|Page 198 Forced<br>Transition Bit (TRn)<br>Replacement<br>Method|
|SFC control<br>instruction|Transition control<br>instruction|SET BLm\TRn||||
|SFC control<br>instruction|Transition control<br>instruction|RST TRn||||
|SFC control<br>instruction|Transition control<br>instruction|RST BLm\TRn||||
|SFC control<br>instruction|Block switching<br>instruction|BRSET (s)|Not provided*3|Provided||
|SFC program for program execution management|||Not provided|Provided||
|Program execution type setting|||Not provided*1<br>(Fixed to "scan execution type")|Provided||

*1 For the Universal model QCPU and LCPU, the execution type of the program can be set.
*2 For the following CPU modules, the operation mode at double block START cannot be set.
 Universal model QCPU other than the Q00UJCPU, Q00UCPU, Q01UCPU, and Q02UCPU, whose serial number (first five digits) is
"12052" or later
 LCPU other than the L02(S)CPU and L02(S)CPU-P, whose serial number (first five digits) is "15102" or later
*3 The instruction can be used with the Universal model QCPU whose serial number (first five digits) is "13102" or later.

APPX
###### Appendix 3 Restrictions on Basic Model QCPU, Universal Model QCPU, and LCPU and Alternative Methods 195

<!-- page: 198 -->
###### **Step Transition Watchdog Timer Replacement Method**

**Operation of step transition watchdog timer**

The step watchdog timer measures the ON time of the special relay for step transition watchdog timer start (SM90 to SM99),

and when it exceeds the time set to the special register for step transition watchdog timer setting (SD90 to SD99), the

corresponding annunciator (F) set to any of (SD90 to SD99) is turned ON. The following figure shows a step transition

watchdog timer program.

**Step transition watchdog timer replacement method**

When performing the same operation as that of the step transition watchdog timer, create the following program at the

operation output.

APPX
###### 196 Appendix 3 Restrictions on Basic Model QCPU, Universal Model QCPU, and LCPU and Alternative Methods

<!-- page: 199 -->
###### **Periodic Execution Block Replacement Method**

**Operation of periodic execution block**

A periodic execution block is executed in each scan where the specified execution interval has elapsed. The following figure

shows the operation performed when blocks 0, 1, 2, 10 and 11 are used and blocks 10 and 11 are set as the periodic

execution blocks.

**Periodic execution block replacement method**

When the execution interval measured by the timer in the sequence program reaches the set time, the specified block is

activated by the STOP/RESTART bit. When the set time is not reached, the block is in a stop status. To hold the output also

when the block is in a stop status, select "Change OUT instruction in specified block to SET instruction" or "Coil output held for

stop-time output mode".

APPX
###### Appendix 3 Restrictions on Basic Model QCPU, Universal Model QCPU, and LCPU and Alternative Methods 197

###### **A**

<!-- page: 200 -->
###### **Forced Transition Bit (TRn) Replacement Method**

**Operation by forced transition bit**

The forced transition bit forcibly satisfies a transition condition. When the forced transition bits are used, the preset input

conditions can be ignored and the transition conditions can be satisfied in due order.

**Forced transition bit replacement method**

Describe any bit device in the transition condition, where it is desired to cause a forced transition, under the OR condition and

turn ON the bit device described under the OR condition to cause a forced transition.

APPX
###### 198 Appendix 3 Restrictions on Basic Model QCPU, Universal Model QCPU, and LCPU and Alternative Methods

<!-- page: 201 -->
###### **Active Step Change Instruction (SCHG) Replacement Method**

**Operation of active step change instruction**

The active step change instruction deactivates the instruction-executed step and forcibly activates the specified step in the

same block.

**Active step change instruction replacement method**

Using a jump transition and selection branching, create a program that will cause a jump to the specified step when the

transition condition is established.

APPX
###### Appendix 3 Restrictions on Basic Model QCPU, Universal Model QCPU, and LCPU and Alternative Methods 199

###### **A**

<!-- page: 202 -->
#### **INDEX**

**B**

Basic model QCPU . . . . . . . . . . . . . . . . . . . . . . . 6

**H**

High Performance model QCPU . . . . . . . . . . . . . . 6
High-speed Universal model QCPU . . . . . . . . . . . 6

**L**

LCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6

**M**

MELSAP3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7

**P**

Process CPU . . . . . . . . . . . . . . . . . . . . . . . . . . . 6

**Q**

QCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
QnACPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
QnCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
QnHCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
QnPHCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
QnPRHCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
QnUD(E)(H)CPU . . . . . . . . . . . . . . . . . . . . . . . . 6
QnUDPVCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . 6
QnUDVCPU . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6

**R**

Redundant CPU . . . . . . . . . . . . . . . . . . . . . . . . . 6

**S**

SFC. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7

**U**

Universal model Process CPU . . . . . . . . . . . . . . . 6
Universal model QCPU . . . . . . . . . . . . . . . . . . . . 6

###### **200**

<!-- page: 203 -->
#### **MEMO**

###### **I**

###### **201**

<!-- page: 204 -->
#### **INSTRUCTION INDEX**

**A**

AND . . . . . . . . . . . . . . . . . . . . . . . . . . . 81,83,85
ANI . . . . . . . . . . . . . . . . . . . . . . . . . . . . 81,83,85

**B**

BMOV . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90
BRSET . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106

**D**

DMOV . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 87

**L**

LD . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 81,83,85
LDI . . . . . . . . . . . . . . . . . . . . . . . . . . . . 81,83,85

**M**

MOV . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 87

**O**

OR . . . . . . . . . . . . . . . . . . . . . . . . . . . . 81,83,85
ORI . . . . . . . . . . . . . . . . . . . . . . . . . . . . 81,83,85

**P**

PAUSE . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96

**R**

RST. . . . . . . . . . . . . . . . . . . . . . . . . . . 94,99,103
RSTART . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96

**S**

S(P).SFCSCOMR . . . . . . . . . . . . . . . . . . . . . . 134
S(P).SFCTCOMR . . . . . . . . . . . . . . . . . . . . . . 140
SCHG . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 105
SET. . . . . . . . . . . . . . . . . . . . . . . . . . . 94,99,103

###### **202**

<!-- page: 205 -->
#### **MEMO**

###### **I**

###### **203**

<!-- page: 206 -->
#### **REVISIONS**

*The manual number is given on the bottom left of the back cover.

Japanese manual number: SH-080023-AD

This manual confers no industrial property rights of any other kind, nor does it confer any patent licenses. Mitsubishi Electric Corporation cannot be held
responsible for any problems involving industrial property rights which may occur as a result of using the contents noted in this manual.

 1999 MITSUBISHI ELECTRIC CORPORATION

###### **204**

<!-- page: 207 -->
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

###### **205**

<!-- page: 208 -->
#### **TRADEMARKS**

Ethernet is a registered trademark of Fuji Xerox Corporation in Japan.

Microsoft and Windows are either registered trademarks or trademarks of Microsoft Corporation in the United States and/or

other countries.

Unicode is either a registered trademark or a trademark of Unicode, Inc. in the United States and other countries.

The company names, system names and product names mentioned in this manual are either registered trademarks or

trademarks of their respective companies.

In some cases, trademark symbols such as ' [] ' or ' [] ' are not specified in this manual.

###### **206**

SH(NA)-080041-X

<!-- page: 209 -->


<!-- page: 210 -->
SH(NA)-080041-X(1809)MEE
MODEL: QNA/QCPU-P(SF)-E
MODEL CODE: 13JF60

HEAD OFFICE : TOKYO BUILDING, 2-7-3 MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310, JAPAN

NAGOYA WORKS : 1-14, YADA-MINAMI 5-CHOME, HIGASHI-KU, NAGOYA, JAPAN

When exported from Japan, this manual does not require application to the
Ministry of Economy, Trade and Industry for service transaction permission.

Specifications subject to change without notice.
