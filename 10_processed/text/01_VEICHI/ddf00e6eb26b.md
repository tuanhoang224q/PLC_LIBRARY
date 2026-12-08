---
doc_id: ddf00e6eb26b
source: 00_raw/01_VEICHI/vc-24v5pow-user-manual-v1.0_f038d98dd93d.pdf
pages: 4
---

<!-- page: 1 -->
**VC-24V5POW Expansion Power Module User Manual**

Thank you for purchasing the VC-24V5POW extended power module developed and produced by Suzhou VEICHI Electric Technology
Co., Ltd. Before using our company's VC series PLC products, please read this manual carefully, so as to have a clearer grasp of the
characteristics of the product and to install and use it correctly. Apply more securely and take full advantage of the product's rich
functionality.

**Hints:**

Before starting to use, please read the operating instructions and precautions carefully to reduce the occurrence of accidents. The personnel
responsible for product installation and operation must be strictly trained, abide by the safety regulations of the relevant industry, strictly
abide by the relevant equipment precautions and special safety instructions provided in this manual, and operate the equipment according
to the correct operation method.

1 Interface description

1.1 Interface description

The expansion interface and user terminal of VC-24V5POW are covered with covers, as shown in Figure 1-1.

Figure 1-1 Appearance of the module interface

1.2 Product model description

### VC- 24V5 POW

POW（Power Supply）

24V5（24V to 5V）

VC:VEICHI programmable controller

Figure 1-2 Product model description

1.3 Terminal Definition

|Serial<br>number|Tagging I|nstructions|Serial<br>number|Tagging|Instructions|
|---|---|---|---|---|---|
|01|24V<br>P<br>p|ower supply 24V<br>ositive|<br>02|COM|Power<br>supply<br>24V<br>negative|
|03|<br>||04|PG|ground terminal|

Table 1-3 Terminal Definition Table

**Instructions:** In order to supply power to other expansion modules, the expansion power supply module needs an external 24V power

1

<!-- page: 2 -->
supply, and the expansion power supply needs to be superior to or at the same time as the main module, otherwise it will affect the main
module to identify the expansion module.

1.4 Accessed systems

Through the expansion interface, the VC-24V5POW can be connected with the VC series PLC main module or other right expansion
modules. Its expansion interface can also be used to connect other expansion modules of the same model or different models of the VC
series. As shown in Figure 1-4.

Push Right Push left

VC1-1614MAR

Figure 1-4 Schematic diagram of connection with the main module and other expansion modules

1.5 Wiring Instructions

**5** aspects that must be paid attention to when wiring:

1. During installation and wiring, make sure that the external power supply is turned off to prevent electric shock and damage to the module;

2. It is recommended to connect the power supply through an external 24V switching power supply and use a twisted pair shielded cable.
Cables should be kept away from power cords or other wires that may cause electrical interference.

3. After the power is turned on, the PWR indicator light indicates that the power supply is in working state. If it does not light up, please
consider the abnormal power input and the possibility of module failure.

4. If there is excessive electrical interference, connect the module ground terminal PG.

5. Do not use the empty pins on the user terminals.

6. In order to ensure that the main module can successfully identify all modules, please ensure that the expansion power module is powered
on first or at the same time.

2 Instructions for use

2.1 Power Specifications

Project Instructions

Input voltage Input voltage range 18~30VDC

The output
Output voltage and current rating 5V/1.5A
voltage

Operating
-25℃~55℃
temperature

IP rating IP20

Table 2-1 Power Specifications

2.2 Indicator light description

Project Instructions

When the PWR light is on, it means that 5V is output normally and the module is
Signal indicator
working normally.
Expansion module rear-level interface Connect the rear-level module, does not support hot swap

Expansion module front-end interface Connect to the front-end module, does not support hot swap

Table 2-2 Indicator description

<!-- page: 3 -->
3 Installation

3.1 Dimensions

3.2 Installation method

Figure 3-1 Dimensions and mounting hole dimensions (unit: mm)

The installation method is the same as that of the main module, please refer to "VC Series Programmable Controller User Manual" for
details. The installation schematic is shown in Figure 5-2.

