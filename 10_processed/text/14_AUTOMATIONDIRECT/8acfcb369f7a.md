---
doc_id: 8acfcb369f7a
source: 00_raw/14_AUTOMATIONDIRECT/bx-4thm4da-1_ac482c0bc9b3.pdf
pages: 2
---

<!-- page: 1 -->
|General Specifications<br>Operating Temperature 0° to 60°C (32° to 140°F)||
|---|---|
|Storage Temperature|-20° to 70°C (-4° to 158°F)|
|Humidity|5 to 95% (non-condensing)|
|Environmental Air|No corrosive gases permitted|
|Vibration|IEC60068-2-6 (Test Fc)|
|Shock|IEC60068-2-27 (Test Ea)|
|Enclosure Type|Open Equipment<br>UL 61010-1 and UL 61010-2-201 File E139594, Canada<br>|
|Agency Approvals<br>|and USA<br>CE (EN 61131-2 EMC, EN 61010-1 and EN 61010-2-201<br>Safety)<br>|
|Noise Immunity<br>EU Directive|NEMA ICS3-304<br>See the “EU Directive” topic in the BRX Help File.|
|Weight|110g (3.9oz)|
|Heat Dissipation<br>Software Version Required|3.75W<br>Do-more! Designer Version V2.6, or later.|

*Meets EMC and Safety requirements. See the D.O.C. for details.

**Thermocouple Input**
**Analog Output Expansion Module**
4-ch input, 4-ch output,16-bit

I/O Terminal Blocks included. (See Terminal Block Connector Spec. table inside.)

|Terminal Block Connector Specifications<br>BX-RTB10<br>Part Number BX-RTB10-1* BX-RTB10-2*<br>(Included)||||
|---|---|---|---|
|Connector Type|Screw Type-90°|Spring Clamp Type-180°|Screw Type-180°|
|Pitch<br>|3.81mm<br>|3.81mm|3.81mm<br>|
|Recommended<br>Screw Torque<br>|<1.77 lb·in<br>(0.2 N·m)|N/A|<1.77 lb·in<br>(0.2 N·m)|
|Screwdriver<br>Blade Width|2.5mm|||
|Equiv. Dinkle part #|EC381V-10P-BK|ESC381V-10-BK|EC381F-10P-BK|

*Sold separately

Not compatible with the ZIPLink Wiring System

**WARNING:** To minimize the risk of potential safety problems, you should
follow all applicable local and national codes that regulate the installation and
operation of your equipment. These codes vary from area to area and it is your
responsibility to determine which codes should be followed, and to verify that the
equipment, installation, and operation are in compliance with the latest revision
of these codes.

_**Equipment damage or serious injury to personnel can result from the**_
_**failure to follow all applicable codes and standards. We do not guarantee the**_
_**products described in this publication are suitable for your particular applica-**_
_**tion, nor do we assume any responsibility for your product design, installation,**_
_**or operation.**_

If you have any questions concerning the installation or operation of this
equipment, or if you need additional information, please call Technical Support at
770-844-4200.
This publication is based on information that was available at the time it was
printed. At AutomationDirect.com [®] we constantly strive to improve our products
and services, so we reserve the right to make changes to the products and/or
publications at any time without notice and without any obligation. This publication may also discuss features that may not be available in certain revisions of
the product.

Do-more BRX Manual available at
www.automationdirect.com/pn/doc/manual/BX-4THM4DA-1

#### IMPORTANT!

|Thermocouple Input Specifications||
|---|---|
|Input Channels|4 Differential|
|Commons|N/A|
|Input Impedance|>1MΩ|
|Resolution|16-bit, ±0.1°C or °F|
|Thermocouple Input Ranges|Type J<br>Type E<br>Type K<br>Type R<br>Type S<br>Type T<br>Type B<br>Type N<br>Type C<br>–190° to 760°C 	(–310° to 1400°F) (Default)<br>	–210° to 	1000°C 	(–346° to 1832°F)<br>	–150° to 	1372°C 	(–238° to 2502°F)<br> <br>65° to 	1768°C 	( 149° to 3214°F)<br> <br>65° to 	1768°C 	( 149° to 3214°F)<br>	–230° to 400°C 	(–382° to 752°F)<br>  529° to 	1820°C 	( 984° to 3308°F)<br>	– 70° to 	1300°C 	( –94° to 2372°F)<br> <br>65° to 	2320°C 	( 149° to 4208°F)|
|Cold Junction Compensation|Automatic|
|Thermocouple Linearization|Automatic|
|Accuracy vs. Temperature|±50PPM per °C (maximum)|
|Maximum Inaccuracy<br>Temperature<br>Linear Voltage Input Ranges|±3°C maximum (excluding thermocouple error)<br>(including temperature drift)<br>0-39mV<br><br>        ±78mV<br> <br>±156mV<br>|
|<br>Maximum Inaccuracy Voltage|±39mV<br>        0-156mV<br>0-1.25V<br>0.06% @25°C, 0.10% @ 0-60°C|
|<br>Sample Duration Time<br>|<br>270ms<br>|
|All Channel Update Rate<br>Open Circuit Detection Time<br>|1.6 s<br>Within 2-10 s<br>|
|Maximum Ratings|Fault protected inputs to ±50V|
|Common Mode Range|0.6V|
|Common Mode Rejection|100dB @ DC and 130dB @ 60Hz|
|<br>Conversion Method|<br>Sigma-Delta|

|Document Name|Edition/Revision Date|
|---|---|
|<br>BX-4THM4DA-1|1st Ed.<br>11/3/2020|

Copyright 2021, AutomationDirect.com Incorporated/All Rights Reserved Worldwide.

