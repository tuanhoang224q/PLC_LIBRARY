---
doc_id: ad2dd6b05aa1
source: 00_raw/17_PLCOPEN/document_5c9666ce83c7.pdf
pages: 5
---

<!-- page: 1 -->
# **PLCopen®**

_**for efficiency in automation**_

## **SafeMotion as a system independent solution**

### **Introduction**

The introduction of safety-approved networks makes the control of drives and motors more and more a
software item: hard-wired systems are replaced by software commands over networked systems. This is
also pushed by initiatives like Industry 4.0 to create more flexibility preferably at the same quality and
price levels. However, the different networks come with different solutions, which create problems at
the users especially in production environments with heterogeneous networks. To harmonize this,
PLCopen started a working group on SafeMotion, which created a generic proposal to solve the motion
control safety aspects over the different networks like ProfiSafe, Safety over Ethercat, CIP Safety over
Sercos, OpenSafety, CC-Link IE and Mechatrolink, as well as user area’s as described in OMAC.

### **The Changing Motion Control environment**

The emergence of (fast) digital networks made it possible to link many motors to a controller. In many
cases servo technology replaces the large single motor solution, making the functionalities locally
available in the machine and also replacing the previously mechanical solutions by software control.
This solution is also referred to as “mechatronic solutions”.

**Mechanical**
**solution.**

**Control**
**solution**

_Figure 1: From mechanical to mechatronics_

Usage of multiple motors changes the safety connections: from a hardwired safety solution to a solution
over a safety network with a dedicated safety controller added to the functional controller (PLC).

<!-- page: 2 -->
# **PLCopen®**

_**for efficiency in automation**_

_Figure 2: From hardwired to networked safety functionalities_

The next step is to integrate the transfer of the safety data in the standard network, along with the logic
and motion data. As a result only one network is necessary for the whole machine, integrating logic,
motion and safety. Nowadays this kind of network types is widely available on the market.
The next logical step is to integrate the controllers in one platform too. In this way the development
environment for safety and non-safety can be integrated in one common system, which creates the
possibility to include the safety functionality in the project from the start.

_Figure 3: Combined logic motion and safety networks with integrated controls_

Looking to the future it will be able to transfer the information on movements per axis over the safety
protocols too, and use safe motion sensors which can provide accurate safe positions in a digital form.
In that way it will be possible to calculate the overall behavior of a machine. For instance the
movements of the working piece in a robot arm can be limited to a safe speed.
In order to support these trends, it is necessary to reflect the safety functionality in the software
environment. This paper identifies user friendly solutions for this.
Note that a “safety drive” is not equal to “safe drive [system]” like referred to in the automotive.

<!-- page: 3 -->
# **PLCopen®**

_**for efficiency in automation**_

### **Overview Motion related Safety**

The following motion related safety functionalities can be identified:

|Safe Stop and brake<br>functions||
|---|---|
|**STO**|Safe Torque Off|
|**SS1**|Safe Stop 1|
|**SOS**|Safe Operating<br>Stop|
|**SS2**|Safe Stop 2|
|**SBC**|Safe Brake<br>Control|

