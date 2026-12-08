---
doc_id: ffc78f7ceb71
source: 00_raw/09_PANASONIC/mn_fp0_thermocouple_technical_pid_en_ced708ef95d8.pdf
pages: 32
---

<!-- page: 1 -->
###### PROGRAMMABLE CONTROLLER
#### FP0 Thermocouple Unit
# Technical Manual

[Applicable Models]

FP0-TC4
FP0-TC8

WUME-FP0TC-03

2026.6 industry.panasonic.com/

<!-- page: 2 -->
### **Safety Precautions**

Observe the following notices to ensure personal safety or to prevent accidents.
To ensure that you use this product correctly, read this User’s Manual thoroughly before use.
Make sure that you fully understand the product and information on safety.
This manual uses two safety flags to indicate different levels of danger.
###### **WARNING**

**If critical situations that could lead to user’s death or serious injury is assumed by**
**mishandling of the product.**
-Always take precautions to ensure the overall safety of your system, so that the whole system
remains safe in the event of failure of this product or other external factor.
-Do not use this product in areas with inflammable gas. It could lead to an explosion.
-Exposing this product to excessive heat or open flames could cause damage to the lithium
battery or other electronic parts.
###### **CAUTION**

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
### **Copyright / Trademarks**

-This manual and its contents are copyrighted.
-You may not copy this manual, in whole or part, without written consent of Panasonic Industry
Co., Ltd.
-Windows is a registered trademark of Microsoft Corporation in the United States and other
countries.
-All other company names and product names are trademarks or registered trademarks of
their respective owners.

PLC_ORG

<!-- page: 3 -->
## **Table of Contents**

**Precautions before Usage**

**1 Unit Outlines .............................................................................................................................. 3**

1.1 Functions ............................................................................................................................................................................................................. 3

1.2 Model ..................................................................................................................................................................................................................... 3

1.3 Unit Connection Limit ..................................................................................................................................................................................... 3

**2 Part Names and Functions ........................................................................................................ 4**

**3 Input Range Setting Switch ....................................................................................................... 5**

**4 Wiring ......................................................................................................................................... 6**

4.1 Wiring of Screw Terminal Block Type ...................................................................................................................................................... 8

4.2 Wiring of Push-in Terminal Block Type ................................................................................................................................................ 10

**5 Conversion Characteristic ....................................................................................................... 14**

**6 What is Averaging ?................................................................................................................. 16**

**7 I/O Allocations and Program ................................................................................................... 17**

7.1 I/O No. ............................................................................................................................................................................................................... 17

7.2 Program ............................................................................................................................................................................................................. 18

**8 When Error Occurred ............................................................................................................... 21**

8.1 What to Do ....................................................................................................................................................................................................... 21

8.2 Digital Value when Out of Range ............................................................................................................................................................ 21

**9 Specifications........................................................................................................................... 22**

9.1 Specifications .................................................................................................................................................................................................. 22

9.2 Dimensions ....................................................................................................................................................................................................... 25

1

<!-- page: 4 -->
## **Precautions before Usage**

**- Accuracy**
・ Connecting/disconnecting the Thermocouple input terminal block while the Thermocouple Unit is ON will

lower accuracy temporarily. Accordingly, use the temperature data obtained 15 minutes after its action.
・ When a high-accurate temperature data is required, use the temperature data obtained 15 minutes after

turning ON the Thermocouple Unit. (However, the temperature data within 15 minutes is also within the
Indication accuracy range.)
・ A rapid temperature change in the Thermocouple Unit might change the temperature data temporarily.
・ The direct air (wind) from the cooling fan built in the control panel etc. to the Thermocouple Unit will lower

accuracy. Prevent direct air.

**- Programming**
・ From Power-ON to the converted data Ready, the digital value will be K8001 or K16001. Create a ladder

program not to use the data obtained during that period.
・ When the thermocouple is broken, the digital value will change to K8000 or K16000 within 70 seconds.