**Tech Support 770-844-4200** **Your Automation Foundation!™**

<!-- page: 2 -->
|TC0+<br>TC0-<br>TC1+<br>TC1-<br>TC2+<br>TC2-<br>TC3+<br>TC3-<br>COM<br>COM<br>COM<br>COM<br>1C<br>I0+<br>I1+<br>I2+|INTERNAL<br>MODULECIRCUITRY<br>CH0 T/C<br>INPUT<br>CH1 T/C<br>INPUT<br>CH2 T/C|
|---|---|
|TC0+<br>TC0-<br>TC1+<br>TC1-<br>TC2+<br>TC2-<br>TC3+<br>TC3-<br>COM<br>COM<br>COM<br>COM<br>1C<br>I0+<br>I1+<br>I2+|INPUT<br>~~CH~~3 T/C<br>INPUT<br>ISOLATED<br>ANALOG<br>CIRCUIT<br>POWER<br>ISOLATED ANALOG<br>CIRCUIT COMMON<br>CH0 DAC<br>CH1 DAC<br>CH2 DAC<br>CH3 DAC<br>|
|0V<br>24V+<br>-   +<br>4 VDC<br>s 2 or LPS<br>r Supplied<br>Power<br><br>I3+<br>1C<br>||

|AMnoaldougl eC uInrrsetnatl lOatuitopnut Specifications||
|---|---|
|<br>Outputs per Module<br>|<br>4|
|~~To Install,~~~~**remove**~~<br>Commons<br>|~~To remove,~~~~** depress**~~<br> <br>1|
|<br>~~**Connector Cover**~~<br>Module Signal Output Range<br>|~~**disengagement plungers**~~<br>~~**at top and bottom**~~<br>0-20mA, 4-20mA (Default)|
|<br>Signal Resolution<br>|<br>~~**of module**~~<br>16 bit, 15 bit (Default)|
|PWR<br><br>Resolution Value of LSB<br>(least significant bit)<br>(@ 16 bit resolution)<br> <br> <br> <br>Output type<br> <br>Output Value in Fault Mode<br> <br>|<br>(1 LSB = 1 count)<br>0-20mA = 0.305μA<br>4-20mA =  0.244μA<br>Current Sourcing up to 20mA<br>0mA in 0-20mA mode,<br>|
|RUN<br>TERM<br>STOP<br>RUN<br>ERR<br>TX<br>RX<br>LNK<br>ACT<br>~~2~~<br>**Align**<br>~~**expansio**~~<br> <br> <br> <br>Maximum Load Impedance<br><br>Maximum Capacitive Load<br><br>Allowed Load Type<br><br>Maximum Continuous Overload<br><br>All Channel Update Rate<br> <br>Maximum Inaccuracy<br> <br>Maximum Full Scale Calibration Error<br>|~~**n**~~<br> <br>mA in 4-20mA mode<br>700Ω<br>1000pF<br>Grounded<br>30mA<br>2.5ms per enabled channel<br>±0.1% of range<br>±0.08% of range|
|~~**connectors, i**~~<br>~~**and listen for “**~~<br>~~**as the lock eng**~~<br> <br> <br> <br>Maximum Offset Calibration Error<br> <br>Conversion Method<br> <br>Accuracy vs. Temperature<br> <br>Maximum Crosstalk<br>|~~** nsert,**~~<br>~~**   Click”**~~<br>~~**   ages**~~<br> <br> <br>±0.08% of range<br>Successive Approximation<br>±25PPM / ºC maximum<br>+10μV|
|<br>Linearity Error (end to end)<br>|<br>±0.08% of range|
|<br>**4.57″**<br><br>**3.25″**<br>**[82.6mm]**<br> <br> <br>Ou~~tput Sta~~bility a~~nd Repe~~atability<br> <br> <br>Output Ripple<br> <br>Output Settling Time<br><br>Channel to Backplane Isolation<br> <br>Channel to Channel Isolation<br><br>Loop Fusing (external)<br>|<br>**4.24″**<br>~~**[107.8mm]**~~<br>**1.08″**<br>**[27.5mm]**<br> <br>±0.03% of full rangeafter 10 minute<br>warm-up (typical)<br>~~±0.03% of range~~/mA<br>320μs<br>1800VAC applied for 1~~sec~~o~~nd~~<br>~~N~~one<br>~~F~~ast-acting 0.032A recomm~~end~~ed|
|~~**[116.2mm]**~~<br> <br><br>Module Power<br>Backplane Power Consumption<br><br>External DC Power Required<br><br> <br>|**2X Ø #8 Thru all**<br><br>**1.00″**<br>**[25.4mm]**<br> <br>0.3W<br>Class2 or LPSpower supply<br>24VDC (±20%)<br>125mA|

#### I/O Wiring

Analog Voltage Input Circuits

WX

WX

WX

|TCn+<br>4-wire<br>Voltage<br>Transmitter TCn-<br>+ –<br>AC or DC Transmitter Power Supply||
|---|---|
|4-wire<br>Voltage<br>Transmitt<br>+<br>–||
|AC or DC<br><br>||
|<br>||
|Load Cell<br>or<br>Strain Gaug~~e~~<br><br>|TCn+|
|+<br>–||
|AC or DC<br><br>||
|Voltage Divider<br>TCn+<br>TCn-||

For maximum accuracy:

**NOTE:** Shield should be
connected only at one end, to
ground at the source device.

Analog Current Source Output

*An Edison S500-32-R 0.032A fast-acting fuse is recommended
for all analog voltage inputs, analog outputs, and current loops.

NOTE: Shield should be connected only at one end, to ground at the

source device.
