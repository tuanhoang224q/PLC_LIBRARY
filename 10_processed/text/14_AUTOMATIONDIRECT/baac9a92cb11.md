---
doc_id: baac9a92cb11
source: 00_raw/14_AUTOMATIONDIRECT/bx-dm1e-m-d_bf46658a1618.pdf
pages: 2
---

<!-- page: 1 -->
**DM1 technology**

on-board I/O.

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

Do-more! BRX Manual available at
www.automationdirect.com/pn/doc/manual/
BX-DM1E-M-D

### IMPORTANT!

|Document Name|Edition/Revision Date|
|---|---|
|<br>BX-DM1E-M-D|1st Ed. RevE<br>7/10/202|

Copyright 2019–2024, AutomationDirect.com Incorporated/All Rights Reserved Worldwide.

|Pinout<br>1|RS232<br>GND|RS485<br>GND|
|---|---|---|
|<br>   2|<br> RX|<br> D-|
|<br>   3|<br> TX|<br> D+|

|Built-in RS-232/485 Port Specifications<br>Port Name RS-232/RS-485 Serial Port||
|---|---|
|Description*|Non-isolated serial port that can communicate via<br>RS-232 or RS-485 (software selectable). Includes<br>ESD protection and built-in surge protection.|
|Supported Protocols|Do-more Protocol (Default)<br>Modbus RTU (Master & Slave)<br>K-Sequence (Slave)<br>ASCII (In & Out)|
|Data Rates|1200, 2400, 4800, 9600, 19200, 38400, 57600, and<br>115200|
|Default Settings|RS-232, 115200 bps, No Parity, 8 Data Bits, 1 Stop<br>Bit, Station #1|
|Port Type|3-pin terminal strip 3.5mm pitch<br>|
|Port Status LED|Green LED is illuminated when active for TXD and<br>RXD|
|RS-485 Station Addresses|1-247|
|Cable Recommendations|RS-232 use L19772-XXX from AutomationDirect.com<br>RS-485 use L19827-XXX from AutomationDirect.com|
|Replacement Connector|ADC Part # BX-RTB03S|
|Removable connector included.<br>TX<br>RX<br>RS232/RS485<br>**Pinout  RS232**<br>**RS485**<br>   1<br> GND<br> GND<br>   2<br> RX<br> D-<br>   3<br> TX<br> D+<br>**GND**<br>**RX/D-**<br>**TX/D+**||

|CPU Mode Switch Functions<br>RUN position CPU is forced into RUN Mode if no errors are encountered.||
|---|---|
|TERM position|RUN, PROGRAM and DEBUG modes are available. In this<br>position, the mode of operation can be changed through the<br>Do-more Designer Software.|
|STOP position|CPU is forced into STOP Mode.|

|microSD Specifications<br>Port Name microSD Card Slot|||||
|---|---|---|---|---|
|Description|Standard microSD socket for data logging / file management||||
|Maximum Card<br>Capacity|32GB||||
|Transfer Rate<br>(ADATA microSDHC<br>Class 4 memory card)|Mbps|Minimum|Typical|Maximum|
|Transfer Rate<br>(ADATA microSDHC<br>Class 4 memory card)|Read|14.3|14.4|14.6|
|Transfer Rate<br>(ADATA microSDHC<br>Class 4 memory card)|Write|4.8|4.9|5.1|
|Port Status LED|Green LED is illuminated when card is inserted/detected||||
|Optional microSD Card|ADC Part # MICSD-16G||||