Practice in the ladder program a process for avoiding risk, would result from a broken thermocouple, and
exchange the thermocouple.
・ When the Input range setting switch is set for 4 channels or more, use a program described in “7.2

Program>, without fail.

## **Abbreviated Notation of Products**

The following abbreviations are used in this manual.

|Thermocouple input points|Connection type|Product No.|Abbreviation|
|---|---|---|---|
|4 points|Screw terminal block|AFP0420|FP0-TC4|
|4 points|Push-in terminal block|AFP0420U||
|8 points|Screw terminal block|AFP0421|FP0-TC8|
|8 points|Push-in terminal block|AFP0421U||

2

<!-- page: 5 -->
# **1 Unit Outlines**

## **1.1 Functions**

**1. Thermocouple input unit for FP0/FP** Σ **Control Unit**
The temperature data obtained using the thermocouple is converted to the digital value to be read into the
FP0/ FP Σ Control Unit.

**2. Thermocouple types K, J, T and R are available.**

**3. Three temperature measurement ranges are available.**
-100.0 to +500.0 (Thermocouple types: K and J)
-100.0 to +400.0 (Thermocouple type : T)
0.0 to +1500.0 (Thermocouple type : R)

**4. The data can be converted to Celsius or Fahrenheit.**
The temperature data measured using the sensor is converted to degree Celsius or the degree
Fahrenheit is inside the Thermocouple Unit.

**5. The averaging function is installed.**
The converted data (degree Celsius or Fahrenheit) is averaged, so that even unstable input signals can
be properly read.

**6. The broken-thermocouple detector is attached.**
A thermocouple, broken, can be detected.

## **1.2 Model**

|Product name|Specifications|Connection type|Product No.|
|---|---|---|---|
|FP0 Thermocouple unit|Input 4ch<br>K, J, T, R thermocouples|Screw terminal block<br>|AFP0420|
|FP0 Thermocouple unit|Input 4ch<br>K, J, T, R thermocouples|Push-in terminal block<br>|AFP0420U<br>|
|FP0 Thermocouple unit|Input 8ch<br>K, J, T, R thermocouples|Screw terminal block<br>|AFP0421|
|FP0 Thermocouple unit|Input 8ch<br>K, J, T, R thermocouples|Push-in terminal block|AFP0421U|

## **1.3 Unit Connection Limit**

**- Number limit**

Up to three expansion units can be connected with the Control Unit.

**- Position limit**

Install the thermocouple unit on the right side of the other expansion unit. If it is installed on the left side, the
Indication accuracy will deteriorate.

3

<!-- page: 6 -->
# **2 Part Names and Functions**

**- Thermocouple Unit**

Note: The above figure shows the screw terminal block type. The push-in terminal block type has a different shape.

① **Input range setting switch**

Changes between the input ranges (thermocouple types). Only the same range setting is available for all
channels. (The setting cannot be specified per channel.)

② **Thermocouple input terminal block (9-pin)**

Connect the thermocouples.

③ **Expansion connector**

Connects the expansion unit to the internal circuit of the Control Unit.

④ **DIN rail attachment lever (One-touch hook)**

The unit can be installed to the DIN rail through one-touch operation.
This is also used for installing the unit to the FP0 Slim Type Mounting Plate (AFP0803).

⑤ **Expansion hook**

Fixes the expansion unit with the Control Unit.

4

<!-- page: 7 -->
# **3 Input Range Setting Switch**

**- Input range setting switch**

1

2

MODE 3
4
5

(The following switch settings are read once when the Control Unit is turned ON. No change will not be
reflected even if made while ON.)

**1) Input range setting switch**

||OFF ON||||
|---|---|---|---|---|
|MODE SW<br>1 <br>2|||||
|Thermocouple type|K|J|T|R|

**2) Temperature unit switch**

||OFF ON||
|---|---|---|
|MODE SW<br>3|||
|Unit|℃|℉|