|RUN VEICHI<br>VERCR-24V5POW<br>+24<br>COM<br>V1+PG<br>0I UN T1 10 00 00 0PW0 1 1R1 1 R1 10 02 22 2UN0 1 13 3 E1 1R0 04 44 4R1 10 05 55 50 1 06 6 610 077 1 V3+I+ 1- 2-V VI<br>VCV 1E -I 16C 1H 4I V2+<br>MAR 0 11 0 33 7 I2+ I<br>V4+I3+ 3-VI<br>wide DIN slot I4+ 4-VI||RUN VEI<br>VERCR-24V5PO<br>+24<br>COM<br>V1+PG<br>1 V2+I+1-VI<br>V3+I2+ 2-VI<br>V4+I3+ 3-VI<br>I4+ 4-VI|CHI<br>W|
|---|---|---|---|
|wide DIN slot<br>IN<br>0UT<br>PWR RUN ERR<br>00<br>01<br>02<br>03<br>04<br>05<br>06<br>07<br>10<br>11<br>12<br>13<br>14<br>15<br>16<br>17<br>00<br>01<br>02<br>03<br>04<br>05<br>06<br>07<br>10<br>11<br>12<br>13<br>14<br>15<br>VC1-1614MAR<br>VEICHI<br>RUN<br>ERR<br>VC-24V5POW<br>VEICHI<br>24<br>+<br>V1+<br>I1+<br>PG<br>COM<br>VI<br>1-<br>V2+<br>I2+ VI<br>2-<br>V3+<br>I3+ VI<br>3-<br>V4+<br>I4+ VI<br>4-|IN<br>0UT<br>PWR RUN ERR<br>00<br>01<br>02<br>03<br>04<br>05<br>06<br>07<br>10<br>11<br>12<br>13<br>14<br>15<br>16<br>17<br>00<br>01<br>02<br>03<br>04<br>05<br>06<br>07<br>10<br>11<br>12<br>13<br>14<br>15<br>VC1-1614MAR<br>VEICHI|||

Push back the DIN slot clip

Figure 3-2 Using DIN slot to install and fix

4 Run Check

4.1 Routine Inspection

1. Check that the analog input wiring meets the requirements (see1.5 Wiring Instructions).

2. Check whether the VC-24V5POW expansion interface is reliably inserted into the expansion interface.

3. Check whether the 5V and 24V power supplies are overloaded.

4. Check the application to ensure that the correct operating method and parameter range are selected in the application.

5. Set the VC main module to RUN state.

4.2 Troubleshooting

If the VC-24V5POW does not operate normally, please check the following items.

●Check the status of the main module "ERR" indicator;

Blinking: Check the connection of the expansion module and whether the configuration model of the special module is consistent with the
actual connection module model;

Off: The expansion interface is connected correctly;

●Check the analog wiring.

Confirm the wiring is correct, please refer to Figure 1-5 wiring method;

●Check the status of the "PWR" indicator of this module

On: 5Vdc power output is normal.

Off: The circuit does not output 5Vdc power supply or the indicator light is damaged;

●Check the power-on sequence to ensure that the expansion module is powered on before or at the same time as the main module. And

3

<!-- page: 4 -->
check whether the wiring of the front and rear modules is normal.

Information for users

1. The warranty scope refers to the programmable controller body.

2. The warranty period is 18 months. Under normal use during the warranty period, our company will repair the product for free.

3. The starting time of the warranty period is the date of manufacture and ex-factory of the product. The machine code is the only basis for
judging the warranty period. Equipment without machine code will be treated as out-of-warranty.

4. Even within the warranty period, a certain repair fee will be charged if the following conditions occur:

Machine failure caused by not operating in accordance with the user manual;

Machine damage caused by fire, flood, abnormal voltage, etc.;

Damage caused by using the programmable controller for abnormal functions.

5. The service fee is calculated according to the actual cost. If there is another contract, the contract will be dealt with first.

6. Please be sure to keep this card and present it to the maintenance unit during the warranty period.

7. If you have any questions, you can contact the agent, or contact our company directly.

Suzhou VEICHI Electrical Technology Co.Ltd.

Customer Service Center in China

address: No. 1000, Songjia Road, Wuzhong Economic and Technological Development Zone

Tel: 0512-66171988 Fax: 0512-6617-3610

Service Hotline: 400-600-0303W ebsite: www.veichi.com

Data version V1.0 Archive time 2021-07-30

Copyright, all rights reserved. Contents are subject to change without prior notice.

# **VEICHI Product warranty card**

|Customer<br>Information|Unit address:||
|---|---|---|
|<br> <br> <br>**Customer**<br>**Information**|**Company name:**|**Contact:**|
|<br> <br> <br>**Customer**<br>**Information**|**Company name:**|**Contact number:**|
|<br> <br> <br> <br>**Product**<br>**information**|**Product number:**<br> <br>||
|<br> <br> <br> <br>**Product**<br>**information**|**Body barcode:**<br> <br>||
|<br> <br> <br> <br>**Product**<br>**information**|**Agency name:**<br>||
|<br>**Fault**<br>**information**|**Repair time and content:**<br>**Repair man:**||
|<br>**Mailing**<br>**address**|**Suzhou VEICHI Electrical Technology Co. Ltd**<br>**Address:NO.1000 Songjia Avenue,Guoxiang Street,Wuz**<br>**hong District,Suzhou,China 215124**||