|Ethernet Specifications|||
|---|---|---|
|Port Name|ETHERNET||
|Description<br>|Standard transformer isolated Ethernet<br>port with built-in surge protection.<br>||
|Transfer Rate<br>|10Mbps (Yellow LED) and 100Mbps (Green LED)<br>LED is solid when network LINK is established.<br>||
|Port Status LED<br>Supported Protocols|LED flashes when port is active (ACT).<br>Do-more! Protocol<br>Ethernet Remote I/O<br>Modbus TCP/IP (Client & Server)<br>EtherNet/IP (Explicit & Implicit, Scanner & Adapter)<br>HOST ECOM (DirectLogic), HTTP<br>SMTP (Email), SNTP (Time Server)<br>TCP/IP, UDP/IP (Raw packet)<br>MQTT||
|Cable Recommendation|C5E-STxxx-xx from AutomationDirect.com||
|Port Type|RJ45, Category 5, 10/100 BASE-T, Auto Crossover||
|Ethernet Port Numbers:<br>MODBUS TCP/IP<br>EtherNet/IP<br>HOST ECOM<br>Do-more Protocol||502, TCP<br>44818, TCP<br>28784, UDP<br>28784, UDP|

**Tech Support 770-844-4200** **Your Automation Foundation!™**

<!-- page: 2 -->
|General Specifications<br>Operating Temperature 0° to 60°C (32° to 140°F)||
|---|---|
|Storage Temperature|-20° to 85°C (-4° to 185°F)|
|Humidity|5 to 95% (non-condensing)|
|Environmental Air|<br>No corrosive gases permitted|
|Vibration<br>|IEC60068-2-6 (Test Fc)<br>|
|Shock|IEC60068-2-27 (Test Ea)|
|Enclosure Type|Open Equipment|
|Agency Approvals|UL61010-2 - UL File # E185989 Canada and USA|
|Agency Approvals|CE Compliant EN61131-2*|
|Noise Immunity<br>|NEMA ICS3-304<br>|
|EU Directive|See the “EU Directive” topic in the Help File|
|Weight|171g (6 oz)|

*Meets EMC and Safety requirements. See the D.O.C. for details.

|Terminal Block Connector Specifications<br>Part Number BX-RTB03S BX-RTB3 BX-RTB3-1||||
|---|---|---|---|
|Connector Typ|e<br>Screw Type-90°|Screw Type-90°|Spring Clamp<br>Type-180°|
|Wire Exit|180°|||
|Pitch|3.5mm|5.0mm||
|Screw Size<br>|M2<br> <br>|M2.5<br>|N/A|
|Recommended<br>Screw torque<br>|<br><1.77Lb-in  (0.2<br>N-m)<br>|< 3.98 Lb-in (0.45<br>N-m)|N/A|
|Screwdriver Bl<br>Width|ade<br>2.5mm|3.5mm||
|Wire Gauge<br>(Single Wire)|28-16 AWG|28-12 AWG|28-14 AWG|
|Wire Gauge (T<br>Wires)|wo<br>28-16 AWG|28-16 AWG|28-16 AWG<br>(Dual Wire Ferrule<br>Required)|
|Wire Strip Len|gth<br>0.24in (6mm)|0.3in (7.5mm)|0.37in (9.5mm)|
|Equiv. Dinkle p|art #<br>EC350V-03P-BK|5ESDV-03P-BK|5ESDSR-03P-BK|

|Pinout<br>1|Connection<br>GND|
|---|---|
|2|PWR –|
|3|PWR +|

|Power Supply Specifications<br>Nominal Voltage Range* 12–24 VDC||
|---|---|
|Input Voltage Range (Tolerance)*<br>|10–36 VDC<br>|
|Maximum Input Voltage Ripple|<+/- 10%|
|Maximum Input Power|30W|
|Cold Start Inrush Current|5A, 2ms|
|Maximum Inrush Current (Hot Start)|5A, 2ms|
|Internal Input Protection|Reverse Polarity Protection and Undervoltage|
|Heat Dissipation|3.2W Max|
|Voltage Withstand  (dielectric)|1500VAC Power Inputs to Ground  applied for<br>1 minute|
|Replacement Connector|ADC Part # BX-RTB03|
|Removable<br>Connector<br>Included|**Pinout**<br>**Connection**<br>1<br>GND<br>2<br>PWR –<br>3<br>PWR +|