**3) Input channel selection switch**

||OFF ON||||
|---|---|---|---|---|
|MODE SW<br> 4<br>5|||||
|Input channel|CH0, 1|CH0 to CH3|CH0 to CH5|CH0 to CH7|
|Number of input<br>channels|2|4|6 *|8 *|

- Do not specify it for 4-channel input type.

5

<!-- page: 8 -->
# **4 Wiring**

**- Terminal layout and Wiring diagram**

**- Precautions for thermocouple input signal wiring**

・ Connect the thermocouple in accordance with the polarity of the thermocouple.
・ When extending the signal line of a thermocouple, use the compensating conductor of the thermocouple
to be used. (It is recommended to use a sealed conductor and ground it.)
・ Do not use AC line or bundled wires for the thermocouple input signal wires.

**- Input line wiring**

・ Keep the space more than 100mm between the input line and the power line/high-voltage line.
・ It is recommended grounding the unit using the insulated compensating wire.

6

<!-- page: 9 -->
**- Input terminal block**

|Pin No.|Name|Function|
|---|---|---|
|1|CH.0 +|CH0 + thermocouple input|
|2|CH.0 -|CH0 - thermocouple input|
|3|CH.1 +|CH1 + thermocouple input|
|4|CH.1 -|CH1 - thermocouple input|
|5|CH.2 +|CH2 + thermocouple input|
|6|CH.2 -|CH2 - thermocouple input|
|7|CH.3 +|CH3 + thermocouple input|
|8|CH.3 -|CH3 - thermocouple input|
|9|NC|No connection|

The following Pins are for FP0-TC8 only.

|1|CH.4 +|CH4 + thermocouple input|
|---|---|---|
|2|CH.4 -|CH4 - thermocouple input|
|3|CH.5 +|CH5 + thermocouple input|
|4|CH.5 -|CH5 - thermocouple input|
|5|CH.6 +|CH6 + thermocouple input|
|6|CH.6 -|CH6 - thermocouple input|
|7|CH.7 +|CH7 + thermocouple input|
|8|CH.7 -|CH7 - thermocouple input|
|9|NC|No connection|

- Where between channels are insulated using the Photo Mos relay.

7

<!-- page: 10 -->
## **4.1 Wiring of Screw Terminal Block Type**

**Attached terminal block/Suitable wires**
A screw-down connection type is used for the terminal block. The suitable wires are given below.

**Terminal block socket**
The terminal socket manufactured by Phoenix Contact is used.

|No. of pins|Model Number|
|---|---|
|9 pins|MC1,5/9-ST-3,5|

**Suitable wires (Twisted wire)**

|Size|Nominal cross-sectional area|
|---|---|
|AWG#28 to 16|0.08 mm2 to 1.25 mm2|

**Pole terminal**
If a pole terminal is being used, the following models manufactured by Phoenix Contact Co. should be used.

|Manufacturer|Cross-sectional<br>area (mm2)|Size|Model Number||
|---|---|---|---|---|
|**Manufacturer**|**Cross-sectional**<br>**area (mm2) **|**Size**|**With insulating**<br>**sleeve**|**Without insulating**<br>**sleeve**|
|Phoenix<br>Contact Co.|0.25|AWG #24|AI 0,25 - 6 BU|A 0,25 - 7|
|Phoenix<br>Contact Co.|0.34|AWG #22|AI 0.34 - 6 TQ|A 0,34 - 7|
|Phoenix<br>Contact Co.|0.50|AWG #20|AI 0,5 - 6 WH|A 0,5 - 6|
|Phoenix<br>Contact Co.|0.75|AWG #18|AI 0,75 - 6 GY|A 0,75 - 6|
|Phoenix<br>Contact Co.|1.00|AWG #18|-|A 1 - 60|
|Phoenix<br>Contact Co.|0.52|AWG #20 (for 2<br>pcs)|AI - TWIN 2 <br>0.5 - 8 WH|-|