|Safe Motion<br>Basics Functions||
|---|---|
|**SLS**|Safety Limited Speed|
|**SS1**|Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF|
|**SS2**|(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS|
|**SLP**|Safely-Limited position|
|**…**|SafeEncoder.<br>Combine to encoders|

|Safe Motion Safe Motion<br>Basics Functions Advance Functions<br>Safe Stop and brake SLS Safety Limited Speed SLA Safety Limited<br>functions Acceleration<br>SS1 Safety Stop 1.<br>STO Safe Torque Off maintaining power and SAR Safe Acceleration<br>after certain time delay range<br>SS1 Safe Stop 1 OFF SSR Safe Speed Range<br>SOS Safe Operating (Stop function) like Stop SLT Safely-Limited Torque<br>Stop Cat.2 of EN60204,<br>Controlled shut down STR Safe Torque Range<br>SS2 Safe Stop 2 SS2 while maintaining the<br>supply of power, and after SLI Safely-Limited<br>SBC Safe Brake Standstill Increment<br>Control Can includes SOS<br>SDI Safe Direction<br>SLP Safely-Limited position<br>SCA Safe Cam<br>… SafeEncoder.<br>SSM Safe Speed Monitor<br>Combine to encoders<br>SMT Safe Motor<br>Temperature|Safe Motion<br>Advance Functions||
|---|---|---|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SLA**|Safety Limited<br>Acceleration|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SAR**|Safe Acceleration<br>range|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SSR**|Safe Speed Range|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SLT**|Safely-Limited Torque|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**STR**|Safe Torque Range|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SLI**|Safely-Limited<br>Increment|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SDI**|Safe Direction|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SCA**|Safe Cam|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SSM**|Safe Speed Monitor|
|**Safe Stop and brake**<br>**functions**<br>**STO**<br>Safe Torque Off<br>**SS1**<br>Safe Stop 1<br>**SOS**<br>Safe Operating<br>Stop<br>**SS2**<br>Safe Stop 2<br>**SBC**<br>Safe Brake<br>Control<br>**Safe Motion**<br>**Advance Functions**<br>**SLA**<br>Safety Limited<br>Acceleration<br>**SAR**<br>Safe Acceleration<br>range<br>**SSR**<br>Safe Speed Range<br>**SLT**<br>Safely-Limited Torque<br>**STR**<br>Safe Torque Range<br>**SLI**<br>Safely-Limited<br>Increment<br>**SDI**<br>Safe Direction<br>**SCA**<br>Safe Cam<br>**SSM**<br>Safe Speed Monitor<br>**SMT**<br>Safe Motor<br>Temperature<br>**Safe Motion**<br>**Basics Functions**<br>**SLS**<br>Safety Limited Speed<br>**SS1**<br>Safety Stop 1.<br>maintaining power and<br>after certain time delay<br>OFF<br>**SS2**<br>(Stop function) like Stop<br>Cat.2 of EN60204,<br>Controlled shut down<br>while maintaining the<br>supply of power, and after<br>Standstill<br>Can includes SOS<br>**SLP**<br>Safely-Limited position<br>**…**<br>SafeEncoder.<br>Combine to encoders|**SMT**|Safe Motor<br>Temperature|

_Figure 4: Grouped overview of safety functions_

### **Mapping to the safe networks**

In order to use the safety integrated networks the safety functions have to be mapped. This chapters
provides an overview, however this can be incomplete and is not intended for implementations. For this
purpose the applicable network standards have to be used. Also note that there is no preference or order
applicable here: it just is a small overview.

What is generic in the current status of the safety integrated networks is that there are basically two
bytes or words (double bytes) used for communicating the safety commands and status. However there
are slight difference in the content and meaning of the words at bit level.

|Bit|OMAC|ProfiSafe|EtherCAT|OpenSafety|CIP /<br>Sercos|CC-Link IE|MECHATRO<br>LINK|
|---|---|---|---|---|---|---|---|
|0|STO|||Reset|Mode|STO||
|1|SS1|||Activate|E-Stop|SS1||
|2|SS2|||STO|Enabling|SS2||
|3|SOS|||SBC|SMM1|SOS||
|4|SLS||SSR|SS1|SMM2|SSR||
|5|UserD|SLT|SDIp|Reserved|SMM3|SDIp||
|6|UserD|SLP|SDIn|Vendor|SMM4|SDIn||
|7|Error Ack|Internal|Error Ack|Vendor|SMM5|Error Ack||

_Figure 5: Overview of the Control Byte_

<!-- page: 4 -->
# **PLCopen®**

_**for efficiency in automation**_

### **Proposal for Safety Drives**

_**SF_SafetyRequest for activating & monitoring drive function**_
In PLCopen Safety Part 1 the function block SF_SafetyRequest is defined graphically as shown in
figure 6.

SF_SafetyRequest Activate Ready S_OpMode S_SafetyActive S_Acknowledge S_SafetyRequest MonitoringTime Error Reset DiagCode

_Figure 6: Graphical representation of SF_SafeRequest_

The description of SF_SafeRequest provides a basic overview of the functionality is shown in picture 7.

_Figure 7: Description of SF_SafeRequest with reduced set of inputs and outputs_

The main inputs and outputs of SF_SafetyRequest shall be linked as follows:

  - Top-left ( _Activation through safety logic_ ): Input **S_OpMode** is linked to the logic determining

whether the safety drive function (e.g. safely limited torque) needs to become active within the
time specified on input MonitoringTime (not shown). This may be the output value of a
monitoring a device (e.g. monitoring a light curtain, or monitoring a mode selecting device), or
some combination of conditions.

  - Top right ( _Further use in safety logic_ ): Output **S_SafetyActive** provides the feedback whether

the safety drive function has become active _within the specified monitoring time_ after its need
has been determined (input S_OpMode). If this output is active it can be used to activate the next
step, like e.g. opening a gate.

  - Bottom left ( _Bit in drive’s status word_ ): Input **S_Acknowledge** reflects the status of the drive

relevant to the safety drive function requested by this FB (e.g. whether the limitation of torque is
currently active), and is the reflection of the process input image w.r.t. to the drive.

  - Bottom right ( _Bit in drive’s control word_ ): Output **S_SafetyRequested** is the bit that goes to the

drive in the safe control word for activating the function in the drive. Note that the control word
can be a byte and the drive can be safe logic.
If the input on the top left is FALSE, there is no activation so output top right is FALSE. However if
there is a safety request and the input top left is TRUE, the top right output reflects the status of the
drive or its exceeding of the monitoring time. The bottom right bit reflects the operation by setting the

<!-- page: 5 -->
# **PLCopen®**

_**for efficiency in automation**_

relevant bit in the control word for safety active, and after acknowledge of this in the safety drive, the
bottom left input reflects this change (to TRUE).
This SF_SafetyRequest functionality can be used in a broad safety sense, incl. the safe motion
functionalities. For instance, in order to use this FB for SLT (Safely Limited Torque) one combines the
inputs Axis2SLT_noNeed and Axis2SLT_fdbk to generate the relevant safety outputs Axis2SLT_active
and Axis2SLT_ctrl, as depicted in 0 providing the required safety functionality. Multiple instances of
SF_SafetyRequest may be used to cover all safety drive functions (IEC61800, profiles, vendor-specific).

In this way most of the safety drive functionalities can be mapped easily, especially by providing a
“guideline” with defined naming conventions, containing a generic scheme how to name signals related
to the functions supported by a safety drive as described below. Combined with an I/O or Drive
configurator these names can be generated automatically for the bits in the drive‘s status / control word,
matching the drive‘s profile (symbolic names).

In this way PLCopen provides all these SafeMotion functionalities, while it covers multiple instances of
the same function on the same drive, e.g. 2 x SLS with different velocities. And it allows the application
to distinguish the activation of SS1 from the activation of STO, and also the activation of SS2 from the
activation SOS, in drives that supports these functions separately.
Also for the supplier the certification process gets much simpler, while the user gets a consistent user
interface that supports all needed functionalities, and even can group the same functionalities easily to
provide a better overview of the safety application program.

**The Safety Drive Naming Scheme**
In order to have a consistent interface, the following naming scheme is proposed. For every safety drive
_d_ and every safety drive function _f_ supported by the drive according to its profile and configuration, the
corresponding FB instance and I/O signals shall be given the following names:

||if d has one instance<br>of f|if d has multiple instances<br>of f|
|---|---|---|
|Name of the SF_SafetyRequest instance|SF_<_d_><_f_>**_Mon**|SF_<_d_><_f_><_k_>**_Mon**|
|Symbolic name of the bit in the input<br>image indicating that the drive function is<br>now active|S_<_d_><_f_>**_fdbk**|S_<_d_><_f_><_k_>**_fdbk**|
|Symbolic name of the bit in the output<br>image by which the drive function is<br>requested|S_<_d_><_f_>**_ctrl**|S_<_d_><_f_><_k_>**_ctrl**|

Where:
_d_ is the name given to the safety drive in the application;
_f_ is the acronym for the safety drive function; for standard safety drive functions the following
common acronyms shall be used:
_f_  { STO, SS1, SS2, SOS, SBC, SLA, SLI, SLP, SLS, SLT, SAR, SSR, STR, SDI, SEL, SCA, SSM,

SMT };
_k_ is the number of the instance of the safety drive function (if the drive is configured to have multiple
instances of the same drive instance.

The specification can be downloaded from the PLCopen website.

[info@PLCopen.org](mailto:info@PLCopen.org)
[www.PLCopen.org](http://www.plcopen.org/)