**Pressure welding tool for pole terminals**

|Manufacturer|Model Number|
|---|---|
|Phoenix Contact Co.|CRIMPFOX 6|

**For tightening the terminal block**
When tightening the terminals of the terminal block, use a screwdriver (Product No. 1205037) with a blade size of 0.4 x
2.5 (Part No. SZS 0,4x2,5).
The tightening torque should be 0.22 to 0.25 N m (2.3 to 2.5 kgf-cm) or less.

8

<!-- page: 11 -->
**Wiring method**

**(1) Remove a portion of the wire's insulation.**

**(2) Insert the wire into the terminal block until it contacts the back of the block socket, and then tighten the**
**screw clockwise to fix the wire in place. (The tightening torque: 0.22 to 0.25 N m (2.3 to 2.5 kgf-cm))**

**Notes for wiring**

- When removing the wire's insulation, be careful not to scratch the core wire.

- Do not twist the wires to connect them.

- Do not solder the wires to connect them. The solder may break due to vibration.

- After wiring, make sure stress is not applied to the wire.

- In the terminal block socket construction, if the wire is fastened upon counterclockwise rotation of the screw, the

connection is faulty. Disconnect the wire, check the terminal hole, and then re-connect the wire.

9

<!-- page: 12 -->
## **4.2 Wiring of Push-in Terminal Block Type**

**Supplied connector**
A spring-loaded connection type is used for the connector.

**Supplied connector socket**

|Manufacturer|Model Number|
|---|---|
|Phoenix Conta|ct Co. FK-MCP 1,5/ 9-ST-3,5|

**Notes for wiring**

- When removing the wire's insulation, be careful not to scratch the core wire.

- After wiring, make sure stress is not applied to the wire.

- Do not solder the core wire. Soldering may cause wire breakage due to vibration.

- Do not apply stress on the cable after wiring.

- Handle with care to avoid injury caused by the edge of the connector.

- Insert only one wire per terminal.

##### **4.2.1 Wiring method of twisted wires**

**Suitable wires (Twisted wire)**

|Size|Nominal cross-sectional area|
|---|---|
|AWG #26 to 1|6<br>0.14 mm2 to 1.25 mm2|

**Wiring method**
**(1) Remove a portion of the wire's insulation.**

10

<!-- page: 13 -->
11
(3) While holding down the button, insert the wire until it hits the end.

(4) After inserting the wire, please confirm that it cannot be disconnected.

<!-- page: 14 -->
##### **4.2.2 Wiring method of pole terminals**

Please refer to the following suitable products for wiring.

**Suitable wire when connecting pole terminals (Twisted wire)**

|Connection|Size|Nominal cross-sectional area|
|---|---|---|
|Pole terminal without insulating sleeve|AWG #24 to 16|0.25 mm² to 1.25 mm²|
|Pole terminal with insulating sleeve|AWG #24 to 20|0.25 mm² to 0.5 mm²|

**Pressure welding tool for pole terminals**

|Manufacturer|Model Number|
|---|---|
|Phoenix Contact Co.|CRIMPFOX 6|

**Wiring method**
**(1) Remove a portion of the wire's insulation.**

**(2)** **Attach the pole terminal to the core wire section. When attaching, do not twist the core wire.**

**(3)** **After attaching the pole terminal, press-fit the terminal with a pressure connection tool for the pole terminal.**
**(4)** **After press-fitting the wire, insert it into this product.**

12

<!-- page: 15 -->
##### **4.2.3 How to remove wires**

**ng method** ** ress a flat-blade screwdriver o**   **While holding down the button,**

13

<!-- page: 16 -->
# **5 Conversion Characteristic**

**-** **K and J range (-100.0** ℃ **to 500.0** ℃ **)** **-** **T range (-100.0** ℃ **to 400.0** ℃ **)**

**When the input out of the range is made** **When the input out of the range is made**

|Input|converted to|
|---|---|
|-100.1℃ Max.|K -1001|
|500.1℃ Min.|K 5001 or K 8000|
|When the thermocouple<br>is broken|K 8000|

|Input|converted to|
|---|---|
|- 100.1℃ Max.|K -1001|
|400.1℃ Min.|K 4001 or K 8000|
|When the thermocouple<br>is broken|K 8000|

**- R range (0.0** ℃ **to 1500.0** ℃ **)**

**When the input out of the range is made**

|Input|converted to|
|---|---|
|0.0℃ Max.|K 0|
|1500.1℃ Min.|K 15001 or K 16000|
|When the thermocouple<br>is broken|K 16000|

14

<!-- page: 17 -->
**- K and J range (-148.0** ℉ **to 790.0** ℉ **)** **- T range (-148.0** ℉ **to 752.0** ℉ **)**

|Input|converted to|
|---|---|
|148.1℉ Max.|K -1481|
|790.1℉ Min.|K 7901 or K 8000|
|When the<br>thermocouple is<br>broken|K 8000|

**- R range(32.0** ℉ **to 1590.0** ℉ **)**

|When the input out of|the range is made|
|---|---|
|**Input**|**converted to**|
|-148.1℉ Max.|K -1481|
|752.1℉ Min.|K 7521 or K 8000|
|When the<br>thermocouple is<br>broken|K 8000|

**When the input out of the range is made**

|Input|converted to|
|---|---|
|32.0℉ Max.|K 320|
|1590.1℉ Min.|K 15901 or K 16000|
|When the<br>thermocouple is<br>broken|K 16000|

**Note:** The measurement range available for degree Celsius is not available for degree
Fahrenheit, of which the upper-limit measurement is set lower than degree Celsius, since
the digital value (temperature value displayed) for degree Fahrenheit is bigger than that for
degree Celsius.

15

<!-- page: 18 -->
# **6 What is Averaging?**

The following are processed inside the Thermocouple Unit.
The example below is for when the number of the input channels is 2. (The input range setting switches,
No.4 and No.5, are OFF.)

The values for the 6-time measurements, from the latest 8-time measurements, excluding the Max. and the
Min., are averaged and the newest average is always output to WX2 and WX3. (The decimal fractions are
rounded off.)

16

<!-- page: 19 -->
# **7 I/O Allocations and Program**

## 7.1 I/O No.

**- I/O No.**

**Note: *** Install the thermocouple unit on the right side of another expansion unit. If it is installed on the

left side, the Indication accuracy will deteriorate.

***** In case of three expansion units (1 of which is the Thermocouple Unit): Mount the
Thermocouple Unit in the place of Expansion Unit, 3.
*In case of three expansion units (2 of which is the Thermocouple Unit): Mount the
Thermocouple Unit in the places of Expansion Units, 2 and 3.

- The data from each channel is assigned as the I/O data to the data registers below when the A/D Converter
Unit is installed in the above unit configuration.

|Thermocouple Unit<br>input channel|Expansion Unit 1|Expansion Unit 2|Expansion Unit 3|
|---|---|---|---|
|CH0, 2, 4, 6|WX2|WX4|WX6|
|CH1, 3, 5, 7|WX3|WX5|WX7|

**- Example of the I/O allocations**

The converted data for channels when the Thermocouple Unit is installed in Expansion Unit 1 and its
assignment to WX2 and WX3

WX3 WX2

Converted data for CH 0, 2, 4 and 6

Conversion data switch flag

|A1|A0|WX3|WX2|
|---|---|---|---|
|0||CH1 data|CH0 data|
|0|1|CH3 data|CH2 data|
|1|0|CH5 data|CH4 data|
|1||CH7 data|CH6 data|

17

<!-- page: 20 -->
## 7.2 Program

##### 7.2.1 Thermocouple Types K, J and T

**- Ladder program to read the data from input channels**

The program to store in the data registers, DT0 to DT7, the temperature
data for CH0 to CH7 of the Thermocouple Unit installed on the 1st.

**Reference:** “7.1 I/O No.”.

18

<!-- page: 21 -->
**- Conversion data switch flag**
When transferring the data from the Thermocouple Unit to the Control Unit, it is converted to the 32-bit data
including the channel information. The data for WX2 can be used as is, but the following process is required
for the WX3 data since its higher 2 bits are used as a conversion data switch flag.

**- What to do**
When the temperature data is negative, the data for WX2 and WX3 will be two’s complement.
That is, bit F for WX2 and bit D for WX3 will be “1”.
The higher 2 bits for WX3 are used as the conversion data switch flag, so that masking using “00” is
needed when the conversion data is positive, using “11” when negative.

|Data for CH3|WX3|→|Data after masked|
|---|---|---|---|
|1 <br>|0100000000000001<br>|→ <br>|0000000000000001<br>|
|-1|0111111111111111|→|1111111111111111|

The above values to be masked.

**Note:** X3D, X3E, X3F, WX2 and WX3 are changed depending on where the Thermocouple Unit is
installed.

19

<!-- page: 22 -->
##### 7.2.2 Thermocouple Types, R

**- Ladder program to read the data from input channels**

The program to store in the data registers, DT0 to DT7, the temperature data for CH0 to CH7, of the
Thermocouple Unit installed on the first.

**Reference:** “7.1 I/O No.”.

**- Conversion data switch flag**

When transferring the data from the Thermocouple Unit to the Control Unit, it is converted to the 32-bit data
including the channel information. The data for WX2 can be used as is, but the following process is required
for the WX3 data since its higher 2 bits are used as a conversion data switch flag.

**- What to do**

The temperature data is positive only, so that the data of bit 0 to bit F for WX2 and bit 0 to bit D for WX3
can be handled intact as a temperature.
The higher two bits for WX3 are used as the conversion data switch flag, so that masking using “00” is
needed.

|Data for CH3|WX3|→|Data after masked|
|---|---|---|---|
|1|0100000000000001|→|0000000000000001|

The above values to be masked

Conversion data switch flag

**Note:** X3E, X3F, WX2 and WX3 are changed depending on where the Thermocouple Unit is

installed.

20

<!-- page: 23 -->
# **8 When Error Occurred**

## 8.1 What to Do

What to do ①
Check whether the input signal lines are properly connected.
When the thermocouple is not connected properly or broken, K8000 is displayed for the
Thermocouple type K, J and T and K16000 for R.

What to do ②
Check whether the Input range setting switch (, which specifies the allowable temperature range,
the thermocouple type and the valid channel) are properly set.

What to do ③
Use the program described in “7.2 Program” when the number of input channels are more than 4.

## 8.2 Digital Value when Out of Range

When the input of the FP0 Thermocouple Unit is out of the range, the digital values below are displayed.

||K, J range||T range||R range||
|---|---|---|---|---|---|---|
||℃|℉|℃|℉|℃|℉|
|**The temp-measured**<br>**>the upper limit**|5001 or<br>8000|7901 or<br>8000|4001 or<br>8000|7521 or<br>8000|15001 or<br>16000|15901 or<br>16000|
|**The temp-measured**<br>**<the lower limit**|- 1001|- 1481|- 1001|- 1481|0|32|
|**The thermocouple is**<br>**connected improperly**<br>**or broken**|8000||||16000||

21

<!-- page: 24 -->
# **9 Specifications**

## 9.1 Specifications

|- General specifications||
|---|---|
|**Item**|**Specifications**|
|Consumption current increased<br>for the Control Unit|25mA Max. (24V DC)|
|Operating ambient temperature|0℃ to +55℃|
|Storage ambient temperature|-20℃ to +70℃|
|Operating ambient humidity|30%RH to 85%RH (at25C no condensing)|
|Storage ambient humidity|30%RH to 85%RH (at25C no condensing)|
|Withstand voltage|between “all the thermocouple input terminals” and “all the Control<br>unit power/functional earth terminals”: 500V AC for 1min.<br>between thermocouple input terminal channels: 200V AC for 1 min.|
|Insulation resistance|between “all the thermocouple input terminals” and “all the Control<br>unit power/functional earth terminals”: more than 100MΩ <br>(Testing voltage: 500V DC)|
|Vibration resistance|10Hz to 55Hz 1 sweep/min. with double amplitude in 0.75mm<br>for 10 min. on 3 axes (toward X, Y and Z directions)|
|Shock resistance|98m/s2 for 4 times on 3 axes (toward X, Y and Z directions)|
|Noise immunity|1000V [P-P] Pulse width 50ns, 1µs (using noise simulator)|
|Operating condition|Must be free from corrosive gases and excessive dust.|
|CE and UKCA marking directive<br>compliance|CE marking (EMC Directive, RoHS Directive)<br>UKCA marking (EMC Regulations, RoHS Regulations)|
|Overvoltage category|Category II|
|Altitude:|2,000m above sea level or lower|
|Pollution degree|Pollution degree 2|
|Weight|about 85g (FP0-TC4)<br>about 95g (FP0-TC8)|

22

<!-- page: 25 -->
|- Input specifications|||
|---|---|---|
|**Item**|**Specification**||
|Input point|**AFP0420/AFP0420U**<br>Up to 4 channels per unit (The number of Input points can be changed 2<br>and 4 channels are available.)<br>**AFP0421/AFP0421U**<br>Up to 8 channels per unit (The number of Input points can be changed <br>2, 4, 6 and 8 channels are available.)||
|Input range|Thermocouple types K, J|-100.0℃ to 500.0℃*8<br>-148.0℉ to 790.0℉*1*8|
|Input range|Thermocouple type T|-100.0℃ to 400.0℃*8<br>-148.0℉ to 752.0℉*1*8|
|Input range|Thermocouple type R|0.0℃ to 1500.0℃ <br>32.0℉ to 1590.0℉*1|
|Digital output|K and J (when using℃) <br>: K - 1000 to K 5000<br>K and J (when using℉) <br>: K - 1480 to K 7900*1||
|Digital output|When range over using(℃) : K -1001, K 5001 or K 8000<br>When range over using(℉) <br>: K -1481, K 7901 or K 8000||
|Digital output|(when the thermocouple Broken: K 8000) *2 <br>(Until the temperature can be measured at the initial startup: K 8001) *3||
|Digital output|T (when using℃) <br>: K - 1000 to K 4000<br>T (when using℉) <br>: K - 1480 to K 7520*1||
|Digital output|When range over using(℃) : K -1001, K 4001 or K 8000<br>When range over using(℉) <br>: K -1481, K 7521 or K 8000||
|Digital output|(when the thermocouple Broken: K 8000) *2 <br>(Until the temperature can be measured at the initial startup: K 8001) *3||
|Digital output|R (when using℃) <br>: K 0 to K 15000<br>R (when using℉) <br>: K 320 to K 15900*1||
|Digital output|When range over using(℃) : K 0,<br>K 15001 or K 16000<br>When range over using(℉) <br>: K 0,<br>K 15901 or K 16000||
|Digital output|(when the thermocouple Broken: K 16000) *2 <br>(Until the temperature can be measured at the initial startup: K 16001) *3||
|Resolution|0.1℃ <br>||
|Sampling cycle*5|300 ms<br>: when using 2 channels for input points*4<br>500 ms<br>: when using 4 channels for input points*4<br>700 ms<br>: when using 6 channels for input points*4<br>900 ms<br>: when using 8 channels for input points*4||
|Indication accuracy|<br>K and J and T±0.2% F.S. (at 25℃) *8 <br>±0.4% F.S. (at 0 to +55℃) *8||
|Indication accuracy|R <br> ±0.2% F.S. (at 25℃) <br>±0.4% F.S. (at 0 to +55℃)||
|Reference junction<br>compensation<br>accuracy|1.0℃||
|Input impedance|more than 1MΩ||
|Insulation method|・between thermocouple input terminals and Control Unit internal circuits<br>Photo-coupler insulation/DC-DC insulation<br>・between thermocouple input terminal channels<br>Photo Mos relay insulation||
|Input/Output points|Input 32 points<br>16 points for WX2, 4, 6: Analog input CH0, 2, 4, 6 (WX2) *6*7 <br>16 points for WX3, 5, 7: Analog input CH1, 3, 5, 7 (WX3) *6*7<br>Output  32 points (reserved.)||

23

<!-- page: 26 -->
*1 The measurement range available for degree Celsius is not available for degree Fahrenheit, of which the
upper-limit measurement is set lower than degree Celsius, since the digital value (temperature value
displayed) for degree Fahrenheit is bigger than that for degree Celsius.
*2 When the thermocouple is broken, the digital value will become K8000 or K16000 within 70 seconds
since broken. Practice in the ladder program a process for avoiding a risk, would be resulting from a
broken thermocouple, and exchange the thermocouple.
*3 Until the conversion data is ready after the initial startup was made, the digital value shows K8001
or K16001. Those are not temperature data. Create a ladder program, so that they are not acquired as
a temperature data.
*4 The settings of the Input channel selection switch.
*5 Conversion values for 6-time measurements (6 from the latest 8 measurements, excluding Max. and
Min.) are averaged, so it takes time for the digital value to be displayed due to the rapid temperature
change.
*6 The Control Unit reads the data for 2 channels per 1 scan by the Control Unit.
Read the data using the program described in 7.2.
*7 These changes depend on where the Thermocouple Unit is installed. (This is when the Thermocouple
Unit is installed on the first.)
*8 If the measurement temperature is below -50 ℃ /-58 ℉, temperature measurement is possible, but
accuracy cannot be guaranteed.

**-** **Insulation outline**

Thermocouple Unit

circuit

Max.）

24

||Photo-coupler<br>insulation||
|---|---|---|
|D|C-DC convert<br>insulation|er|

<!-- page: 27 -->
## 9.2 Dimensions

##### 9.2.1 Screw Terminal Block Type

**AFP0420**

**AFP0421**

25

<!-- page: 28 -->
##### 9.2.2 Push-in Terminal Block Type

**AFP0420U**

**AFP0421U**

26

<!-- page: 29 -->
##### **Record of changes**

|Manual No.|Date|Description of changes|
|---|---|---|
|ARCT1F366E<br>ARCT1F366E-1<br>ARCT1F366E-2<br>ARCT1F366E-3<br>ARCT1F366E-4<br>WUME-FP0TC-01<br>WUME-FP0TC-02<br>WUME-FP0TC-03|SEPT.2002<br>FEB.2006<br>NOV.2008<br>AUG.2011<br>JUL.2013<br>APR.2024<br>JUL.2025<br>JUN.2026|First edition<br>Second edition<br>Third edition<br>- Change in Corporate name<br>Fourth edition<br>- Change in Corporate name<br>- Fixed Errors<br>Fifth edition<br>- Change in Corporate name<br>Sixth edition<br>- Change in Corporate name<br>Seventh edition<br>- Addition of Push-in terminal block type<br>Eighth edition<br>- Change in specifications<br> Indication accuracy<br>    Reference junction compensation accuracy|

<!-- page: 30 -->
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
 ix) medical devices（except for general controls）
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

<!-- page: 31 -->


<!-- page: 32 -->
Panasonic Industry Co., Ltd.

1006, Oaza Kadoma, Kadoma-shi, Osaka 571-8506, Japan
https://industry.panasonic.com/

Please visit our website for inquiries and about our sales network.

©Panasonic Industry Co., Ltd. 2002-2026

June, 2026 WUME-FP0TC-03
