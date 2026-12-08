---
doc_id: 1fcc6c2ccf2a
source: 00_raw/02_MITSUBISHI/sh080767engo_7e2c00e27313.pdf
pages: 386
---

<!-- page: 1 -->
## C Controller Module User's Manual (Utility Operation, Programming)

-Q12DCCPU-V (Basic mode)
-Q06CCPU-V
-Q06CCPU-V-B
-SW3PVC-CCPU-E

<!-- page: 2 -->


<!-- page: 3 -->
A - 1
SAFETY PRECAUTIONS
(Read these precautions before using this product.)
Before using this product, please read this manual and the relevant manuals carefully and pay full attention
to safety to handle the product correctly.
The instructions given in this manual are concerned with this product only. For the safety instructions of the
programmable controller system, please read the CPU module user's manual.
In this manual, the safety precautions are classified into two levels: "
WARNING" and "
CAUTION".
Under some circumstances, failure to observe the precautions given under "
CAUTION" may lead to
serious consequences.
Observe the precautions of both levels because they are important for personal and system safety.
Make sure that the end users read this manual and then keep the manual in a safe place for future
reference.
[Design Precautions]
WARNING
Configure safety circuits external to the C Controller module to ensure that the entire system
operates safely even when a fault occurs in the external power supply or the C Controller module.
For the following controls, configure an interlock circuit in the user program to ensure that the entire
system will always operate safely.
(1) Changing data of the running C Controller module from the development environment (personal
computer) connected
(2) Changing the operating status
(3) Operating from the development environment (personal computer)
Especially, in the case of control from an external device to a remote C Controller module, immediate
action cannot be taken for a problem on the C Controller module due to a communication failure.
To prevent this, configure an interlock circuit in the user program, and determine corrective actions to
be taken between the external device and C Controller module in case of a communication failure.
WARNING
CAUTION
Indicates that incorrect handling may cause hazardous conditions,
resulting in death or severe injury.
Indicates that incorrect handling may cause hazardous conditions,
resulting in minor or moderate injury or property damage.

<!-- page: 4 -->
A - 2
[Security Precautions]
[Setup and Maintenance Precautions]
WARNING
To maintain the security (confidentiality, integrity, and availability) of the C Controller module and the
system against unauthorized access, denial-of-service (DoS) attacks, computer viruses, and other
cyberattacks from external devices via the network, take appropriate measures such as firewalls,
virtual private networks (VPNs), and antivirus solutions.
WARNING
Configure safety circuits external to the C Controller module to ensure that the entire system
operates safely even when a fault occurs in the external power supply or the C Controller module.
For the following controls, configure an interlock circuit in the user program to ensure that the entire
system will always operate safely.
(1) Changing data of the running C Controller module from the development environment (personal
computer) connected
(2) Changing the operating status
(3) Operating from the development environment (personal computer)
Especially, in the case of control from an external device to a remote C Controller module, immediate
action cannot be taken for a problem on the C Controller module due to a failure of data
communication.
To prevent this, configure an interlock circuit in the user program, and determine corrective actions to
be taken between the external device and C Controller module in case of a failure of data
communication.
CAUTION
Before performing online operations (especially, program modification, forced output, and operation
status change) for the running C Controller module from the peripheral connected, read relevant
manuals carefully and ensure the safety.
Improper operation may damage machines or cause accidents.

<!-- page: 5 -->
### **CONDITIONS OF USE FOR THE PRODUCT**

(1) MELSEC programmable controller ("the PRODUCT") shall be used in conditions;

i) where any problem, fault or failure occurring in the PRODUCT, if any, shall not lead to any major or serious accident;

and

ii) where the backup and fail-safe function are systematically or automatically provided outside of the PRODUCT for the

case of any problem, fault or failure occurring in the PRODUCT.

(2) The PRODUCT has been designed and manufactured for the purpose of being used in general industries.

MITSUBISHI ELECTRIC SHALL HAVE NO RESPONSIBILITY OR LIABILITY (INCLUDING, BUT NOT LIMITED TO

ANY AND ALL RESPONSIBILITY OR LIABILITY BASED ON CONTRACT, WARRANTY, TORT, PRODUCT

LIABILITY) FOR ANY INJURY OR DEATH TO PERSONS OR LOSS OR DAMAGE TO PROPERTY CAUSED BY the

PRODUCT THAT ARE OPERATED OR USED IN APPLICATION NOT INTENDED OR EXCLUDED BY

INSTRUCTIONS, PRECAUTIONS, OR WARNING CONTAINED IN MITSUBISHI ELECTRIC USER'S, INSTRUCTION

AND/OR SAFETY MANUALS, TECHNICAL BULLETINS AND GUIDELINES FOR the PRODUCT.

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

Notwithstanding the above restrictions, Mitsubishi Electric may in its sole discretion, authorize use of the PRODUCT in

one or more of the Prohibited Applications, provided that the usage of the PRODUCT is limited only for the specific

applications agreed to by Mitsubishi Electric and provided further that no special quality assurance or fail-safe,

redundant or other safety features which exceed the general specifications of the PRODUCTs are required. For details,

please contact the Mitsubishi Electric representative in your region.

(3) Mitsubishi Electric shall have no responsibility or liability for any problems involving programmable controller trouble and

system trouble caused by DoS attacks, unauthorized access, computer viruses, and other cyberattacks.

##### **A - 3**

<!-- page: 6 -->
REVISIONS

*The manual number is given on the bottom left of the back cover.

|Print date|*Manual number|Revision||
|---|---|---|---|
|Jun., 2009|SH(NA)-080767ENG-A|First edition||
|Jan., 2010|SH(NA)-080767ENG-B|||
|Jan., 2010|SH(NA)-080767ENG-B||Partial correction|
|Aug., 2010|SH(NA)-080767ENG-C|||
|Aug., 2010|SH(NA)-080767ENG-C||Partial correction|
|Mar., 2011|SH(NA)-080767ENG-D|||
|Mar., 2011|SH(NA)-080767ENG-D||Partial correction|
|Jul., 2011|SH(NA)-080767ENG-E|||
|Jul., 2011|SH(NA)-080767ENG-E||Partial correction|
|Dec., 2012|SH(NA)-080767ENG-F|||
|Dec., 2012|SH(NA)-080767ENG-F||Partial correction|
|Oct., 2013|SH(NA)-080767ENG-G|||
|Oct., 2013|SH(NA)-080767ENG-G||Partial correction|
|Dec., 2013|SH(NA)-080767ENG-H|||
|Dec., 2013|SH(NA)-080767ENG-H||Partial correction|
|Mar., 2014|SH(NA)-080767ENG-I|||
|Mar., 2014|SH(NA)-080767ENG-I||Partial correction|
|Jul., 2014|SH(NA)-080767ENG-J|||
|Jul., 2014|SH(NA)-080767ENG-J||Partial correction|

##### **A - 4**

<!-- page: 7 -->
*The manual number is given on the bottom left of the back cover

|Print date|*Manual number|Revision||
|---|---|---|---|
|Jun., 2015|SH(NA)-080767ENG-K|||
|Jun., 2015|SH(NA)-080767ENG-K||Partial correction|
|Dec., 2015|SH(NA)-080767ENG-L|||
|Dec., 2015|SH(NA)-080767ENG-L||Partial correction|
|Oct., 2017|SH(NA)-080767ENG-M|||
|Oct., 2017|SH(NA)-080767ENG-M||Partial correction|
|Apr., 2022|SH(NA)-080767ENG-N|||
|Apr., 2022|SH(NA)-080767ENG-N||Partial correction|
|Nov., 2023|SH(NA)-080767ENG-O|||
|Nov., 2023|SH(NA)-080767ENG-O||Partial correction|

Japanese manual version SH-080765-Q

This manual confers no industrial property rights or any rights of any other kind, nor does it confer any patent licenses.

Mitsubishi Electric Corporation cannot be held responsible for any problems involving industrial property rights which may

occur as a result of using the contents noted in this manual.

© 2009 MITSUBISHI ELECTRIC CORPORATION

##### **A - 5**

<!-- page: 8 -->
PRECAUTIONS

##### **A - 6**

The following precautions are given in this section.

|Precautions|Reference page|
|---|---|
|For installation, uninstallation|Page A-6|
|For each utility|Page A-6|
|For programming|Page A-7|
|For debugging a program|Page A-11|
|For using FTP|Page A-16|
|For the Wind River Systems product|Page A-16|

**(1)** **Precautions for installation and uninstallation**

(a) Installation by overwriting

        - When installing utility by overwriting, the same folder where the existing one

is installed must be used.
Any other folders cannot be used.
        - Installation by overwriting is available only onto the same version of

SW3PVC-CCPU.
To install another version of utility, uninstall existing one before installation.

(b) Uninstallation

Do not terminate uninstallation during processing.
If terminated, redo the uninstallation all over again.
If the uninstallation fails after terminating the uninstallation, reinstall the software
and then uninstall it again.

**(2)** **Precautions for utility**

(a) Communication error of utility

When the line is congested, communication errors (time out errors) are more likely
to occur (monitoring stops if running) in each utility.
If a utility communication error has occurred, set the connection target again in
Connection setting.

(b) Connection during script file processing

Connection from utility to a C Controller module may not be available during
processing a script file (while the RUN LED is flashing).
Finish the script file processing before connecting utility to a C Controller module.
If the RUN LED remains flashing, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation) and troubleshoot the problem.

(c) Terminating Microsoft [® ] Windows [®]

Do not terminate Microsoft [® ] Windows [®] while utility other than Device monitoring
utility is running.
Terminate all the running utility (other than Device monitoring utility) first and then

Microsoft [® ] Windows [®] .

<!-- page: 9 -->
(d) Parameters

Parameters written from utility other than Device monitoring utility to a C
Controller module will take effect when the C Controller module is powered off and
then on or is reset.
Written parameters will not take effect by changing the C Controller module status
from STOP to RUN by remote operation or by a switch.

**(3)** **Precautions for programming**

(a) Restrictions on the bus interface functions and MELSEC data link functions

1) Endian format (memory layout)
There are two models of the Q06CCPU-V(-B), which are in little endian format
(memory layout) and in big endian format.
Create user programs in either little or big endian that is appropriate to the
model used.
(Set the compiler by selecting "A toolchain" when creating a project on

2) User program execution
Execute a user program by starting a task from the script file.

The system may malfunction if the user program is executed without a task
being started.

3) Execution type priority
Set the priority of a task for executing the FTP user program as described
below.

[When access is not made via FTP during user program execution]
Set the priority of the user program task to 100 or more (100 to 255).
If the priority is set within 0 to 99, the system may not operate properly.

[When access is made via FTP during user program execution]
The actual FTP processing (task) of the C Controller module is performed at
the priority of 200.
When accessing via FTP during executing a user program, perform
programming as described below.

          - Set the priority of the user program task within 201 to 255.
          - When setting the priority of the user program task within 100 to 200, insert

a wait processing (such as taskDalay) in the user program to let the actual
FTP processing operate.

##### **A - 7**

<!-- page: 10 -->
4) To communicate with a target device by Ethernet communication
(excluding utility communications)
Check the port number being used in the C Controller module by using the
VxWorks- standard "inetstatShow" command.
Do not use any port number that has already been used. Normal
communication may not be available if used.

Execute the "inetstatShow" command as follows:

[For the Q12DCCPU-V]
Use the Telnet tool.

[For the Q06CCPU-V(-B)]
Execute from the Tornado Shell.

Example) When using the Telnet tool on the Q12DCCPU-V

**Figure A.1 When using Telnet tool on the Q12DCCPU-V**

5) When writing a file from a user program in the Q06CCPU-V(-B)
Do not write a file to the standard ROM.
Write it to a CompactFlash card, network device (such as FTP/NFS/netDrv
driver) file, or RAM disk.
For details of network devices and RAM disks, refer to the manual for
VxWorks.

6) When the operation status is changed from RUN to STOP/PAUSE
When the operation status of the C Controller module is changed from RUN to
STOP/PAUSE, the user program task does not stop.
Use the QBF_Read StatusEx function when splitting the user program
processing according to the operation status of the C Controller module.

##### **A - 8**

<!-- page: 11 -->
7) Relation between system tasks and the system watchdog timer, user
watchdog timer, and link device refresh cycles
When using any of the following functions, set a sufficiently long time for each
of the system watchdog timer, user watchdog timer, and link device refresh
cycles.

       - Shell command
       - Workbench/Tornado connection
       - File access
       - Mount/unmount of CompactFlash card
       - Ethernet communications
       - NFS server communication
If any of the above is used, CPU utilization for a system task with high priority
may increase and a system watchdog timer error, a user watchdog timer error,
and link refresh timeout may occur more frequently.
For the link refresh timeout, the rate of occurrence may also increase when
bus interface driver processing (connections with peripheral devices or
communication with an intelligent function module, etc.) is used.

8) Common restrictions
For restrictions common to the bus interface functions and MELSEC data link
functions, refer to the following.

Page 9-26, "9.6 Precautions for Functions"

(b) Restrictions on the bus interface function

1) Clock setting
Do not set the clock of the C Controller module while the QBF_WaitEvent
function or the QBF_WaitUnitEvent function is in process.

2) Execution results of remote STOP/PAUSE and the bus interface function
When the operation status of the C Controller module is either the remote
STOP or remote PAUSE, the following execution results will be an error during
STOP/PAUSE.

       - Output (Y) (QBF_Y_OutBitEx function, QBF_Y_OutWordEx function)
       - Writing to buffer memory (QBF_ToBuf function)
The Y output and writing to buffer memory can be executed from the <<Module
monitoring>> tab of the C Controller setting utility.

3) Restrictions on the bus interface function
Refer to the following.

Page 9-23, "9.5 Programming Flow for Bus Interface Functions"

(c) Precautions on MELSEC data link functions

Opening and closing of a communication line (mdOpen and mdClose functions) is
allowed only once each at the start (task start) and the end (task end) of each user
program.
Repeating opening/closing in every communication degrades communication
performance.
For the Q06CCPU-V-B, the MELSEC data link functions cannot be used.
For restrictions on MELSEC data link functions, refer to the following.

Page 10-5, "10.5 MELSEC Data Link Function Programming Flow"

##### **A - 9**

<!-- page: 12 -->
(d) Login user

1) Default account
To prevent illegal access, delete the default account (User name and
password) using the loginUserDelete function.

2) Retaining login user setting
The login user settings are cleared and return to default when the C Controller
module is powered off or is reset.
To retain the login user settings, describe a registration (adding/deleting) of the
settings in a script file.
Describe either of the following in the script file.

       - Directly describe the login user operation commands (loginUserAdd

function or loginUserDelete function).
       - Provide a description that starts the user program task for login user

operation.
For login user settings, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation).

(e) Power off and reset during writing a user file

Data corruption or a file system error may occur if the C Controller system is
powered off or is reset (including remote RESET) during writing data to a user file
in the standard RAM, standard ROM, or CompactFlash card.
To power off or reset the C Controller system during writing data to a user file in
the standard RAM, standard ROM, or CompactFlash card, perform the following
first.

1) When writing data to a file in the standard RAM or standard ROM

1, CHAPTER 12)

2) When writing data to a file in a CompactFlash card
Close the file where data are being written, and unmount the CompactFlash

For the stop processing of the CompactFlash card, refer to the C Controller
Module User's Manual (Hardware Design, Function Explanation).

(f) Watchdog timer

A user watchdog timer error occurs when the user watchdog timer cannot be reset
due to some reasons such as user program runaway.
When a user watchdog timer occurs, perform the following.

     - Increase the WDT time set by the QBF_StartWDT function.
     - Lower the CPU utilization of tasks that require high utilization.

Or set them not to operate.
     - Review user programs.
After the above operations, reset the C Controller system.
For resetting, refer to the C Controller Module User's Manual (Hardware Design,
Function Explanation).

(g) IP address

The IP address of the C Controller module cannot be set from a user program.
Set in the <<Online operation>> tab of C Controller setting utility.

##### **A - 10**

<!-- page: 13 -->
(h) Script file "STARTUP.CMD"

In the script file, describe commands for setting a login user (adding/deleting) and
user program startups as necessary.

        - Setting a login user

C Controller Module User's Manual (Hardware Design, Function
Explanation)
        - Creating a script file

Page 9-51, "9.9 Creating a Script File "STARTUP.CMD""

(i) Task activation
Always specify the VX_FP_TASK option for the third argument of taskSpawn
when activating a task that:

        - Performs floating-point operations.
        - Calls a function that returns a floating-point value.
        - Calls a function that takes a floating-point value as an argument.
If the above task is activated without the VX_FP_TASK option specified, the
operating system may run away.
When specifying the VX_FP_TASK option in a script file, refer to the following.

Page 9-51, Section 9.9 (2)

For details on the VX_FP_TASK option, refer to the following.

Manuals for VxWorks

**(4)** **Precautions for program debugging**

(a) VxWorks image file

When debugging a user program, specify the VxWorks image file same as the
one in the C Controller module to Workbench or to Tornado.
The serial No. and function version of the file to be specified must be identical with
those of the C Controller module. (Example for Q12DCCPU-V: Q12DCCPU

1) When VxWorks image files are not identical
When the VxWorks image file in the development environment (personal
computer) and in the C Controller module are not identical, copy the image file
in the C Controller module into the development environment (personal

The image file of the C Controller is stored in the system drive (/SYSTEMROM/
OS_IMAGEFILE).

2) When connected with the different VxWorks image file specified
When the VxWorks image file in the C Controller module and in Workbench or
Tornado are not identical, a system watchdog timer error may occur in the C
Controller module.

Section 9.7)

##### **A - 11**

<!-- page: 14 -->
(b) Precautions for Telnet connection

If the line is disconnected during use of Telnet, it cannot be reconnected until TCP
connection including the Telnet on the C Controller module side is timed out.
If this occurs, reconnect it after timeout.

The timeout time for the C Controller module side Telnet (TCP) connection can be
changed by setting the values in the calculation formula by the following setting
methods.

[Calculation formula for the Q12DCCPU-V]
The timeout time is determined by the following calculation formula.

net.inet.tcp.keepidle: Time from line disconnection to the first retry (ms)

Initial value for C Controller module: 22000

Initial value for VxWorks: 7200000
net.inet.tcp.keepintvl: Retry interval (ms)

Initial value for C Controller module: 1000

Initial value of VxWorks: 75000

   - 1 The number of retries cannot be changed.

[Setting method for the Q12DCCPU-V]
The following explains how to set the initial value to 30 seconds.

     - Setting while the C Controller module is in operation

1) Connect the line to the C Controller module with the Telnet tool.
2) Execute the following two Sysct1() commands with the Telnet tool to set
the timeout time to the initial value.

Sysctl("net.inet.tcp.keepidle = 22000")

Sysctl("net.inet.tcp.keepintvl = 1000")
3) Close the Telnet connection.

     - Setting at the timing of starting C Controller module

1) Describe the following two Sysct1() commands on the script file,
"STARTUP.CMD".

Sysctl("net.inet.tcp.keepidle = 22000")

Sysctl("net.inet.tcp.keepintvl = 1000")
2) Write the above script file, "STARTUP.CMD" to a CompactFlash card,
and insert it into the C Controller module.
3) Upon start of the C Controller module, the timeout time is set to the
initial value.

##### **A - 12**

<!-- page: 15 -->
[Calculation for the Q06CCPU-V(-B)]
The timeout time is determined by the following calculation formula.

tcp_keepidle: Time from line disconnection to the first retry (s)

Initial value: 14400
tcp_keepintvl: Retry interval (in 0.5s units)

Initial value: 150
tcp_keepcnt: Number of retries

Initial value: 8

[Settings methods for the Q06CCPU-V(-B)]
The following explains how to set the initial value to 4 hours and 10 minutes.

  - Setting while the C Controller module is in operation

1) Connect the line to the C Controller module with the Telnet tool.
2) Set the following three external variables with the Telnet tool to change
the timeout time to the initial value.

tcp_keepidle = 14400

tcp_keepintvl = 150

tcp_keepcnt = 8
3) Close the Telnet connection.

  - Setting at the timing of starting the C Controller module

1) Describe the following three external variable settings on the script file,
"STARTUP.CMD".

tcp_keepidle = 14400

tcp_keepintvl = 150

tcp_keepcnt = 8
2) Write the above script file, "STARTUP.CMD" to a CompactFlash card,
and insert it into the C Controller module.
3) Upon start of the C Controller module, the timeout time is set to the
initial value.

##### **A - 13**

<!-- page: 16 -->
(c) Precautions for executing the Shell command from Workbench Shell or Tornado

Shell, or the Telnet tool

1) When executing the Shell command from Workbench Shell or Tornado Shell
Pay attention to the following since the entered Shell commands operate on
the task of priority 1 in the C Controller module.

       - Only alphanumeric characters and special characters can be used.
       - Some commands, such as those exclusively using the CPU module and

those including characters other than alphanumeric characters and
special characters, may be regarded as a command causing a watchdog
timeout error, a control code (such as "CTRL + X"), or being garbled. As a
result, a system error, such as a system watchdog timer error, or stop may
occur in the C Controller module. Pay full attention to the command when
entering it.
       - Some commands (example: the status-indicating Show command) may

disable an interrupt for a long time.
During the time, processing called from an interrupt routine (interrupt
program) (example: bus interface function for ISR) is not executed.
Interrupts that are expected to occur at fixed intervals, such as multiple
CPU synchronous interrupt, may delay. When executing a command, pay
attention to the above.

A VxWorks message may appear on Shell during connecting from Shell to the
C Controller module.
For messages of VxWorks, refer to the manual for VxWorks, Workbench, or
Tornado.

2) When executing the Shell command from the Telnet tool
When executing a Shell command from the Telnet tool, make one-to-one
connection between the Telnet tool and the C Controller module.
Connection cannot be made from multiple Telnet tools to the same C
Controller module.
When exchanging the Telnet tool with another, first close the connection with
the currently used Telnet tool, and then connect the line to the C Controller
module from another Telnet tool.
For Telnet functions, refer to C Controller Module User's Manual (Hardware
Design, Function Explanation).

##### **A - 14**

<!-- page: 17 -->
The Shell commands entered by the Telnet tool of the development
environment (personal computer) operate on the task of the following priorities
in the C Controller module.

|C Controller module|Priority|
|---|---|
|Q12DCCPU-V|1|
|Q06CCPU-V(-B)|2|

When using Shell commands, pay attention to the following:

     - Only alphanumeric characters and special characters can be used.
     - Some commands, such as those exclusively using the CPU module and

those including characters other than alphanumeric characters and
special characters, may be regarded as a command causing a watchdog
timeout error, a control code (such as "CTRL + X"), or being garbled. As a
result, a system error, such as a system watchdog timer error, or stop may
occur in the C Controller module. Pay full attention to the command when
entering it.
     - Some commands (example: the status-indicating Show command) may

disable an interrupt for a long time.
During the time, processing called from an interrupt routine (interrupt
program) (example: bus interface function for ISR) is not executed.
Interrupts that are expected to occur at fixed intervals, such as multiple
CPU synchronous interrupt, may delay. When executing a command, pay
attention to the above.

A VxWorks message may appear on the Telnet tool screen during a Telnet
connection to the C Controller module.
For messages of VxWorks, refer to the manual for VxWorks, Workbench, or
Tornado.

3) When executing the Shell command from Workbench Shell or Tornado Shell,
or the Telnet tool

     - Execution of VxWorks reboot command

Do not reboot VxWorks by executing the reboot function or pressing the

CTRL + X keys. [*1]

If VxWorks is rebooted, the C Controller module does not start properly.
Reset it in the C Controller module.
For resetting, refer to the C Controller Module User's Manual (Hardware
Design, Function Explanation).

- 1 Do not enter characters other than alphanumeric characters or special characters in Shell either

since they may be regarded as a control code.

     - Execution of command without argument specified

If a command that requires an argument is executed without an argument
specified, 0 is substituted for the argument. Some commands causes a
system error or stop (such as a system watchdog timer error) in the C
Controller module.
Before executing a command, confirm the specifications and specified
argument of the command.

Example)
Do not execute the "close" command without an argument. If executed,
the resource reserved in the VxWorks system will be closed.

##### **A - 15**

<!-- page: 18 -->
**(5)** **Precautions for use of FTP**

(a) When reading out files from the C Controller module

A 426 (Data connection error) occurs if many files are read (downloaded) by using
FTP.
In that case, take following actions and read files again.

        - Decrease the number of files to read
        - Read the files in several batches.

**(6)** **Precautions for the Wind River Systems product**

The C Controller module has an embedded real-time operating system, VxWorks,
made and sold by Wind River Systems, Inc. in the United States.
We, Mitsubishi, make no warranty for the Wind River Systems product and will not be
liable for any problems and damages caused by the Wind River Systems product
during use of the C Controller module.
For the problems or specifications of the Wind River Systems product, refer to the
corresponding manual or consult Wind River Systems, Inc.
Contact information is available on the following website.
www.windriver.com

##### **A - 16**

<!-- page: 19 -->
INTRODUCTION

Thank you for purchasing the C Controller module.
Before using this product, please read this manual carefully and develop familiarity with the functions and
performance of the C Controller module to handle the product correctly.
Note that the menu names and operating procedures may differ depending on an operating system in use
and its version. When reading this manual, replace the names and procedures with the applicable ones as
necessary.

CONTENTS

SAFETY PRECAUTIONS ··········································································································· A - 1

CONDITIONS OF USE FOR THE PRODUCT················································································· A - 3

REVISIONS ····························································································································· A - 4

PRECAUTIONS························································································································ A - 6

INTRODUCTION ·····················································································································A - 17

CONTENTS ····························································································································A - 17

ABOUT MANUALS···················································································································A - 21

MANUAL PAGE ORGANIZATION ·······························································································A - 22

HOW TO USE THIS MANUAL ····································································································A - 23

GENERIC TERMS AND ABBREVIATIONS ···················································································A - 24

GLOSSARY ····························································································································A - 29

PRODUCT ORGANIZATION ······································································································A - 30

PACKING LIST························································································································A - 30

DISCONTINUED MODELS ········································································································A - 31

**CHAPTER 1** **OVERVIEW** **1 - 1 to 1 - 4**

1.1 Features ····················································································································1 - 3

**CHAPTER 2** **INSTALLATION AND UNINSTALLATION OF SOFTWARE PACKAGE** **2 - 1 to 2 - 10**

2.1 Development Environment·····························································································2 - 1

2.2 Installation··················································································································2 - 4

2.3 Uninstallation ············································································································2 - 10

**CHAPTER 3** **COMMON UTILITY OPERATIONS** **3 - 1 to 3 - 16**

3.1 Utility List ···················································································································3 - 1

3.2 Activating Utility···········································································································3 - 2

3.3 Exiting Utility···············································································································3 - 3

3.4 Specifying CPU Type ···································································································3 - 4

3.5 Setting Connection Target ·····························································································3 - 5

3.6 Displaying the Help Screen··························································································3 - 10

3.7 Checking Version ······································································································3 - 13

##### **A - 17**

<!-- page: 20 -->
3.8 Parameter Setting File ································································································3 - 14

3.9 Displays on the Title Bar and Status Bar ·········································································3 - 16

**CHAPTER 4** **C CONTROLLER SETTING UTILITY** **4 - 1 to 4 - 50**

4.1 C Controller Setting Utility Function List ··········································································· 4 - 1

4.2 Module Information Tab································································································ 4 - 2

4.3 Event History Tab ······································································································· 4 - 4

4.4 SRAM Monitoring Tab·································································································· 4 - 8

4.5 Module Monitoring Tab································································································4 - 13

4.6 Online Operation Tab··································································································4 - 21

4.7 System Settings Tab···································································································4 - 30

4.8 Device Settings Tab ···································································································4 - 35

4.9 I/O Assignment Settings Tab ························································································4 - 37

4.10 Multiple CPU Settings Tab ···························································································4 - 41

4.11 Communication Diagnostics Tab ···················································································4 - 45

4.12 System Menu············································································································4 - 46

4.13 Reading Initial Setting File and Importing Multiple CPU Parameters ·····································4 - 48

4.14 Precautions ··············································································································4 - 50

**CHAPTER 5** **CC-LINK UTILITY** **5 - 1 to 5 - 23**

5.1 CC-Link Utility Function List ·························································································· 5 - 1

5.2 Module Information Tab································································································ 5 - 2

5.3 Other Station Monitoring Tab························································································· 5 - 6

5.4 Online Operation Tab··································································································· 5 - 9

5.5 Parameter Settings Tab·······························································································5 - 11

5.6 Target Settings Tab····································································································5 - 15

5.7 Test Tab ··················································································································5 - 18

5.8 System Menu············································································································5 - 21

5.9 Precautions ··············································································································5 - 23

**CHAPTER 6** **MELSECNET/H UTILITY** **6 - 1 to 6 - 44**

6.1 MELSECNET/H Utility Function List················································································ 6 - 1

6.2 Module Information Tab································································································ 6 - 2

6.3 Error History Monitoring Tab·························································································· 6 - 9

6.4 Other Station Monitoring Tab························································································6 - 14

6.5 Online Operation Tab··································································································6 - 25

6.6 Parameter Settings Tab·······························································································6 - 27

6.7 Target Settings Tab····································································································6 - 39

##### **A - 18**

<!-- page: 21 -->
6.8 System menu············································································································6 - 42

6.9 Precautions ··············································································································6 - 44

**CHAPTER 7** **CC IE CONTROL UTILITY** **7 - 1 to 7 - 39**

7.1 CC IE Control Utility Function List ···················································································7 - 1

7.2 Module Information Tab ································································································7 - 2

7.3 Diagnostics Result Screen·····························································································7 - 5

7.4 Online Operation Tab ·································································································7 - 20

7.5 Parameter Settings Tab ······························································································7 - 23

7.6 Target Settings Tab····································································································7 - 34

7.7 System Menu············································································································7 - 37

7.8 Precautions ··············································································································7 - 39

**CHAPTER 8** **DEVICE MONITORING UTILITY** **8 - 1 to 8 - 19**

8.1 Device Monitoring Utility Function List··············································································8 - 1

8.2 Batch Monitoring ·········································································································8 - 2

8.3 16-Point Register Monitoring··························································································8 - 4

8.4 Setting Monitoring Target ······························································································8 - 6

8.5 Setting Device to Be Monitored·······················································································8 - 7

8.6 Changing Word Device Values ·······················································································8 - 8

8.7 Continuously Changing Word Device Values···································································8 - 10

8.8 Tuning On and Off Bit Device·······················································································8 - 12

8.9 Changing the Display Format ·······················································································8 - 14

8.10 Start and Stop Monitoring····························································································8 - 15

8.11 Numerical Pad ··········································································································8 - 16

8.12 Other Operations ·······································································································8 - 17

8.13 Precautions ··············································································································8 - 19

**CHAPTER 9** **PROGRAMMING USING BUS INTERFACE FUNCTIONS** **9 - 1 to 9 - 59**

9.1 Outline of Bus Interface Functions···················································································9 - 1

9.2 Bus Interface Function List ····························································································9 - 3

9.3 Programming Procedure ·······························································································9 - 8

9.4 Creating and Compiling a New Project of User Program ······················································9 - 9

9.4.1 For the Q12DCCPU-V ····························································································9 - 9
9.4.2 For the Q06CCPU-V(-B) ·······················································································9 - 17

9.5 Programming Flow for Bus Interface Functions ································································9 - 23

9.6 Precautions for Functions ····························································································9 - 26

9.7 Precautions for Program Debugging ··············································································9 - 31

9.7.1 For Q12DCCPU-V ·······························································································9 - 31

##### **A - 19**

<!-- page: 22 -->
9.7.2 For the Q06CCPU-V(-B)························································································9 - 38

9.8 Program Registration··································································································9 - 46

9.9 Creating a Script File "STARTUP.CMD"··········································································9 - 51

9.10 Device Types for Bus Interface Functions ·······································································9 - 56

**CHAPTER 10 PROGRAMMING USING MELSEC DATA LINK FUNCTIONS** **10 - 1 to 10 - 45**

10.1 Outline of MELSEC Data Link Functions·········································································10 - 1

10.2 MELSEC Data Link Function List···················································································10 - 4

10.3 Programming Procedure······························································································10 - 4

10.4 Creating a New Project of User Program and Compiling ····················································10 - 5

10.5 MELSEC Data Link Function Programming Flow ······························································10 - 5

10.6 Precautions for the MELSEC Data Link Function ······························································10 - 9

10.7 Precautions for Program Debugging ··············································································10 - 9

10.8 Program Registration··································································································10 - 9

10.9 Creating a Script File "STARTUP.CMD"··········································································10 - 9

10.10 Channel ···················································································································10 - 9

10.11 Station No. Setting for MELSEC Data Link Functions ······················································ 10 - 10

10.12 Device Types for the MELSEC Data Link Function·························································· 10 - 12

10.13 Accessible Ranges and Devices of the MELSEC Data Link Function ·································· 10 - 17

10.13.1 Access via a bus································································································ 10 - 17
10.13.2 Access via CC-Link ···························································································· 10 - 23
10.13.3 Access via MELSECNET/H·················································································· 10 - 29
10.13.4 Access via CC-Link IE Controller Network······························································· 10 - 38

**CHAPTER 11 PROGRAMMING USING VxWorks API FUNCTIONS** **11 - 1 to 11 - 2**

**CHAPTER 12 SAMPLE PROGRAMS** **12 - 1 to 12 - 10**

12.1 Procedure for Opening Sample Programs ·······································································12 - 5

**CHAPTER 13 EVENT NUMBER LIST** **13 - 1 to 13 - 8**

**APPENDICES** **APPX - 1 to APPX - 18**

Appendix 1 VxWorks Component List ·············································································· APPX - 1

Appendix 2 Precautions for Program Replacement··························································· APPX - 17

**INDEX** **INDEX - 1 to INDEX - 2**

WARRANTY

INFORMATION AND SERVICES

TRADEMARKS

COPYRIGHTS

##### **A - 20**

<!-- page: 23 -->
ABOUT MANUALS

Relevant manuals

The following manuals are relevant to this product.
Order each manual as needed, referring to the table below.

|Manual name|Manual number<br>(code)|
|---|---|
|C Controller Module User's Manual (Utility Operation, Programming)<br>Describes the installation and uninstallation of VxWorks-based setting and monitoring tool for C<br>Controller module (SW3PVC-CCPU), utility operations, and functions and programming.<br>(This manual) (Sold separately)|SH-080767ENG<br>(13JZ18)|
|C Controller Module User's Manual (Hardware Design, Function Explanation)<br>Describes the system configuration, specifications, functions, handling instructions, wiring, and<br>troubleshooting of the C Controller module (Q12DCCPU-V (Basic mode), Q06CCPU-V, Q06CCPU-V-<br>B).<br>(Sold separately)|SH-080766ENG<br>(13JZ17)|
|MELSEC-Q C Controller Module User's Manual<br>Describes the system configuration, specifications, functions, handling instructions, wiring,<br>troubleshooting, and programming and function of C Controller module (Q24DHCCPU-V,<br>Q24DHCCPU-VG, Q24DHCCPU-LS, Q26DHCCPU-LS, and Q12DCCPU-V (Extended mode)).<br>(Sold separately)|SH-081130ENG<br>(13JZ75)|
|Setting/Monitoring Tools for the C Controller Module Version 4 Operating Manual<br>Describes the system configuration and operation method of Setting/Monitoring Tools for the C<br>Controller Module (SW4PVC-CCPU).<br>(Sold separately)|SH-081131ENG<br>(13JU76)|
|CW Workbench Operating Manual<br>Describes the system configuration, installation/uninstallation, specifications, functions, and<br>troubleshooting of the product.<br>(Sold separately)|SH-080982ENG<br>(13JU71)|
|CW-Sim Operating Manual<br>Describes the system configuration, specifications, functions, and troubleshooting of CW-Sim.<br>(Sold separately)|SH-081159ENG<br>(13JU77)|

##### **A - 21**

<!-- page: 24 -->
MANUAL PAGE ORGANIZATION

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

|Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B<br>A logical station No. is set from the Target settings tab.<br>The logical station No. is used, when a target station is a multiple CPU system, to access<br>a programmable controller CPU other than the control CPU of the target station.<br>Note that the accesses indicated below does not require the logical station No. settings.<br>Page 5-17, "5.6 (4) Access that does not require a logical station No. setting"<br>(1) Precaution for the Target settings tab<br>Set a programmable controller CPU in "Target CPU"<br>(2) Target settings tab<br>Figure 5.10 Target settings tab<br>Table 5.14 Description of Target settings tab<br>Module information Other station monitoring Online operation Parameter settings Target settings Test|||
|---|---|---|
|Item||Descriptio n|
|arget module||Select a module to configure.<br>(Default: "Slot 1")|
|ogical sta. No.<br>Sta. No.<br>Target CPU<br> button<br>Set||Specify a logical station No. for the module selected in "Target module".<br>(Default: 65, Setting range: 65 to 239)<br>The logical sta. No. is a logical number to be specified as "Sta. No." in Device monitoring utility and<br>an user program (MELSEC data link function).|
|ogical sta. No.<br>Sta. No.<br>Target CPU<br> button<br>Set||Select a station No. of the CC-Link module controlled by a multiple CPU system.<br>(Default: 0, Setting range: 0 to 63)|
|ogical sta. No.<br>Sta. No.<br>Target CPU<br> button<br>Set||Select a CPU of the access target (CPU No. in a multiple CPU system).<br>(Default: 1, Setting range: 1 to 4)|
|ogical sta. No.<br>Sta. No.<br>Target CPU<br> button<br>Set|button|Enters the added and changed data (Logical sta. No., Sta. No., and Target CPU) to the Target list.|

5.6 Target Settings Tab 5 - 15

                         - The above page illustration is for explanation purpose only, and is different from the actual page.

|Icon|||Description|
|---|---|---|---|
|**Q12DCCPU-V**|**Q06CCPU-V**|**Q06CCPU-V-B**||
|Q12DCCPU-V|Q06CCPU-V|Q06CCPU-V-B|All or part of the description applies each model.|
|Q12DCCPU-V|Q06CCPU-V|Q06CCPU-V-B|The description applies to each model with some restrictions.|
|Q12DCCPU-V|Q06CCPU-V|Q06CCPU-V-B|The description does not apply to each model.|

##### **A - 22**

<!-- page: 25 -->
HOW TO USE THIS MANUAL

This manual is used to develop familiarity with parameter settings, monitoring, and
programming required for using the C Controller module.
Refer to the following list when using this manual.

This manual does not explain the features, system configurations, specifications,
handling instructions, wiring, or troubleshooting of the C Controller module.
For details of the above, refer to C Controller Module User's Manual (Hardware
Design, Function Explanation).

##### **A - 23**

<!-- page: 26 -->
GENERIC TERMS AND ABBREVIATIONS

Unless otherwise specified, this manual uses the following generic terms and
abbreviations to explain the C Controller module.

**(1)** **C Controller module and SW3PVC-CCPU**

|Generic term/abbreviation|Description|
|---|---|
|Q12DCCPU-V|Abbreviation for the Q12DCCPU-V C Controller module<br>In principle, 'Q12DCCPU-V' indicates Q12DCCPU-V (Basic mode).<br>When the classification is needed for such as comparison with other modes,<br>'Q12DCCPU-V (Basic mode)' and ‘Q12DCCPU-V (Extended mode)’ are mentioned.|
|Q12DCCPU-V<br>(Basic mode)|Status that Q12DCCPU-V is initialized with the basic mode|
|Q12DCCPU-V<br>(Extended mode)|Status that Q12DCCPU-V is initialized with the extended mode<br>For Q12DCCPU-V (Extended mode), refer to the following manual.<br> MELSEC-Q C Controller Module User's Manual|
|Q06CCPU-V|Abbreviation for the Q06CCPU-V C Controller module|
|Q06CCPU-V-B|Abbreviation for the Q06CCPU-V-B C Controller module|
|Q06CCPU-V(-B)|Generic term for the Q06CCPU-V and Q06CCPU-V-B|
|Q24DHCCPU-V|Abbreviation for the Q24DHCCPU-V C Controller module<br>For Q24DHCCPU-V, refer to the following manual.<br> MELSEC-Q C Controller Module User's Manual|
|Q24DHCCPU-VG|Abbreviation for the Q24DHCCPU-VG C Controller module<br>For Q24DHCCPU-VG, refer to the following manual.<br> MELSEC-Q C Controller Module User's Manual|
|Q24DHCCPU-LS|Abbreviation for the Q24DHCCPU-LS C Controller module<br>For Q24DHCCPU-LS, refer to the following manual.<br> MELSEC-Q C Controller Module User's Manual|
|Q26DHCCPU-LS|Abbreviation for the Q26DHCCPU-LS C Controller module<br>For Q26DHCCPU-LS, refer to the following manual.<br> MELSEC-Q C Controller Module User's Manual|
|C Controller module|Generic term for the Q12DCCPU-V, Q06CCPU-V, Q06CCPU-V-B, Q24DHCCPU-V,<br>Q24DHCCPU-VG, Q24DHCCPU-LS, and Q26DHCCPU-LS|
|SW3PVC-CCPU|Abbreviation for Setting/Monitoring Tools for the C Controller Module (SW3PVC-CCPU-<br>E)|
|SW4PVC-CCPU|Abbreviation for Setting/Monitoring Tools for the C Controller Module (SW4PVC-CCPU-E)<br>For SW4PVC-CCPU, refer to the following manual.<br> Setting/Monitoring Tools for the C Controller Module Operating Manual|

##### **A - 24**

<!-- page: 27 -->
**(2)** **CPU modules**

|Generic term/abbreviation|Description|
|---|---|
|ACPU|Generic term for the A1NCPU, A0J2HCPU, A1SCPU, A1SHCPU, A1SJCPU,<br>A1SJHCPU, A2CCPU, A2CJCPU, A2NCPU, A2NCPU-S1, A2SCPU, A2SHCPU,<br>A2ACPU, A2ACPU-S1, A2UCPU, A2UCPU-S1, A2USCPU, A2USCPU-S1,<br>A2USHCPU-S1, A3NCPU, A3ACPU, A3UCPU, and A4UCPU|
|QnACPU|Generic term for the Q2ACPU, Q2ACPU-S1, Q2ASCPU, Q2ASCPU-S1, Q2ASHCPU,<br>Q2ASHCPU-S1, Q3ACPU, Q4ACPU, and Q4ARCPU|
|QCPU (A mode)|Generic term for the Q02CPU-A, Q02HCPU-A, and Q06HCPU-A|
|Basic model QCPU|Generic term for the Q00CPU and Q01CPU|
|High Performance model QCPU|Generic term for the Q02CPU, Q02HCPU, Q06HCPU, Q12HCPU, and Q25HCPU|
|Process CPU|Generic term for the Q02PHCPU, Q06PHCPU, Q12PHCPU, and Q25PHCPU|
|Redundant CPU|Generic term for the Q12PRHCPU and Q25PRHCPU|
|Universal model QCPU|Generic term for the Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, Q03UDCPU,<br>Q04UDHCPU, Q06UDHCPU, Q10UDHCPU, Q13UDHCPU, Q20UDHCPU,<br>Q26UDHCPU, Q03UDECPU, Q04UDEHCPU, Q06UDEHCPU, Q10UDEHCPU,<br>Q13UDEHCPU, Q20UDEHCPU, Q26UDEHCPU, Q50UDEHCPU, Q100UDEHCPU,<br>Q03UDVCPU, Q04UDVCPU, Q06UDVCPU, Q13UDVCPU, and Q26UDVCPU|
|QCPU (Q mode)|Generic term for the Basic model QCPU, High Performance model QCPU, Process<br>CPU, Redundant CPU, and Universal model QCPU|
|LCPU|Generic term for the L02CPU and L26CPU-BT|
|Motion CPU|Generic term for the Q172CPUN, Q172CPUN-T, Q172HCPU, Q172HCPU-T,<br>Q173CPUN, Q173CPUN-T, Q173HCPU, Q173HCPU-T, Q172DCPU and Q173DCPU|
|CPU module|Generic term for the C Controller module, QCPU(Q mode), and Motion CPU|
|Single CPU system|Control system where the C Controller module is mounted in the CPU slot|
|Multiple CPU system|Control system where multiple CPU modules are mounted on a main base unit|
|Control CPU|CPU module that controls I/O modules and intelligent function modules mounted on the<br>main base unit and extension base units.<br>Example: When CPU No. 2 controls a module mounted in Slot 3, CPU No.2 is the<br>control CPU of the module in Slot 3.|
|Controlled module|I/O module and intelligent function module controlled by a control CPU.<br>Example: When CPU No.2 controls a module mounted in Slot 3, the module in Slot 3 is<br>the controlled module of CPU No.2.|
|Non-controlled module<br>(Non-group module)|I/O module and intelligent function module other than controlled modules.<br>Example: When CPU No. 2 controls a module mounted in Slot 3, the module in the Slot<br>3 is the non-controlled module of CPU No.1 and 3.|
|Non-control CPU|CPU module that is not a control CPU.<br>Example: When CPU No. 2 controls the module mounted in Slot 3, the module in Slot 3<br>is a non-control CPU of CPUs No.1 and No.3.|
|Battery|Generic term for the Q6BAT and Q7BAT batteries for CPU module|
|PC CPU module|Abbreviation for the MELSEC-Q series PC CPU module manufactured by CONTEC<br>Co., Ltd|

##### **A - 25**

<!-- page: 28 -->
A - 26
(3) Network modules and PC boards
Generic term/abbreviation
Description
CC-Link module
Generic term for the QJ61BT11 and QJ61BT11N
CC-Link/LT module
Generic term for the QJ61CL12
CC-Link board
Generic term for the Q81BD-J61BT11 and Q80BD-J61BT11N CC-Link system master/
local interface boards, A80BD-J61BT11 CC-Link system master/local interface board,
and A80BD-J61BT13 CC-Link interface board
CC-Link IE Controller Network
module
Generic term for the QJ71GP21-SX and QJ71GP21S-SX
CC-Link IE Controller Network
interface board
Generic term for the Q80BD-J71GP21-SX and Q80BD-J71GP21S-SX CC-Link IE
Controller Network interface boards
CC-Link IE Field Network master/
local module
Abbreviation for the QJ71GF11-T2 CC-Link IE Field Network master/local module
MELSECNET/H module
Generic term for the QJ71LP21-25, QJ71LP21S-25, QJ71LP21G, QJ71LP21GE,
QJ72LP25-25, QJ72LP25G, QJ72LP25GE, QJ71BR11, QJ72BR15, and QJ71NT11B
MELSECNET/H interface board
Generic term for the Q81BD-J71LP21-25, Q80BD-J71LP21-25, Q80BD-J71LP21G,
Q80BD-J71LP21S-25, and Q80BD-J71BR11 MELSECNET/H interface boards

<!-- page: 29 -->
**(4)** **Power supply modules and base units**

|Generic term/abbreviation|Description|
|---|---|
|Q3<br>B|Generic term for the Q33B, Q35B, Q38B, and Q312B main base units on which the CPU<br>modules, Q series power supply module, Q series I/O modules, and intelligent function<br>modules can be mounted|
|Q3<br>SB|Generic term for the Q32SB, Q33SB, and Q35SB slim type main base units on which<br>the C Controller module, Basic model QCPU, High Performance model QCPU,<br>Universal model QCPU, slim type power supply module, Q series I/O modules, and<br>intelligent function modules can be mounted|
|Q3<br>RB|Generic term for the Q38RB main base unit for redundant power supply system on<br>which the CPU modules, redundant power supply module, Q series I/O modules, and<br>intelligent function modules can be mounted|
|Q3<br>DB|Generic term for the Q35DB, Q38DB, and Q312DB multiple CPU high speed main base<br>unit on which the CPU modules, Q series power supply module, Q series I/O modules,<br>and intelligent function modules can be mounted|
|Q5<br>B|Generic term for the Q52B and Q55B extension base units on which the Q series I/O<br>modules and intelligent function modules can be mounted|
|Q6<br>B|Generic term for the Q63B, Q65B, Q68B, and Q612B extension base units on which the<br>Q series power supply modules, Q series I/O modules, and intelligent function modules<br>can be mounted|
|Q6<br>RB|Generic term for the Q68RB extension base unit for redundant power supply system on<br>which the redundant power supply modules, Q series I/O modules, and intelligent<br>function modules can be mounted|
|QA1S6<br>B|Generic term for the QA1S65B and QA1S68B extension base units on which the AnS<br>series power supply modules, AnS series I/O modules, and special function modules<br>can be mounted|
|Main base unit|Generic term for the Q3<br>B, Q3<br>SB, Q3<br>RB, and Q3<br>DB|
|Extension base unit|Generic term for the Q5<br>B, Q6<br>B, Q6<br>RB, and QA1S6<br>B|
|Slim type main base unit|Generic term for the Q3<br>SB|
|Redundant power main base unit|Generic term for the Q3<br>RB|
|Redundant power extension base<br>unit|Generic term for the Q6<br>RB|
|Multiple CPU high speed main<br>base unit|Generic term for the Q3<br>DB|
|Base unit|Generic term for the main base unit, extension base unit, slim type main base unit,<br>redundant power main base unit, redundant power extension base unit, and multiple<br>CPU high speed main base unit|
|Redundant power supply base<br>unit|Generic term for the redundant power main base unit and redundant power extension<br>base unit|
|Q series power supply module|Generic term for the Q61P-A1, Q61P-A2, Q61P, Q61P-D, Q62P, Q63P, Q64P, and<br>Q64PN power supply modules|
|Slim type power supply module|Generic term for the Q61SP slim type power supply module|
|Redundant power supply module|Generic term for the Q63RP, Q64RP power supply module for redundant power supply<br>system|
|Power supply module|Generic term for the Q series power supply module, slim type power supply module, and<br>redundant power supply module|
|Extension cable|Generic term for the QC05B, QC06B, QC12B, QC30B, QC50B, and QC100B extension<br>cables|
|CPU slot|The slot on the right side of the power supply module on the main base unit|

##### **A - 27**

<!-- page: 30 -->
A - 28
(5) Others
Generic term/abbreviation
Description
Q series
Abbreviation for the programmable controllers, MELSEC-Q series
AnS series
Abbreviation for the programmable controllers, compact MELSEC-A series
Ethernet
Generic term for the 100BASE-TX and 10BASE-T network systems
MELSECNET/H
Generic term for the Q series MELSECNET/H network system
GOT
Abbreviation for the Mitsubishi Graphic Operation Terminal
GX Works2
Product name of the software package for the MELSEC programmable controllers
GX Developer
CW Workbench
The abbreviation for the engineering tool for C Controller, CW Workbench
Wind River Workbench
Abbreviation for Workbench 2.6.1 Update manufactured by Wind River Systems, Inc.
For specifications and inquiries of Wind River Workbench, visit the website of Wind
River Systems, Inc.: www.windriver.com
Workbench
Generic term for the CW Workbench and Wind River Workbench
Tornado
Abbreviation for Tornado 2.1.0 for Hitachi SuperH Cumulative patch 1 manufactured by
Wind River Systems, Inc.
For specifications and inquiries of Tornado, visit the website of Wind River Systems,
Inc.: www.windriver.com
VxWorks
Product name of the real-time operating system manufactured by Wind River Systems,
Inc.

<!-- page: 31 -->
A - 29
GLOSSARY
Definitions of the terms used in this manual are explained below.
Term
Description
FTP
FTP is an abbreviation for File Transfer Protocol, which is used to transfer data files.
Telnet
Network protocol, or virtual terminal software, that enables remote login in TCP/IP networks.
CompactFlash card
(CF card)
A storage card regulated by the 'CF+ and CompactFlash Specification' issued by the
CompactFlash Association.
Bus interface functions
Functions offered by SW3PVC-CCPU
The functions allow input to and output from the I/O modules that are controlled by C Controller
modules, access to intelligent function module's buffer memories, and the status reading or
control of the C Controller module.
MELSEC data link
functions
Functions offered by SW3PVC-CCPU
Communication-protocol-independent and standardized communication library.
When creating programs for communication with programmable controller CPUs and C
Controller modules, there is no need to consider the hardware or communication protocol of the
communication target.
The MELSEC data link functions support the following.
• Q series bus interface communication
• CC-Link communication
• MELSECNET/H communication
• CC-Link IE Controller Network communication
For the Q06CCPU-V-B, The MELSEC data link functions cannot be used.

<!-- page: 32 -->
PRODUCT ORGANIZATION

PACKING LIST

**Supported**

**software**

SW4PVC-CCPU

SW3PVC-CCPU

**The following shows the C Controller-compatible software.**

|C Controller|||
|---|---|---|
|**Q12DCCPU-V**|||
|**"15102" or later*1**||**Earlier than**<br>**"15102"*1**|
|**Extended mode**|**Basic mode*2**||

: Available, : Not available

 - 1 First five digits of serial number
 - 2 For Q12DCCPU-V earlier than "15102", the mode cannot be changed. Q12DCCPU-V earlier than

"15102" is regarded as the basic mode in this manual.

The following is the product line of the C Controller module.

|Model name|Product name|Quantity|
|---|---|---|
|Q12DCCPU-V|Q12DCCPU-V C Controller module (Endian format (memory layout): Little<br>endian)|1|
|Q12DCCPU-V|Battery (Q6BAT)|1|
|Q06CCPU-V|Q06CCPU-V C Controller module (Endian format (memory layout): Big endian)|1|
|Q06CCPU-V|Battery (Q6BAT)|1|
|Q06CCPU-V-B|Q06CCPU-V-B C Controller module (Endian format (memory layout): Big endian)|1|
|Q06CCPU-V-B|Battery (Q6BAT)|1|
|SW3PVC-CCPU-E|Setting/Monitoring Tools for the C Controller Module<br>(Volume license product)<br>(CD-ROM)|1|
|SW3PVC-CCPU-E|Software License Agreement|1|
|SW3PVC-CCPU-E|Software Registration Form|1|
|SW3PVC-CCPU-E|License Agreement|1|
|SW3PVC-CCPU-E|Industrial development tool purchasing form (Wind River Workbench)|1|
|SW3PVC-CCPU-E|Industrial development tool purchasing form (Tornado)||

##### **A - 30**

<!-- page: 33 -->
DISCONTINUED MODELS

The following models are described in this manual, but have no longer been produced.
For the onerous repair term after discontinuation of production, refer to "WARRANTY" in
this manual.

##### **A - 31**

<!-- page: 34 -->
**OVERVIEW**
# 1

#### CHAPTER 1 OVERVIEW

This manual explains the parameter setting, monitoring, and programming required for
operation of the C Controller module.

For the features, system configuration, specifications, handling, wiring, and
troubleshooting of the C Controller module, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation).

**(1)** **Manuals relevant to the C Controller module**

The following list shows the manuals relevant to the C Controller module.
For details such as a manual No, refer to "ABOUT MANUALS" section in this manual.

**Table 1.1 Manuals relevant to the C Controller module**

||Hardware<br>(Packed)|Hardware<br>Design|Utility<br>Operation|Maintenance<br>and<br>Inspection|Multiple CPU<br>System|
|---|---|---|---|---|---|
|**Purpose**|**C Controller**<br>**Module User's**<br>**Manual**<br>**(Hardware)**|**C Controller**<br>**Module User's**<br>**Manual**<br>**(Hardware**<br>**Design, Function**<br>**Explanation)**|**C Controller**<br>**Module User's**<br>**Manual (Utility**<br>**Operation,**<br>**Programming)**|**QCPU User's**<br>**Manual**<br>**(Hardware**<br>**Design,**<br>**Maintenance and**<br>**Inspection)**|**QCPU User's**<br>**Manual (Multiple**<br>**CPU System)**|
|Checking the part names and<br>specifications of the C Controller<br>module|*1<br>Outline<br>Details|||||
|Checking the specifications and<br>method of selecting, mounting, and<br>installing the power supply module<br>and base units|Details|||||
|Checking the connecting methods of<br>the power supply module, base units,<br>and I/O module|*1<br>Outline<br>Details|||||
|Checking the functions of the C<br>Controller module|*1<br>Details|||||
|Configuring a single CPU system<br>(Start-up procedure and I/O No.<br>assignment)|*1<br>Details|||||
|Configuring a multiple CPU system<br>(Start-up procedure and I/O No.<br>assignment)|<br>*1<br>Outline<br>Details|||||

- 1 For Q24DHCCPU-V, Q24DHCCPU-VG, Q24DHCCPU-LS, Q26DHCCPU-LS, or Q12DCCPU-V

(Extended mode), refer to the following manual.

MELSEC-Q C Controller Module User's Manual

##### **1 - 1**

<!-- page: 35 -->
**OVERVIEW**
# 1

**Table 1.1 Manuals relevant to the C Controller module (continued)**

##### **1** **2** **3** **4** **5** **6** **7** **8**

||Hardware<br>(Packed)|Hardware<br>Design|Utility<br>Operation|Maintenance<br>and<br>Inspection|Multiple CPU<br>System|
|---|---|---|---|---|---|
|**Purpose**|**C Controller**<br>**Module User's**<br>**Manual**<br>**(Hardware)**|**C Controller**<br>**Module User's**<br>**Manual**<br>**(Hardware**<br>**Design, Function**<br>**Explanation)**|**C Controller**<br>**Module User's**<br>**Manual (Utility**<br>**Operation,**<br>**Programming)**|**QCPU User's**<br>**Manual**<br>**(Hardware**<br>**Design,**<br>**Maintenance and**<br>**Inspection)**|**QCPU User's**<br>**Manual (Multiple**<br>**CPU System)**|
|Parameter settings and monitoring|*2<br>Details|||||
|Programming|*1<br>Details|||||
|Troubleshooting and checking error<br>codes|*1<br>Details|||||
|Checking Event No.|*1<br>Details|||||

- 1 For Q24DHCCPU-V, Q24DHCCPU-VG, Q24DHCCPU-LS, Q26DHCCPU-LS, or Q12DCCPU-V

(Extended mode), refer to the following manual.

MELSEC-Q C Controller Module User's Manual
- 2 For Q24DHCCPU-V, Q24DHCCPU-VG, Q24DHCCPU-LS, Q26DHCCPU-LS, or Q12DCCPU-V

(Extended mode), refer to the following manual.

Setting/Monitoring Tools for the C Controller Module Operating Manual

##### **1 - 2**

<!-- page: 36 -->
**OVERVIEW**
# 1

###### 1.1 Features

**(1)** **Easy setting with utilities**

Various settings, such as parameter setting for the C Controller module and multiple
CPU setting, can be easily configured by using C Controller setting utility.
Also, parameters for the following modules can be set, and device monitoring of an
access target can be configured and executed.

                    - CC-Link modules
                    - MELSECNET/H modules
                    - CC-Link IE Controller Network modules
The setting items and functionalities vary depending on the model of the C Controller
module.
For the functions of each utility, refer to the following.

Page 3-1, "3.1 Utility List"

**Figure 1.1 Utility screens**

##### 1 - 3 1.1 Features

<!-- page: 37 -->
**OVERVIEW**
# 1

**(2)** **Efficient development of user programs with integrated development**

**environment**

(a) For the Q12DCCPU-V

Workbench (CW Workbench or Wind River Workbench), an integrated
development environment, provides efficient development of user programs with
C or C++ language.
Providing a development group that covers all the developing processes from
"software development", "system diagnostics", "testing", to "manufacturing",
Workbench allows users to shorten development period and improve the quality.
ICE is not required since debugging is available from a development environment
(personal computer) by connecting it to the C Controller module by Ethernet.
CW Workbench is an OEM product of Wind River Systems, Inc. The product has
only basic functions required for user program development, such as coding,
building, and debugging, as a subset product of Wind River Workbench3.2.

Development environment (personal computer)

**Figure 1.2 Development with Workbench**

(b) For the Q06CCPU-V(-B)

Tornado, an integrated development environment, provides efficient development
of user programs by using C or C++ language.
ICE is not required since debugging is available from a development environment
(personal computer) by connecting it to the C Controller module by Ethernet.

##### 1.1 Features 1 - 4

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 38 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

#### CHAPTER 2 INSTALLATION AND UNINSTALLATION OF SOFTWARE PACKAGE

###### 2.1 Development Environment

**Table 2.1 Product requirements for SW3PVC-CCPU**

|Item||Description|
|---|---|---|
|Personal computer<br>CPU<br>Memory||PC-AT compatible machine running the following operating systems<br>For writing user programs into a CompactFlash card, a personal computer supporting CompactFlash card is<br>required.|
|Personal computer<br>CPU<br>Memory|CPU|Page 2-2, "Table 2.2 Requirements for operating system and personal computer"|
|Personal computer<br>CPU<br>Memory|Memory||
|Operating system<br>(English version)||•Windows 11 (Home, Pro, Enterprise, Education)<br>•Windows 10 (Home, Pro, Enterprise, Education)|
|Development tool<br>Q12DCCPU-V<br>Q06CCPU-V,<br>Q06CCPU-V-B|||
|Development tool<br>Q12DCCPU-V<br>Q06CCPU-V,<br>Q06CCPU-V-B|Q12DCCPU-V|CW Workbench<br>For product requirements for CW Workbench, refer to the CW Workbench Operating Manual.|
|Development tool<br>Q12DCCPU-V<br>Q06CCPU-V,<br>Q06CCPU-V-B|Q12DCCPU-V|Wind River Workbench 2.6.1 Update<br>For product requirements for Wind River Workbench, refer to the manual of Wind River Workbench.|
|Development tool<br>Q12DCCPU-V<br>Q06CCPU-V,<br>Q06CCPU-V-B|Q06CCPU-V,<br>Q06CCPU-V-B|Tornado 2.1.0 for Hitachi SuperH Cumulative patch 1<br>For product requirements for Tornado, refer to the manual of Tornado.|
|Display||Resolution 1024 768 dots or more|
|Disk space||250MB or more|
|Disk drive||CD-ROM disk drive|
|Ethernet card, board||10BASE-T, 100BASE-TX|

##### 2 - 1 2.1 Development Environment

<!-- page: 39 -->
2
INSTALLATION AND UNINSTALLATION OF
SOFTWARE PACKAGE
2.1 Development Environment

2 - 2
1
OVERVIEW
2
INSTALLATION AND
UNINSTALLATION OF
SOFTWARE PACKAGE
3
COMMON UTILITY
OPERATIONS
4
C CONTROLLER
SETTING UTILITY
5
CC-LINK UTILITY
6
MELSECNET/H UTILITY
7
CC IE CONTROL UTILITY
8
DEVICE MONITORING
UTILITY
Table 2.2 Requirements for operating system and personal computer
Operating system
Personal computer
CPU
Memory
Windows 11 (Home, Pro, Enterprise, Education)
2 or more cores on a
compatible 64-bit processor or
System on a Chip (SoC)
4 GB or more
Windows 10 (Home, Pro, Enterprise, Education)
Intel® CoreTM2 Duo
1GHz or more
1 GB or more

<!-- page: 40 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

###### **POINT**

1. When installing or uninstalling SW3PVC-CCPU and when operating utility,
logon as a user with Administrator attribute.
2. When the following functions are used, this product may not run properly.

                          - Application start-up in Windows compatibility mode
                          - Fast user switching
                          - Remote desktop
                          - Sleep mode
                          - Touch function
                          - Virtual environment such as Client Hyper-V
                          - Tablet mode
                          - Virtual Desktops
                          - Unified Write Filter
                          - Text cursor indicator
3. In the following cases, the screen of this product may not work properly.

                          - The size of the text and other items on the screen is other than 100% (96

DPI, 9 pt etc.).
                          - The resolution of the screen is changed in operation.
                          - Windows theme is changed in operation.
                          - The multi-display is set.
4. Use the product as a standard user or an administrator for Windows 11 and
Windows 10.

##### 2 - 3 2.1 Development Environment

<!-- page: 41 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

###### 2.2 Installation

**(1)** **Preparation for installation**

Before installation, perform the following.

1) Logon as a user with Administrator attribute.

2) Remove all the applications in the start up, restart Windows [®], and logon again
as a user with Administrator attribute.

3) Change settings not to allow any update program of OS, such as Windows [® ]

Update, or other manufacturer's software, such as Java, to start automatically.
The installer may not operate normally if an update program is activated.

###### **POINT**

1. Installation of SW3PVC-CCPU by overwriting is available only onto the same
version.
When installing any other version, uninstall the existing one before
installation.
2. When installing SW3PVC-CCPU by overwriting, file backups are not
necessary for the files stored by utility including a parameter setting file.
Files stored in the "C:\MELSEC\CCPU\Param" folder will not be removed
when installing SW3PVC-CCPU by overwriting.

3. If the installation failed, uninstall the SW3PVC-CCPU, restart Windows [®], and
reinstall it.
4. Do not execute more than one "Setup.exe" in the CD-ROM at the same time.
Doing so may cause the installation not to complete normally.

To reinstall the SW3PVC-CCPU, uninstall it and restart Windows [®] .

##### 2.2 Installation 2 - 4

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 42 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

**(2)** **Installation procedure**

1) Insert a CD-ROM, this product, to the CD-ROM drive.

2) Double-click "Setup.exe" in the Disk1 folder on the CD-ROM to start the
installer of SW3PVC-CCPU.

3) Proceed the installation following the instructions provided by the installer.
For the setting selection, refer to the following instruction.

Page 2-5, "2.2 (2) (a) Selection operation during installation"

4) If the Windows [® ] Firewall was not turned on during the installation, turn it on,
referring to the following.

Page 2-7, "2.2 (3) Operation after installation"

(a) Selection operation during installation

User Account Control

Click the YES button.

Selecting installation destination

Specify the folder of installation destination.

•When installation destination is "C:\MELSEC", click the Next> button.

•When installation destination is other than "C:\MELSEC", click the

button and specify the folder of installation destination.

Browse

(To the next page)

##### 2 - 5 2.2 Installation

<!-- page: 43 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

Windows [® ] Firewall setting

To connect the development environment (personal computer) to the C

Controller module, turn on the Windows [®] Firewall.

•For a quick setup, click the YES button. The connection will be automatically

enabled.

However, if the Windows [®] Firewall is set up not to allow exceptional

connections, manually set the Windows [®] Firewall, referring to the following.

Page 2-7, "2.2 (3) Operation after installation"

•To set it after installation, click the NO button. Be sure to refer to the

following before manually setting the Windows [®] Firewall.

Page 2-7, "2.2 (3) Operation after installation"

End of InstallShield Wizard

Restart Windows [®] at the end of the installation.

(1) Eject the CD-ROM from the CD-ROM drive.

(2) Select "Yes, I want to restart my computer now." and click the

Finish

button. Windows [®] is restarted and now SW3PVC-CCPU is operable.

##### 2.2 Installation 2 - 6

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 44 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

**(3)** **Operation after installation**

If the Windows Firewall was not turned on during the installation, turn it on, referring to
the following.

_1_ Open the Control Panel of Windows [®], and click "System
and Security".

_2_ Select "Allow a program through Windows Firewall" and

click the Change settings button.

_3_ If the left dialog box appears, click the Yes button.

_4_ Check if all utilities of SW3PVC-CCPU are displayed on the
screen.

(To the next page)

##### 2 - 7 2.2 Installation

<!-- page: 45 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

(From the previous page)

_5_ If no utility is displayed or any one is missing, click the

Allow another program

button to display the left dialog box.

Select a utility of SW3PVC-CCPU, and click the Add
button.
Repeat this operation until all utilities of SW3PVC-CCPU
are added.

_6_ Select the "Name" and "Public" checkboxes for all utilities of

##### **1** **2** **3** **4** **5** **6** **7** **8**

(To the next page)

SW3PVC-CCPU, and click the OK button.

_7_ Click "Check firewall status".

##### 2.2 Installation 2 - 8

<!-- page: 46 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

(From the previous page)

_8_ Click "Turn Windows Firewall on or off".

_9_ If the left dialog box appears, click the Yes button.

_10_ Check that the "Block all incoming connections, including
those in the list of allowed programs" checkbox is not

selected, and click the OK button.

If it is selected, clear the checkbox and click the OK button.

(Completed)

##### 2 - 9 2.2 Installation

<!-- page: 47 -->
**INSTALLATION AND UNINSTALLATION OF**
**SOFTWARE PACKAGE**
# 2

###### 2.3 Uninstallation

**(1)** **Preparation for uninstallation**

Perform the following before uninstallation.

1) Logon as a user with Administrator attribute.

2) Terminate all the running utilities.

###### **POINT**

1. If uninstallation cannot be performed, check if the following file names are
displayed as image names in the process of task manager.
If displayed as image names, terminate the process before uninstalling again.

                        - CCIECUtl.exe
                        - CClnkUtl.exe
                        - CCpuUtl.exe
                        - MnethUtl.exe
                        - RtDvmonUtl.exe
2. Uninstallation must be started from Control Panel.

3. To reinstall SW PVC-CCPU, uninstall it, restart Windows [®], and then
reinstall.
4. Do not terminate uninstallation during processing.
If terminated, redo the uninstallation all over again.
If the uninstallation fails after terminating the uninstallation, reinstall the
software and then uninstall it again.

**(2)** **Uninstallation procedure**

Uninstall the software from Control Panel of Windows.

##### 2.3 Uninstallation 2 - 10

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 48 -->
**COMMON UTILITY OPERATIONS**
# 3

#### CHAPTER 3 COMMON UTILITY OPERATIONS

###### 3.1 Utility List

**Table 3.1 Utilities in SW3PVC-CCPU**

|Utility|Description|Availability|||Reference<br>page|
|---|---|---|---|---|---|
|**Utility**|**Description**|**Q12DCCPU**<br>**-V**|**Q06CCPU**<br>**-V**|**Q06CCPU**<br>**-V-B**||
|C Controller setting<br>utility|Functions of C Controller setting utility are as follows.<br>•Displays the module information (LED status, switch status,<br>and error information and others) of a C Controller module<br>•Displays event history<br>•Monitors states (input, output, and buffer memories) of each<br>module mounted with the C Controller module<br>•Sets parameters<br>•Operates the C Controller module online||||Page 4-1|
|CC-Link utility|Performs parameter setting, network monitoring, etc. of the<br>CC-Link module controlled by the C Controller module.||||Page 5-1|
|MELSECNET/H utility|Performs parameter setting, network monitoring, etc. of the<br>MELSECNET/H module controlled by the C Controller<br>module.||||Page 6-1|
|CC IE Control utility|Performs parameter setting, network monitoring, etc. of the<br>CC-Link IE Controller Network module controlled by the C<br>Controller module.||||Page 7-1|
|Device monitoring<br>utility|Monitors and tests device data of the programmable controller<br>CPU.||||Page 8-1|

: Available, : Available but partially restricted, : N/A

For functions added to the C Controller module and SW3PVC-CCPU and function
versions and serial No.s of the CPU module that support the added functions,
refer to the C Controller Module User's Manual (Hardware Design, Function
Explanation).

##### 3 - 1 3.1 Utility List

<!-- page: 49 -->
**COMMON UTILITY OPERATIONS**
# 3

###### 3.2 Activating Utility

To activate a utility, click the following menu in "MELSEC" from Windows Start.

Activates Bus Interface Function HELP

Activates C Controller setting utility

Activates CC IE Control utility

Activates CC-Link utility

Activates Device monitoring utility

Activates MELSEC Data Link Function HELP

Activates MELSECNET/H utility

**Figure 3.1 Items added to the Start menu**

##### 3.2 Activating Utility 3 - 2

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 50 -->
**COMMON UTILITY OPERATIONS**
# 3

###### 3.3 Exiting Utility

**(1)** **Utility other than Device monitoring utility**

To exit utility other than Device monitoring utility, click the Exit button at the bottom
right of the screen.

Click.

**Figure 3.2 Exiting C Controller setting utility**

**(2)** **Device monitoring utility**

To exit Device monitoring utility, select [Menu] [Exit] on the menu bar.

As a dialog box appears, click the Yes button.

Click.

**Figure 3.3 Exiting Device monitoring utility**

##### 3 - 3 3.3 Exiting Utility

<!-- page: 51 -->
**COMMON UTILITY OPERATIONS**
# 3

###### 3.4 Specifying CPU Type

Select the C Controller module for parameter setting and monitoring in utility other than
Device monitoring utility.

**Figure 3.4 Specify CPU type screen**

**Table 3.2 Description of the Specify CPU type screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|CPU type<br>CPU type fixed||Specifies a C Controller module to which parameters are set or to be monitored.<br>(Default: "Q12DCCPU-V")<br>|
|CPU type<br>CPU type fixed|CPU type fixed|The specified CPU type is fixed and this screen will not be displayed on and after next<br>utility operation.<br>To set back to the default (CPU type not fixed), select [Specify CPU type] in the system<br>menu to open this screen and deselect the check box.<br>(Default: Deselected (CPU type not fixed))|
|button<br>OK||Sets the selected C Controller module as the CPU type and closes this screen.|
|button<br>Cancel||Closes this screen without changing the CPU type.|

1. Changing CPU type
Select [Specify CPU type] from the system menu and change the CPU type.

6.8, Page 7-37, Section 7.7)
2. When writing parameters or performing communication processing such as
monitoring to any other CPU type, change the CPU type on this screen in
advance.
For the following communication processing, CPU type change is available in
the processing.

     - Connection target settings
     - Parameter read

##### 3.4 Specifying CPU Type 3 - 4

<!-- page: 52 -->
**COMMON UTILITY OPERATIONS**
# 3

###### 3.5 Setting Connection Target

Connect an development environment (personal computer) and the C Controller module.

**(1)** **Operating procedure**

_1_ Select "192.168.3.3 (Default)" in "Target module".
When the IP address of the C Controller module has been
changed, enter the IP address or host name currently set.

_2_ Select the "Write authority" check box and enter the
following.
User name: target
Password: password
When the account of the C Controller module has been
changed, enter the user name and password currently set
to the account.

_3_ Check the connectivity with the C Controller by clicking the

Test button.

Note that in startup or after reset of the C Controller
module, the timing to click the button differs according to
the script file "STARTUP.CMD" usage.

The timing to click the Test button;
When executing "STARTUP.CMD":
After the RUN LED finished flashing
When not executing "STARTUP.CMD":
15 seconds after the startup or reset of the module.

_4_ Clicking the Connect button establishes a connection

with the C Controller module, and the screen shown on the
left appears.

Click the Yes button when reading out parameters from

the C Controller module.

(Completed)

##### 3 - 5 3.5 Setting Connection Target

<!-- page: 53 -->
3
COMMON UTILITY OPERATIONS
3.5 Setting Connection Target

3 - 6
1
OVERVIEW
2
INSTALLATION AND
UNINSTALLATION OF
SOFTWARE PACKAGE
3
COMMON UTILITY
OPERATIONS
4
C CONTROLLER
SETTING UTILITY
5
CC-LINK UTILITY
6
MELSECNET/H UTILITY
7
CC IE CONTROL UTILITY
8
DEVICE MONITORING
UTILITY
Remark
1.
To read parameters from the C Controller module online, use the following
drive.
2.
If a utility communication error occurred after connecting, restart monitoring
by clicking the
 button or set the connection target again in
Connection settings.
Table 3.3 Drives used for reading parameters
Model
Drive
Q12DCCPU-V with serial No. (first 5 digits)
"12042" or later
The drive in which parameters of the operating C
Controller module are stored
(Standard RAM or CompactFlash card)
Q12DCCPU-V with serial No. (first 5 digits)
"12041" or earlier
Standard RAM
Q06CCPU-V(-B)
Standard ROM
Start monitoring

<!-- page: 54 -->
**COMMON UTILITY OPERATIONS**
# 3

**(2)** **Connection settings screen**

**Figure 3.5 Connection settings screen**

**Table 3.4 Description of the Connection settings screen**

|Item||Description|
|---|---|---|
|Target module||Enter the IP address or host name of the C Controller module to be connected.<br>Click<br> to allow selection from the following.<br>•Connection target history (Up to 8 data, common to all utilities)<br>•"192.168.3.3 (Default)"<br>•"Offline" (other than Device monitoring utility)<br>When entering a host name, do not set multiple IP addresses under the same host name. (If set, a<br>communication is performed with the host whose IP address is last acquired.)|
|Write authority<br>User name<br>Password||Select the checkbox when writing parameters to the C Controller module.<br>For "User name" and "password", enter the user name and password set to the account of the C<br>Controller.<br>Parameters cannot be written to the C Controller module if these are not set.<br>These items cannot be set when:<br>•"Offline" is selected for "Target module" or<br>•This screen has been opened from Device monitoring utility.<br>For restrictions on accessing to a login user, refer to the C Controller Module User's Manual<br>(Hardware Design, Function Explanation).|
|Write authority<br>User name<br>Password|User name||
|Write authority<br>User name<br>Password|Password||
|button<br>Test||Checks the connectivity with the C Controller module specified in "Target module".|
|button<br>Clear history||Clears the connection target log of "Target module".|
|button<br>Detailed settings||Opens the Detailed settings screen. (<br> Page 3-8, Section 3.5 (2) (a))|
|button<br>Connect||Establishes a connection with the C Controller module specified in "Target module".<br>When "Write authority" is selected, the C Controller module authenticates the account.|
|button<br>Exit||Closes the Connection settings screen without changing the connection target.|

##### 3 - 7 3.5 Setting Connection Target

<!-- page: 55 -->
**COMMON UTILITY OPERATIONS**
# 3

(a) Detailed settings screen

Enter values in "Communication check time" and "Retry count" used in Ethernet
communication between a development environment (personal computer) and the
C Controller module.

**Figure 3.6 Detailed settings screen**

**Table 3.5 Description of the Detailed settings screen**

|Item|Description|
|---|---|
|Communication check<br>time|Set a communication check time in Ethernet communication between<br>the development environment (personal computer) and C Controller<br>module. (Unit: seconds)<br>(Default: 10, Setting range: 1 to 360)|
|Retry count|Set the number of retries in Ethernet communication between the<br>development environment (personal computer) and C Controller<br>module.<br>(Default: 2, Setting range: 0 to 9)|
|button<br>OK|Enables the current settings and closes the Detailed settings screen.|
|button<br>Cancel|Closes the Detailed settings screen without enabling the settings.|
|button<br>Default|Sets the values entered in "Communication check time" and "Retry<br>count" back to default.|

###### **POINT**

Communication errors may occur in Ethernet communication between the
development environment (personal computer) and the C Controller module
depending on the line status. When a communication error has occurred, increase
the setting value for "Communication check time" and/or "Retry count".

##### 3.5 Setting Connection Target 3 - 8

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 56 -->
**COMMON UTILITY OPERATIONS**
# 3

1. Offline operation
Parameters can be written to each utility offline.
When writing parameters, a connection must be established with the C
Controller module.
2. Changing connection target
To connect with other target, open the "Connection settings" screen with the
following operations and change the IP address or host name.

                          - For other than Device monitoring utility

Click the Connection settings button at the bottom left of the screen.
                          - For Device monitoring utility

Select [Setting] [Connection settings] from the menu bar.
3. The connection target when other utility is started from the system menu.
Connection is established with the same C Controller module.
4. How to check the connection target and user name

5. When the C Controller module specified in the CPU type on utility (other than
Device monitoring utility) and the connection target C Controller module are
not the same type.
Change the setting to the C Controller module that is to be connected as the
CPU type, and then set it in Connection settings.
For changing the CPU type, refer to the following.

Page 3-4, "3.4 Specifying CPU Type"

##### 3 - 9 3.5 Setting Connection Target

<!-- page: 57 -->
**COMMON UTILITY OPERATIONS**
# 3

###### 3.6 Displaying the Help Screen

**(1)** **Utilities other than Device monitoring utility**

To display the Help screen of utilities other than Device monitoring utility, click the

Help

button at the bottom right of the screen.

Alternatively, press the F1 key while the utility is active.

Click.

**Figure 3.7 Starting Help of C Controller setting utility**

**(2)** **Device monitoring utility**

To display the Help screen of Device monitoring utility, select [Help] [Help] from the
menu bar.

Alternatively, press the F1 key while the utility is active.

**Figure 3.8 Starting Help of Device monitoring utility**

##### 3.6 Displaying the Help Screen 3 - 10

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 58 -->
**COMMON UTILITY OPERATIONS**
# 3

**(3)** **Help screen does not appear**

The screen below may appear instead of the Help screen.
Install the required software following the corrective action

Link

**Figure 3.9 Help screen does not appear**

(a) When a development environment (personal computer) is connectable to the

internet:

1) Click the link shown on the screen above to display Microsoft [® ] Help and
Support article ID No.917607 on the web browser.

2) Install WinHlp32.exe according to the instruction provided in the article ID No.
917607.

(b) When a development environment (personal computer) is not connectable to the

internet:

1) Use another personal computer connectable to the internet and go to the

address below on the web browser to display Microsoft [® ] Help and Support
article ID No.917607.
support.microsoft.com/kb/917607

2) Install WinHlp32.exe according to the instruction in the article ID No. 917607.

3) Transfer WinHlp32.exe to the development environment (personal computer)
and install it.

##### 3 - 11 3.6 Displaying the Help Screen

<!-- page: 59 -->
**COMMON UTILITY OPERATIONS**
# 3

1. The Help screens in SW3PVC-CCPU cannot be displayed simultaneously.
Display one screen at a time.
If another Help screen is started while a Help screen is being displayed, the
first one is closed to display the one last opened.
2. If an error occurs in the C Controller module (host CPU), the Help screen can
be displayed from the System information screen of the C Controller setting

##### 3.6 Displaying the Help Screen 3 - 12

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 60 -->
**COMMON UTILITY OPERATIONS**
# 3

###### 3.7 Checking Version

**(1)** **Utilities other than Device monitoring utility**

To check the version of utilities other than Device monitoring utility, select [Version
information] in the system menu.

**(2)** **Device monitoring utility**

To check the version of Device monitoring utility:

(a) Operation

Click [Help] [Version] from the menu bar to open the Version information screen.

Click.

**Figure 3.10 Checking version**

(b) Version information screen

**Figure 3.11 Version information screen**

**Table 3.6 Version information**

|Item|Description|
|---|---|
|Device monitoring utility|Displays the update date of Device monitoring utility.|
|button<br>OK|Closes the version information screen.|

##### 3 - 13 3.7 Checking Version

<!-- page: 61 -->
**COMMON UTILITY OPERATIONS**
# 3

###### 3.8 Parameter Setting File

**(1)** **Loading and saving parameter setting file**

The following indicates the procedure of reading/saving a parameter setting file.

1) Click the Load File button to load a parameter setting file.

Click the Save File button to save a parameter setting file.

Click.

**Figure 3.12 Loading/saving parameter setting file**

2) Load/save the settings.

**Figure 3.13 Open screen**

**Table 3.7 Description of the Open and Save As screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Look in<br>(Save in)|Specify the location where the parameter setting file is to be loaded (or<br>saved).|
|File name|Enter the file name to be loaded (or saved).|
|button<br>(<br> button)<br>Open<br>Save|Loads (or saves) the file specified in "File name".|
|button<br>Cancel|Closes the screen without loading (or saving).|

##### 3.8 Parameter Setting File 3 - 14

<!-- page: 62 -->
**COMMON UTILITY OPERATIONS**
# 3

1. The name of the parameter setting file currently used is displayed on the
status bar in utilities other than Device monitoring utility.
2. The following table lists the extensions for parameter setting files.

**Table 3.8 Extensions for parameter setting file**

|Utility|Extension for parameter setting file|
|---|---|
|C Controller setting utility|cst|
|CC-Link utility|ccl|
|MELSECNET/H utility|mnh|
|CC IE Control utility|mng|

3. The standard folder, where utilities other than Device monitoring utility save
parameter setting files, is "C:\MELSEC\CCPU\Param". (When SW3PVCCCPU has been installed in "C:\MELSEC")
4. Double-clicking any saved parameter setting file (*.cst, *.ccl, *.mnh, or *.mng)
starts the corresponding utility with the saved parameter setting loaded.
5. When a parameter setting file is loaded, utility will be in the following status.

**Table 3.9 Utility status**

|Item|Status|
|---|---|
|CPU type|Changed back to the one set when the parameter setting file was<br>saved.|
|Connection|Disconnected and monitoring is stopped.<br>To restart monitoring, click the<br> button or set data<br>again in Connection settings.<br>Start monitoring|

**(2)** **Utilizing existing parameter settings in the parameter setting file**

Multiple modules can be used under the same parameter setting by loading a existing
parameter file into multiple development environments (personal computers).

Parameter settings can be utilized without a parameter setting file with the
following procedure.

1. Set parameters in utility other than Device monitoring utility.
2. Open the Connection settings screen and connect to the module where the
parameters are written.

3. Write the parameters to the C Controller module by clicking the Write button
in the <<Online operation>> tab of each utility.
4. By repeating steps 2 and 3, the same parameter setting can be set to multiple
modules.

##### 3 - 15 3.8 Parameter Setting File

<!-- page: 63 -->
3
COMMON UTILITY OPERATIONS
3.9 Displays on the Title Bar and Status Bar

3 - 16
1
OVERVIEW
2
INSTALLATION AND
UNINSTALLATION OF
SOFTWARE PACKAGE
3
COMMON UTILITY
OPERATIONS
4
C CONTROLLER
SETTING UTILITY
5
CC-LINK UTILITY
6
MELSECNET/H UTILITY
7
CC IE CONTROL UTILITY
8
DEVICE MONITORING
UTILITY
3.9
Displays on the Title Bar and Status Bar
Figure 3.14 Title bar and status bar
Table 3.10 Display on the title bar and status bar
No.
Display
Utility name
IP address or host address of the connection target C Controller module
"Offiline" is displayed when in offline.
Name of a parameter setting file
"New" is displayed when no parameter setting file has been loaded or saved.
CPU type specified in the Specify CPU type screen.
User name who has been logged in to the C Controller module.
Q12DCCPU-V
Q06CCPU-V
Q06CCPU-V-B
5
4
3
2
1
1
2
3
4
5

<!-- page: 64 -->
**C CONTROLLER SETTING UTILITY**
# 4

#### CHAPTER 4 C CONTROLLER SETTING UTILITY

###### 4.1 C Controller Setting Utility Function List

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

**Table 4.1 C Controller setting utility function list**

|Name|Description|Availability|||Reference<br>page|
|---|---|---|---|---|---|
|**Name**|**Description**|**Q12DCCPU**<br>**-V**|**Q06CCPU**<br>**-V**|**Q06CCPU**<br>**-V-B**||
|Specify CPU type|Specifies a C Controller module to which parameters are set<br>or to be monitored.||||Page 3-4|
|Connection settings|Sets parameters to a C Controller module which is to be<br>connected with this utility.||||Page 3-5|
|Parameter setting file<br>saving/loading|Saves parameters set in C Controller setting utility into a file,<br>or loads the file.||||Page 3-14|
|Module information|Displays the LED and switch states, error information, and<br>drive information of the C Controller module.||||Page 4-2|
|Event history|Displays and saves the event history of a C Controller module.||||Page 4-4|
|SRAM monitoring|Monitors the battery-backed-up RAM, changes and saves<br>data.||||Page 4-8|
|Module monitoring|Performs the following operations to the modules installed on<br>slots.<br>•Monitors inputs (X), outputs(Y), buffer memories, and CPU<br>shared memory.<br>•Executes forced output of outputs (Y) and forced write to<br>buffer memories and CPU shared memory.<br>•Displays an error code of the latest error occurred in an<br>intelligent function module.<br>•Displays the information of the C Controller system.||||Page 4-13|
|Online operation|Performs the following operations to the C Controller module.<br>•Reads, writes, and verifies parameters or remotely operates<br>the module.<br>•Sets IP address, clock, the MD function, and Option settings.<br>For the Q06CCPU-V-B, the MD function setting is not<br>available.||||Page 4-21|
|System settings|Sets parameters (System settings) of a C Controller module.||||Page 4-30|
|Device setting|Sets parameters (Device settings) of a C Controller module.||||Page 4-35|
|I/O assignment|Sets parameters (I/O assignment settings) of a C Controller<br>module.||||Page 4-37|
|Multiple CPU settings|Sets parameters (Multiple CPU settings) of a C Controller<br>module.||||Page 4-41|
|Communication<br>diagnostics|Diagnoses whether communication with another CPU is<br>available when the C Controller module is in a multiple CPU<br>configuration.||||Page 4-45|

: Available, : Available but partially restricted, : N/A

##### 4 - 1 4.1 C Controller Setting Utility Function List

<!-- page: 65 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.2 Module Information Tab

The Module information tab displays the LED status, switch status, error information, and
drive information of the C Controller module.

**(1)** **Precautions for the Module information tab**

(a) Switching a tab during monitoring

Monitoring stops when a tab is switched to another during monitoring. Monitoring
resumes when the <<Module monitoring>> tab is opened next time.

(b) When a utility communication error has occurred

When a utility communication error has occurred during connection, click the

Start monitoring button or set the connection target again in the Connection

settings so that the communication can be restarted.

(c) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.

**(2)** **Module information tab**

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

**Figure 4.1 Module information tab**

**Table 4.2 Description of the Module information tab**

Module information Event history SRAM monitoring Module monitoring Online operation System settings

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|Reference<br>page|
|---|---|---|---|
|Module information<br>LED information||Displays the information of the C Controller module.||
|Module information<br>LED information|LED information|Displays the LED states of the C Controller module.<br>Note that the CH3 SD/RD indication for the Q12DCCPU-V and the CH2 SD/RD<br>indication for the Q06CCPU-V(-B) are disabled.|*1|

- 1 For part names and functions of the C Controller module, refer to the C Controller Module User's

Manual (Hardware Design, Function Explanation)

(To the next page)

##### 4.2 Module Information Tab 4 - 2

<!-- page: 66 -->
**C CONTROLLER SETTING UTILITY**
# 4

**Table 4.2 Description of the Module information tab (continued)**

Module information Event history SRAM monitoring Module monitoring Online operation System settings

|Item||Description|Reference<br>page|
|---|---|---|---|
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear||||
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear|Toggle switch information|Displays the RUN/STOP/MODE switch and RESET/SELECT switch states of the C<br>Controller module.|*1|
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear|7-segment LED information|Displays the 7-segment LED status of the C Controller module.<br>For the Q06CCPU-V(-B), this indication is disabled.|*1|
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear|CPU operating status|Displays the operating status ("RUN", "STOP", "PAUSE") of the C Controller<br>module, including remote operation.|*1|
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear|Parameter boot drive|Displays the drive in which the parameters of the operating C Controller module<br>are stored.||
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear|Error code|Displays the latest error code among stop/continue errors currently occurring.|Help in this<br>utility|
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear|or<br> button<br>Start monitoring<br>Stop monitoring|Starts or stops monitoring the C Controller module.<br>"*" flashes in the upper right of the button during monitoring.<br>These buttons are disabled in the offline status.||
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear|Error information|When a stop or continue error has occurred in the C Controller module,<br>corresponding error item for stop or continue error changes from<br>(white) to<br>(red).|*2|
|Module information<br>Toggle switch information<br>7-segment LED information<br>CPU operating status<br>Parameter boot drive<br>Error code<br> or<br> button<br>Error information<br> button<br>Start monitoring<br>Stop monitoring<br>Error clear|button<br>Error clear|Clears a continuation error detected in a C Controller module when appropriate<br>actions were taken for the cause of the error and the problem was resolved.<br>This button cannot be clicked when:<br>•A stop error has occurred.<br>•The Q12DCCPU-V with serial number (first 5 digits) "12041" or earlier is used.<br>•The Q06CCPU-V(-B) is used.||
|Drive information<br>Standard RAM information<br>Standard ROM information<br>CF card information<br> button<br>Update||Displays drive information of the C Controller module.||
|Drive information<br>Standard RAM information<br>Standard ROM information<br>CF card information<br> button<br>Update|Standard RAM information|Displays its size, used space, and free space of a standard ROM.*3<br>For the Q06CCPU-V(-B), this information is not displayed.|*4|
|Drive information<br>Standard RAM information<br>Standard ROM information<br>CF card information<br> button<br>Update|Standard ROM information|Displays its size, used space, and free space of a standard ROM.*3<br>For the Q12DCCPU-V, this information is not displayed.|*4|
|Drive information<br>Standard RAM information<br>Standard ROM information<br>CF card information<br> button<br>Update|CF card information|When a CompactFlash card is installed, entire space, used space, and free space<br>of the CompactFlash card are displayed.*3<br>"Empty" is displayed for the following cases.<br>•A CompactFlash card is not installed when the Q12DCCPU-V or Q06CCPU-V is<br>used.<br>•When the Q06CCPU-V-B is used.|*4|
|Drive information<br>Standard RAM information<br>Standard ROM information<br>CF card information<br> button<br>Update|button<br>Update|Updates either of the "Standard RAM information" or "Standard ROM information",<br>and "CF card information".||

                      - 1 For part names and functions of the C Controller module, refer to the C Controller Module User's

Manual (Hardware Design, Function Explanation).
                      - 2 For corrective actions for errors, refer to the C Controller Module User's Manual (Hardware Design,

Function Explanation).
                      - 3 "Used space" indication of the "Standard RAM information", "Standard ROM information", and "CF

card information" includes the space used by the file system.
                      - 4 For data and size that can be stored, refer to the C Controller Module User's Manual (Hardware

Design, Function Explanation).

##### 4 - 3 4.2 Module Information Tab

<!-- page: 67 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.3 Event History Tab

**(1)** **Precautions for the Event history tab**

(a) Event history update timing

Event history is updated by acquiring the data from the C Controller module when
a connection is established to the C Controller module in Connection settings or

when the Update button is clicked.

(b) Event history displays the data registered by QBF_RegistEventLog function

The event history displays the data registered by QBF_RegistEventLog function.

(c) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(d) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.

(e) Precautions for using QBF_RegistEventLog function

specified into the argument SrcStr[] of the QBF_RegistEventLog function, it will be
difficult to differentiate the data in the <<Event history>> tab.
Do not specify the same character string as in "source flag".

The event occurrence can be located in the following ways.

     - Checking "Event type" of the Detailed event information screen

Page 4-6, "4.3 (3) Detailed event information screen"
     - Checking the event history file

Page 4-7, "4.3 (4) Specifications of the Event history file"

##### 4.3 Event History Tab 4 - 4

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 68 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(2)** **Event history tab**

The events occurred in the C Controller module are displayed or saved in this tab.

**Figure 4.2 Event history tab**

**Table 4.3 Description of the Event history tab**

Module information [Event history] SRAM monitoring Module monitoring Online operation System settings

|Item||Description|Reference<br>page|
|---|---|---|---|
|Event history<br>Date<br>Time<br>Source<br>Event No.<br>Event information*1||Displays the history up to 512 events occurred in the C Controller module.<br>If 513 or more events have occurred, a new event is inserted by deleting the oldest<br>one.<br>The event history is displayed in reverse chronological order.<br>Double-clicking an event opens the Detailed event information screen.|Page 4-6<br>Page 13-1|
|Event history<br>Date<br>Time<br>Source<br>Event No.<br>Event information*1|Date|Displays the date of event occurrence.|Page 13-1|
|Event history<br>Date<br>Time<br>Source<br>Event No.<br>Event information*1|Time|Displays the time of event occurrence.|Page 13-1|
|Event history<br>Date<br>Time<br>Source<br>Event No.<br>Event information*1|Source|Displays the source of event occurrence. (Example "MQbfDrv" is displayed when a<br>event occurred in the bus interface drive (bus part).)|Page 13-1|
|Event history<br>Date<br>Time<br>Source<br>Event No.<br>Event information*1|Event No.|Displays the No. of event occurred.|Page 13-1|
|Event history<br>Date<br>Time<br>Source<br>Event No.<br>Event information*1|Event information*1|Displays event information of the event occurred.|Page 13-1|
|button<br>Update||Acquires and displays the latest event history in the C Controller module.||
|button<br>Clear||Deletes the event history in the C Controller module.||
|button<br>Save event history||Saves the displayed event history into a CSV format file.|Page 4-7|

          - 1 Displaying all event information at once may not be available when too many events occurred.

To check all data of the event information, double-click the event to display the Detailed event
information screen and confirm the information.

##### 4 - 5 4.3 Event History Tab

<!-- page: 69 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(3)** **Detailed event information screen**

The detailed information of the event that is double-clicked on the Event history tab is

**Figure 4.3 Detailed information screen**

**Table 4.4 Description of the Detailed information screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description||Reference<br>page|
|---|---|---|---|
|Date, Time, Source, Event No., Event<br>info|Displays the Detailed event information.||Page 4-5<br>Page 13-1|
|Event type|Displays the type of the event.||Page 13-1|
|Event type|**Indication**|**Description**||
|Event type|System (Err.)|The event is a C Controller system error.||
|Event type|System (Warning)|The event is a C Controller system warning.||
|Event type|System (Info.)|The event is a C Controller system information.||
|Event type|Application|The event is registered from a user program<br>(QBF_RegistEventLog function).||
|button<br>OK|Displays the Detailed event information screen.|||
|button<br>Previous|Displays the next latest detailed event information than the currently displayed one.<br>Clicking the<br> button while the latest detailed event information is<br>displayed, a message appears and the oldest detailed event information is<br>displayed.<br>Previous|||
|button<br>Next|Displays the next oldest detailed event information than the currently displayed<br>one.<br>Clicking the<br> button while the oldest detailed event information is displayed,<br>a message appears and the latest detailed event information is displayed.<br>Next|||
|button<br>Help|Starts a Help of C Controller setting utility and displays the information of the event.|||

##### 4.3 Event History Tab 4 - 6

<!-- page: 70 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(4)** **Specifications of the Event history file**

A file format can be selected in "Files of type" on the following screen.

**Figure 4.4 Save As screen**

To use the text data of the Event history file in a user program etc., select "EventLog
File(*.csv)" when saving.

To use them on Microsoft [® ] Excel etc., select "EventLog File[Form2](*.csv)" when
saving.

When "EventLog File(*.csv)" is selected When "EventLog File[Form2](*.csv)" is selected

**Figure 4.5 Example of Event history files**

(a) Source flag

The source file (the third column) of the event history file indicates the following
information.

**Table 4.5 Source flag**

|Source flag|Source*1|Data type|
|---|---|---|
|0000|Character string specified by<br>the QBF_RegistEventLog<br>function.|An event registered from QBF_RegistEventLog<br>function.|
|0001|MQbfDrv|Bus interface driver (bus part) related|
|0002|MXwdkDrv|Bus interface driver (system part) related|
|0003|MUtlIfQbf|Utility communication interface (bus interface part)<br>related|
|0004|MUtlIfMd|Utility communication interface (MELSEC<br>communication part) related|
|0005|MUtlIfCom|Utility communication interface (common part)<br>related|
|0006|MMain|C Controller module main body part related|
|0007|MFDrv|Flash ROM and standard RAM related|
|0008|MCfDrv|CompactFlash card related|
|0009|MEtherDrv|Ethernet related|

- 1 Corresponding to "Source" in the Event history tab.

The folder to save the event history file is "C:\MELSEC\CCPU\Param" by default
(when SW3PVC-CCPU has been installed in "C:\MELSEC").

##### 4 - 7 4.3 Event History Tab

<!-- page: 71 -->
4
C CONTROLLER SETTING UTILITY
4.4 SRAM Monitoring Tab

4 - 8
1
OVERVIEW
2
INSTALLATION AND
UNINSTALLATION OF
SOFTWARE PACKAGE
3
COMMON UTILITY
OPERATIONS
4
C CONTROLLER
SETTING UTILITY
5
CC-LINK UTILITY
6
MELSECNET/H UTILITY
7
CC IE CONTROL UTILITY
8
DEVICE MONITORING
UTILITY
4.4
SRAM Monitoring Tab
(1) Precaution for SRAM monitoring tab
The SRAM monitoring tab is updated when the
 button is clicked by
acquiring data only in the display area from the battery-backed-up RAM of the C
Controller module.
(2) SRAM monitoring tab
Monitoring of battery-backed-up RAM and changing/saving data can be performed on
this screen.
WARNING
For the following controls, configure an interlock circuit in the user
program to ensure that the entire system will always operate safely.
(1) Changing data of the running C Controller module by connecting
a development environment (personal computer) to the C
Controller module, configure an interlock circuit in the user
program to ensure that the entire system will always operate
safely.
(2) Changing the operating status
(3) Operating from the development environment (personal
computer)
   Especially, in the case of a control from an external device to a
remote C Controller module, immediate action cannot be taken for a
problem on the C Controller due to a communication failure.
To prevent this, configure an interlock circuit in the user program,
and determine corrective actions to be taken between the external
device and C Controller module in case of a communication failure.
Figure 4.6 SRAM monitoring tab
Q12DCCPU-V
Q06CCPU-V
Q06CCPU-V-B
Start monitoring
SRAM monitoring

<!-- page: 72 -->
**C CONTROLLER SETTING UTILITY**
# 4

The battery-backed-up RAM data, which were entered, cleared, or restored from
the SRAM monitoring screen, can be accessed by the following functions. (
Page 9-3, Section 9.2)

                         - QBF_ReadSRAM function
                         - QBF_WriteSRAM function

**Table 4.6 Description of the SRAM monitoring tab**

Module information Event history SRAM monitoring Module monitoring Online operation System settings

|Item|Description|Reference<br>page|
|---|---|---|
|SRAM monitoring|Monitors battery-backed-up RAM data.<br>Double-click one of the data being monitored, or select one and then press the<br>[Enter] key to enter data. (<br> Page 4-10)||
|Offset|Set the start address of the data to be monitored. (In increments of 0x10)<br>When a value is set other than in increments of 0x10, the fraction is dropped at the<br>start of monitoring.<br>When a value outside the setting range is set, it will automatically be corrected to a<br>value within the range, at the start of monitoring.<br>(Default: 0, Setting range: 0 to 1FFFF)||
|or<br> button<br>Start monitoring<br>Stop monitoring|Starts or stops monitoring the C Controller module.<br>"*" flashes in the upper right of the button during monitoring.<br>These buttons are disabled in the offline status.||
|button<br>Clear|Changes all battery-backed-up RAM data to 0.||
|Numeric format|Select a value format to display in the SRAM monitoring. (Default: "HEX.")||
|Display format|Select a display format of SRAM monitoring.*1(Default: "8 bits")||
|button<br>Data restoration|Restores the buttery-backed-up RAM data, which were saved by the<br> <br>button, to the C Controller module.<br>Monitoring is stopped from the time the<br> button is pressed until<br>restoration is completed.<br>Save data<br>Data restoration|Page 4-11|
|button<br>Save data|Saves all battery-backed-up RAM data.<br>Monitoring stops from when the<br> button is clicked until all data are<br>saved.<br>Save data|Page 4-12|

                      - 1 Endian format (memory layout) of the C Controller module is applied when "16 bits" or "32 bits" is

selected.
Example) Display format when "32 bits" is selected

Memory status SRAM monitoring screen display

|+00|+00|
|---|---|
|78<br>56<br>34<br>12|12<br>34<br>56<br>78|
|78<br>56<br>34<br>12||

For the For the
Q12DCCPU-V Q06CCPU-V-B
and Q06CCPU-V

|+00|+01|+02|+03|
|---|---|---|---|
|12|34|56|78|

**Figure 4.7 Display example when "32 bits" is selected**

##### 4 - 9 4.4 SRAM Monitoring Tab

<!-- page: 73 -->
4
C CONTROLLER SETTING UTILITY
4.4 SRAM Monitoring Tab

4 - 10
1
OVERVIEW
2
INSTALLATION AND
UNINSTALLATION OF
SOFTWARE PACKAGE
3
COMMON UTILITY
OPERATIONS
4
C CONTROLLER
SETTING UTILITY
5
CC-LINK UTILITY
6
MELSECNET/H UTILITY
7
CC IE CONTROL UTILITY
8
DEVICE MONITORING
UTILITY
(3) Data settings screen
Data can be entered into the battery-backed-up RAM from this screen.
Figure 4.8 Data settings screen
Table 4.7 Description of the Data settings screen
Item
Description
Reference
page
Input format
Select a format of the value to be entered in "Input data".
(Default: "Numeric format" of the screen which opened this screen.)
Target address
Displays the address of the battery-backed-up RAM where the data are to be
entered.
Input data
Enter data to be entered into the battery-backed-up RAM.
 button
Writes data entered in "Input data" to the battery-backed-up RAM.
 button
Closes the Data settings screen without writing the input data to the battery-
backed-up RAM.
Target address
Input data
OK
Cancel

<!-- page: 74 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(4)** **Restoration of battery-backed-up RAM data**

Binary battery-backed-up RAM data, which were saved in the personal computer, are
restored to the C Controller module.

**Figure 4.9 Restore data dialog box**

(a) Restorable file specification

**Table 4.8 Restorable file specification**

##### 4 - 11 4.4 SRAM Monitoring Tab

<!-- page: 75 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(5)** **Specifications of the battery-backed-up RAM data save file**

Battery-backed-up RAM data can be saved either in the CSV or binary format.
A file format can be selected in "Files of type" on the following screen.

**Figure 4.10 Save As screen**

(a) Specifications of the CSV format

To use the text data of the Battery-backed-up RAM data save file in a user
program, select "SRAM Data File(*.csv)" when saving.

To use them on Microsoft [® ] Excel etc., select "SRAM Data File[Form2](*.csv)"
when saving.

When "SRAM Data File(*.csv)" is selected When "SRAM Data File[Form2](*.csv)" is selected

**Figure 4.11 Example of save files**

(b) Specifications of the binary format

                      - The extension is "bin".
                     - When data are saved in the binary format, the battery-backed-up RAM data

are saved as is.

The standard folder to store the battery-backed-up RAM data is
"C:\MELSEC\CCPU\Param" by default (when SW3PVC-CCPU has been installed
in "C:\MELSEC").

##### 4.4 SRAM Monitoring Tab 4 - 12

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 76 -->
4 - 13
4.5 Module Monitoring Tab

4
C CONTROLLER SETTING UTILITY
4.5
Module Monitoring Tab
(1) Precautions for Module monitoring tab
(a) Switching a tab during monitoring
Monitoring stops when the tab is switched to another during monitoring.
Monitoring resumes when the <<Module monitoring>> tab is opened next time.
(b) When a utility communication error has occurred
When a utility communication error has occurred during connection, click the
 button or set the connection target again in the Connection
settings so that the communication can be restarted.
(c) During reset
Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.
WARNING
For the following controls, configure an interlock circuit in the user
program to ensure that the entire system will always operate safely.
(1) Changing data of the running C Controller module by connecting
a development environment (personal computer) to the C
Controller module, configure an interlock circuit in the user
program to ensure that the entire system will always operate
safely.
(2) Changing the operating status
(3) Operating from the development environment (personal
computer)
   Especially, in the case of a control from an external device to a
remote C Controller module, immediate action cannot be taken for a
problem on the C Controller due to a communication failure.
To prevent this, configure an interlock circuit in the user program,
and determine corrective actions to be taken between the external
device and C Controller module in case of a communication failure.
Q12DCCPU-V
Q06CCPU-V
Q06CCPU-V-B
Start monitoring

<!-- page: 77 -->
**C CONTROLLER SETTING UTILITY**
# 4

(d) Monitored or tested module

The monitoring from this screen and the following tests are performed for the
module selected by "Slot No.".

                     - Forced output of Output (Y)
                     - Forced write to buffer memory
                     - Forced write to CPU shared memory
The setting in the "Type" field of Parameter settings (I/O assignment settings)
does not affect the target.
Note that tests can be performed for only the modules that are controlled by the C
Controller module.

(e) Monitoring of CC-Link module

When monitoring or forced write to buffer memory has been performed to the CCLink module where the block data assurance per station function is enabled, cyclic
data will be automatically refreshed.

However, data are automatically refreshed only when monitoring or forced write to
buffer memory has been performed within the range set in "Station information
settings" for the master station.
The range set in "Station information settings" can be confirmed by "Slave station
offset, size information" (buffer memory address: 3E0H to 5DFH) of the CC-Link
module.
For details of the block data assurance per station function, refer to the C
Controller Module User's Manual (Hardware Design, Function Explanation).

The following area will not be refreshed when monitoring or forced write to buffer
memory has been performed.

                      - The write (send) area of link refresh devices (buffer memory) will not be

refreshed when monitoring has been performed.
                     - The read (receive) area of link refresh devices (buffer memory) will not be

refreshed when forced write to buffer memory has been performed.

(f) Precautions for changing module configuration

When module configuration is changed after starting C Controller setting utility,
any of the following operation updates the module configuration information.

                     - Set the Connection settings.

                     - Click the Start monitoring button in the <<Module monitoring >> tab.

                     - Click the System info button in the <<Module monitoring >> tab.

##### 4.5 Module Monitoring Tab 4 - 14

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 78 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(2)** **Module monitoring tab**

The status of input (X), output (Y), and buffer memory of the module installed to the
selected slot are monitored on this tab.
The forced output of the output (Y) and forced write to the buffer memory are allowed.

**Figure 4.12 Module monitoring tab**

**Table 4.9 Description of the Module monitoring tab**

Module information Event history SRAM monitoring Module monitoring Online operation System settings

|Item|Description|Reference<br>page|
|---|---|---|
|Slot No.|Specify a slot No. to be monitored.<br>This item cannot be changed during monitoring. Stop monitoring for changing.<br>In a multiple CPU system, the CPU shared memory can be monitored by setting<br>the slot No. where a CPU module is mounted.<br>"CPU" can be set only in a multiple CPU system configuration.<br>(Default: 0, Setting range: "CPU", 0 to 63)||
|Start I/O No.|Displays the start I/O No. of the module installed to the slot specified in "Slot No.".||
|Control CPU|Displays the CPU No. that controls a module installed in the slot specified in "Slot<br>No.".<br>Displays " " (blank) when the slot where a CPU module is installed, or the slot to<br>which "CPU (Empty)" is set as I/O assignment, is specified in "Slot No.".<br>("*" appears on the right side of the CPU No. of the C Controller module when it is<br>connected with C Controller setting utility and is a control CPU.)||
|Type|<br>Displays the I/O points and type of the module if the slot where other than a CPU<br>module is installed is specified in "Slot No.".<br>Within parentheses, the value set in "points" in Parameter settings (I/O assignment<br>settings) is displayed.<br>Displays CPU No. and "connected CPU" when the slot where a CPU module (own<br>station) is mounted is specified in "Slot No.".<br>Displays CPU No. when the slot where a CPU module (another CPU) is mounted is<br>specified in "Slot No.".<br>Displays "CPU (Empty)" when the slot to which "CPU (Empty)" is set as I/O<br>assignment is specified in "Slot No.".||

##### 4 - 15 4.5 Module Monitoring Tab

<!-- page: 79 -->
**C CONTROLLER SETTING UTILITY**
# 4

**Table 4.9 Description of the Module monitoring tab (continued)**

Module information Event history SRAM monitoring Module monitoring Online operation System settings

|Item||Description|Reference<br>page|
|---|---|---|---|
|or<br> button<br>Start monitoring<br>Stop monitoring||Starts or stops monitoring the C Controller module.<br>"*" flashes in the upper right of the button during monitoring.<br>These buttons are disabled in the offline status.||
|button<br>System info||Displays the System information screen.<br>This button is disabled during monitoring.|Page 4-17|
|Input*1||Monitors the input (X) of the module specified in "Slot No.".<br> 0: OFF<br> 1: ON||
|Output*1||Monitors the output (Y) of the module specified in "Slot No.".<br> 0: OFF<br> 1: ON<br>Double-clicking this item enables forced output using the data setting screen.<br>(<br> Page 4-10, Section 4.4 (3))||
|Buffer memory,<br>CPU shared memory<br>Address format<br>Offset||Specifying an intelligent function module in "Slot No." enables monitoring of the<br>buffer memory.<br>Specifying a CPU module in "Slot No." enables monitoring of the CPU shared<br>memory.<br>Double-clicking this item enables forced output by using the data setting screen.<br>(<br> Page 4-10, Section 4.4 (3))<br>(Default: the value to be monitored, Setting range: see below)<br>•"Display format" is "16 bits": -32768 to 32767 (0H to FFFFH)<br>•"Display format" is "32 bits": -2147483648 to 2147483647 (0H to FFFFFFFFH)||
|Buffer memory,<br>CPU shared memory<br>Address format<br>Offset|Address format|Select the numeric format for "Address" (Default: "HEX.")||
|Buffer memory,<br>CPU shared memory<br>Address format<br>Offset|Offset|Select an address of the buffer memory or CPU shared memory to be monitored.<br>(Default: 0, Setting range: see below)<br>•Buffer memory: 0 or more (<br> Manual for the CPU used)<br>•CPU shared memory: 0 to FFFH, 2710H to 5F0FH<br>For the Q06CCPU-V(-B), the range from 2710H to 5F0FH are not available.<br> C Controller Module User's Manual (Hardware Design, Function<br>Explanation)||
|Latest error||Displays an error code of the latest error occurred in an intelligent function module.<br>"No error" is displayed when the error code is "0".<br>"-" is displayed when monitoring other than an intelligent function module.<br>For error codes of the intelligent function module, refer to the manual for each<br>module.||
|Numeric format||Select a numeric format for the buffer memory or CPU shared memory.<br>(Default: "HEX.")||
|Display format||Select a display format for the buffer memory or CPU shared memory.<br>(Default: "16 bits")||

                      - 1 The displayed input and output data covers the points assigned in Parameter settings (I/O

assignment settings) for the module mounted to the specified slot No.

##### 4.5 Module Monitoring Tab 4 - 16

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 80 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(3)** **System information screen**

Information of the C Controller system can be displayed on this screen.

**Figure 4.13 System information screen**

**Table 4.10 Description of the System information screen**

System
configuration

|Item||Description|Reference<br>manual|
|---|---|---|---|
|CPU status<br>CPU module<br>Status<br>Switch<br>Error code<br>Present error<br>Date<br>Time||Displays the status of CPU modules that configure the C Controller system.<br>Double-clicking the C Controller module or programmable controller CPU with an<br>error opens the Error details screen. (<br> Page 4-19, Section 4.5 (3) (a))||
|CPU status<br>CPU module<br>Status<br>Switch<br>Error code<br>Present error<br>Date<br>Time|CPU module|Displays CPU No. of the CPU module.<br>"Empty" is displayed when no CPU module is mounted.<br>(Display: "No.1" to "No.4", "Empty")||
|CPU status<br>CPU module<br>Status<br>Switch<br>Error code<br>Present error<br>Date<br>Time|Status|Displays the operation status of the CPU module.<br>(Display: "RUN", "STOP", "PAUSE", and "RESET")||
|CPU status<br>CPU module<br>Status<br>Switch<br>Error code<br>Present error<br>Date<br>Time|Switch|Displays the switch status of the CPU module.<br>(Display: "RUN", "STOP", and "RESET")||
|CPU status<br>CPU module<br>Status<br>Switch<br>Error code<br>Present error<br>Date<br>Time|Error code|Displays an error code of the first stop error and continuous error occurred in the<br>CPU module.<br>The other errors can be confirmed on the Module information tab (<br> Page 4-2,<br>Section 4.2) or the Event history tab (<br> Page 4-4, Section 4.3).||
|CPU status<br>CPU module<br>Status<br>Switch<br>Error code<br>Present error<br>Date<br>Time|Present error|Displays an message corresponding to the "Error code"||
|CPU status<br>CPU module<br>Status<br>Switch<br>Error code<br>Present error<br>Date<br>Time|Date|Displays the date of the error occurrence.||
|CPU status<br>CPU module<br>Status<br>Switch<br>Error code<br>Present error<br>Date<br>Time|Time|Displays the time of the error occurrence.||

##### 4 - 17 4.5 Module Monitoring Tab

(To the next page)

<!-- page: 81 -->
**C CONTROLLER SETTING UTILITY**
# 4

**Table 4.10 Description of the System information screen (continued)**

|Item||Description|Reference<br>page|
|---|---|---|---|
|CPU status<br> button<br>Error code help||||
|CPU status<br> button<br>Error code help|button<br>Error code help|Selecting a C Controller module (own station) and clicking the<br> <br>button starts Help of C Controller setting utility, which displays help information of a<br>current error.<br>This button is available only when the C Controller module (own station) is<br>selected.<br>For errors of programmable controller CPU(s), refer to the manual for the<br>programmable controller CPU used.<br>Error code help||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.||Displays the information of CPU modules that configure the C Controller system.<br>Double-clicking a module (or selecting a module and pressing the [Enter] key)<br>updates the display to information of the selected module, and closes the System<br>information screen.<br>Note that CPU module selection is not allowed for a single CPU system.||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Slot|Displays the "slot No." of the module. In the parenthesis, module's base No. and<br>mounting position in the base unit are displayed.||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Type|Displays the module type.<br>(Display: "Empty", "Input", "Hi.Input", "Output", "I/O mix", "Intelli.", "Interrupt", and<br>"CPU")||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Series|Displays the series name of the module.<br>(Display: "Q" (fixed))||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Model name|Displays the model name of the module.||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Points|Displays the I/O points of the module.<br>(Display: 0, 16, 32, 48, 64, 128, 256, 512, 1024)||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Start I/O No.|Displays the I/O No. of the module.<br>(Display: 0000 to 0FF0, 3E00 to 3E30)||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Control CPU|Displays the CPU No. of the control CPU of the module.<br>(Display: "No.1" to "No.4")||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Serial No.|Displays the serial No. of the module.||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Ver.|Displays the function version of the module.||
|System configuration<br>Slot<br>Type<br>Series<br>Model name<br>Points<br>Start I/O No.<br>Control CPU<br>Serial No.<br>Ver.<br>Product No.|Product No.|Displays the product No. of the C Controller module.<br>When the model does not have product No. indication, "-" is displayed.<br>For the Q06CCPU-V(-B), this item is not displayed.||
|button<br>Save system information||Saves the displayed information of the C Controller system into the system<br>information file.|Page 4-20|
|button<br>Select||Selecting a module and clicking the<br> button changes the display to<br>information of the selected module, and closes the System information screen.<br>Select|Page 4-15|
|button<br>Exit||Closes the System information screen.||

The information displayed on the System information screen is based on the
configuration when the screen was opened.
To update the information, close and reopen the System information screen.

##### 4.5 Module Monitoring Tab 4 - 18

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 82 -->
**C CONTROLLER SETTING UTILITY**
# 4

(a) Error details screen

**Figure 4.14 Error details screen**

**Table 4.11 Description of the Error details screen**

                      - 1 For errors of the C Controller module, refer to the C Controller Module User's Manual (Hardware

Design, Function Explanation).
For errors of the programmable controller CPU, refer to the manual for the programmable
controller CPU used.

##### 4 - 19 4.5 Module Monitoring Tab

<!-- page: 83 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(4)** **Specifications of the system information save file**

A file format can be selected in "Files of type" on the following screen.

**Figure 4.15 Save As screen**

To use the text data of the system information save file in a user program, select
"System Info File(*.csv)" when saving.

To use them on Microsoft [® ] Excel etc., select "System Info File[Form2](*.csv)" when
saving.

When "System Info File(*.csv)" is selected When "System Info File[Form2](*.csv)" is selected

**Figure 4.16 Example of system information save files**

The standard folder of the system information save file is
"C:\MELSEC\CCPU\Param" (when SW3PVC-CCPU has been installed in
"C:\MELSEC").

##### 4.5 Module Monitoring Tab 4 - 20

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 84 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.6 Online Operation Tab

**(1)** **Precautions for the Online operation tab**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.

(c) The drive to which parameters are written

When writing parameters from each of the utilities to the following C Controller
module, write them to the same drive.

                       - Q12DCCPU-V whose serial number (first five digits) is "12042" or later
If the parameters are written to different drives, those of the drive, which include C
Controller setting parameters, will take effect.

**(2)** **Online operation tab**

Read, write, and verification of parameters, and remote operation, clock setting, and
IP address setting for the C Controller module are available in this tab.

Operation

Target CPU

**Figure 4.17 Online operation tab**

##### 4 - 21 4.6 Online Operation Tab

<!-- page: 85 -->
**C CONTROLLER SETTING UTILITY**
# 4

**Table 4.12 Description of the Online operation tab**

Module information Event history SRAM monitoring Module monitoring Online operation System settings

|Item||Description|Reference<br>page|
|---|---|---|---|
|Target drive||Set a target drive for reading, writing, or verifying parameters.<br>This setting is not available for the Q06CCPU-V(-B).<br>(Default: Parameter boot drive)|*1|
|Read parameters<br> button<br>Read||Reads parameters from the C Controller module.||
|Write parameters<br> button<br>"Clear all parameters of all drives<br>prior to writing." checkbox (for the<br>Q12DCCPU-V)<br>"Clear all parameters before<br>writing." checkbox (for the<br>Q06CCPU-V(-B))<br>Write||Writes parameters set in C Controller setting utility into the C Controller module.<br>The written parameters take effect when the C Controller module is powered off<br>and then on or is reset.<br>Parameters can be written only when "Write authority" is selected in Connection<br>settings. If "Write authority" is not selected, select it in the Connection settings<br>screen before writing parameters. (<br> Page 3-5, Section 3.5)||
|Write parameters<br> button<br>"Clear all parameters of all drives<br>prior to writing." checkbox (for the<br>Q12DCCPU-V)<br>"Clear all parameters before<br>writing." checkbox (for the<br>Q06CCPU-V(-B))<br>Write|"Clear all parameters of all drives<br>prior to writing." checkbox (for the<br>Q12DCCPU-V)|If the<br> button is clicked with this checkbox selected, all parameters<br>(including the following) of all drives will be cleared before parameter writing.<br>•CC-Link module parameters<br>•MELSECNET/H module parameters<br>•CC-Link IE Controller Network module parameters<br>•Intelligent function module parameters<br>Write||
|Write parameters<br> button<br>"Clear all parameters of all drives<br>prior to writing." checkbox (for the<br>Q12DCCPU-V)<br>"Clear all parameters before<br>writing." checkbox (for the<br>Q06CCPU-V(-B))<br>Write|"Clear all parameters before<br>writing." checkbox (for the<br>Q06CCPU-V(-B))|||
|Verify parameters<br> button<br>Verify||Cross-check the parameters set in the C Controller module and in C Controller<br>setting utility.<br>The result is displayed in a message box.||
|Remote operation<br>Operation<br>Target CPU<br> button<br>Execute||Remotely controls a C Controller module or programmable controller CPU.|*2|
|Remote operation<br>Operation<br>Target CPU<br> button<br>Execute|Operation|Select a remote operation.<br>(Default: "RUN")|*2|
|Remote operation<br>Operation<br>Target CPU<br> button<br>Execute|Target CPU|Select a CPU that is remote operation target.<br>To remotely operate a own station in a multiple CPU system configuration, select<br>"connected CPU". Selecting a CPU No. causes an error.<br>(Default: "connected CPU")|*2|
|Remote operation<br>Operation<br>Target CPU<br> button<br>Execute|button<br>Execute|Executes a specified remote operation.<br>For precautions for the remote RESET operation during writing a user file, refer to<br>the C Controller Module User's Manual (Hardware Design, Function Explanation).|*2|
|<br> button<br>Detail||<br>Opens the Detailed settings screen.<br>Sets the IP address, clock, MD function, and Option settings.<br>Detailed settings is available only when "Write authority" is checked in Connection<br>settings. If "Write authority" is not checked, check it in Connection settings and<br>then set the Detailed settings. (<br> Page 3-5, Section 3.5)<br>For the Q06CCPU-V-B, the MD function setting is not available.|<br>Page 4-23|

User's Manual (Hardware Design, Function Explanation).
- 2 For remote operation, refer to the C Controller Module User's Manual (Hardware Design, Function

Explanation).

##### 4.6 Online Operation Tab 4 - 22

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 86 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(3)** **Detailed settings screen**

The IP address, clock, MD function and Option for the C Controller module can be set
on this screen.
For the Q06CCPU-V-B, the MD function setting is not available.

**Figure 4.18 Detailed settings screen**

**Table 4.13 Description of the Detailed settings screen**

|Item|Description|Reference<br>page|
|---|---|---|
|<<IP address>> tab|Set the IP address for the C Controller module.|Page 4-24|
|<<Clock>> tab|Set the clock of the C Controller module.|Page 4-27|
|<<MD function>> tab|Set the timeout value of the communications made by the MELSEC data link<br>function.<br>For the Q06CCPU-V-B, this item is not available.|Page 4-28|
|<<Option>> tab|Set priority of the processing for communications with the C Controller module.|Page 4-28|
|button<br>Exit|Closes the Detailed settings screen.||

##### 4 - 23 4.6 Online Operation Tab

<!-- page: 87 -->
**C CONTROLLER SETTING UTILITY**
# 4

(a) IP address tab

The IP address for the C Controller module can be set in this tab.

**Figure 4.19 IP address tab**

**Table 4.14 Description of the IP address tab**

|Item||Description|Reference<br>page|
|---|---|---|---|
|IP address settings CH1<br>IP address<br>Subnet mask<br>Default gateway||Set whether to enable or disable the 10BASE-T/100BASE-TX interface of CH1.<br>CH1 and CH2 cannot be set to blank (disable) simultaneously.<br>(Default: checked (enable))||
|IP address settings CH1<br>IP address<br>Subnet mask<br>Default gateway|IP address|Set the IP address for the 10BASE-T/100BASE-TX interface of CH1.<br>(Default: 192.168.3.3, Setting range:<br> Page 4-25, Section 4.6 (3) (a) 1))||
|IP address settings CH1<br>IP address<br>Subnet mask<br>Default gateway|Subnet mask|Set the subnet mask for the 10BASE-T/100BASE-TX interface of CH1.<br>(Default: 255.255.255.0, Setting range:<br> Page 4-25, Section 4.6 (3) (a) 1))||
|IP address settings CH1<br>IP address<br>Subnet mask<br>Default gateway|Default gateway|Set the IP address of the default gateway for the 10BASE-T/100BASE-TX interface<br>of CH1.<br>(Default: blank, Setting range:<br> Page 4-25, Section 4.6 (3) (a) 1))||
|IP address settings CH2<br>IP address<br>Subnet mask<br>Default gateway||Set whether to enable or disable the 10BASE-T/100BASE-TX interface for CH2.<br>For the Q06CCPU-V(-B), this item is not available.<br>CH1 and CH2 cannot be set to blank (disable) simultaneously.<br>(Default: not checked (enable))||
|IP address settings CH2<br>IP address<br>Subnet mask<br>Default gateway|IP address|Set the IP address for the 10BASE-T/100BASE-TX interface of CH2.<br>(Default: blank, Setting range:<br> Page 4-25, Section 4.6 (3) (a) 1))||
|IP address settings CH2<br>IP address<br>Subnet mask<br>Default gateway|Subnet mask|Set the IP address for the default gateway for the 10BASE-T/100BASE-TX<br>interface of CH2.<br>(Default: blank, Setting range:<br> Page 4-25, Section 4.6 (3) (a) 1))||
|IP address settings CH2<br>IP address<br>Subnet mask<br>Default gateway|Default gateway|Set the IP address for the default gateway for the 10BASE-T/100BASE-TX<br>interface of CH2.<br>(Default: blank, Setting range: <br> Page 4-25, Section 4.6 (3) (a) 1))||
|button<br>Set||Writes the settings of "IP address settings CH1" and "IP address settings CH2" into<br>the C Controller module.||

##### 4.6 Online Operation Tab 4 - 24

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 88 -->
**C CONTROLLER SETTING UTILITY**
# 4

1) IP address setting
                        - IP address setting range

The following table indicates the IP addresses settable to the C Controller
module.
For the IP address setting, consult your network administrator (network
planner or person in charge of IP addresses)

**Table 4.15 IP address setting range**

|Class|High-order bits of IP address|IP address range|
|---|---|---|
|A|0|0.0.0.0 to 126.255.255.255 (excluding 0.x.x.x)|
|B|10|128.0.0.0 to 191.255.255.255|
|C|110|192.0.0.0 to 223.255.255.255|

Note that the IP address must satisfy all the conditions indicated in the
following table.

**Table 4.16 Conditions of the IP address**

**Conditions**

•Bits in the network address portion [(*1)] are not set with only 0s or only 1s.

•Bits in the host portion [(*1)] are not set with only 0s or only 1s.

•Network address of CH1 and CH2 are different.

                           - 1 The network address portion is the potion where the subnet mask is corresponding to

bit 1 in a IP address.
The host portion is the potion where the subnet mask is corresponding to bit 0 in a IP
address.
Example)

||Network address portion|||Host<br>portion|
|---|---|---|---|---|
|IP address|192.|168.|3.|3|
|Subnet mask (Binary)|11111111.|||00000000|

                        - Subnet mask setting range

Note that the subnet mask must satisfy all the conditions indicated in the
following table.

**Table 4.17 Conditions of the subnet mask**

|Conditions|Setting example|
|---|---|
|•Set with only 1s including the most significant bit.<br>0 is not inserted between 1s.<br>•The least significant bit is 0.|255.255.0.0|

- Update of the settings

The settings made in this tab are displayed by reading out from the C
Controller module when this tab is opened.
If failed to read out the settings, an error message appears and the
settings will be back to default.

                         - Setting IP address back to the initialization status or factory setting

To set the IP address of the C Controller module back to the initialization
status or factory setting, execute the "Default IP setting" mode by the
hardware self-diagnostic function.
For details of the hardware self-diagnostic function, refer to the C
Controller Module User's Manual (Hardware Design, Function
Explanation).

##### 4 - 25 4.6 Online Operation Tab

<!-- page: 89 -->
**C CONTROLLER SETTING UTILITY**
# 4

                        - To enable the settings

The entered IP address takes effect when the C Controller module is
powered off and then on or is reset.
When the IP address is changed, set the connection target with the new
IP address in Connection setting.

##### 4.6 Online Operation Tab 4 - 26

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 90 -->
**C CONTROLLER SETTING UTILITY**
# 4

(b) Clock tab

Clock data of the C Controller can be set in this tab.

**Figure 4.20 Clock tab**

**Table 4.18 Description of the Clock tab**

|Item||Description|Reference<br>page|
|---|---|---|---|
|Date*1||Set the clock of the C Controller module and displays it.<br>This setting is disabled when "Synchronize clock with CPU No.1" is checked.<br>(Setting range:2000/1/1 to 2099/12/31)|*2|
|Time*1||Set the clock of the C Controller module and displays it.<br>This setting is disabled when "Synchronize clock with CPU No.1" is checked.<br>(Setting range: 00:00:00 to 23:59:59)|*2|
|Clock synchronization function<br>Synchronize clock with CPU No.1||Set the multiple CPU clock synchronization function of the C Controller module.<br>For the Q06CCPU-V(-B), this setting is not available.||
|Clock synchronization function<br>Synchronize clock with CPU No.1|Synchronize clock with CPU No.1|Set whether to enable or disable the multiple CPU clock synchronization function of<br>the C Controller module.<br>When the checkbox is checked, the clock of the C Controller module synchronizes<br>with the CPU No.1 in the multiple CPU system.<br>This item cannot be set when the connected C Controller module is in a single<br>CPU system or is CPU No. 1 in a multiple CPU system.<br>The setting takes effect when the C Controller module is powered off and then on<br>or is reset.<br>(Default: Selected (synchronized))|*2|
|button<br>Set||Writes the "Date" and "Clock" data into the C Controller module.||

                   - 1 The clock data are displayed by reading from the C Controller module when this tab is opened.

When failed to read the data, an error message appears and the clock data of a personal computer
is displayed.
                   - 2 For the clock function, refer to the C Controller Module User's Manual (Hardware Design, Function

Explanation).

1) Precautions for the clock setting
When "Synchronize clock with CPU No.1" is disabled (deselected), power off
and then on or reset the C Controller module before setting "Date" and "Time".
Set "Date" and "Time" after powering off and then on or resetting the C
Controller module.

##### 4 - 27 4.6 Online Operation Tab

<!-- page: 91 -->
**C CONTROLLER SETTING UTILITY**
# 4

(c) MD function tab

The timeout value used in the MELSEC data link function can be set in this tab.
For the Q06CCPU-V-B, this setting is not available.

**Figure 4.21 MD function tab**

**Table 4.19 Description of the MD function tab**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|Reference<br>page|
|---|---|---|---|
|MD function timeout value<br>Q series bus interface (Channel<br>No.12)<br>MELSECNET/H (Channel No. 51<br>to 54)<br>CC-Link (Channel No.81 to 88)<br>CC-Link IE Controller Network<br>(Channel No. 151 to 154)||Set the timeout value for the communication made by the MELSEC data link<br>function.<br>Default value is recommended to use unless any problem, such as too late<br>response from the MD function, is concerned.<br>Change the timeout time value from the default in the above case.<br>For details of precautions for the MELSEC data link function, refer to the following.<br> Page 10-5, Section 10.5||
|MD function timeout value<br>Q series bus interface (Channel<br>No.12)<br>MELSECNET/H (Channel No. 51<br>to 54)<br>CC-Link (Channel No.81 to 88)<br>CC-Link IE Controller Network<br>(Channel No. 151 to 154)|Q series bus interface (Channel<br>No.12)|Set the timeout value for the communication on the Q series bus interface<br>(Channel No.12). (In units of seconds)<br>(Default: 15, Setting range: 1 to 360)||
|MD function timeout value<br>Q series bus interface (Channel<br>No.12)<br>MELSECNET/H (Channel No. 51<br>to 54)<br>CC-Link (Channel No.81 to 88)<br>CC-Link IE Controller Network<br>(Channel No. 151 to 154)|MELSECNET/H (Channel No. 51<br>to 54)|Set the timeout value for the communication on the MELSECNET/H (Channel<br>No.51 to 54). (In units of seconds)<br>(Default: 15, Setting range: 1 to 360)||
|MD function timeout value<br>Q series bus interface (Channel<br>No.12)<br>MELSECNET/H (Channel No. 51<br>to 54)<br>CC-Link (Channel No.81 to 88)<br>CC-Link IE Controller Network<br>(Channel No. 151 to 154)|CC-Link (Channel No.81 to 88)|Set the timeout value for the communication on the CC-Link (Channel No.81 to<br>88). (In units of seconds)<br>(Default: 30, Setting range: 1 to 360)||
|MD function timeout value<br>Q series bus interface (Channel<br>No.12)<br>MELSECNET/H (Channel No. 51<br>to 54)<br>CC-Link (Channel No.81 to 88)<br>CC-Link IE Controller Network<br>(Channel No. 151 to 154)|CC-Link IE Controller Network<br>(Channel No. 151 to 154)|Set the timeout value for the communication on the CC-Link IE Controller Network<br>(Channel No. 151 to 154). (In units of seconds)<br>(Default: 15, Setting range: 1 to 360)||
|button<br>Default||Change the settings back to default.||
|button<br>Set||Write the "MD function timeout value" data into the C Controller module.<br>The timeout value takes effect after powering off and on or resetting the C<br>Controller module.||

##### 4.6 Online Operation Tab 4 - 28

<!-- page: 92 -->
**C CONTROLLER SETTING UTILITY**
# 4

(d) Option tab

The priority of processing for communications with the C Controller module can be
set in this tab.

**Figure 4.22 Option tab**

|Table 4.20 Description of the Option tab||||
|---|---|---|---|
|IP address<br>Clock<br>MD function<br>Option||||
|**Item**||**Description**|**Reference**<br>**page**|
|SW3PVC-CCPU communication<br>setting<br>Priority||Set the processing priority for communications with the C Controller module.<br>The smaller the value, the higher the priority. Conversely, the larger the value, the<br>lower the priority.<br>"Priority" setting may affect the communication between each utility and a C<br>Controller module or behavior of the user program.<br>•Priority for utility........ <br> Page 4-29, Section 4.6 (3) (d) 1)<br>•Priority for user program...<br> Page 9-26, Section 9.6<br>(Default: 99, Setting range: 99 to 255)||
|SW3PVC-CCPU communication<br>setting<br>Priority|Priority|||
|button<br>Default||Changed the settings back to default.||
|button<br>Set||Write the "Priority" data into the C Controller module.<br>The "Priority" takes effect after powering off and on or resetting the C Controller<br>module.||

1) "Priority" for "SW3PVC-CCPU communication setting"
    - The default setting can be used for normal system operation.
    - Change the "Priority" value when the default value may affect the behavior

of user programs.
Note that changing "Priority" value may cause timeout in a communication
between utility and the C Controller module.

##### 4 - 29 4.6 Online Operation Tab

<!-- page: 93 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.7 System Settings Tab

Parameters (system settings) of the C Controller module and system-related parameters
can be set in this tab.

**(1)** **Precautions for the System settings tab**

(a) Multiple CPU system configuration

Set the multiple CPU parameters on the CPU No. 1.
For the CPU module No.2 and later, utilize the parameters set on the CPU No.1.
For the multiple CPU parameter, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation).

**(2)** **System settings tab**

**Figure 4.23 System settings tab**

|Table 4.21 Description of the System settings tab|||
|---|---|---|
|Module information<br>Event history<br>SRAM monitoring<br>Module monitoring<br>Online operation System settings|||
|**Item**|**Description**|**Reference**<br>**page**|
|Points occupied by empty slot|Set the points to each empty slot of the main base unit and extension base unit.<br>In a multiple CPU, the settings for each CPU module must be identical.<br>(Default: 16 points)||
|Remote reset|<br>Set whether to allow remote reset of the C Controller module.<br>(Default: not checked (not allowed))||

##### 4.7 System Settings Tab 4 - 30

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 94 -->
**C CONTROLLER SETTING UTILITY**
# 4

|Table 4.21 Description of the System settings tab (continued)||||
|---|---|---|---|
|Module information<br>Event history<br>SRAM monitoring<br>Module monitoring<br>Online operation System settings||||
|**Item**||**Description**|**Reference**<br>**page**|
|Output mode at STOP to RUN||Select the output (Y) status in the case where the C Controller module is switched<br>from STOP to RUN, either from "Previous state" or "Reset output (Y)".<br>(Default: "Previous state")||
|Intelligent function module settings||Clicking the<br> button opens the Intelligent function module<br>interrupt event settings screen.<br>Interrupt event setting|Page 4-33|
|Initial settings of intelligent function<br>module<br> button<br>Setting list<br> button<br>Load initial setting file<br>Clear||Reads the Initial settings of intelligent function module.<br>The Initial settings are written to the C Controller module along with other<br>parameters. Subsequently, they are written to the buffer memory of the intelligent<br>function module when the bus interface driver starts up.||
|Initial settings of intelligent function<br>module<br> button<br>Setting list<br> button<br>Load initial setting file<br>Clear|button<br>Load initial setting file|Loads the Initial settings of intelligent function module from a project file of GX<br>Developer.|Page 4-48|
|Initial settings of intelligent function<br>module<br> button<br>Setting list<br> button<br>Load initial setting file<br>Clear|Setting list|Displays "I/O address", "Module name", and "Initial setting" loaded by clicking the<br> button.<br>Load initial setting file||
|Initial settings of intelligent function<br>module<br> button<br>Setting list<br> button<br>Load initial setting file<br>Clear|button<br>Clear|Deletes the information displayed in the setting list.||
|button<br>Default||Change the settings back to default.||
|WDT (Watchdog timer) setting||Set the time of the system watchdog timer.<br>(Default: 1000, Setting range: 20 to 2000)|*1|
|Error check||Select desired error detection.<br>"Battery check"<br>"Fuse blown check"<br>"Module verification"<br>(Default: all checked (detect errors))||
|Operation mode at the time of error||Set whether to continue or stop operation of the C Controller when an error is<br>detected in "Fuse blown" or "Module verify error"<br>(Default: Stop)||
|Module synchronization||Set whether to synchronize the startup of the bus interface driver with that of the<br>intelligent function module.<br>Check the checkbox when making the startup of the C Controller module<br>synchronized with that of the intelligent function module (positioning module).<br>When not setting "Module synchronization", interlocks must be provided between<br>the C Controller module and intelligent function module.<br>(Default: checked (synchronize))||
|Built-in Ethernet port open settings<br>Enable MELSOFT connection||Set this for communication with peripheral devices through Ethernet.<br>This setting is not available for the following:<br>•Q12DCCPU-V whose serial No. (first five digits) is "12041" or earlier<br>•Q06CCPU-V(-B)|*1|
|Built-in Ethernet port open settings<br>Enable MELSOFT connection|Enable MELSOFT connection|Set whether to enable connection with a peripheral such as GX Developer.<br>(Default: not checked (disable))||

                      - 1 For the system watchdog timer and communication with peripheral devices through Ethernet, refer

to the C Controller Module User's Manual (Hardware Design, Function Explanation).

(To the next page)

##### 4 - 31 4.7 System Settings Tab

<!-- page: 95 -->
**C CONTROLLER SETTING UTILITY**
# 4

**Table 4.21 Description of the System settings tab (continued)**

Module information Event history SRAM monitoring Module monitoring Online operation [System settings]

**Reference**

**page**

##### **1** **2** **3** **4** **5** **6** **7** **8**

Page 13-1

||Description|
|---|---|
||Set whether to register the event history data.<br>This setting is not available for the following:<br>•Q12DCCPU-V whose serial No. (first five digits) is "12041" or earlier<br>•Q06CCPU-V(-B)|
|Do not register system<br>(information) event details.|Set whether to register System (Info.) events to the event history or not.<br>Events of System (Err.) and System (Warning) are registered to the event history<br>regardless of this setting.<br>If this is selected, System (Info.) events, such as clock data setting or correction,<br>will not be registered to the event history.<br>Therefore, if System (Info.) events have occurred frequently, overwriting and<br>deletion of System (Err.) or System (Warning) events can be prevented.<br>(Default: not checked (not register))|

##### 4.7 System Settings Tab 4 - 32

<!-- page: 96 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(3)** **Intelligent function module interrupt event settings screen**

Interrupt event data of an intelligent function module can be set on this screen.
The interrupt event is an event for interrupt notification that occurs in response to an
interrupt from an intelligent function module.
For interrupt events from the intelligent function module, refer to the C Controller
Module User's Manual (Hardware Design, Function Explanation).

**Figure 4.24 Intelligent function module interrupt event settings screen**

**Table 4.22 Description of the Intelligent function module interrupt event settings screen**

|Item|Description|Reference<br>page|
|---|---|---|
|Interrupt event start No.|Set the start No. of the interrupt event.<br>(Default: blank, Setting range: 50 to 255)||
|Number of interrupt events|Set the No. of the interrupt events.<br>(Default: blank, Setting range: 1 to 16)||
|Start I/O No.|Set the start I/O No. of the intelligent function module.<br>(Default: blank, Setting range: 0000 to 0FF, 3E00 to 3E30)||
|Start SI No.|Set the SI No. (Interrupt event No.<br> Page 4-34, Section 4.7 (3) (a)) of the<br>intelligent function module.<br>(Default: blank, Setting range: 0 to 15)||
|button<br>Check|Checks whether the settings are correct.||
|button<br>End|Saves the settings and closes the Intelligent function module interrupt event<br>settings screen.||
|button<br>Cancel|Closes the Intelligent function module interrupt event settings screen without<br>saving the settings.||

##### 4 - 33 4.7 System Settings Tab

<!-- page: 97 -->
4
C CONTROLLER SETTING UTILITY
4.7 System Settings Tab

4 - 34
1
OVERVIEW
2
INSTALLATION AND
UNINSTALLATION OF
SOFTWARE PACKAGE
3
COMMON UTILITY
OPERATIONS
4
C CONTROLLER
SETTING UTILITY
5
CC-LINK UTILITY
6
MELSECNET/H UTILITY
7
CC IE CONTROL UTILITY
8
DEVICE MONITORING
UTILITY
(a) List for No. and factors of interrupt event
Table 4.23 List for Event No. and factor of event
Interrupt event No.
Interrupt factor
0
Interrupt by interrupt module
1st point
1
2nd point
2
3rd point
3
4th point
4
5th point
5
6th point
6
7th point
7
8th point
8
9th point
9
10th point
10
11th point
11
12th point
12
13th point
13
14th point
14
15th point
15
16th point
16 to 49
Not used
50 to 255
Intelligent function module interrupt
Using parameters, set which intelligent
function module uses the No.

<!-- page: 98 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.8 Device Settings Tab

Parameters (device settings) of the C Controller module can be set in this tab.
Set whether to enable the device function or the points of the devices used.
For the device function, refer to the C Controller Module User's Manual (Hardware Design,
Function Explanation).

The devices set on this screen cannot be used for the following C Controller module.

                   - Q12DCCPU-V whose serial No. (first five digits) is "12041" or earlier

**(1)** **Device settings tab**

**Figure 4.25 Device settings tab**

**Table 4.24 Description of the Device settings tab**

Device settings I/O assignment settings Multiple CPU settings Communication diagnostics

|Item|Description|||||Reference<br>page|
|---|---|---|---|---|---|---|
|Use device function|Set whether to use the device function or not.<br>(Default: not checked (Do not use the device function.))<br>When using the device function, the device points can be changed in 16-point units<br>within the ranges shown below. Enter a value for each "Dev. point" in the number<br>format specified in the "Dig." field.|||||*1|
|Use device function|**Description**|**Sym.**|**Dig.**|**Default**|**Setting range**||
|Use device function|Internal relay|M|10|8K|0 to 60K||
|Use device function|Data register|D|10|12K|0 to 4086K||
|Device total|Displays the total size of the devices in K bytes.*2||||||
|Word device|Displays the total size of the word devices in K bytes.*2||||||
|Bit device|Displays the total size of the bit devices in K bytes.*2||||||
|button<br>Default|Changes the settings to default values.||||||

                 - 1 For the device function, refer to the C Controller Module User's Manual (Hardware Design,

Function Explanation).
                 - 2 The total size is displayed as a value rounded up to the nearest integer.

(Example: When the total size is 0.1KB, "1" is displayed before KB.)

##### 4 - 35 4.8 Device Settings Tab

<!-- page: 99 -->
**C CONTROLLER SETTING UTILITY**
# 4

Special relays (SM) and special registers (SD) can be used regardless of the
above setting.

##### 4.8 Device Settings Tab 4 - 36

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 100 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.9 I/O Assignment Settings Tab

Parameters (I/O assignment) of the C Controller module can be set in this tab.
Assign I/O to slots and set parameters related to the base units where modules are
installed.
For the I/O assignment, refer to the C Controller Module User's Manual (Hardware Design,
Function Explanation).

**(1)** **Precautions for the I/O assignment settings tab**

(a) Multiple CPU system configuration

Set the multiple CPU parameter on the CPU No. 1.
For the CPU module No.2 and later, utilize the parameters set on the CPU No.1.
For the multiple CPU parameter, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation).

**(2)** **I/O assignment settings tab**

**Figure 4.26 I/O assignment settings tab**

**Table 4.25 Description of the I/O assignment settings tab**

Device settings I/O assignment settings Multiple CPU settings Communication diagnostics

|Item||Description|Reference<br>page|
|---|---|---|---|
|I/O assignment<br>Slot||I/O assignment setting.<br>In a multiple CPU system, the settings for each CPU module must be identical.||
|I/O assignment<br>Slot|Slot|Displays "slot No." of the module. In the parenthesis, module's base No. and<br>mounting position in the base unit are displayed.||

(To the next page)

##### 4 - 37 4.9 I/O Assignment Settings Tab

<!-- page: 101 -->
**C CONTROLLER SETTING UTILITY**
# 4

**Table 4.25 Description of the I/O assignment settings tab (continued)**

Device settings I/O assignment settings Multiple CPU settings Communication diagnostics

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|Reference<br>page|
|---|---|---|---|
|I/O assignment<br>Type<br>Model name<br>Points<br>Start X/Y<br> button<br> button<br>Switch settings<br>Detailed settings||||
|I/O assignment<br>Type<br>Model name<br>Points<br>Start X/Y<br> button<br> button<br>Switch settings<br>Detailed settings|Type|Select the type of the mounted module.<br>In a multiple CPU system, no error will be displayed when "CPU (Empty)" is set to<br>the position where the C Controller module does not support.<br>Check for incorrect setting.<br>(Default: " "(blank))||
|I/O assignment<br>Type<br>Model name<br>Points<br>Start X/Y<br> button<br> button<br>Switch settings<br>Detailed settings|Model name|Enter the model name of the mounted module.||
|I/O assignment<br>Type<br>Model name<br>Points<br>Start X/Y<br> button<br> button<br>Switch settings<br>Detailed settings|Points|When changing I/O points, select the I/O points of the slot.<br>(Default: " "(blank))||
|I/O assignment<br>Type<br>Model name<br>Points<br>Start X/Y<br> button<br> button<br>Switch settings<br>Detailed settings|Start X/Y|When changing I/O No., select the I/O No. of the slot.||
|I/O assignment<br>Type<br>Model name<br>Points<br>Start X/Y<br> button<br> button<br>Switch settings<br>Detailed settings|button<br>Switch settings|Opens the Switch settings for I/O and intelligent function module screen.|Page 4-39|
|I/O assignment<br>Type<br>Model name<br>Points<br>Start X/Y<br> button<br> button<br>Switch settings<br>Detailed settings|button<br>Detailed settings|Opens the Intelligent function module detailed settings screen.|Page 4-40|
|Base setting<br>Base model<br>Power model<br>Extension cable<br>Slots<br>Base mode<br>, <br> <br>button<br>8 slot default<br>12 slot default||Base unit setting.<br>In a multiple CPU system, the settings for each CPU module must be identical.||
|Base setting<br>Base model<br>Power model<br>Extension cable<br>Slots<br>Base mode<br>, <br> <br>button<br>8 slot default<br>12 slot default|Base model|Enter the model name of the base unit.||
|Base setting<br>Base model<br>Power model<br>Extension cable<br>Slots<br>Base mode<br>, <br> <br>button<br>8 slot default<br>12 slot default|Power model|Enter the model name of the power supply module.||
|Base setting<br>Base model<br>Power model<br>Extension cable<br>Slots<br>Base mode<br>, <br> <br>button<br>8 slot default<br>12 slot default|Extension cable|Enter the model name of the extension cable.||
|Base setting<br>Base model<br>Power model<br>Extension cable<br>Slots<br>Base mode<br>, <br> <br>button<br>8 slot default<br>12 slot default|Slots|Select the number of slots of the base unit.<br>(Default: none)||
|Base setting<br>Base model<br>Power model<br>Extension cable<br>Slots<br>Base mode<br>, <br> <br>button<br>8 slot default<br>12 slot default|Base mode|Select Base mode either from "Auto" or "Detail"<br>(Default: "Auto")||
|Base setting<br>Base model<br>Power model<br>Extension cable<br>Slots<br>Base mode<br>, <br> <br>button<br>8 slot default<br>12 slot default|, <br> <br>button<br>8 slot default<br>12 slot default|Batch-sets the base unit to the specified number of slots.||
|<br>button<br>Import multiple CPU parameters||Reads out multiple CPU parameters either from the following file.<br>•Project file created with GX Developer<br>•Parameter setting file created with C Controller setting utility.|Page 4-48|
|button<br>Default||Changes the settings back to default.||

##### 4.9 I/O Assignment Settings Tab 4 - 38

<!-- page: 102 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(3)** **Switch settings for I/O and intelligent function module screen**

Switch settings for I/O and intelligent function module can be set on this screen.
For the switch settings, refer to the C Controller Module User's Manual (Hardware
Design, Function Explanation).

**Figure 4.27 Switch settings for I/O and intelligent function module screen**

**Table 4.26 Description of the Switch settings for I/O and intelligent function module screen**

|Item|Description|Reference<br>page|
|---|---|---|
|Input format|Select the numerical input format. (Default: "HEX.")||
|Slot, Type, Model name|Displays the "Slot", "Type", and "Model" set on the I/O assignment screen.|Page 4-37|
|Switch 1 to Switch 5|Set the switches of the programmable controller CPU or intelligent function<br>module.<br>In a multiple CPU system, the settings for each CPU module must be identical.<br>Switch settings of the programmable controller CPU is available only in the<br>12DCCPU-V.||
|button<br>End|Saves the settings and closes the Switch settings for I/O and intelligent function<br>module screen.||
|button<br>Cancel|Closes the Switch settings for I/O and intelligent function module screen without<br>saving the settings.||

##### 4 - 39 4.9 I/O Assignment Settings Tab

<!-- page: 103 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(4)** **Intelligent function module detailed settings screen**

Detailed settings for I/O modules and intelligent function modules can be set on this
screen.
For setting items on this screen, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation).

**Figure 4.28 Intelligent function module detailed settings screen**

**Table 4.27 Description of the Intelligent function module detailed settings screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description||Reference<br>page|
|---|---|---|---|
|Slot, Type, Model name|Displays the "Slot", "Type", and "Model" set on the I/O assignment screen.||Page 4-37|
|Error time output mode|Select the output mode for error detection.<br>(Default: "Clear")|||
|H/W error time CPU operation mode|Select the operation mode of the C Controller module for H/W error detection.<br>(Default: "Stop")|||
|I/O response time|Set the I/O response time.|||
|I/O response time|**Mounted module**|**Default**||
|I/O response time|High-speed input module, interrupt<br>module|0.2||
|I/O response time|Input module, I/O combined module|10||
|I/O response time|(In increments of ms)|||
|Control CPU|Set the control CPU<br>In a multiple CPU system, the settings for each CPU module must be identical.<br>(Default: "No.1")|||
|button<br>End|Saves the settings and closes the Intelligent function module detailed settings<br>screen.|||
|button<br>Cancel|Closes the Intelligent function module detailed settings screen without saving the<br>settings.|||

##### 4.9 I/O Assignment Settings Tab 4 - 40

<!-- page: 104 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.10 Multiple CPU Settings Tab

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

Parameters of the C Controller module (multiple CPU setting) for configuring a multiple
CPU system can be set in this tab.
Set parameters regarding the multiple CPU system.

**(1)** **Precautions for the Multiple CPU settings tab**

(a) Parameter setting

Set the multiple CPU parameters on the CPU No.1.
For the CPU module No.2 or later, utilize the parameters set on the CPU No.1.
For the multiple CPU parameter, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation).

**(2)** **Multiple CPU settings tab**

Q12DCCPU-V Q06CCPU-V(-B)

**Figure 4.29 Multiple CPU settings tab**

**Table 4.28 Description of the Multiple CPU settings tab**

Device settings I/O assignment settings Multiple CPU settings Communication diagnostics

|Item|Description|Reference<br>page|
|---|---|---|
|Number of CPUs|Set the total number of the programmable controller CPUs, C Controller modules,<br>and Motion CPUs that comprise the multiple CPU system.<br>In a multiple CPU system, the settings for each CPU module must be identical.<br>(Default: 1)||
|Host CPU number|<br>Set the CPU No. of the host CPU (C Controller module).<br>For the Q06CCPU-V(-B), this setting is not available.<br>This item is disabled when "Number of CPUs" is set to "1".<br>(Default: No specification)||

##### 4 - 41 4.10 Multiple CPU Settings Tab

<!-- page: 105 -->
**C CONTROLLER SETTING UTILITY**
# 4

**Table 4.28 Description of the Multiple CPU settings tab (continued)**

Device settings I/O assignment settings Multiple CPU settings Communication diagnostics

|Item|||Description|||||Reference<br>page|
|---|---|---|---|---|---|---|---|---|
|Operation mode|||Set the operation mode for a CPU stop error on each programmable controller<br>CPU.<br>In a multiple CPU system, the settings for each CPU module must be identical.<br>This item is disabled when "Number of CPUs" is set to "1".<br>(Default: checked (all CPUs are to be stopped for an error on each CPU module))||||||
|Multiple CPU synchronous startup<br>setting|||Check the target CPU module(s) of the multiple CPU synchronized boot-up.<br>For the Q06CCPU-V(-B), this setting is not available.<br>In a multiple CPU system, the settings for each CPU module must be identical.<br>This item is disabled when "Number of CPUs" is set to "1".<br>(Default: checked (Multiple CPU synchronized boot-up is enabled))||||||
|Online module change|||Set whether to allow online change on the Process CPU.<br>In a multiple CPU system, the settings for each CPU module must be identical.<br>This item is disabled when "Number of CPUs" is set to "1".||||||
|I/O sharing when using Multiple CPUs|||Set whether to import the non-group input and/or output states.<br>In a multiple CPU system, the settings for each CPU module must be identical.<br>This item is disabled when "Number of CPUs" is set to "1".<br>(Default: not checked (not import the input and output states)||||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|||Set the Multiple CPU high speed transmission area.<br>For the Q06CCPU-V(-B), this item is disabled.<br>In a multiple CPU system, the settings for each CPU module must be identical.<br>This item is disabled when "Number of CPUs" is set to "1".||||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|Use multiple CPU high speed<br>transmission||Set when using multiple CPU high-speed transmission.<br>(Default: checked (the function is enabled))||||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area||Set the points to the multiple CPU high-speed transmission area where each CPU<br>module uses to send data.<br>(Default: see below, Setting range: 12 to 14 points or less (Note that total 16 points<br>or less including the system area))||||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area||**Setting of "Number of**<br>**CPUs"**|**Send range for each CPU**|||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area||**Setting of "Number of**<br>**CPUs"**|**CPU No.1**|**CPU No.2**|**CPU No.3**|**CPU No.4**||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area||2|7|||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area||3|7|3||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area||4|3|||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area|User setting area|Displays usable range in the user setting area.||||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area|Auto refresh|Displays the points of the multiple CPU high-speed transmission area where each<br>CPU module performs auto refresh.<br>For setting the multiple CPU high-speed transmission area, open the Auto refresh<br>settings screen by clicking the<br> button. (<br> Page 4-44, Section 4.10<br>(3))<br>Setting||||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|CPU specific send range<br>User setting area<br>Auto refresh<br>system area|system area|Set size for the system area that is used as the multiple CPU high-speed<br>transmission area.<br>This item is disabled when "Advanced settings" is not checked.<br>(Default: 1)||||||
|Multiple CPU high speed transmission<br>area setting<br>Use multiple CPU high speed<br>transmission<br>CPU specific send range<br>User setting area<br>Auto refresh<br>system area<br>Advanced settings|Advanced settings||<br>Check when using the system area.<br>(Default: not checked (not use))||||||

##### 4.10 Multiple CPU Settings Tab 4 - 42

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 106 -->
**C CONTROLLER SETTING UTILITY**
# 4

**Table 4.28 Description of the Multiple CPU settings tab (continued)**

Device settings I/O assignment settings Multiple CPU settings Communication diagnostics

|Item||Description|Reference<br>page|
|---|---|---|---|
|Communication area setting (refresh<br>setting)*1<br>Change screens<br>Send range for each CPU||Set the auto refresh area within CPU modules||
|Communication area setting (refresh<br>setting)*1<br>Change screens<br>Send range for each CPU|Change screens|Select any of registered refresh setting.<br>(Default: "Setting1")||
|Communication area setting (refresh<br>setting)*1<br>Change screens<br>Send range for each CPU|Send range for each CPU|Set the points of a shared memory by which each CPU module use to send data.<br>Points for "Start" and "End" are automatically calculated and displayed.<br>(Default: 0, Setting range: 0 to 2048)||
|<br>button<br>Import multiple CPU parameters||Reads out multiple CPU parameters either from the following file.<br>•Project file created with GX Developer<br>•Parameter setting file created with C Controller setting utility.|Page 4-48|
|button<br>Default||Changes the settings back to default.||

                 - 1 The following dialog box appears when switching this screen to another without setting the number

smaller than the refresh setting.

**Figure 4.30 Dialog box**

Clicking the OK button moves up the preset refresh setting to an empty area with the smaller No.

Example)
<At setup> <After screen chan

|Setting 1|Setting A|Setting 1<br>Setting 2<br>Setting 3<br>Setting 4|Setting A|
|---|---|---|---|
|Setting 2|No setting||Setting B|
|Setting 3|No setting|||
|Setting 4|Setting B||No setting|

**Figure 4.31 Refresh settings example**

###### **POINT**

Points for the system area used for dedicated instructions can be changed to 2K
by selecting "Advanced settings" which increases the number of dedicated
instructions to be simultaneously executed.
For dedicated instructions, refer to the manual for the Motion CPU used.

##### 4 - 43 4.10 Multiple CPU Settings Tab

<!-- page: 107 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(3)** **Auto refresh settings screen**

Points of the Multiple CPU high speed transmission area to which each CPU module
performs auto refresh can be set on this screen.

**Figure 4.32 Auto refresh settings screen**

**Table 4.29 Description of the Auto refresh settings screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|<<CPU No.1>> tab<br>to <<CPU No.4>> tab||Select the CPU module to be configured.<br>Either "(Send)" or "(Receive)" is displayed with a tab name when<br>"No.1" to "No.4" are selected for "Host CPU number".<br>"(Send)" and "(Receive)" indicates whether respective CPU data<br>are sent to or received from the C Controller module.|
|CPU specific send range<br>points<br>Start<br>End||Set the points to the Multiple CPU high speed transmission area<br>where each CPU module performs auto refresh.<br>(Default: " "(blank), Setting range: up to "Max. points")|
|CPU specific send range<br>points<br>Start<br>End|points||
|CPU specific send range<br>points<br>Start<br>End|Start|Displays the Multiple CPU high speed transmission area set in<br>"Auto refresh" by address.<br>The C Controller module calculates the value to display.|
|CPU specific send range<br>points<br>Start<br>End|End||
|Total points||Displays total of the points set in "Auto refresh".|
|Settable points||Displays the maximum points that can be set in "Auto refresh".|
|button<br>Check||Check for incorrect setting.|
|button<br>End||Saves the settings and closes the Auto refresh settings screen.|
|button<br>Cancel||Closes the Auto refresh settings screen without saving the<br>settings.|

##### 4.10 Multiple CPU Settings Tab 4 - 44

<!-- page: 108 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.11 Communication Diagnostics Tab

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

Whether access from the C Controller module in a multiple CPU system to another CPU is
available or not can be checked in this tab.

**(1)** **Precautions for the Communication diagnostics tab**

(a) When a utility communication error has occurred

When a utility communication error has occurred during diagnosing, set the
connection target again in the Connection settings so that the communication can
be restarted.

**(2)** **Communication diagnostics tab**

**Figure 4.33 Communication diagnostics tab**

**Table 4.30 Description of the Communication diagnostics tab**

Device settings I/O assignment settings Multiple CPU settings Communication diagnostics

|Item||Description|Reference<br>page|
|---|---|---|---|
|Communication diagnostics<br>Target CPU<br>Repeat count<br> or<br> button<br>Execution count<br>Result<br>Mean time to communicate<br>Error code<br>Start<br>Stop||Performs communication diagnostics||
|Communication diagnostics<br>Target CPU<br>Repeat count<br> or<br> button<br>Execution count<br>Result<br>Mean time to communicate<br>Error code<br>Start<br>Stop|Target CPU|Select the CPU to diagnose.<br>Selecting the host CPU displays the error code "19203".<br>Selecting an empty slot displays the error code "19200".<br>(Default: "No.1")||
|Communication diagnostics<br>Target CPU<br>Repeat count<br> or<br> button<br>Execution count<br>Result<br>Mean time to communicate<br>Error code<br>Start<br>Stop|Repeat count|Specify the number of times that communication diagnostics is performed.<br>(Default: 5, Setting range 1 to 32767)||
|Communication diagnostics<br>Target CPU<br>Repeat count<br> or<br> button<br>Execution count<br>Result<br>Mean time to communicate<br>Error code<br>Start<br>Stop|or<br> button<br>Start<br>Stop|Executes or stops the communication diagnostics.||
|Communication diagnostics<br>Target CPU<br>Repeat count<br> or<br> button<br>Execution count<br>Result<br>Mean time to communicate<br>Error code<br>Start<br>Stop|Execution count|Displays the number of times that communication diagnostics has been executed.||
|Communication diagnostics<br>Target CPU<br>Repeat count<br> or<br> button<br>Execution count<br>Result<br>Mean time to communicate<br>Error code<br>Start<br>Stop|Result|"Normal" appears when the execution result is normal.<br>"Error" appears when the execution was resulted in an error.<br>"Diagnosing" appears during diagnosing.||
|Communication diagnostics<br>Target CPU<br>Repeat count<br> or<br> button<br>Execution count<br>Result<br>Mean time to communicate<br>Error code<br>Start<br>Stop|Mean time to communicate|Displays the mean time required for communication.||
|Communication diagnostics<br>Target CPU<br>Repeat count<br> or<br> button<br>Execution count<br>Result<br>Mean time to communicate<br>Error code<br>Start<br>Stop|Error code|Displays an error code of communication diagnostics.<br>For details of error codes, refer to HELP of the MELSEC data link function.||

##### 4 - 45 4.11 Communication Diagnostics Tab

<!-- page: 109 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.12 System Menu

**(1)** **System menu**

System menu in C Controller setting utility can be accessed either in the following four
way.

                    - Right-click on the title bar.

                    - Click the ( ) icon on the title bar.

                    - Press the [Alt] key and then the [ ] key.

                    - Right-click the icon ( ) on the task bar while pressing the [Shift] key.

**Figure 4.34 System menu**

**Table 4.31 Description of the System menu**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|Reference<br>page|
|---|---|---|
|Move, Minimize, Close|Refer to manuals for Microsoft® Windows®.||
|Specify CPU type|Specifies a C Controller module to which parameters are set or to be monitored.<br>This item cannot be selected during monitoring.|Page 3-4|
|CC-Link utility|Starts CC-Link utility.<br>When C Controller setting utility is connected online, this utility is started with the<br>same connection target connected.|Page 5-1|
|MELSECNET/H utility|Starts MELSECNET/H utility.<br>When C Controller setting utility is connected online, this utility is started with the<br>same connection target connected.|Page 6-1|
|CC IE Control utility|Starts CC IE Control utility.<br>When C Controller setting utility is connected online, this utility is started with the<br>same connection target connected.<br>For the Q06CCPU-V-B, this utility cannot be used.|Page 7-1|
|Device monitoring utility|Starts Device monitoring utility.<br>When C Controller setting utility is connected online, this utility is started with the<br>same connection target connected.<br>For the Q06CCPU-V-B, this utility cannot be used.|Page 8-1|
|Version information|Opens the version information screen.|Page 4-47|

##### 4.12 System Menu 4 - 46

<!-- page: 110 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(2)** **Version information screen**

Version information of C Controller setting utility can be checked on this screen.

**Figure 4.35 Version information screen (Example: Version 3.03D)**

**Table 4.32 Description of the version information screen**

|Item||Description|Reference<br>page|
|---|---|---|---|
|Software package<br>SW3PVC-CCPU-E<br>C Controller setting utility||||
|Software package<br>SW3PVC-CCPU-E<br>C Controller setting utility|SW3PVC-CCPU-E|Displays the version of SW3PVC-CCPU.||
|Software package<br>SW3PVC-CCPU-E<br>C Controller setting utility|C Controller setting utility|Displays the update date of C Controller setting utility.||
|Product information<br>Model name<br>Serial No.<br>Function version<br>Product No.||Displays the product information of the C Controller module (Model name, Serial<br>No., and product No.) when this utility is connected to the module online.<br>The System information screen also displays the same information.<br>This information cannot be displayed offline.<br>In a multiple CPU system, the information can also be confirmed in the system<br>monitor (product information list) of GX Developer.<br>For the Q06CCPU-V(-B), "-" appears for the product No.||
|Product information<br>Model name<br>Serial No.<br>Function version<br>Product No.|Model name|||
|Product information<br>Model name<br>Serial No.<br>Function version<br>Product No.|Serial No.|||
|Product information<br>Model name<br>Serial No.<br>Function version<br>Product No.|Function version|||
|Product information<br>Model name<br>Serial No.<br>Function version<br>Product No.|Product No.|||
|button<br>OK||Closes the version information screen.||

##### 4 - 47 4.12 System Menu

<!-- page: 111 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.13 Reading Initial Setting File and Importing Multiple CPU Parameters

**(1)** **Displaying the screen**

Display the Open project screen in either of the following ways.

                   - Click the Load initial setting file button in the System settings tab.

                   - Click the Import multiple CPU parameters button in the I/O assignment settings
tab.

                   - Click the Import multiple CPU parameters button in the Multiple CPU settings
tab

**(2)** **Open project screen**

A project of the set data can be selected on this screen.

**Figure 4.36 Open project screen**

**Table 4.33 Description of the Open project screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Project drive|Select the drive where a project is saved.|
|Drive/Path|Enter the drive and path for the project.|
|Project name|Enter the project name to be read.|
|button<br>Open|Reads out the project.|
|button<br>Cancel|Closes the screen without reading out the project.|

##### 4.13 Reading Initial Setting File and Importing Multiple CPU Parameters 4 - 48

<!-- page: 112 -->
**C CONTROLLER SETTING UTILITY**
# 4

**(3)** **Precautions for utilizing set data**

(a) Initial setting file of intelligent function modules and multiple CPU parameters can

be imported from the following files.

**Table 4.34 Files to import**

|Item|Description|
|---|---|
|Initial setting file of intelligent function module|Project file in GX Developer (<br> Page 4-49, Section 4.13 (3) (d))<br>For GX Works2, the projects saved in the format of GX Developer can be reused.|
|Multiple CPU parameters|•Project file in GX Developer<br>For GX Works2, the projects saved in the format of GX Developer can be reused.<br>•Parameter setting file in C Controller setting utility|

(b) When transferring data of GX Developer set by another personal computer, to a

development environment (personal computer), transfer the project folder of GX
Developer.
The project cannot be specified if only file was transferred.

(c) When multiple CPU parameters are utilized between different CPU types, (
Page 3-4, Section 3.4) default values will be displayed for the parameters not
supported by the CPU type.

(d) Reading out a project file of GX Developer

On the C Controller module, the Initial settings of intelligent function module can
be read out through a project file of GX Developer.
Note that only the initial settings made by GX Configurator can be read out.

**Table 4.35 Availability of intelligent function module parameter read**

|Name|Availability|Measures for unreadable GX Configurator|
|---|---|---|
|GX Configurator-AD|||
|GX Configurator-DA|||
|GX Configurator-SC||Write each parameter of the serial communication module to the buffer memory using the Bus<br>interface function (QBF_ToBuf).|
|GX Configurator-CT|||
|GX Configurator-TC|||
|GX Configurator-TI|||
|GX Configurator-FL|||
|GX Configurator-PT|||
|GX Configurator-AS|||
|GX Configurator-QP||•For the Q12DCCPU-V<br>To write parameters to a positioning module, connect a development environment (personal<br>computer) and the C Controller module with a USB, and use GX Configurator-QP Version<br>2.30G or later.<br> GX Configurator-QP Version 2 Operating Manual<br>•For the Q06CCPU-V(-B)<br>Write parameters to a positioning module to the buffer memory using the Bus interface<br>function (QBF_ToBuf).<br>By using the sample program (QPParamSet.c), the parameter file created with GX<br>Configurator-QP can be transferred to the positioning module. (<br> Page 12-1, CHAPTER<br>12)|
|GX Configurator-CC||Set parameters for the CC-Link module using CC-Link utility of SW3PVC-CCPU.|

: Read available, : Read N/A

##### 4 - 49 4.13 Reading Initial Setting File and Importing Multiple CPU Parameters

<!-- page: 113 -->
**C CONTROLLER SETTING UTILITY**
# 4

###### 4.14 Precautions

**(1)** **Simultaneous use of utility**

Up to eight C Controller setting utilities can be simultaneously activated.

**(2)** **Written parameters**

Parameters written to the C Controller module take effect when the C Controller
module is powered off and then on or is reset.

**(3)** **Tabs available to operate offline**

When C Controller setting utility connection is offline, data can be set only in the
System settings tab, I/O assignment settings tab, and Multiple CPU settings tab.

**(4)** **Terminating Microsoft** [® ] **Windows** [®]

Do not terminate Microsoft [® ] Windows [®] while C Controller setting utility is running.

Terminate C Controller setting utility first and then Microsoft [® ] Windows [®] .

**(5)** **Connection during script file processing**

Connection from utility to a C Controller module may not be available during
processing a script file (while the RUN LED is flashing).
If the RUN LED remains flashing, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation) and troubleshoot the problem.

**(6)** **Time required for connection from each utility to the C Controller**

**module**
The following time is required for the C Controller module to connect to each utility
after power-on or reset.

     - When executing a script file, "STARTUP.CMD":

Upon completion of the RUN LED flashing.
     - When not executing a script file, "STARTUP.CMD":

Fifteen (15) seconds after completion of start or reset
Do not attempt a connection before the above time has elapsed after completion of
power-on or reset.
Changing "Priority" to a larger value in the Option tab of C Controller setting utility
increases the time after which the C Controller module can be connected.

##### 4.14 Precautions 4 - 50

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 114 -->
**CC-LINK UTILITY**
# 5

#### CHAPTER 5 CC-LINK UTILITY

###### 5.1 CC-Link Utility Function List

**Table 5.1 CC-Link utility function list**

|Name|Description|Availability|||Reference<br>page|
|---|---|---|---|---|---|
|**Name**|**Description**|**Q12DCCPU**<br>**-V**|**Q06CCPU**<br>**-V**|**Q06CCPU**<br>**-V-B**||
|Specify CPU type|Specifies a C Controller module to which parameters are set<br>or to be monitored.||||Page 3-4|
|Connection settings|Sets parameters to a C Controller module which is to be<br>connected with this utility.||||Page 3-5|
|Parameter setting file<br>saving/loading|Saves parameters set in C Controller setting utility into a file or<br>loads the file.||||Page 3-14|
|Module information<br>display|Displays information of the CC-Link module (own station)<br>controlled by the connected C Controller module.||||Page 5-2|
|Other station<br>monitoring|Displays line states of other stations (CC-Link network<br>stations).||||Page 5-6|
|Online operation|Reads, writes, verifies the CC-Link parameter.||||Page 5-9|
|Parameter settings|Sets parameters for the CC-Link modules.||||Page 5-11|
|Target settings|Sets a logical station number for access to a CPU module in a<br>multiple CPU system where a CC-Link module is mounted.||||Page 5-15|
|Test|Tests the mounted CC-Link modules.||||Page 5-18|

: Available, : Available but partially restricted, : N/A

##### 5 - 1 5.1 CC-Link Utility Function List

<!-- page: 115 -->
**CC-LINK UTILITY**
# 5

###### 5.2 Module Information Tab

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

The Module information tab displays information of the CC-Link module (own station)
controlled by the connected C Controller module.

**(1)** **Precautions for the Module information tab**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, click the

Start monitoring button or set the connection target again in the Connection

settings so that the communication can be restarted.

(b) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.

**(2)** **Module information tab**

**Figure 5.1 Module information tab**

**Table 5.2 Description of Module information tab**

Module information Other station monitoring Online operation Parameter settings Target settings Test

|Item||Description|
|---|---|---|
|Target module||Select the CC-Link module to display its information.<br>(Default: "Slot 1 to 4")|
|button,<br> button<br>Start monitoring<br>Stop monitoring||Starts/stops monitoring of the CC-Link module.<br>"*" flashes in the upper right of the button during monitoring.<br>These buttons are disabled in the offline status.|
|Slot n<br>(n is within the range set to "Target module")<br>Start I/O No.<br>Channel No.||Displays information of the CC-Link module.<br>The information is displayed in ascending order of start I/O No.|
|Slot n<br>(n is within the range set to "Target module")<br>Start I/O No.<br>Channel No.|Start I/O No.|Displays the start I/O No. of the CC-Link module.|
|Slot n<br>(n is within the range set to "Target module")<br>Start I/O No.<br>Channel No.|Channel No.|Displays the channel No. of the CC-Link module whose parameters have been set.<br>"-" appears when "Channel No." has not been set.|

(To the next page)

##### 5.2 Module Information Tab 5 - 2

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 116 -->
**CC-LINK UTILITY**
# 5

**Table 5.2 Description of Module information tab (continued)**

Module information Other station monitoring Online operation Parameter settings Target settings Test

|Item||Description|
|---|---|---|
|Slot n<br>Sta. No.<br>Link scan time<br>Data link status<br>Error status<br> button<br>Details|||
|Slot n<br>Sta. No.<br>Link scan time<br>Data link status<br>Error status<br> button<br>Details|Sta. No.|Displays the station No., Station type, and Operation mode.<br>(Display example: "0: Master station (Ver.2 mode)", "1: Local station")<br>For details of operation mode, refer to the following.<br> Page 5-3, Section 5.2 (2) (a)|
|Slot n<br>Sta. No.<br>Link scan time<br>Data link status<br>Error status<br> button<br>Details|Link scan time|Displays current link scan time of the CC-Link module. (In increments of ms)|
|Slot n<br>Sta. No.<br>Link scan time<br>Data link status<br>Error status<br> button<br>Details|Data link status|Displays data link status of the CC-Link module. (<br> Page 5-3, Section 5.2 (2) (b))|
|Slot n<br>Sta. No.<br>Link scan time<br>Data link status<br>Error status<br> button<br>Details|Error status|Displays error status of the CC-Link module. (<br> Page 5-4, Section 5.2 (2) (c))|
|Slot n<br>Sta. No.<br>Link scan time<br>Data link status<br>Error status<br> button<br>Details|button<br>Details|Opens the Detailed module information screen. (<br> Page 5-4, Section 5.2 (3))<br>This button is disabled during monitoring.|

(a) Operation mode

The following indicates details of the Operation mode.

**Table 5.3 Details of Operation mode**

|Display|Description|
|---|---|
|No display|Cyclic transmission data size has not been increased.<br>Remote net(Ver.1 mode)|
|(Additional mode)|Both the CC-link module supporting/not supporting the cyclic<br>transmission data size increase exist.<br>Remote net(Add. mode)|
|(Ver.2 mode)|Cyclic transmission data size has been increased.<br>Remote net(Ver.2 mode)|

(b) Data link status

The following indicates details of the Data link status.

**Table 5.4 Details of Data link status**

|Display|Description|
|---|---|
|In data link|Data link is being performed.|
|Suspended data link|Data link is suspended.|
|Initial status|In initial status (before parameter update)|
|Waiting for receiving parameters|Parameters have not been received.|
|Disconnecting (no request polling)|Disconnected from data link network due to no request from the<br>master station.|
|Disconnecting (Link error)|Disconnected from data link network due to a line error.|
|Disconnecting (Other)|Disconnected from data link network due to any other factor.|
|Performing line test|Line test is in process.|
|Performing parameter setting test|Parameter setting test is in process from the master station.|
|Performing auto-return|Processing for automatically returning to data link network is<br>being performed.|
|Resetting|CC-Link module is being reset.|

##### 5 - 3 5.2 Module Information Tab

<!-- page: 117 -->
**CC-LINK UTILITY**
# 5

(c) Error status

The following indicates details of the Error status.

**Table 5.5 Details of error status**

|Display|Description|
|---|---|
|Normal|Normal status.|
|Transport error|Transmission channel error was detected.|
|Parameter error|Parameter error was detected.|
|CRC error|CRC error was detected.|
|Timeout error|Timeout error was detected.|
|Abort error|CC-Link module (gate array) error was detected.|
|Setting error|Setting error was detected.|
|Other error|Any other error was detected.<br>Refer to the manual for the CC-Link module and troubleshoot the<br>problem.|

**(3)** **Detailed module information screen**

Detailed information of the CC-Link module are displayed on this screen.

**Figure 5.2 Detailed module information screen**

**Table 5.6 Description of Detailed module information screen**

|Item|Description||
|---|---|---|
|Start I/O No., Channel No., Sta. No.|Displays detailed information of the CC-Link module. (|Page 5-2, Section 5.2 (2))|
|Mode switch status|Displays the mode switch status of the CC-Link module. (<br> Page 5-5, Section 5.2 (3) (a))||
|Data link status|Displays data link status of the CC-Link module. (<br> Page 5-3, Section 5.2 (2) (b))||
|Error status|Displays error status of the CC-Link module. (<br> Page 5-4, Section 5.2 (2) (c))||
|Model name|Displays the model name of the CC-Link module.||
|Product information|Displays the product information (serial No. and function version) of the CC-Link module.||
|Link scan time (ms)|Displays the maximum, minimum, and current scan time of the CC-Link module. (In increments of<br>ms)||
|button<br>OK|Closes the Detailed module information screen.||
|button<br>Save SB/SW|Saves the link special relay (SB) and link special register (SW) data of the CC-Link module into a<br>CSV format file. (<br> Page 5-5, Section 5.2 (4))||

The information displayed on the Detailed module information screen is based on
the setting when the screen was opened.
To update the information, close and reopen the Detailed module information
screen.

##### 5.2 Module Information Tab 5 - 4

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 118 -->
**CC-LINK UTILITY**
# 5

(a) Mode switch status

The following indicates details of the Mode switch states.

**Table 5.7 Details of Mode switch states**

|Display|Transmission<br>speed|Mode|
|---|---|---|
|0: 156kbps (Online)|156Kbps|Online|
|1: 625kbps (Online)|625Kbps||
|2: 2.5Mbps (Online)|2.5Mbps||
|3: 5Mbps (Online)|5Mbps||
|4: 10Mbps (Online)|10Mbps||
|5: 156kbps (Line test<br>)|156Kbps|Line test<br>When <br> =1, station No. is 0.<br>When =2, station No. is 1 to 64.|
|6: 625kbps (Line test<br>)|625Kbps||
|7: 2.5Mbps (Line test<br>)|2.5Mbps||
|8: 5Mbps (Line test<br>)|5Mbps||
|9: 10Mbps (Line test<br>)|10Mbps||
|A: 156kbps (Hardware test)|156Kbps|Hardware test|
|B: 625kbps (Hardware test)|625Kbps||
|C: 2.5Mbps (Hardware test)|2.5Mbps||
|D: 5Mbps (Hardware test)|5Mbps||
|E: 10Mbps (Hardware test)|10Mbps||
|F: Not available|||

**(4)** **Specifications of the SB/SW save file**

A file format can be selected in "Save as" on the following screen.

**Figure 5.3 Save As screen**

To use the text data of the SB/SW save file in a user program etc., select "SBSWSave
File(*.csv)" when saving.

To use them on Microsoft [® ] Excel etc., select "SBSWSave File[Form2](*.csv)" when
saving.

When "SBSWSave File(*.csv)" is selected When "SBSWSave File[Form2](*.csv)" is selected

**Figure 5.4 Examples of SB/SW save files**

The folder of the SB/SW save file is stored in "C:\MELSEC\CCPU\Param" by
default. (When SW3PVC-CCPU has been installed in "C:\MELSEC").

##### 5 - 5 5.2 Module Information Tab

<!-- page: 119 -->
**CC-LINK UTILITY**
# 5

###### 5.3 Other Station Monitoring Tab

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

This tab displays the line states of other stations (CC-Link network stations).

**(1)** **Precautions for the Other station monitoring tab**

(a) Monitoring status

Monitoring is stopped while CC-Link utility is being started.

To start monitoring, click the Start monitoring button.

(b) When a utility communication error has occurred

When a utility communication error has occurred during connection, click the

Start monitoring button or set the connection target again in the Connection

settings so that the communication can be restarted.

(c) During reset

Communications are not available the C Controller module is reset. Start
communications after the reset is complete.

**(2)** **Other station monitoring tab**

**Figure 5.5 Other station monitoring**

**Table 5.8 Description of the Other station monitoring tab**

Module information Other station monitoring Online operation Parameter settings Target settings Test

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|Target module<br>Start I/O No.<br>Own station information<br> button<br>No.<br>View all stations||Select the module to monitor as other station monitoring.<br>(Default: "Slot 1", Setting range: "Slot 1" to "Slot 8")|
|Target module<br>Start I/O No.<br>Own station information<br> button<br>No.<br>View all stations|Start I/O No.|Displays the start I/O No. of the CC-Link module selected in "Target module".<br>|
|Target module<br>Start I/O No.<br>Own station information<br> button<br>No.<br>View all stations|Own station information|Displays the station No., station type, and operation mode.<br>For details of operation mode, refer to the following.<br> Page 5-3, Section 5.2 (2) (a)|
|Target module<br>Start I/O No.<br>Own station information<br> button<br>No.<br>View all stations|button<br>View all stations|Opens the View all stations screen. (<br> Page 5-8, Section 5.3 (3))|
|Target module<br>Start I/O No.<br>Own station information<br> button<br>No.<br>View all stations|No.|<br>Displays the connection number.|

##### 5.3 Other Station Monitoring Tab 5 - 6

<!-- page: 120 -->
5 - 7
5.3 Other Station Monitoring Tab

5
CC-LINK UTILITY
(a) States
Details of states are given below.
Table 5.8 Description of the Other station monitoring tab (continued)
Item
Description
Target module
Sta. No.
Displays the station No.
Reserved station information
Displays the reserved station.
Error invalid station information
Displays the error invalid station.
Station type
Displays the error invalid station.
Occupied number
Displays the number of occupied stations.
Status
Displays the status of each station module. (
 Page 5-7, Section 5.3 (2) (a))
Transient error
Displays the transient error of each module.
Expanded cyclic setting
Displays the expanded cyclic setting.
This item are not displayed when the status of the target module is "Remote net(Ver.1 mode).
Remote station points
Displays the number of remote station points.
This item are not displayed when the status of the target module is "Remote net(Ver.1 mode).
, or
 button
Starts or stops monitoring the CC-Link module.
"*" flashes in the upper right of the button during monitoring.
These buttons are disabled in the offline status.
Table 5.9 Details of states
Display
Description
Normal
Normal
Temporary error invalidity status Temporary error is invalid.
Data link error
Link status is in error.
WDT error
Watchdog timer error has occurred.
Blown fuse confirmation error
There is a station that has a fuse blow.
Station No. duplication
Station number is duplicated.
Switch changing
Switch setting was changed.
Module information
Other station monitoring
Online operation
Parameter settings
Target settings
Test
Start monitoring
Stop monitoring

<!-- page: 121 -->
**CC-LINK UTILITY**
# 5

**(3)** **View all stations screen**

The following indicates communication states of other stations.

**Figure 5.6 View all stations screen**

**Table 5.10 Description of View all stations screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Status of each station|Communication status of each station is coded in color as follows.<br>  White: Normal communication<br>  Red: Error station<br>  Green: Error invalid station<br>  Blue: Reserved station<br>  Yellow: Temporary error invalid station<br>The information displayed on the screen is based on the communication status when the<br>screen was opened.<br>Any changes on the communication status after opening the screen does not take effect to the<br>display.|
|button<br>OK|Closes the View all stations screen.|

##### 5.3 Other Station Monitoring Tab 5 - 8

<!-- page: 122 -->
**CC-LINK UTILITY**
# 5

###### 5.4 Online Operation Tab

The CC-Link parameters can be read, written, or verified from this tab.

**(1)** **Precautions for the Online operation tab**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is completes.

(c) The drive to which parameters are written

When writing parameters from each of the utilities to the following C Controller
module, write them to the same drive.

                       - Q12DCCPU-V whose serial No. (first five digits) is "12042" or later
If the parameters are written to different drives, those of the drive, which include C
Controller setting parameters, will take effect.

**(2)** **Online operation tab**

**Figure 5.7 Online operation tab**

**Table 5.11 Description of Online operation tab**

Module information Other station monitoring Online operation Parameter settings Target settings Test

|Item|Description|
|---|---|
|Target drive|Set a target drive for reading, writing, or verifying parameters.*1<br>This setting is not available for the Q06CCPU-V(-B).<br>(Default: Parameter boot drive)|
|Read parameters<br> button<br>Read|Reads out the CC-Link parameter from the C Controller module.|

- 1 For the drives to which parameters can be written (user memory), refer to the C Controller Module

User's Manual (Hardware Design, Function Explanation).

(To the next page)

##### 5 - 9 5.4 Online Operation Tab

<!-- page: 123 -->
5
CC-LINK UTILITY
5.4 Online Operation Tab

5 - 10
1
OVERVIEW
2
INSTALLATION AND
UNINSTALLATION OF
SOFTWARE PACKAGE
3
COMMON UTILITY
OPERATIONS
4
C CONTROLLER
SETTING UTILITY
5
CC-LINK UTILITY
6
MELSECNET/H UTILITY
7
CC IE CONTROL UTILITY
8
DEVICE MONITORING
UTILITY
Remark
To read, write, or verify parameters, connect the C Controller module and the
development environment (personal computer) online.
Table 5.11 Description of Online operation tab (continued)
Item
Description
Write parameters
 button
Writes the CC-Link parameter to the C Controller module.
The written parameters take effect when the C Controller module is powered off and then on or is
reset.
Parameters can be written only when "Write authority" is selected in Connection settings. If "Write
authority" is not selected, select it in the Connection settings screen before writing parameters.
(
 Page 3-5, Section 3.5)
Verify parameters
 button
Verifies the CC-Link parameters set in the C Controller module and in CC-Link utility.
The verification result is displayed in a message box.
Module information
Other station monitoring
Online operation
Parameter settings
Target settings
Test
Write
Verify

<!-- page: 124 -->
**CC-LINK UTILITY**
# 5

###### 5.5 Parameter Settings Tab

Set the CC-Link module parameter in the Parameter settings tab.

**(1)** **Parameter settings tab**

**Figure 5.8 Parameter settings tab**

**Table 5.12 Description of Parameter settings tab**

Module information Other station monitoring Online operation Parameter settings Target settings Test

|Item|Description|
|---|---|
|Number of modules|Set the number of CC-Link modules that are to be controlled by the C Controller module.<br>Selecting "(Blank)" means no setting (Setting cleared).<br>(Default: "(Blank)")|
|Target module|Select a module to configure. (Default: 1)<br>The numbers for this item will be automatically rearranged in ascending order of start I/O numbers<br>when saving the parameter setting file or when switching the tab.|
|Start I/O No.|Set a start I/O No. of a CC-Link IE Controller Network module.<br>(Setting range: 0 to FE0H (The set value must be unique, and not duplicated with the one for<br>another CC-Link IE Controller Network module.))|
|Channel No.|Set a channel No. of a CC-Link IE Controller Network module.<br>The set value is used to open the channel from Device monitoring utility or a user program<br>(MELSEC data link functions).<br>For the Q06CCPU-V-B, this setting is not available.<br>Channel No. must be unique, and not duplicated with the one for another CC-Link IE Controller<br>Network module.|
|button<br>Default|Sets the parameters for Operation settings and Station information settings back to default.|
|button<br>Check|Checks for any setting error.|

(To the next page)

##### 5 - 11 5.5 Parameter Settings Tab

<!-- page: 125 -->
**CC-LINK UTILITY**
# 5

**Table 5.12 Description of Parameter settings tab (continued)**

Module information Other station monitoring Online operation Parameter settings Target settings Test

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|Operation settings<br>Type<br>Mode<br>Expanded cyclic setting<br>Error event: input data status<br>CPU stop: data link status<br>Occupied number<br> button<br>Other settings||Set the operation mode of the CC-Link module.|
|Operation settings<br>Type<br>Mode<br>Expanded cyclic setting<br>Error event: input data status<br>CPU stop: data link status<br>Occupied number<br> button<br>Other settings|Type|Select a type of the CC-Link module.<br>(Default: "Master station")|
|Operation settings<br>Type<br>Mode<br>Expanded cyclic setting<br>Error event: input data status<br>CPU stop: data link status<br>Occupied number<br> button<br>Other settings|Mode|Select a mode of the CC-Link module.<br>(Default: "Remote net(Ver.1 mode"))|
|Operation settings<br>Type<br>Mode<br>Expanded cyclic setting<br>Error event: input data status<br>CPU stop: data link status<br>Occupied number<br> button<br>Other settings|Expanded cyclic setting|Select the expanded cyclic setting of the CC-Link module.<br>This setting is available only when "Local station" is set in "Type" and other than "Remote net(Ver.1<br>mode)" is specified in "Mode".<br>(Default: "Single")|
|Operation settings<br>Type<br>Mode<br>Expanded cyclic setting<br>Error event: input data status<br>CPU stop: data link status<br>Occupied number<br> button<br>Other settings|Error event: input data status|Set how the input data be handled in the event of data link error.<br>(Default: "Clear")|
|Operation settings<br>Type<br>Mode<br>Expanded cyclic setting<br>Error event: input data status<br>CPU stop: data link status<br>Occupied number<br> button<br>Other settings|CPU stop: data link status|Set how the link data to be handled in the event of CPU stop.<br>This setting is available for the J61BT11N.<br>For the QJ61BT11, the "Refresh" is applied regardless of the setting on this tab.<br>(Default: "Refresh")|
|Operation settings<br>Type<br>Mode<br>Expanded cyclic setting<br>Error event: input data status<br>CPU stop: data link status<br>Occupied number<br> button<br>Other settings|Occupied number|Set the number of occupied stations of the CC-Link module (local station).<br>This setting is available only when "Local station" is set in "Type".<br>(Default: "Exclusive station 1")|
|Operation settings<br>Type<br>Mode<br>Expanded cyclic setting<br>Error event: input data status<br>CPU stop: data link status<br>Occupied number<br> button<br>Other settings|button<br>Other settings|Opens the "Other settings" screen. (<br> Page 5-14, Section 5.5 (2))|
|Station information settings<br>All connect count<br>Station Type<br>Expanded cyclic setting<br>Occupied number<br>Remote station points||Set the total of connected modules and each CC-Link module station information.<br>This setting is available only when "Master station" is set in "Type", and any of the following is set in<br>"Mode".<br>•Remote net(Ver.1 mode)<br>•Remote net(Ver.2 mode)<br>•Remote net(Add. mode)|
|Station information settings<br>All connect count<br>Station Type<br>Expanded cyclic setting<br>Occupied number<br>Remote station points|All connect count|Set the number of modules that are to be connected to the CC-Link module.<br>(Default: 64)|
|Station information settings<br>All connect count<br>Station Type<br>Expanded cyclic setting<br>Occupied number<br>Remote station points|Station Type|Select a type of the station.<br>Default values are given below.<br>•When "Remote net(Ver.1 mode)" is set in "Mode": "Remote I/O station"<br>•When "Remote net(Ver.2 mode)" or "Remote net(Add. mode)" is set in "Mode": "Ver.1 Remote I/O<br>station"|
|Station information settings<br>All connect count<br>Station Type<br>Expanded cyclic setting<br>Occupied number<br>Remote station points|Expanded cyclic setting|Select a expanded cyclic points of the CC-Link module.<br>(Default: "Single")<br>This setting is available only when the following conditions are satisfied.<br>•When "Remote net(Ver.2 mode)" or "Remote net(Add. mode)" is set in "Mode".<br>•When "Ver.2 Remote device station" or "Ver.2 Intelligent device station" is set in "Type".|
|Station information settings<br>All connect count<br>Station Type<br>Expanded cyclic setting<br>Occupied number<br>Remote station points|Occupied number|Select the number of occupied stations.<br>(Default: "Exclusive station 1")|
|Station information settings<br>All connect count<br>Station Type<br>Expanded cyclic setting<br>Occupied number<br>Remote station points|Remote station points|Select the points of remote station.<br>This setting is available only when "Remote net(Ver.2 mode)" is set in "Mode".<br>For defaults and setting range, refer to the CC-Link System Master/Local Module User's Manual.|

(To the next page)

##### 5.5 Parameter Settings Tab 5 - 12

<!-- page: 126 -->
5 - 13
5.5 Parameter Settings Tab

5
CC-LINK UTILITY
Table 5.12 Description of Parameter settings tab (continued)
Item
Description
Station information settings
Reserve/invalid station select
Set the CC-Link module as a reserved or invalid station.
(Default: "No setting")
Intelligent buffer select (word)
This setting is available when any of the following is set in "Type".
•Intelligent device station
•Ver.1 Intelligent device station
•Ver.2 Intelligent device station
Send
Specify the send area. (In increments of words)
(Default: 64, Setting range: 0, 64 to 4096)
Receive
Specify the receive area. (In increments of words)
(Default: 64, Setting range: 0, 64 to 4096)
Automatic
Specify the automatic update area. (In increments of words)
(Default: 128, Setting range: 0, 128 to 4096)
 button
Clears parameters set in "Station information setting" and set defeat values instead.
Module information
Other station monitoring
Online operation
Parameter settings
Target settings
Test
Clear

<!-- page: 127 -->
**CC-LINK UTILITY**
# 5

**(2)** **Other settings screen**

**Figure 5.9 Other settings screen**

**Table 5.13 Description of Other settings screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Retry count*1|Set the number of retries in the case of a communication error (transient transmission error<br>occurrence)<br>(Default: 3, Setting range: 1 to 7)|
|Auto return station count*1|Set the number of modules that can be automatically reconnected in one link scan.<br>(Default: 1, Setting range: 1 to 10)|
|Standby master station No.*1|Set a station No. of the standby master station.<br>(Default: 0 (no setting), Setting range: 0 to 64)|
|CPU down: data link status*1|Set the data link status when an error occurs in the C Controller module.<br>(Default: "Stop")|
|Delay information setting*1|Set "0".|
|Block data assurance per station|Set whether to use the block data assurance per station function.<br>(Default: unchecked (not use))|
|button<br>Set|Applies the settings and closes the Other settings screen.|
|button<br>Cancel|Closes the Other settings screen without applying the settings.|

                 - 1 This setting is available when "Master station" is set in "Type", and any of the following is set in

"Mode".

•Remote net(Ver.1 mode)

•Remote net(Ver.2 mode)

•Remote net(Add mode)

##### 5.5 Parameter Settings Tab 5 - 14

<!-- page: 128 -->
**CC-LINK UTILITY**
# 5

###### 5.6 Target Settings Tab

A logical station No. is set from the Target settings tab.
The logical station No. is used, when a target station is a multiple CPU system, to access
a programmable controller CPU other than the control CPU of the target station.
Note that the accesses indicated below does not require the logical station No. settings.

Page 5-17, "5.6 (4) Access that does not require a logical station No. setting"

**(1)** **Precaution for the Target settings tab**

Set a programmable controller CPU in "Target CPU"

**(2)** **Target settings tab**

**Figure 5.10 Target settings tab**

**Table 5.14 Description of Target settings tab**

Module information Other station monitoring Online operation Parameter settings Target settings Test

|Item||Description|
|---|---|---|
|Target module||Select a module to configure.<br>(Default: "Slot 1")|
|Logical sta. No.<br>Sta. No.<br>Target CPU<br> button<br>Set||Specify a logical station No. for the module selected in "Target module".<br>(Default: 65, Setting range: 65 to 239)<br>The logical sta. No. is a logical number to be specified as "Sta. No." in Device monitoring utility and<br>a user program (MELSEC data link function).|
|Logical sta. No.<br>Sta. No.<br>Target CPU<br> button<br>Set|Sta. No.|Select a station No. of the CC-Link module controlled by a multiple CPU system.<br>(Default: 0, Setting range: 0 to 63)|
|Logical sta. No.<br>Sta. No.<br>Target CPU<br> button<br>Set|Target CPU|Select a CPU of the access target (CPU No. in a multiple CPU system).<br>(Default: 1, Setting range: 1 to 4)|
|Logical sta. No.<br>Sta. No.<br>Target CPU<br> button<br>Set|button<br>Set|<br>Enters the added and changed data (Logical sta. No., Sta. No., and Target CPU) to the Target list.|

##### 5 - 15 5.6 Target Settings Tab

<!-- page: 129 -->
**CC-LINK UTILITY**
# 5

**Table 5.14 Description of Target settings tab (continued)**

Module information Other station monitoring Online operation Parameter settings Target settings Test

##### **1** **2**

**(3)** **Access example**

When the settings in the following tab are applied in the below system, a CC-Link
module controlled by the C Controller module can access CPU No.4 via another CCLink module (whose control CPU is CPU No.2) by using the logical station No. "65".
The access is also available by opening channel No.81 and setting 65 for the station
No. in Device monitoring utility or a user program (MELSEC data link function).

##### **3** **4** **5** **6** **7** **8**

C Controller
module

**Figure 5.11 System configuration example**

   - 1 When CPU No.4 cannot configure a multiple CPU system, access to CPU No. 4 is not available by

using a logical station No.

The following indicates the Target settings for the above access example.

**Figure 5.12 Target settings tab setting**

##### 5.6 Target Settings Tab 5 - 16

<!-- page: 130 -->
**CC-LINK UTILITY**
# 5

**(4)** **Access that does not require a logical station No. setting**

In the following access, use the station No. of a CC-Link module on other station.
The logical station No. setting is not required.

**Figure 5.13 Access that does not require a logical station No. setting**

##### 5 - 17 5.6 Target Settings Tab

<!-- page: 131 -->
**CC-LINK UTILITY**
# 5

###### 5.7 Test Tab

A network test and line test for the mounted CC-Link module can be executed from this
tab.

**(1)** **Precautions for the Test tab**

(a) Connection status for testing

The network and line test can be executed while the CC-Link module is online.
While in offline, the both tests cannot be executed.

(b) Line test

Select station(s) to be tested by selecting either "All stations (1 to 64)" or
"Selected station" as necessary and then conduct the test.

(c) When an communication error has occurred

To restart the communication, set data again in the Connection settings.

**(2)** **Test tab**

**Figure 5.14 Test tab**

**Table 5.15 Description of the Test tab**

Module information Other station monitoring Online operation Parameter settings Target settings Test

|Item||Description|
|---|---|---|
|Target module<br>Start I/O No.||Select a module for testing.<br>(Default: "1" slot)|
|Target module<br>Start I/O No.|Start I/O No.|<br>Displays the start I/O No. of the CC-Link module.|

##### 5.7 Test Tab 5 - 18

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 132 -->
**CC-LINK UTILITY**
# 5

**Table 5.15 Description of the Test tab (continued)**

Module information Other station monitoring Online operation Parameter settings Target settings Test

|Item||Description||
|---|---|---|---|
|Target module<br>Own station information<br>Test item<br> button<br>Start||||
|Target module<br>Own station information<br>Test item<br> button<br>Start|Own station information|Displays a station No., type of the station, and operation mode.<br>For details of the operation mode, refer to the following.<br> Page 5-3, Section 5.2 (2) (a)||
|Target module<br>Own station information<br>Test item<br> button<br>Start|Test item|Select the test to conduct.||
|Target module<br>Own station information<br>Test item<br> button<br>Start|Test item|**Display**|**Description**|
|Target module<br>Own station information<br>Test item<br> button<br>Start|Test item|Line test|Tests the connected station for connectivity with a data link.<br>(Selectable for the Master station only)|
|Target module<br>Own station information<br>Test item<br> button<br>Start|Test item|Network test|Tests a data link start and stop.|
|Target module<br>Own station information<br>Test item<br> button<br>Start|button<br>Start|Conduct a test selected in the above "Test item".<br>Line test........... <br> Page 5-19, Section 5.7 (3) (a)<br>Network test.... <br> Page 5-20, Section 5.7 (3) (b)||

**(3)** **Testing procedure**

(a) Line test

The line test can be conducted only when the data link status of the CC-Link

When the line test for "All stations (1 to 64)" resulted in error, which indicates
possible error station, conduct the line test again selecting "Selected station".

1) Setting

Select the target station of the line test and click the OK button to start the
test.

**Figure 5.15 Line test screen**

2) Results

For "All stations (1 to 64)" For "Selected station"

**Figure 5.16 Result screen**

For details of error codes, refer to Help of the bus interface function.

##### 5 - 19 5.7 Test Tab

<!-- page: 133 -->
**CC-LINK UTILITY**
# 5

(b) Network test

The network test can be conducted only when the data link status of the CC-Link

1) Setting

Select whether to start or stop a data link and then click the OK button to start
the test.

**Figure 5.17 Network test screen**

2) Result
The test result is displayed on the following screen.

**Figure 5.18 Network test result screen**

For details of error codes, refer to Help of the bus interface function.

##### 5.7 Test Tab 5 - 20

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 134 -->
**CC-LINK UTILITY**
# 5

###### 5.8 System Menu

**(1)** **System menu**

System menu in CC-Link utility can be accessed either in the following four way for
operation.

                    - Right-click on the title bar.

                    - Click the ( ) icon on the title bar.

                    - Press the [Alt] key and then the [ ] key.

                    - Right-click the icon ( ) on the task bar while pressing the [Shift] key.

**Figure 5.19 System menu**

**Table 5.16 Description of System menu**

|Item|Description|
|---|---|
|Move, Minimize, Close|Refer to manuals for Microsoft® Windows®.|
|Specify CPU type|Specifies a C Controller module to which parameters are set or to be monitored. (<br> Page 3-4,<br>Section 3.4)<br>This item is disabled during monitoring.|
|C Controller setting utility|Starts C Controller setting utility. (<br> Page 4-1, CHAPTER 4)<br>When CC-Link utility is connected online, this utility is started with the same connection target<br>connected.|
|Device monitoring utility|Starts Device monitoring utility. (<br> Page 8-1, CHAPTER 8)<br>When CC-Link utility is connected online, this utility is started with the same connection target<br>connected.<br>For the Q06CCPU-V-B, this utility cannot be used.|
|Version information|Opens the Version information screen. (<br> Page 5-22, Section 5.8 (2))|

##### 5 - 21 5.8 System Menu

<!-- page: 135 -->
**CC-LINK UTILITY**
# 5

**(2)** **Version information screen**

Version information of CC-Link utility can be checked on this screen.

**Figure 5.20 Version information screen (Example: Version 3.01B)**

**Table 5.17 Description of Version information screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

##### 5.8 System Menu 5 - 22

<!-- page: 136 -->
**CC-LINK UTILITY**
# 5

###### 5.9 Precautions

**(1)** **Parameter details**

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

For details of respective parameters, refer to CC-Link System Master/Local Module
User's Manual.

**(2)** **Simultaneous use of utilities**

Up to eight CC-Link setting utilities can be used simultaneously.

**(3)** **Written parameters**

Parameters written to the C Controller module take effect when the C Controller is
powered off and then on or is reset.

**(4)** **Tabs available to operate offline**

When CC-Link utility connection is offline, data can be set only in the Parameter
settings tab and the Target settings tab.
For the Q06CCPU-V-B, only parameters shown in the Target settings tab can be set.

**(5)** **Terminating Microsoft** [® ] **Windows** [®]

Do not terminate Microsoft [® ] Windows [®] while CC-Link utility is running.

Terminate CC-Link utility first and then Microsoft [® ] Windows [®] .

**(6)** **Connection during script file processing**

Connection from utility to a C Controller module may not be available during
processing a script file (while the RUN LED is flashing).
If the RUN LED remains flashing, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation) and troubleshoot the problem.

**(7)** **Time required for connection from each utility to the C Controller**

**module**
The following time is required for the C Controller module to connect to each utility
after power-on or reset.

                    - When executing a script file, "STARTUP.CMD":

Upon completion of the RUN LED flashing.
                    - When not executing a script file, "STARTUP.CMD":

Fifteen (15) seconds after completion of start or reset
Do not attempt a connection before the above time has elapsed after completion of
power-on or reset.
Changing "Priority" to a larger value in the Option tab of C Controller setting utility
increases the time after which the C Controller module can be connected.

##### 5 - 23 5.9 Precautions

<!-- page: 137 -->
**MELSECNET/H UTILITY**
# 6

#### CHAPTER 6 MELSECNET/H UTILITY

###### 6.1 MELSECNET/H Utility Function List

**Table 6.1 MELSECNET/H Utility function list**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|Availability|||Reference<br>page|
|---|---|---|---|---|---|
|**Item**|**Description**|**Q12DCCPU**<br>**-V**|**Q06CCPU**<br>**-V**|**Q06CCPU**<br>**-V-B**||
|Specify CPU type|Specifies a C Controller module to which parameters are set<br>or to be monitored.||||Page 3-4|
|Connection settings|Sets parameters to a C Controller module which is to be<br>connected with this utility.||||Page 3-5|
|Parameter setting file<br>saving/loading|Saves parameters set in MELSECNET/H utility into a file or<br>loads the file.||||Page 3-14|
|Module information|Displays information of the MELSECNET/H (host station)<br>controlled by the connected C Controller module.||||Page 6-2|
|Error history<br>monitoring|Displays the history of errors that occurred in the<br>MELSECNET/H module.||||Page 6-9|
|Other station<br>monitoring|Displays line states of other stations (MELSECNET/H network<br>stations).||||Page 6-14|
|Online operation|Reads, writes, verifies the MELSECNET/H parameter.||||Page 6-25|
|Parameter settings|Sets parameters for the MELSECNET/H modules.||||Page 6-27|
|Target settings|Sets a logical station number for access to a CPU module in a<br>multiple CPU system where a MELSECNET/H module is<br>mounted.||||Page 6-39|

: Available, : Available but partially restricted, : N/A

##### 6.1 MELSECNET/H Utility Function List 6 - 1

<!-- page: 138 -->
**MELSECNET/H UTILITY**
# 6

###### 6.2 Module Information Tab

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

The Module information tab displays information of the MELSECNET/H module (host
station) controlled by the connected C Controller module.

**(1)** **Precautions for the Module information tab**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, click the

Start monitoring button or set the connection target again in the Connection

settings so that the communication can be restarted.

(b) During reset

Communications are not available while the C Controller module is being reset.
Start communication after the reset is complete.

**(2)** **Module information tab**

**Figure 6.1 Module information tab**

**Table 6.2 Description of the Module information tab**

|Item||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|
|Link device refresh time<br>Max.<br>Min.||Displays total link device refresh time required to refresh the<br>MELSECNET/H and CC-Link IE Controller Network controlled by the C<br>Controller module (host CPU). (In increments of ms)|||
|Link device refresh time<br>Max.<br>Min.|Max.|Displays the maximum total link device refresh time in the past record.<br>"-" appears when Link device refresh cycle(<br> Page 6-27, Section<br>6.6) is 0ms.|||
|Link device refresh time<br>Max.<br>Min.|Min.|Displays the minimum total link device refresh time in the past record.<br>"-" appears when Link device refresh cycle(<br> Page 6-27, Section<br>6.6) is 0ms.|||

##### 6 - 2 6.2 Module Information Tab

<!-- page: 139 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.2 Description of the Module information tab (continued)**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|
|Link device refresh time<br>Current|||||
|Link device refresh time<br>Current|Current|Displays current total link device refresh time.<br>"-" appears when Link device refresh cycle (<br> Page 6-27, Section<br>6.6) is 0ms.|||
|or<br> button<br>Start monitoring<br>Stop monitoring||Starts or stops monitoring of the MELSECNET/H module.<br>"*" flashes in the upper right of the button during monitoring.<br>These buttons are disabled in the offline status.|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details||Displays information of the CC-Link module.<br>The information is displayed in ascending order of start I/O No.|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|Start I/O No.|Displays the start I/O No. of the MELSECNET/H module.|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|Channel No.|Displays the channel No. of the MELSECNET/H module.<br>"-" appears when "Channel No." has not been set. (<br> Page 6-27,<br>Section 6.6)|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|Network No.|Displays the network No. of the MELSECNET/H module.<br>"-" appears when "Network No." has not been set. (<br> Page 6-27,<br>Section 6.6)||SW0040|
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|Group No.|Displays the group No. of the MELSECNET/H module.<br>"-" appears when "Group No." has not been set. (<br> Page 6-27,<br>Section 6.6)||SW0041|
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|Sta. No.|Displays the station No. of the MELSECNET/H module.||SW0042|
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|Type|Displays the type of the MELSECNET/H module.|SB0044||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|Status|Displays the communication status of the MELSECNET/H module.<br>(<br> Page 6-3, Section 6.2 (2) (a))||SW0047|
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|Link scan time|Displays the scan time of the MELSECNET/H module.<br>(In increments of ms)|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Details|button<br>Details|Opens the Module information tab. (<br> Page 6-4, Section 6.2 (3))<br>This button is disabled during monitoring.|||

(a) Communication status

Details of communication states are given below.

**Table 6.3 Details of communication states**

|Display|Description|
|---|---|
|In data link|Data link is being performed.|
|Suspend data link (Other)|Cyclic transmission was stopped from the other<br>station.|
|Suspend data link (Hostself)|Cyclic transmission was stopped by the host station.|
|Baton pass (No area)|No B/W transmission assignment to the host station.|
|Baton pass (Parameter Halt)|An error has detected in any of the host station<br>parameter.|
|Baton pass (No Receive)|Common parameters have not been received.|
|Disconnecting (no baton)|Station No. duplication, or cable not connected.|
|Disconnecting (Link error)|Cable not connected.|
|Testing|Online or offline test is being conducted.|
|Resetting|Hardware error.|

##### 6.2 Module Information Tab 6 - 3

<!-- page: 140 -->
**MELSECNET/H UTILITY**
# 6

**(3)** **Detailed module information screen.**

Detailed information of the MELSECNET/H module are displayed on this screen.

**Figure 6.2 Detailed module information screen**

**Table 6.4 Description of the Detailed module information screen**

|Item||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|
|Model name||Displays the model name of the MELSECNET/H module.|||
|Product information||Displays the product information (serial No. and version) of the<br>MELSECNET/H module.|||
|button<br>OK||Closes the Detailed module information screen.|||
|button<br>Save SB/SW||Saves the link special relay (SB) and link special register (SW)<br>information of the MELSECNET/H module into a CSV format file.<br>(<br> Page 6-8, Section 6.2 (4))|||
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta. No.<br>Network<br>Type||Displays the own station information of the MELSECNET/H module.|||
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta. No.<br>Network<br>Type|Start I/O No.|Displays the start I/O No. of the own station.|||
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta. No.<br>Network<br>Type|Network No.|Displays the network to of the own station.||SW0040|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta. No.<br>Network<br>Type|Group No.|Displays the group No. of the own station.||SW0041|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta. No.<br>Network<br>Type|Sta. No.|Displays the station No. of the own station.||SW0042|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta. No.<br>Network<br>Type|Network|Displays the network to which the MELSECNET/H module is<br>connected.|SB0057,<br>SB005A|SW0046|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta. No.<br>Network<br>Type|Type|Displays the type of the own station.|SB0044||

##### 6 - 4 6.2 Module Information Tab

(To the next page)

<!-- page: 141 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.4 Description of the Detailed module information screen (continued)**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|---|
|Own station information<br>Parameter setting<br>Reserved station setting<br>Transmission mode<br>Duplex transmission<br>setting<br>Duplex transmission<br>status<br>Transmission speed|||Displays operation setting status of the own station.|||
|Own station information<br>Parameter setting<br>Reserved station setting<br>Transmission mode<br>Duplex transmission<br>setting<br>Duplex transmission<br>status<br>Transmission speed|Parameter setting||Displays the parameter setting status of the host station with any of the<br>following.<br>•Common parameter<br>•Common + Specific parameter<br>•Default parameter<br>•Default + Specific|SB0054|SW0054|
|Own station information<br>Parameter setting<br>Reserved station setting<br>Transmission mode<br>Duplex transmission<br>setting<br>Duplex transmission<br>status<br>Transmission speed|Reserved station setting||Displays whether a reserved station exists in the network.|SB0064||
|Own station information<br>Parameter setting<br>Reserved station setting<br>Transmission mode<br>Duplex transmission<br>setting<br>Duplex transmission<br>status<br>Transmission speed|Transmission mode||Displays the transmission mode of the own station. (Display: "Normal<br>mode", "Constant scan XX ms" (XX represents the constant link scan<br>setting time))||SW0068|
|Own station information<br>Parameter setting<br>Reserved station setting<br>Transmission mode<br>Duplex transmission<br>setting<br>Duplex transmission<br>status<br>Transmission speed|Duplex transmission<br>setting||Displays the multiplex transmission setting of the own station.<br>"-" is displayed in the case of a coaxial bus system.<br>(Display: "Normal transmission", "Multiplex transmission")|SB0069||
|Own station information<br>Parameter setting<br>Reserved station setting<br>Transmission mode<br>Duplex transmission<br>setting<br>Duplex transmission<br>status<br>Transmission speed|Duplex transmission<br>status||Displays the multiplex transmission status of the own station.<br>"-" is displayed in the case of a coaxial bus system.<br>(Display: "Normal transmission", "Multiplex transmission", "-")|SB006A||
|Own station information<br>Parameter setting<br>Reserved station setting<br>Transmission mode<br>Duplex transmission<br>setting<br>Duplex transmission<br>status<br>Transmission speed|Transmission speed||Displays the transmission speed of the own station. (Display: "10Mbps",<br>"25Mbps")|||
|Control station information<br>Assign control station<br>Present control station<br>Transmission information<br>Sub control station<br>transmission<br>Remote I/O station<br>number<br>Block 1<br>Block 2|||Displays the control station information of the MELSECNET/H network<br>system.|||
|Control station information<br>Assign control station<br>Present control station<br>Transmission information<br>Sub control station<br>transmission<br>Remote I/O station<br>number<br>Block 1<br>Block 2|Assign control station||Displays the specified control station in the MELSECNET/H network<br>system.<br>"0" appears when the control station is faulty.||SW0057|
|Control station information<br>Assign control station<br>Present control station<br>Transmission information<br>Sub control station<br>transmission<br>Remote I/O station<br>number<br>Block 1<br>Block 2|Present control station||Displays the current control station in the MELSECNET/H network<br>system.<br>"0" appears when the control station is faulty.||SW0056|
|Control station information<br>Assign control station<br>Present control station<br>Transmission information<br>Sub control station<br>transmission<br>Remote I/O station<br>number<br>Block 1<br>Block 2|Transmission information||Displays the transmission information of the MELSECNET/H network<br>system.<br>(Display: "Control station communication", "Sub control station<br>transmission")|SB0056||
|Control station information<br>Assign control station<br>Present control station<br>Transmission information<br>Sub control station<br>transmission<br>Remote I/O station<br>number<br>Block 1<br>Block 2|Sub control station<br>transmission||Displays the sub control station transmission status of the<br>MELSECNET/H network system.<br>(Display: "Yes", "No")|SB0058||
|Control station information<br>Assign control station<br>Present control station<br>Transmission information<br>Sub control station<br>transmission<br>Remote I/O station<br>number<br>Block 1<br>Block 2|Remote I/O station<br>number<br>Block 1<br>Block 2||Displays the station No. of the remote I/O master station for each block.|||
|Control station information<br>Assign control station<br>Present control station<br>Transmission information<br>Sub control station<br>transmission<br>Remote I/O station<br>number<br>Block 1<br>Block 2|Remote I/O station<br>number<br>Block 1<br>Block 2|Block 1|Displays the station No. of the remote I/O master station of Block 1.||SW005C|
|Control station information<br>Assign control station<br>Present control station<br>Transmission information<br>Sub control station<br>transmission<br>Remote I/O station<br>number<br>Block 1<br>Block 2|Remote I/O station<br>number<br>Block 1<br>Block 2|Block 2|Displays the station No. of the remote I/O master station of Block 2.||SW005D|

(To the next page)

##### 6.2 Module Information Tab 6 - 5

<!-- page: 142 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.4 Description of the Detailed module information screen (continued)**

|Item|||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|---|
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|||Displays the network status|||
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|Mode||Displays the operation mode of the own station.<br>(Display: "Online", "Offline", "Loop test")||SW0043|
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|F loop status<br>Loopback station||Displays the forward loop status.<br>"-" is displayed in the case of a coaxial bus system.<br>(Display: "Normal", "Loopback transmission", "Data link disable", "-")|SB0091,<br>SB0099||
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|F loop status<br>Loopback station|Loopback station|Displays the No. of the station that is performing loopback on the<br>forward loop side.<br>"-" is displayed in the case of a coaxial bus system.<br>The field goes blank when data link is not available.<br>(Display: 1 to 64, "Not performed", "-", "(blank)")||SW0099|
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|R loop status<br>Loopback station||Displays the reverse loop status.<br>"-" is displayed in the case of a coaxial bus system.<br>(Display: "Normal", "Loopback transmission", "-")|SB0095,<br>SB009A||
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|R loop status<br>Loopback station|Loopback station|Displays the No. of the station that is performing loopback on the<br>reverse loop side.<br>"-" is displayed in the case of a coaxial bus system.<br>The field goes blank when data link is not available.<br>(Display: 1 to 64, "Not performed", "-", "(blank)")||SW009A|
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|Link scan time<br>Max.<br>Min.<br>Current||Displays link scan time. (In increments of ms)|||
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|Link scan time<br>Max.<br>Min.<br>Current|Max.|Displays the maximum link scan time in the past record.<br>The field goes blank when data link is not available.||SW006B|
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|Link scan time<br>Max.<br>Min.<br>Current|Min.|Displays the minimum link scan time in the past record.<br>The field goes blank when data link is not available.||SW006C|
|Link information<br>Mode<br>F loop status<br>Loopback station<br>R loop status<br>Loopback station<br>Link scan time<br>Max.<br>Min.<br>Current|Link scan time<br>Max.<br>Min.<br>Current|Current|Displays the current link scan time.<br>The field goes blank when data link is not available.||SW006D|
|Data link information<br>Total number of link<br>stations<br>Station of maximum<br>normal transmission<br>Station of maximum data<br>link<br>Transmission status<br>Reason for transmission<br>interruption<br>Reason for transmission<br>stop|||Displays the data link status of the MELSECNET/H.|||
|Data link information<br>Total number of link<br>stations<br>Station of maximum<br>normal transmission<br>Station of maximum data<br>link<br>Transmission status<br>Reason for transmission<br>interruption<br>Reason for transmission<br>stop|Total number of link<br>stations||Displays the total number of linked stations on MELSECNET/H.||SW0059|
|Data link information<br>Total number of link<br>stations<br>Station of maximum<br>normal transmission<br>Station of maximum data<br>link<br>Transmission status<br>Reason for transmission<br>interruption<br>Reason for transmission<br>stop|Station of maximum<br>normal transmission||Displays the maximum number of stations that are communicating<br>normally.||SW005A|
|Data link information<br>Total number of link<br>stations<br>Station of maximum<br>normal transmission<br>Station of maximum data<br>link<br>Transmission status<br>Reason for transmission<br>interruption<br>Reason for transmission<br>stop|Station of maximum data<br>link||Displays the maximum number of data link stations on MELSECNET/H.||SW005B|
|Data link information<br>Total number of link<br>stations<br>Station of maximum<br>normal transmission<br>Station of maximum data<br>link<br>Transmission status<br>Reason for transmission<br>interruption<br>Reason for transmission<br>stop|Transmission status||Displays the transmission status of MELSECNET/H.<br>(<br> Page 6-3, Section 6.2 (2) (a))||SW0047|
|Data link information<br>Total number of link<br>stations<br>Station of maximum<br>normal transmission<br>Station of maximum data<br>link<br>Transmission status<br>Reason for transmission<br>interruption<br>Reason for transmission<br>stop|Reason for transmission<br>interruption||Displays the reason for transmission interruption on MELSECNET/H.<br>(<br> Page 6-7, Section 6.2 (3) (a))||SW0048|
|Data link information<br>Total number of link<br>stations<br>Station of maximum<br>normal transmission<br>Station of maximum data<br>link<br>Transmission status<br>Reason for transmission<br>interruption<br>Reason for transmission<br>stop|Reason for transmission<br>stop||Displays the reason for transmission stop on MELSECNET/H.<br>(<br> Page 6-7, Section 6.2 (3) (b))||SW0049|

The information displayed on the Detailed module information screen is based on
the information when the screen was opened.
To display the updated information, close and reopen the Detailed module
information screen.

##### 6 - 6 6.2 Module Information Tab

<!-- page: 143 -->
**MELSECNET/H UTILITY**
# 6

(a) Reason for transmission interruption

The following lists the display in Reason for transmission interruption.

**Table 6.5 Details of Reason for transmission interruption**

|Display|Description/Action|
|---|---|
|Normal<br>|Communicating normally<br>|
|Offline||
|Offline test|Offline test being conducted.|
|Initial status|Error occurred. (Error code: F101, F102, F105)|
|Shift control station|Error occurred. (Error code: F104, F106)|
|Online testing|Error occurred. (Error code: F103, F109, F10A)|
|Baton disappearance|Error occurred. (Error code: F107)|
|Baton repetition|Error occurred. (Error code: F108)|
|Same station present|Error occurred. (Error code: F10B)|
|Control Station repetition|Error occurred. (Error code: F10C)|
|Reception retry error|Error occurred. (Error code: F10E)|
|Transmission retry error|Error occurred. (Error code: F10F)|
|Timeout error|Error occurred. (Error code: F110)|
|Link error|Error occurred. (Error code: F112)|
|Disconnecting|Error occurred. (Error code: F11B)|
|No baton to own station|Error occurred. (Error code: F11F)|
|Error code: XXXX|Error (Refer to the displayed error code)|

(b) Cause of transmission stop

The following lists the description of display in the Reason for transmission stop
field on the screen.

**Table 6.6 Details of Reason for transmission stop**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Display|Description|
|---|---|
|Normal|Communicating normally|
|Stop instruction present (All)|Cyclic transmission of all stations was stopped from the own or<br>other station.|
|Stop instruction present<br>(HostSelf)|Cyclic transmission of the own station was stopped.|
|Stop instruction present<br>(Station <br>)|Cyclic transmission of the own station was stopped from the other<br>station (Station No.<br>).|
|No parameter|No parameter can be received.|
|Illegal parameter|The set parameter is invalid.|
|Connected CPU error|Medium or critical error has occurred on the CPU module in the<br>own station.|
|Suspend communication|Data link error occurred on the own station.|

##### 6.2 Module Information Tab 6 - 7

<!-- page: 144 -->
**MELSECNET/H UTILITY**
# 6

**(4)** **Specifications of the SB/SW save file**

A file format can be selected in "Save as" on the following screen.

**Figure 6.3 Save As screen**

To use the text data of the SB/SW save file in a user program, select "SBSWSave
File(*.csv)" when saving.

To use them on Microsoft [® ] Excel etc., select "SBSWSave File[Form2](*.csv)" when
saving.

When "SBSWSave File(*.csv)" is selected When "SBSWSave File[Form2](*.csv)" is selected

**Figure 6.4 Example of the SB/SW save file**

The folder of the SB/SW save file is "C:\MELSEC\CCPU\Param" by default.
(When SW3PVC-CCPU has been installed in "C:\MELSEC").

##### 6 - 8 6.2 Module Information Tab

<!-- page: 145 -->
**MELSECNET/H UTILITY**
# 6

###### 6.3 Error History Monitoring Tab

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

The Error history monitoring tab displays the historical data of loop errors, communication
errors, and transient transmission errors.

**(1)** **Precautions for the Error history monitoring tab**

(a) Number of historical data

Up to 16 loop switching or transient transmission errors are stored.
When the number of stored data reaches to 16, the next error will be stored by
deleting the oldest.
(No.1 (oldest) to No. 16 (newest))

(b) Transient transmission error

For the error codes and error types displayed in the Transient transmission errors,
refer to the Q Corresponding MELSECNET/H Network System Reference Manual
(PLC to PLC network)

**(2)** **Error history monitoring tab**

**Figure 6.5 Error history monitoring tab**

**Table 6.7 Description of the Error history monitoring tab**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|Target module|Specify a MELSECNET/H for error history monitoring.<br>(Default: 1)|||
|button<br>Clear error history|Opens the Clear error history screen. (<br> Page 6-12,<br>Section 6.3 (3))|||
|, or<br> button<br>Start monitoring<br>Stop monitoring|Starts or stops monitoring MELSECNET/H module.<br>"*" flashes in the upper right of the button during monitoring.<br>These buttons are disabled in the offline status.|||

(To the next page)

##### 6.3 Error History Monitoring Tab 6 - 9

<!-- page: 146 -->
**MELSECNET/H UTILITY**
# 6

|Table 6.7 Description of the Error history monitoring tab (continued)|||||
|---|---|---|---|---|
|Module information<br>Error history monitoring<br>Other station monitoring|||||
|**Item**||**Description**|**Corresponding**<br>**SB**|**Corresponding**<br>**SW**|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type||Displays the own station information of the MELSECNET/H<br>module.|||
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Start I/O No.|Displays the start I/O No. of the own station.|||
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Network No.|Displays the network No. of the own station.||SW0040|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Group No.|Displays the group No. of the own station.||SW0041|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Sta.No.|Displays the station No. of the own station.||SW0042|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Network|Displays the network to which the MELSECNET/H module is<br>connected.|SB0057,<br>SB005A|SW0046|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Type|Displays the type of the own station.|SB0044||
|Loop switching<br>Sta. No.<br>Factor<br>Switched status||Displays the factor of loop switching and the status after the<br>switching.<br>(For optical loop only)|||
|Loop switching<br>Sta. No.<br>Factor<br>Switched status|Sta. No.|Displays the number of the station that requested loop<br>switching or loopback.||SW00E0 to<br>SW00E7|
|Loop switching<br>Sta. No.<br>Factor<br>Switched status|Factor|Displays the factor of loop switching or loopback.||SW00D0 to<br>SW00DF|
|Loop switching<br>Sta. No.<br>Factor<br>Switched status|Switched status|Displays the data link status after loop switching.||SW00D0 to<br>SW00DF|
|Transient transmission errors<br>Err. code<br>Error type||Displays error codes for transient transmission errors that<br>occurred on the own station.<br>For details of errors, refer to the Q Corresponding<br>MELSECNET/H Network System Reference Manual (PLC to<br>PLC network).|||
|Transient transmission errors<br>Err. code<br>Error type|Err. code|Displays error codes that are reported during transient<br>transmission.||SW00F0 to<br>SW00FF|
|Transient transmission errors<br>Err. code<br>Error type|Error type|Displays types of errors that occurred during transient<br>transmission.|||

(To the next page)

##### 6 - 10 6.3 Error History Monitoring Tab

<!-- page: 147 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.7 Description of the Error history monitoring tab**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|---|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|||Displays the number of error occurrences.<br>For details of factors and corrective actions, refer to the<br>following.<br> Page 6-13, Section 6.3 (4)|||
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Loop switching||Displays the number of times that loop switching and loopback<br>has been executed.<br>"-" is displayed in the case of a coaxial bus system.||SW00CE|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Transient transmission errors||Displays the number of transient transmission errors that has<br>been occurred.||SW00EE|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Retry||Displays the number of retries (for transmission errors).||SW00C8,<br>SW00C9|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Line trouble||"-" is displayed in the case of a coaxial bus system.||SW00CC,<br>SW00CD|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Communication<br>error|UNDER|Displays the number of UNDER errors that has been occurred.||SW00B8,<br>SW00C0|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Communication<br>error|CRC|Displays the number of CRC errors that has been occurred.||SW00B9,<br>SW00C1|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Communication<br>error|OVER|Displays the number of OVER errors that has been occurred.||SW00BA,<br>SW00C2|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Communication<br>error|SHORTFRAME|Displays the number of short frame (too short data message)<br>errors that has been occurred.||SW00BB,<br>SW00C3|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Communication<br>error|ABORT|Displays the number of AB.IF errors that has been occurred.||SW00BC,<br>SW00C4|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Communication<br>error|TIMEOUT|Displays the number of timeout errors that has been occurred.||SW00BD,<br>SW00C5|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Communication<br>error|Exceeded 2KB|Displays the number of errors exceeding 2K bytes that has<br>been occurred.||SW00BE,<br>SW00C6|
|Number of error occurrences<br>Loop switching<br>Transient transmission errors<br>Retry<br>Line trouble<br>Communication<br>error<br>UNDER<br>CRC<br>OVER<br>SHORTFRAME<br>ABORT<br>TIMEOUT<br>Exceeded 2KB<br>DPLL ERROR|Communication<br>error|DPLL ERROR|Displays the number of DPLL (data not properly recognized in<br>synchronization/modulation) errors.||SW00BF,<br>SW00C7|

##### 6.3 Error History Monitoring Tab 6 - 11

<!-- page: 148 -->
**MELSECNET/H UTILITY**
# 6

**(3)** **Clear error history screen**

Clear the number of errors to 0.

**Figure 6.6 Clear error history screen**

**Table 6.8 Description of the Clear error history screen**

|Item||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|
|Clear type<br>Clear retry counter<br>Clear communication error<br>counter<br>Clear F. loop transmission error<br>Clear R. loop transmission error<br>Clear loop switching counter<br>Clear transient transmission error||Select the item(s) for clearing the number of error occurrences.|||
|Clear type<br>Clear retry counter<br>Clear communication error<br>counter<br>Clear F. loop transmission error<br>Clear R. loop transmission error<br>Clear loop switching counter<br>Clear transient transmission error|Clear retry counter|Select to clear the number of retries (link special register<br>SW00C8, SE00C9) to 0.<br>(Default: not checked (not cleared to 0))|SB0005||
|Clear type<br>Clear retry counter<br>Clear communication error<br>counter<br>Clear F. loop transmission error<br>Clear R. loop transmission error<br>Clear loop switching counter<br>Clear transient transmission error|Clear communication error<br>counter|Select to clear the number of communication errors (link<br>special register SW00B8 to SW00C7) to 0.<br>(Default: not checked (not cleared to 0))|SB0006||
|Clear type<br>Clear retry counter<br>Clear communication error<br>counter<br>Clear F. loop transmission error<br>Clear R. loop transmission error<br>Clear loop switching counter<br>Clear transient transmission error|Clear F. loop transmission error|Select to clear the number of forward loop side line errors (link<br>special register SW00CC) to 0.<br>(Default: not checked (not cleared to 0))|SB0007||
|Clear type<br>Clear retry counter<br>Clear communication error<br>counter<br>Clear F. loop transmission error<br>Clear R. loop transmission error<br>Clear loop switching counter<br>Clear transient transmission error|Clear R. loop transmission error|Select to clear the number of reverse loop side line errors (link<br>special register SW00CD) to 0.<br>(Default: not checked (not cleared to 0))|SB0008||
|Clear type<br>Clear retry counter<br>Clear communication error<br>counter<br>Clear F. loop transmission error<br>Clear R. loop transmission error<br>Clear loop switching counter<br>Clear transient transmission error|Clear loop switching counter|Select to clear the number of loop switching (link special<br>register SW00CE to SW00E7) to 0.<br>(Default: not checked (not cleared to 0))|SB0009||
|Clear type<br>Clear retry counter<br>Clear communication error<br>counter<br>Clear F. loop transmission error<br>Clear R. loop transmission error<br>Clear loop switching counter<br>Clear transient transmission error|Clear transient transmission error|Select to clear the number of transient transmission errors (link<br>special register SW00EE,SW00EF) to 0.<br>(Default: not checked (not cleared to 0))|SB000A||
|button<br>Execute||Clears the item(s) selected on this screen.<br>(Turns the corresponding SB of the selected item(s) from on to<br>off.)|||
|button<br>Exit||Closes the Clear error history screen.|||

##### 6 - 12 6.3 Error History Monitoring Tab

<!-- page: 149 -->
**MELSECNET/H UTILITY**
# 6

**(4)** **Factors and actions**

The following table shows factors and corrective actions for each error.
The information can also be checked from the following link special registers (SW) as
well as on the Error history monitoring tab.
For details of special registers (SW), refer to the Q Corresponding MELSECNET/H
Network System Reference Manual (PLC to PLC network).

**Table 6.9 Error factors and corrective actions**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Link special register|Factor|Corrective action|
|---|---|---|---|
|Loop switching|SW00CE|Station's power on/off, cable fault, noise, etc.|Page 6-13, Section 6.3 (4) (a)|
|Transient transmission<br>errors|SW00EE|Target station's power off, target station's CPU<br>failure, cable fault, noise, etc.|Check the error code of the transient<br>transmission error, and take<br>corrective actions.|
|Retry|SW00C8, SW00C9|Station's power on/off, cable fault, noise, etc.|Page 6-13, Section 6.3 (4) (a)|
|Line trouble|SW00CC, SW00CD|Adjacent station's power off, cable fault, noise,<br>etc.||
|UNDER|SW00B8, SW00C0|Adjacent station's power on off, cable fault,<br>etc.||
|CRC|SW00B9, SW00C1|Source station of data transmission was<br>disconnected, cable fault, hardware fault,<br>noise, etc.||
|OVER|SW00BA, SW00C2|Cable fault, hardware fault, noise, etc.||
|SHORTFRAME|SW00BB, SW00C3|||
|ABORT|SW00BC, SW00C4|Source station of data transmission was<br>disconnected, cable fault, hardware fault,<br>noise, etc.||
|TIMEOUT|SW00BD, SW00C5|Too-short data link monitoring time, cable fault,<br>noise, etc.||
|Exceeded 2KB|SW00BE, SW00C6|Cable fault, hardware fault, noise, etc.||
|DPLL ERROR|SW00BF, SW00C7|||

(a) Errors other than transient transmission errors

Unless the error count frequently increases during operation, no specific action is
required.
Take the following corrective actions if the error count frequently increases.

1) Check the status (on/off) of power supply for the own and other stations.

2) Check cables and connectors (for disconnection, loose connectors, broken
cables, and improper cable lengths).

3) Conduct a self-loopback test, internal self-loopback test, and hardware test.

4) Conduct a station-to-station test and forward/reverse loop test.

5) Review its wiring, referring to the manuals for the network module and/or
MELSECNET/H board used.
Or, reinstall the system, referring to the user's manual for the CPU module
used.

##### 6.3 Error History Monitoring Tab 6 - 13

<!-- page: 150 -->
**MELSECNET/H UTILITY**
# 6

###### 6.4 Other Station Monitoring Tab

The Other station monitoring tab displays the status of the other stations (MELSECNET/H
network stations).

**(1)** **Precautions for the Other station monitoring tab**

(a) Monitoring status

When MELSECNET/H utility is started, monitoring is in stop status.

Click the Start monitoring button to start monitoring.

(b) When a utility communication error has occurred

When a utility communication error has occurred during connection, click the

Start monitoring button or set the connection target again in the Connection

settings so that the communication can be restarted.

(c) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.

**(2)** **Other station monitoring tab**

**Figure 6.7 Other station monitoring tab**

**Table 6.10 Description of the Other station monitoring tab**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|Target module|Select the MELSECNET/H module for monitoring.<br>(Default: 1)|||
|or<br> button<br>Start monitoring<br>Stop monitoring|Starts or stops monitoring the MELSECNET/H module.<br>"*" flashes in the upper right of the button during monitoring.<br>These buttons are disabled in the offline status.|||

(To the next page)

##### 6 - 14 6.4 Other Station Monitoring Tab

<!-- page: 151 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.10 Description of the Other station monitoring tab (continued)**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type||Displays the own station information of the MELSECNET/H module.|||
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Start I/O No.|Displays the start I/O No. of the own station.|||
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|<br>Network No.|<br>Displays the network No. of the own station.||SW0040|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Group No.|Displays the group No. of the own station.||SW0041|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Sta.No.|Displays the station No. of the own station.||SW0042|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Network|Displays the network to which the MELSECNET/H module is<br>connected.|SB0057,<br>SB005A|SW0046|
|Own station information<br>Start I/O No.<br>Network No.<br>Group No.<br>Sta.No.<br>Network<br>Type|Type|Displays the type of the own station.|SB0044||
|Other station information<br> button<br>Other station information<br>Error status<br>Details||Displays the error occurrence of the other stations. (<br> Page 6-15,<br>Section 6.4 (3))<br>Double-clicking an item opens the Details screen that displays the<br>detailed information of the item.|||
|Other station information<br> button<br>Other station information<br>Error status<br>Details|button<br>Details|Opens the Details screen to display the detailed information of the<br>selected item. (<br> Page 6-15, Section 6.4 (3))|||
|Other station information<br> button<br>Other station information<br>Error status<br>Details|Other station information|Displays errors in "Error status" when an error corresponding to the<br>item in "Other station information" has occurred.|||
|Other station information<br> button<br>Other station information<br>Error status<br>Details|Error status||||

**(3)** **Details screens**

Detailed information of the item selected on the Other station monitoring tab are
displayed on each screen below.
The following lists the details screen corresponding to each item selected on the
Other station monitoring tab.

**Table 6.11 Other station monitoring tab selection and corresponding Details screen**

|Selection on the Other station<br>monitoring tab|Corresponding Details screen|Reference page|
|---|---|---|
|Communication status of each<br>station<br>|Communication status of each station<br>screen<br>|Page 6-16, Section 6.4 (3) (a)<br>|
|Data link status of each station|Data link status of each station screen|Page 6-17, Section 6.4 (3) (b)|
|Parameter status of each<br>station|Parameter status of each station screen|Page 6-18, Section 6.4 (3) (c)|
|CPU operating status of each<br>station|CPU operating status of each station<br>screen|Page 6-19, Section 6.4 (3) (d)|
|CPU RUN status of each station|CPU RUN status of each station screen|Page 6-20, Section 6.4 (3) (e)|
|Loop status of each station|Loop status of each station screen|Page 6-21, Section 6.4 (3) (f)|
|Reserved station designation of<br>each station|Reserved station designation of each<br>station screen|Page 6-22, Section 6.4 (3) (g)|
|PSU operation states of each<br>station extension|PSU operation states of each station<br>extension screen|Page 6-23, Section 6.4 (3) (h)|
|Each station network type<br>status|Each station network type status screen|Page 6-24, Section 6.4 (3) (i)|

The information on the Details screens is based on the information when the
screen was opened.
To display the updated information, close and reopen the Details screen.

##### 6.4 Other Station Monitoring Tab 6 - 15

<!-- page: 152 -->
**MELSECNET/H UTILITY**
# 6

(a) Communication status of each status screen

Displays the baton pass status. (Availability of transient transmission)
Displayed number of the stations is based on the "Total stations" set on the
Parameter settings tab.

**Figure 6.8 Communication status of each status screen**

**Table 6.12 Description of the Communication status of each status screen**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the Communication status of each station screen.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|Communication status of each<br>station|Displays baton pass status (Availability of transient transmission)<br>in the following color code.<br>Light blue: Normally communicating station or reserved station<br>Red: Communication error status (disconnected)||SW0070 to<br>SW0073|

##### 6 - 16 6.4 Other Station Monitoring Tab

<!-- page: 153 -->
**MELSECNET/H UTILITY**
# 6

(b) Data link status of each station screen

Displays the cyclic transmission status.
The number of displayed stations is based on the "Total stations" set in the
Parameter settings tab.

**Figure 6.9 Data link status of each station screen**

**Table 6.13 Description of the Data link status of each station screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the Data link status of each station screen.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|Data link status of each station|Displays the cyclic transmission status in the following color<br>code.<br>Light blue: Normal or reserved station<br>Red: Error station (Data link not performed)||SW0074 to<br>SW0077|

##### 6.4 Other Station Monitoring Tab 6 - 17

<!-- page: 154 -->
**MELSECNET/H UTILITY**
# 6

(c) Parameter status of each station screen

Displays the parameter communication status and parameter error status of each
station.
The number of displayed stations is based on the "Total stations" set in the
Parameter settings tab.

**Figure 6.10 Communication status of each station screen**

**Table 6.14 Description of the Communication status of each station screen**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the Communication status of each station screen.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|Communication status of each station<br>parameter|Displays the parameter communication status of each station<br>in the following color code.<br>Light blue: Status other than "communicating with<br>parameters", reserved station, or unconnected station<br>Red: Communicating with parameters||SW0078 to<br>SW007B|
|Error status of each station parameter|Displays the parameter error status of each station in the<br>following color code.<br>Light blue: Parameters normal, reserved station, or<br>unconnected station<br>Red: Parameter error||SW007C to<br>SW007F|

##### 6 - 18 6.4 Other Station Monitoring Tab

<!-- page: 155 -->
**MELSECNET/H UTILITY**
# 6

(d) CPU operation status of each station screen

Displays the CPU operation status.
The number of displayed stations is based on the "Total stations" set in the
Parameter settings tab.

**Figure 6.11 CPU operation status of each station screen**

**Table 6.15 Description of the CPU operation status of each station screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the "CPU operation status of each station" screen.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|CPU operation status of each station|Displays the CPU operation status in the following color code.<br>Light blue: CPU normal, reserved station, unconnected station<br>Red: CPU fault Medium error (WDT error, etc.) or, critical error<br>(Hardware error, etc.)<br>Yellow: CPU fault minor error||SW0080 to<br>SW0083,<br>SW0088 to<br>SW008B|

##### 6.4 Other Station Monitoring Tab 6 - 19

<!-- page: 156 -->
**MELSECNET/H UTILITY**
# 6

(e) CPU RUN status of each station screen

Displays the RUN/STOP states of the CPUs.
The number of displayed stations is based on the "Total stations" set in the
Parameter settings tab.

**Figure 6.12 CPU RUN status of each station screen**

**Table 6.16 CPU RUN status of each station screen**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the CPU RUN status of each station screen.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|CPU status|Displays the RUN/STOP status of each CPU.<br>RUN: RUN, STEP RUN<br>STOP: STOP, PAUSE<br>DOWN: ERROR, or unconnected station<br>Reserved Sta.: Reserved station||SW0084 to<br>SW0087|

##### 6 - 20 6.4 Other Station Monitoring Tab

<!-- page: 157 -->
**MELSECNET/H UTILITY**
# 6

(f) Loop status of each station screen

In the case of the optical loop system, this screen displays the forward and
reverse loop states.
The number of displayed stations is based on the "Total stations" set in the
Parameter settings tab.

**Figure 6.13 Loop status of each station screen**

**Table 6.17 Description of the Loop status of each station screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the Loop status of each station screen.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|F. loop status of each station|Displays the forward loop status in the optical loop system in<br>the following color code.<br>Light blue: Normal, reserved station, or unconnected station<br>Red: Error station||SW0091 to<br>SW0094|
|R. loop status of each station|Displays the reverse loop status in the optical loop system in<br>the following color code.<br>Light blue: Normal, reserved station, or unconnected station<br>Red: Error station||SW0095 to<br>SW0098|

##### 6.4 Other Station Monitoring Tab 6 - 21

<!-- page: 158 -->
**MELSECNET/H UTILITY**
# 6

(g) Reserved station designation of each station screen

Displays the setting status of the reserved status.
The number of displayed stations is based on the "Total stations" set in the
Parameter settings tab.

**Figure 6.14 Reserved station designation of each station screen**

**Table 6.18 Description of the Reserved station designation of each station screen**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the Reserved station designation of each station<br>screen.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|Reserved station designation of each<br>station|Displays the reserved station setting status in the following<br>color code.<br>Light blue: Non-reserved station<br>Blue: Reserved station||SW0064 to<br>SW0067|

##### 6 - 22 6.4 Other Station Monitoring Tab

<!-- page: 159 -->
**MELSECNET/H UTILITY**
# 6

(h) PSU operation status of each station extension screen

Displays the status of 24VDC external power supply for MELSECNET/H module.
The number of displayed stations is based on the "Total stations" set in the
Parameter settings tab.

**Figure 6.15 PSU operation status of each station extension**

**Table 6.19 Description of the PSU operation status of each station extension**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the PSU operation status of each station extension.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|PSU operation status of each station<br>extension|Displays the 24VDC external power supply status of the<br>MELSECNET/H module in the following color code.<br>Light blue: No external power supply<br>Blue: External power supply||SW008C to<br>SW008F|

##### 6.4 Other Station Monitoring Tab 6 - 23

<!-- page: 160 -->
**MELSECNET/H UTILITY**
# 6

(i) Each station network type status screen
Displays consistency of the network types that are set in the control station and in
the normal station.
The number of displayed stations is based on the "Total stations" set in the
Parameter settings tab.

**Figure 6.16 Each station network type status screen**

**Table 6.20 Description of the Each station network type status screen**

|Item|Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|
|button<br>OK|Closes the Each station network type status screen.|||
|Own station information|Displays the own station information of the MELSECNET/H<br>module.<br>(<br> Page 6-14, Section 6.4 (2))|SB0044,<br>SB0057,<br>SB005A|SW0040,<br>SW0041,<br>SW0042,<br>SW0046|
|Each station network type status|Displays the consistency of the network types set in the control<br>station and in the normal station in the following color code.<br>Light blue: Normal, reserved, or communication error station<br>whose network type is the same as that of the control station.<br>Red: Normal station whose network type is different from that of the<br>control station.||SW01E0 to<br>SW01E3|

##### 6 - 24 6.4 Other Station Monitoring Tab

<!-- page: 161 -->
**MELSECNET/H UTILITY**
# 6

###### 6.5 Online Operation Tab

MELSECNET/H parameters can be read, written, or verified from this tab.

**(1)** **Precautions for the Online operation tab**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.

(c) The drive to which parameters are written

When writing parameters from each of the utilities to the following C Controller
module, write them to the same drive.

                       - Q12DCCPU-V whose serial No. (first five digits) is "12042" or later
If the parameters are written to different drives, those of the drive, which include C
Controller setting parameters, will take effect.

**(2)** **Online operation tab**

**Figure 6.17 Online operation tab**

**Table 6.21 Description of the Online operation tab**

|Item|Description|
|---|---|
|Target drive|Set a target drive for reading, writing, or verifying parameters.*1<br>This setting is not available for the Q06CCPU-V(-B).<br>(Default: Parameter boot drive)|
|Read parameters<br> button<br>Read|Reads out MELSECNET/H parameters from the C Controller module.|

     - 1 For the drives to which parameters can be written (user memory), refer to the C Controller Module

User's Manual (Hardware Design, Function Explanation).

(To the next page)

##### 6.5 Online Operation Tab 6 - 25

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 162 -->
6 - 26
6.5 Online Operation Tab

6
MELSECNET/H UTILITY
Remark
Reading, writing, and verification of parameters can be performed only when the
C Controller module and a development environment (personal computer) is
connected online.
Table 6.21 Description of the Online operation tab (continued)
Item
Description
Write parameters
 button
Writes MELSECNET/H parameters to the C Controller module.
The written parameters take effect when the C Controller module is powered off and then on or is reset.
Parameters can be written only when "Write authority" is selected on the Connection settings screen. If "Write
authority" is not selected, select it in the Connection settings screen before writing parameters. (
 Page
3-5, Section 3.5)
Verify parameters
 button
Compares the MELSECNET/H parameters of the C Controller module with those of the MELSECNET/H utility.
The results are displayed in a message box.
Parameter settings
Target settings
Online operation
Write
Verify

<!-- page: 163 -->
**MELSECNET/H UTILITY**
# 6

###### 6.6 Parameter Settings Tab

Parameters of the MELSECNET/H module can be set in this tab.

**(1)** **Precautions for the Parameter settings tab**

(a) Link device refresh cycle and Routing parameter

"Link device refresh cycle" and "Routing parameter" are parameters common to
CC-Link IE Controller Networks.
When the defined parameters written from CC IE Control utility differs from that in

this utility, the following dialog box appears after clicking the Write button in the
<<Online operation>> tab.

**Figure 6.18 Dialog box**

**(2)** **Parameter settings tab**

**Figure 6.19 Parameter setting tab**

**Table 6.22 Description of the Parameter setting tab**

|Item|Description|
|---|---|
|Number of modules|Set the number of MELSECNET/H modules controlled by the C Controller module.<br>Selecting "(blank)" is regarded as no setting (setting clear).<br>(Default: "(blank)")|

(To the next page)

##### 6.6 Parameter Settings Tab 6 - 27

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 164 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.22 Description of the Parameter setting tab (continued)**

|Item||Description|
|---|---|---|
|Link device refresh cycle||Set the refresh cycle of the link device. (In increments of ms)<br>When using both the CC-Link IE Controller Network and MELSECNET/H, set the same value as<br>the value set in CC IE Control utility.<br>When enabling Block data assurance per station (<br> Page 6-37, Section 6.6 (6)), set 10 or more<br>to the "Link device refresh cycle" and set "Refresh parameters".<br>If 0 is set, refresh is not performed, all the settings for the refresh are cleared, and the<br> button is disabled.<br>(Default: 100, Setting range: 0, 10 to 1000)<br>For details of the link device refresh cycle, refer to the C Controller Module User's (Hardware<br>Design, Function Explanation).<br>Refresh parameters|
|button<br>Routing parameter||Displays the Routing parameter settings screen. (<br> Page 6-31, Section 6.6 (3))|
|Target module||Select a module to configure. (Default: 1)<br>The numbers for this item will be automatically rearranged in ascending order of start I/O numbers<br>when saving the parameter setting file or when switching the tab.|
|Start I/O No.||Set the start I/O No. of the MELSECNET/H module.<br>(Setting range: 0 to FE0H (Note that the number must be unique and cannot be duplicated with the<br>start I/O No. of other MELSECNET/H module.)|
|Channel No.||Set the channel No. of the MELSECNET/H module.<br>Use this value when opening the channel from Device monitoring utility or a user program<br>(MELSEC data link function).<br>For the Q06CCPU-V-B, this setting is not available.<br>The channel No. must be unique and cannot be duplicated with a channel No. of other<br>MELSECNET/H modules.|
|button<br>Refresh parameters||Displays the Refresh parameter setting screen. (<br> Page 6-33, Section 6.6 (4))<br>When enabling Block data assurance per station, (<br> Page 6-37, Section 6.6 (6)), set 10 or<br>more to the "Link device refresh cycle" and set "Refresh parameters".|
|button<br>Check||Checks for any setting error.|
|button<br>Default||Set the operation settings, network range assignments, and refresh parameters back to default.|
|Operation settings<br>Network No.<br>Group No.<br>Network type<br>Mode<br>Return||Operation settings for the MELSECNET/H module.|
|Operation settings<br>Network No.<br>Group No.<br>Network type<br>Mode<br>Return|Network No.|Set the network No. of the MELSECNET/H module.<br>(Default: 1, Setting range: 1 to 239)|
|Operation settings<br>Network No.<br>Group No.<br>Network type<br>Mode<br>Return|Group No.|Set the group No. of the MELSECNET/H module.<br>(Default: 0, Setting range: 0 to 32)|
|Operation settings<br>Network No.<br>Group No.<br>Network type<br>Mode<br>Return|Network type|Set the type of the MELSECNET/H module.<br>(Default: "MNET/H mode (Control station)")|
|Operation settings<br>Network No.<br>Group No.<br>Network type<br>Mode<br>Return|Mode|Set the mode of the MELSECNET/H module. (Default: "Online")|
|Operation settings<br>Network No.<br>Group No.<br>Network type<br>Mode<br>Return|Return|<br>Return setting of the control station.<br>This setting is available when any of the following is selected for "Network type".<br>•MNET/H mode (Control station)<br>•MNET/10 mode (Control station)<br>•MNET/H Ext. mode (Control station)<br>(Default: "Return as control station")|

##### 6 - 28 6.6 Parameter Settings Tab

<!-- page: 165 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.22 Description of the Parameter setting tab (continued)**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear||Assign network ranges.<br>•MNET/H mode (Control station)<br>•MNET/10 mode (Control station)<br>•MNET/H Ext. mode (Control station)|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|Total stations|Set a total number of stations (including the control station) to the target network.<br>(Default: 2)|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|Assignment method|Switches the device range input method between Points/Start and Start/End.<br>(Default: "Start/End")|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|Monitoring time|Set the monitoring time for the link scan time. (In increments of 10ms)<br>(Default: 200, Setting range: 1 to 200)<br>|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|Switch screens|Select the link device to which network range is to be assigned.<br>"Low speed LB" and "Low speed LW" can be set when MNET/H mode (Control station) or MNET/H<br>Ext. mode (Control station) is selected for "Network type".<br>(Default: "LB/LW settings")|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|Points|Set the No. of the link device points assigned to the target station.<br>This setting is available when "Point/Start" is selected for "Assignment method".<br>(Default: "(blank)", Setting range:<br> Page 6-30, Section 6.6 (2) (a))|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|Start|Set the start No. of the link device assigned to the target station.<br>(Default: "(blank)", Setting range:<br> Page 6-30, Section 6.6 (2) (a))|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|End|Set the end No. of the link device assigned to the target station.<br>This setting is available when "Start/End" is selected for "Assignment method".<br>(Default: "(blank)", Setting range:<br> Page 6-30, Section 6.6 (2) (a))|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|button<br>Specify I/O master Sta.|Sets the selected station as an I/O master station of the link device (LX/LY), or cancels the setting.<br>This button is enabled when "(LX/LY) settings (1)" or "(LX/LY) settings (2)" is selected for "Switch<br>screens".|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|button<br>Specify reserved Sta.|Sets the selected station as a reserved station, or cancels the setting.|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|button<br>Equal assignment|Displays the Equal assignment screen. (<br> Page 6-35, Section 6.6 (5))|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|button<br>Supplementary settings|Displays the Supplementary settings screen. (<br> Page 6-37, Section 6.6 (6))|
|Network range assignment<br>Total stations<br>Assignment method<br>Monitoring time<br>Switch screens<br>Points<br>Start<br>End<br> button<br> button<br> button<br> button<br> button<br>Specify I/O master Sta.<br>Specify reserved Sta.<br>Equal assignment<br>Supplementary settings<br>Clear|button<br>Clear|Clears the "Points", "Start", and "End" settings and then sets the "Total stations" and "Monitoring<br>time" settings back to default.|

##### 6.6 Parameter Settings Tab 6 - 29

<!-- page: 166 -->
**MELSECNET/H UTILITY**
# 6

(a) Network range assignment

The following table indicates the setting ranges of network assignment.

**Table 6.23 Setting ranges of network range assignment**

|Device||Points/Start/End|Setting range|
|---|---|---|---|
|LX||Points|16 to 8192*1|
|LX||Start|0000 to 1FF0*1|
|LX||End|000F to 1FFF*2|
|LY||Points|16 to 8192*1|
|LY||Start|0000 to 1FF0*1|
|LY||End|000F to 1FFF*2|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|LB|Points|16 to 16384*1|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|LB|Start|0000 to 3FF0*1|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|LB|End|000F to 3FFF*2|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|LW|Points|1 to 16384|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|LW|Start|0000 to 3FFF|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|LW|End|0000 to 3FFF|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|Low-<br>speed LB|Points|16 to 8192*1|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|Low-<br>speed LB|Start|2000 to 3FF0*1|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|Low-<br>speed LB|End|200F to 3FFF*2|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|Low-<br>speed LW|Points|1 to 8192|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|Low-<br>speed LW|Start|2000 to 3FFF|
|When "Network type"*3is either of the following<br>•MNET/H mode (Control station)<br>•MNET/H Ext. mode (Control station)|Low-<br>speed LW|End|2000 to 3FFF|
|When "Network type"*3 is "MNET/10 mode (Control station)|LB|Points|16 to 8192*1|
|When "Network type"*3 is "MNET/10 mode (Control station)|LB|Start|0000 to 1FF0*1|
|When "Network type"*3 is "MNET/10 mode (Control station)|LB|End|000F to 1FFF*2|
|When "Network type"*3 is "MNET/10 mode (Control station)|LW|Points|1 to 8192|
|When "Network type"*3 is "MNET/10 mode (Control station)|LW|Start|0000 to 1FFF|
|When "Network type"*3 is "MNET/10 mode (Control station)|LW|End|0000 to 1FFF|

                      - 1 Only a multiple of 16 can be set to "Points" and "Start" of LX, LY, and LB.
                      - 2 Only a (multiple of 16 minus 1) can be set to "End" of LX, LY, and LB.
                      - 3 Set the "Network type" in the Parameter settings tab.

##### 6 - 30 6.6 Parameter Settings Tab

<!-- page: 167 -->
**MELSECNET/H UTILITY**
# 6

**(3)** **Routing parameter settings screen**

Transfer destination, relay network No., and relay station No. are set on this screen.

###### **POINT**

1. The MELSECNET/H module controlled by the C Controller module cannot be
used a relay station which operates as a bridge.
For a relay station, use the MELSECNET/H module that is controlled by a
programmable controller CPU which is capable of configuring multiple
network systems.
2. Routing parameters are common in the following channels.
Different parameters cannot be set for each channel No.

                          - MELSECNET/H (Channel No.51 to 54)
                          - CC-Link IE Controller Network (Channel No.151 to 154)

**Figure 6.20 Routing parameter settings screen**

**Table 6.24 Description of the Routing parameter settings screen**

|Item|Description|
|---|---|
|Transfer target network No.|Set the transfer target network No.<br>(Default: "(blank)", Setting range: 1 to 239)|
|Relay network No.|Set the relay network No.<br>(Default: "(blank)", Setting range: 1 to 239)|
|Relay station No.|Set the relay station No.<br>(Default: "(blank)", Setting range: 1 to 120)|

(To the next page)

##### 6.6 Parameter Settings Tab 6 - 31

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 168 -->
6 - 32
6.6 Parameter Settings Tab

6
MELSECNET/H UTILITY
Table 6.24 Description of the Routing parameter settings screen (continued)
Item
Description
Max. size of transient transmission via
other network No.
For each channel No., set the maximum transmission size of data sent by transient transmission
from a user program via another network (No.).
Channel No.51 to Channel No.54
For each channel No., set the maximum transmission size for the case where data are sent by
transient transmission to another network (No.) via a MELSECNET/H module.
Only when the relay stations and target stations of transient transmission are the MELSEC-Q
series network modules, select 960 words.
When the relay stations and target stations of transient transmission are other than the MELSEC-Q
series network modules, select 480 words. If 960 words is set for this case, data may be cut off,
resulting in incorrect transient transmission.
(Default: 480 words)
 button
Clears the "Transfer target network No.", "Relay network No.", and "Relay station No." settings.
 button
Checks the "Transfer target network No.", "Relay network No.", and "Relay station No." settings.
 button
Saves the settings and closes the Routing parameter settings screen.
 button
Closes the Routing parameter settings screen without saving the settings.
Clear
Check
End
Cancel

<!-- page: 169 -->
**MELSECNET/H UTILITY**
# 6

**(4)** **Refresh parameter settings screen**

Set refresh parameters.

**Figure 6.21 Refresh parameter settings screen**

**Table 6.25 Description of the Refresh parameter settings screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|Assignment method||The device range input method can be switched between Points/Start and Start/End.<br>(Default: "Start/End")|
|Link side<br>Device name<br>Points<br>Start<br>End||Set the refresh parameters of the target module selected on the Parameter settings tab.<br>Up to 64 refresh parameters can be set.<br>Set a unique value for each device. Duplicated devices are not allowed.|
|Link side<br>Device name<br>Points<br>Start<br>End|Device name|Set the name of the link device to be refreshed.<br>(Default:<br> Page 6-34, Section 6.6 (4) (a), Setting range:<br> Page 6-34, Section 6.6 (4) (b))|
|Link side<br>Device name<br>Points<br>Start<br>End|Points|Set the points of the link device to be refreshed.<br>(Default:<br> Page 6-34, Section 6.6 (4) (a), Setting range:<br> Page 6-34, Section 6.6 (4) (c))|
|Link side<br>Device name<br>Points<br>Start<br>End|Start|Set the start No. of the link device to be refreshed.<br>(Default:<br> Page 6-34, Section 6.6 (4) (a), Setting range:<br> Page 6-34, Section 6.6 (4) (c))|
|Link side<br>Device name<br>Points<br>Start<br>End|End|Set the end No. of the link device to be refreshed.<br>(Default:<br> Page 6-34, Section 6.6 (4) (a), Setting range:<br> Page 6-34, Section 6.6 (4) (c))|
|CPU side<br>Device name<br>Points<br>Start<br>End||Displays refresh parameters of the CPU module.<br>Displayed data are corresponding to each setting in "Link side".|
|CPU side<br>Device name<br>Points<br>Start<br>End|Device name|Displays the name of the device to be refreshed on the CPU module.<br>(Display:<br> Page 6-34, Section 6.6 (4) (b))|
|CPU side<br>Device name<br>Points<br>Start<br>End|Points|Displays the points of the device to be refreshed on the CPU module.<br>Displays the same start No. as the one in "Points" in the "Link side" field.|
|CPU side<br>Device name<br>Points<br>Start<br>End|Start|Displays the start No. of the device to be refreshed on the CPU module.<br>Displays the same start No. as the one in "Start" in the "Link side" field.|
|CPU side<br>Device name<br>Points<br>Start<br>End|End|Displays the start No. of the device to be refreshed on the CPU module.<br>Displays the same start No. as the one in "End" in the "Link side" field.|
|button<br>Default||Set the "Link side" and "CPU side" settings back to default.|
|button<br>Check||Checks the "Link side" and "CPU side" settings for error.|
|button<br>End||Saves the settings and closes the Refresh parameter settings screen.|
|button<br>Cancel||Closes the Refresh parameter settings screen without saving the settings.|

##### 6.6 Parameter Settings Tab 6 - 33

<!-- page: 170 -->
**MELSECNET/H UTILITY**
# 6

(a) Default

The following indicates the default for "Device name", "Points", "Start", and "End".

**Table 6.26 Default for "Device name", "Points", "Start", and "End"**

|Device name|Points|Start|
|---|---|---|
|LB|8192|0000|
|LW|8192|0000|

(b) Device names

The following indicates the setting ranges of the "Device names" on the "Link
side", and the display of the "Device names" on the "CPU side".

**Table 6.27 "Device names" on "Link side" and "CPU side"**

|"Link side" setting range|"CPU side" display|
|---|---|
|LX|LX buffer|
|LY|LY buffer|
|LB|LB buffer|
|LW|LW buffer|

(c) Setting range on the link side

The following indicates the setting ranges of the link side "Points", "Start", and
"End".
(The same setting ranges are applied to "Trans.1" to "Trans.64".)

**Table 6.28 Setting ranges of link side "Points", "Start", and "End"**

|Device name|Points/Start/End|Setting range|
|---|---|---|
|LX|Points|16 to 8192*1|
|LX|Start|0000 to 1FF0*1|
|LX|End|000F to 1FFF*2|
|LY|Points|16 to 8192*1|
|LY|Start|0000 to 1FF0*1|
|LY|End|000F to 1FFF*2|
|LB|Points|16 to 16384*1|
|LB|Start|0000 to 3FF0*1|
|LB|End|000F to 3FFF*2|
|LW|Points|1 to 16384|
|LW|Start|0000 to 3FFF|
|LW|End|0000 to 3FFF|

                      - 1 Only a multiple of 16 can be set to "Points" and "Start" of LX, LY, and LB.
                      - 2 Only a (multiple of 16 minus 1) can be set to "End" of LX, LY, and LB.

##### 6 - 34 6.6 Parameter Settings Tab

<!-- page: 171 -->
**MELSECNET/H UTILITY**
# 6

**(5)** **Equal assignment screen**

The link device points of all stations can be equally assigned on this screen.
For the start and end stations, set values within the number of the stations for equal
assignment target, which can be calculated in the following expression:
(Total link stations - (Start station No. - 1))

(a) When "LB/LW settings" is set for "Switch screens" in the Parameter settings tab.

**Figure 6.22 Equal assignment screen (for LB/LW settings)**

**Table 6.29 Description of the Equal assignment screen (for LB/LW settings)**

|Item|||Description|
|---|---|---|---|
|Identical point assignment|||Equally assigns entered points to the link devices of each station. (In increments of 16)<br>(Default "(Blank)", Setting range: 16 or more)|
|button<br>OK|||Validates the equal assignment setting according to entered values and closes the Equal<br>assignment screen.|
|button<br>Cancel|||Discard the settings and closes the Equal assignment screen.|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|||Equally divides the entered points and assigns them to the link devices of each station.|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned||Set the method for equal assignment to LB|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Start station|Set the first of the stations to which equal assignment will be performed.<br>(Default "(Blank)", Setting range: 1 to (Value set in "Total stations"))<br>The value for "Total stations" can be set in the "Network range assignment" in the Parameter<br>settings tab. (<br> Page 6-27, Section 6.6 (2))|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|End station|Set the last of the stations to which equal assignment will be performed.<br>(Default "(Blank)", Setting range: (Value set in "Start station" to "Total stations"))<br>The value for "Total stations" can be set on the "Network range assignment" in the Parameter<br>settings tab. (<br> Page 6-27, Section 6.6 (2))|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Start No.|Set the start No. of the link device to be equally assigned.<br>(Default "(Blank)", Setting range:<br> Page 6-30, Section 6.6 (2) (a))|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Total points assigned|Set the total points of the link devices to be equally assigned.<br>(Default "(Blank)", Setting range:<br> Page 6-30, Section 6.6 (2) (a))|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|LW equal assignment||Set the method for equal assignment to LW.<br>Set each item the same as for "LB equal assignment"|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|Low speed LB equal assignment||Set the method for equal assignment to low-speed LB.<br>Setting method is the same as for "LB equal assignment" described above.|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment<br>Low speed LB equal assignment<br>Low speed LW equal assignment|Low speed LW equal assignment||Set the method for equal assignment to low-speed LW.<br>Setting method is the same as for "LB equal assignment" described above.|

##### 6.6 Parameter Settings Tab 6 - 35

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 172 -->
**MELSECNET/H UTILITY**
# 6

(b) When "LX/LY settings (1)" or "LX/LY settings (2)" is set for "Switch screens" in the

Parameter settings tab.

**Figure 6.23 Equal assignment screen (for LX/LY settings (1))**

**Table 6.30 Description of the Equal assignment screen (for LX/LY settings (1) and (2))**

|Item|||Description|
|---|---|---|---|
|Identical point assignment|||Equally assigns entered points to the link devices of each station. (In increments of 16)<br>Note that the points will not be assigned to the station, which is set as the I/O master station. (<br> <br>Page 6-27, Section 6.6 (2))<br>(Default "(Blank)", Setting range: 16 or more)|
|button<br>OK|||Validates the equal assignment setting according to entered values and closes the Equal<br>assignment screen.|
|button<br>Cancel|||Discard the settings and closes the Equal assignment screen.|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|||Equally divides the entered points and assigns them to the link devices of each station.|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned||Set the method for equal assignment to LY(1) or LY(2).|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Start station|Set the first of the stations to which equal assignment will be performed.<br>(Default "(Blank)", Setting range: 1 to (Value set in "Total stations"))<br>The value for "Total stations" can be set in the "Network range assignment" in the Parameter<br>settings tab. (<br> Page 6-27, Section 6.6 (2))|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|End station|Set the last of the stations to which equal assignment will be performed.<br>(Default "(Blank)", Setting range: (Value set in "Start station" to "Total stations"))<br>The value for "Total stations" can be set in the "Network range assignment" in the Parameter<br>settings tab. (<br> Page 6-27, Section 6.6 (2))|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Start No.|Set the start No. of the link device to be equally assigned.<br>(Default "(Blank)", Setting range:<br> Page 6-30, Section 6.6 (2) (a))|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Total points assigned|Set the total points of the link devices to be equally assigned.<br>(Default "(Blank)", Setting range:<br> Page 6-30, Section 6.6 (2) (a))|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|L station to M station equal<br>assignment||Set the method for equal assignment to LX(1) or LX(2).<br>Setting method is the same as for "M station to L station equal assignment" described above.|

##### 6 - 36 6.6 Parameter Settings Tab

<!-- page: 173 -->
**MELSECNET/H UTILITY**
# 6

**(6)** **Supplementary settings screen**

The supplementary settings is used for advanced settings.
Default values can be applied for normal usage.

**Figure 6.24 Supplementary settings screen**

**Table 6.31 Description of the Supplementary settings screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Constant scan|Constant scan is used to maintain the link scan time at a constant time.<br>Set a value to prevent fluctuation of the link scan time. (Unit: ms)<br>(Default: "(Blank)"), Setting range: 1 to 500|
|Max. number of returned stations per<br>scan|Set the number of communication error stations that can return during one link scan.<br>(Default: 2, Setting range: 1 to 64 ("Total stations" setting))<br>"Total station" can be set in the "Network range assignment" field in the Parameter settings tab.<br>(<br> Page 6-27, Section 6.6 (2))|
|With multiplex transmission|<br>Select this when executing the multiplex transmission function.<br>Multiplex transmission is used in the optical loop system to increase the transmission speed by<br>using both the forward and reverse loops simultaneously when they are in a normal condition.<br>This setting is available only when "Total stations" is set to 4 or more.<br>"Total station" can be set in the "Network range assignment" field in the Parameter settings tab.<br>(<br> Page 6-27, Section 6.6 (2))<br>(Default: Not selected (Not execute))|
|There is a data link thorough the sub-<br>controlling station when the controlling<br>station is down.|Select this when allowing another normal station on the network to continue communication (the<br>control station switch function) as a alternate station (sub-control station) when the specified control<br>station is disconnected due to some fault.<br>(Default: Selected (Enable the control station switch function))|
|Block send data assurance per station|Select this when securing consistency*1 of link data for each station in cyclic transmission.<br>This enables to handle multiple word data without providing interlocks in the program.<br>Note that this function*1 can be used only for the link device refresh processing between the C<br>Controller module and MELSECNET/H module.<br>Set the following parameters when selecting any of these items for assuring data per station.<br>•"Link device refresh cycle" in the "Parameter settings" tab.<br>(<br> Page 6-27, Section 6.6 (2))<br>•Refresh parameters in the "Refresh parameter settings" tab.<br>(<br> Page 6-33, Section 6.6 (4))<br>(Default:<br> Page 6-38, Section 6.6 (6) (a))|
|Block receive data assurance per<br>station||

- 1 Securing consistency means preventing 2-word (32 bits) link data, such as the current value of the

positioning module, from being divided into new and old data in units of 1 word (16 bits) due to
cyclic transmission timing.
The link device refresh processing between the C Controller module and MELSECNET/H module

(To the next page)

##### 6.6 Parameter Settings Tab 6 - 37

<!-- page: 174 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.31 Description of the Supplementary settings screen (continued)**

|Item||Description|
|---|---|---|
|Transient settings<br>Max. number of transients per<br>scan<br>Max. number of transients per<br>station||Determine the conditions for transient transmission.|
|Transient settings<br>Max. number of transients per<br>scan<br>Max. number of transients per<br>station|Max. number of transients per<br>scan|Enter the number of transient transmissions (total of entire network) that can be performed by one<br>network during one scan.<br>(Default: 2, Setting range: 1 to 255)|
|Transient settings<br>Max. number of transients per<br>scan<br>Max. number of transients per<br>station|Max. number of transients per<br>station|Enter the number of transient transmissions that can be performed by one station during one scan.<br>(Default: 2, Setting range: 1 to 10 ("Max. number of transients per scan" setting)|
|Low speed cyclic transmission<br>settings<br>Transmit data of one station per<br>scan<br>Interval of fixed cycle<br>Timer settings||Set the execution conditions when sending link data (LB, LW) in slow cycles (low speed cyclic<br>transmission) in addition to the normal cyclic transmission.<br>This setting is available only when "Low speed LB" and "Low speed LW" of "Network range<br>assignment" are set on the "Parameter settings" tab.|
|Low speed cyclic transmission<br>settings<br>Transmit data of one station per<br>scan<br>Interval of fixed cycle<br>Timer settings|Transmit data of one station per<br>scan|Select this when collectively sending data to another station per link scan.|
|Low speed cyclic transmission<br>settings<br>Transmit data of one station per<br>scan<br>Interval of fixed cycle<br>Timer settings|Interval of fixed cycle|Low-speed cyclic transmission is performed at specified intervals.<br>(Default: "(Blank)", Setting range: 1 to 65535 (Unit: Sec.))|
|Low speed cyclic transmission<br>settings<br>Transmit data of one station per<br>scan<br>Interval of fixed cycle<br>Timer settings|Timer settings|Low-speed cyclic transmission is performed at specified time.<br>Any of "Hour", "Min.", and "Sec." settings cannot be skipped.<br>When no value are set to "Year", "Month", and "Day", the transmission is executed at specified time<br>every day.<br>When no value are set to "Year" and "Month", the transmission is executed at specified time every<br>month.<br>When no value is set to "Year", the transmission is executed at specified time every year.<br>(Default: "(Blank)", Setting range: 00:00:00, January 1, 2000 to 23:59:59, December 31, 2099)|
|button<br>End||Saves the settings and closes the Supplementary setting screen.|
|button<br>Cancel||Closes the Supplementary setting screen without saving the settings.|

(a) "Block send data assurance per station" "Block receive data assurance per

station"

Section 6.6 (2))

**Table 6.32 Network types and default**

|Network type|Default|
|---|---|
|MNET/H mode (Control station)|Send and receive both deselected|
|MNET/10 mode (Control station)||
|MNET/H Extended mode (Control station)|Send and receive both selected|

##### 6 - 38 6.6 Parameter Settings Tab

<!-- page: 175 -->
**MELSECNET/H UTILITY**
# 6

###### 6.7 Target Settings Tab

Logical station numbers are set on this tab.
Logical station numbers are used when the target station is a multiple CPU system to
access the programmable controller other than control CPU in the target station.
Note that the logical station number setting is not required for the following access.

Page 6-41, "6.7 (4) Access that does not require a logical station No. setting"

**(1)** **Precaution for the Target settings tab**

Select a programmable controller CPU for the "Target module".

**(2)** **The Target settings tab**

**Figure 6.25 Target settings tab**

**Table 6.33 Description of the Target settings tab**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|Target module||Select the module to be configured.<br>(Default: "Slot 1")|
|Logical Sta. No.<br>Network No.<br>Sta. No.<br>Target CPU<br> button<br>Set||Specify the logical station No. of the module selected in "Target module".<br>(Default: 65, Setting range: 65 to 239)<br>The logical station No. is logical numbers to be set in "Sta. No." in Device monitoring utility and<br>MELSEC data link function (MELSECNET data link function).|
|Logical Sta. No.<br>Network No.<br>Sta. No.<br>Target CPU<br> button<br>Set|Network No.|Set the network No. of the CC-Link IE Controller Network module and MELSECNET/H module<br>controlled by the multiple CPU system.<br>(Default: 1, Setting range: 1 to 239)|
|Logical Sta. No.<br>Network No.<br>Sta. No.<br>Target CPU<br> button<br>Set|Sta. No.|Set the station No. of the CC-Link IE Controller Network module and MELSECNET/H module<br>controlled by the multiple CPU system.<br>(Default: 1, Setting range: 1 to 120)|
|Logical Sta. No.<br>Network No.<br>Sta. No.<br>Target CPU<br> button<br>Set|Target CPU|Set the CPU (CPU No. used in the multiple CPU system) to be accessed.<br>(Default: 1, Setting range: 1 to 4)|
|Logical Sta. No.<br>Network No.<br>Sta. No.<br>Target CPU<br> button<br>Set|button<br>Set|<br>Registers the settings (Logical Sta. No., Network No., Sta. No., and Target CPU) to the Target list.|

##### 6.7 Target Settings Tab 6 - 39

<!-- page: 176 -->
**MELSECNET/H UTILITY**
# 6

**Table 6.33 Description of the Target settings tab (continued)**

**(3)** **Access example**

When the settings in the following screen are applied in the below system, a
MELSECNET/H module controlled by the C Controller module can access to the CPU
No.4 via the MELSECNET/H module (controlled by CPU No. 2, network No. 1) by
using the logical station No. "65".
The access is also available by opening channel No. 51 and setting 65 for the station
No. in Device monitoring utility or a user program (MELSEC data link function).

module

**Figure 6.26 System configuration**

                      - 1 When CPU No. 4 cannot configure a multiple CPU system, access to the CPU No. 4 is not

available by using the logical station number.

The target settings for the above access is shown below.

**Figure 6.27 Target settings tab**

##### 6 - 40 6.7 Target Settings Tab

<!-- page: 177 -->
**MELSECNET/H UTILITY**
# 6

**(4)** **Access that does not require a logical station No. setting**

In the following access, use the station No. of a MELSECNET/H module on other
station.
The logical station number setting is not required.

**Figure 6.28 Access that does not require a logical station No. setting**

##### 6.7 Target Settings Tab 6 - 41

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 178 -->
**MELSECNET/H UTILITY**
# 6

###### 6.8 System menu

**(1)** **System menu**

Open the system menu of MELSECNET/H utility in any of the following four methods.

                    - Right-click on the title bar.

                    - Click the ( ) icon on the title bar.

                    - Press the [Alt] key and then the [ ] key.

                    - Right-click the icon ( ) on the task bar while pressing the [Shift] key.

**Figure 6.29 System menu**

**Table 6.34 Description of the System menu**

|Item|Description|
|---|---|
|Move, Minimize, Close|Refer to the Microsoft® Windows® manual.|
|Specify CPU type|Specifies a C Controller module to which parameters are set or to be monitored. (<br> Page 3-4,<br>Section 3.4)<br>This item is not selectable during monitoring.|
|C Controller setting utility|Starts C Controller setting utility. (<br> Page 4-1, CHAPTER 4)<br>While online, check that C Controller setting utility is connected to the same target device as for<br>MELSECNET/H utility.|
|Device monitoring utility|Starts Device monitoring utility. (<br> Page 8-1, CHAPTER 8)<br>While online, check that Device monitoring utility is connected to the same target device as for<br>MELSECNET/H utility.<br>For the Q06CCPU-V-B, Device monitoring utility is not available.|
|Version information|Opens the Version information screen. (<br> Page 6-43, Section 6.8 (2))|

##### 6 - 42 6.8 System menu

<!-- page: 179 -->
**MELSECNET/H UTILITY**
# 6

**(2)** **Version information screen**

Displays the version information of MELSECNET/H utility.

**Figure 6.30 Version information screen (Example: Version 3.01B)**

**Table 6.35 Description of the Version information screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

##### 6.8 System menu 6 - 43

<!-- page: 180 -->
**MELSECNET/H UTILITY**
# 6

###### 6.9 Precautions

**(1)** **Parameter details**

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

For details of each parameter, refer to Q Corresponding MELSECNET/H Network
System Reference Manual (PLC to PLC network).

**(2)** **Simultaneous use of utility**

Up to eight MELSECNET/H utilities can be simultaneously activated.

**(3)** **Written parameters**

Parameters written to the C Controller module take effect when the C Controller
module is powered off and then on or is reset.

**(4)** **Tabs available to operate offline**

When MELSECNET/H utility connection is offline, data can be set only in the
Parameter settings tab and the Target settings tab.
For the Q06CCPU-V-B, only parameters shown in the Target settings tab can be set.

**(5)** **Terminating Microsoft** [® ] **Windows** [®]

Do not terminate Microsoft [® ] Windows [®] while MELSECNET/H utility is running.

Terminate MELSECNET/H utility first and then Microsoft [® ] Windows [®] .

**(6)** **Connection during script file processing**

Connection from utility to a C Controller module may not be available during
processing a script file (while the RUN LED is flashing).
If the RUN LED remains flashing, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation) and troubleshoot the problem.

**(7)** **Time required for connection from each utility to the C Controller**

**module**
The following time is required for the C Controller module to connect to each utility
after power-on or reset.

                    - When executing a script file, "STARTUP.CMD":

Upon completion of the RUN LED flashing.
                    - When not executing a script file, "STARTUP.CMD":

Fifteen (15) seconds after completion of start or reset
Do not attempt a connection before the above time has elapsed after completion of
power-on or reset.
Changing "Priority" to a larger value in the Option tab of C Controller setting utility
increases the time after which the C Controller module can be connected.

##### 6 - 44 6.9 Precautions

<!-- page: 181 -->
**CC IE CONTROL UTILITY**
# 7

#### CHAPTER 7 CC IE CONTROL UTILITY

###### 7.1 CC IE Control Utility Function List

**Table 7.1 CC IE Control utility function list**

**page**

**Reference**

##### **1** **2** **3** **4** **5** **6** **7** **8**

Parameter setting file

saving/loading

Module information

display

Page 7-2

Target settings

Page 7-34

|Description|Applicability||
|---|---|---|
|**Description**|**Q12DCCPU**<br>**-V**|**Q06CCPU**<br>**-V**|
|Specifies a C Controller module for parameter setting and monitoring.|||
|Sets the C Controller module to which CC IE Control utility is to be<br>connected.|||
|Saves parameters set in CC IE Control utility into a file or loads the file.|||
|Displays information on the CC-Link IE Controller Network module (own<br>station) that is controlled by the connected C Controller module.<br>|||
|Reads, writes, or verifies CC-Link IE Controller Network parameters.|||
|Sets parameters for the CC-Link IE Controller Network modules.|||
|Sets a logical station number for access to a CPU module in a multiple<br>CPU system when a CC-Link IE Controller Network module is mounted in<br>the system.|||

: Applicable, : Applicable but partially restricted, : N/A

##### 7.1 CC IE Control Utility Function List 7 - 1

<!-- page: 182 -->
**CC IE CONTROL UTILITY**
# 7

###### 7.2 Module Information Tab

The Module information tab displays information of the CC-Link IE Controller Network
module (own station) that is controlled by the connected C Controller module.

**(1)** **Precautions for the Module information tab**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, click the

Start monitoring button or set the connection target again in the Connection

settings so that the communication can be restarted.

(b) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.

**(2)** **Module information tab**

**Figure 7.1 Module information tab**

**Table 7.2 Description of Module information tab**

|Item||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|
|Link device refresh time<br>Max.<br>Min.||Displays the total link device refresh time required to refresh the<br>MELSECNET/H and CC-Link IE Controller Networks, which are controlled<br>by the C Controller module (host CPU). (In increments of ms)|||
|Link device refresh time<br>Max.<br>Min.|Max.|Displays the maximum total link device refresh time recorded in the past.<br>When Link device refresh cycle(<br> Page 7-23, Section 7.5) is 0ms, "-"<br>appears.|||
|Link device refresh time<br>Max.<br>Min.|Min.|Displays the minimum total link device refresh time recorded in the past.<br>When Link device refresh cycle (<br> Page 7-23, Section 7.5) is 0ms, "-"<br>appears.|||

(To the next page)

##### 7 - 2 7.2 Module Information Tab

<!-- page: 183 -->
**CC IE CONTROL UTILITY**
# 7

**Table 7.2 Description of Module information tab (continued)**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|Corresponding<br>SB|Corresponding<br>SW|
|---|---|---|---|---|
|Link device refresh time<br>Current|||||
|Link device refresh time<br>Current|Current|Displays the current total link device refresh time.<br>When Link device refresh cycle(<br> Page 7-23, Section 7.5) is 0ms, "-"<br>appears.|||
|button<br>Diagnostics||Displays the "CC IE Control Network diagnostics result" screen.<br>(<br> Page 7-5, Section 7.3)<br>This button cannot be clicked in the offline status.<br>|||
|or<br> button<br>Start monitoring<br>Stop monitoring||Starts or stops monitoring the CC-Link IE Controller Network module.<br>"*" flashes in the upper right of the button during monitoring.<br>These buttons are disabled in the offline status.|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW||Displays CC-Link IE Controller Network module information in order of<br>start I/O No.|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|Start I/O No.|Displays the start I/O No. of the CC-Link IE Controller Network module.|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|Channel No.|Displays the channel No. of the CC-Link IE Controller Network module.<br>When the "Channel No." parameter is not specified (<br> Page 7-23,<br>Section 7.5), "-" appears.|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|Network No.|Displays the network No. of the CC-Link IE Controller Network module.<br>When the "Network No." parameter is not specified (<br> Page 7-23,<br>Section 7.5), "-" appears.||SW0040|
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|Group No.|Displays the group No. of the CC-Link IE Controller Network module.<br>When the "Group No." parameter is not specified (<br> Page 7-23,<br>Section 7.5), "-" appears.)||SW0041|
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|Sta. No.|Displays the station No. of the CC-Link IE Controller Network module.||SW0042|
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|Type|Displays the type of the CC-Link IE Controller Network module.|SB0044||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|Status|Displays the communication status of the CC-Link IE Controller Network<br>module as one of the following.<br>• In data link<br>• Suspend data link<br>• Baton passing<br>• Suspend baton pass<br>• Offline testing<br>• Offline||SW0047|
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|Link scan time|Displays the link scan time of the CC-Link IE Controller Network module.<br>(In increments of ms)|||
|1 Slot to 4 Slot<br>Start I/O No.<br>Channel No.<br>Network No.<br>Group No.<br>Sta. No.<br>Type<br>Status<br>Link scan time<br> button<br>Save SB/SW|button<br>Save SB/SW|Saves information of the CC-Link IE Controller Network module's link<br>special relay (SB) and link special register (SW) into a CSV file. (<br> <br>Page 7-4, Section 7.2 (3))|||

##### 7.2 Module Information Tab 7 - 3

<!-- page: 184 -->
**CC IE CONTROL UTILITY**
# 7

**(3)** **Specifications of the SB/SW save file**

A file format can be selected in "Save as type" on the following screen.

**Figure 7.2 SaveAs screen**

To use the text data of the SB/SW save file in a user program etc, select "SBSWSave
File(*.csv)" when saving.

To use them on Microsoft [® ] Excel etc., select "SBSWSave File[Form2](*.csv)" when
saving.

When "SBSWSave File(*.csv)" is selected When "SBSWSave File[Form2](*.csv)" is selected

**Figure 7.3 Example of SB/SW save files**

The folder of the SB/SW save file is "C:\MELSEC\CCPU\Param" by default (when
SW3PVC-CCPU has been installed in "C:\MELSEC").

##### 7 - 4 7.2 Module Information Tab

<!-- page: 185 -->
**CC IE CONTROL UTILITY**
# 7

###### 7.3 Diagnostics Result Screen

Clicking the Diagnostics button in the <<Module information>> tab displays this
screen.

**Figure 7.4 CC IE Control Network diagnostics result screen**

###### **POINT**

When there are two or more CC-Link IE Controller Network modules that are
controlled by the C Controller module, the following "Select diagnostics
destination" window is displayed prior to "CC IE Control Network diagnostics
result".

Select a network to be diagnosed and click the OK button.

**Figure 7.5 Select diagnostics destination screen**

##### 7.3 Diagnostics Result Screen 7 - 5

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 186 -->
7 - 6
7.3 Diagnostics Result Screen

7
CC IE CONTROL UTILITY
Table 7.3 Description of Select diagnostics destination
Item
Description
 button
Displays the Select diagnostics destination" screen when there are two or more CC-Link IE Controller
Network modules that are controlled by the C Controller module.
Change the network to one that is to be diagnosed.
Selected station
Entering a station No. and clicking the
 button changes the display to the one for the
selected station.
The status of the selected station is displayed in the "Network device status of selected station" area.
(Default: Station No. of the connected station, Setting range: 1 to 120)
 button
Determines the entry in "Selected station".
 button
Starts automatic updating of "CC IE Control Network diagnostics result".
 button
Stops automatic updating of "CC IE Control Network diagnostics result".
Network information
Displays the link status and station status of the network.
(
 Page 7-7, Section 7.3 (1))
Network device status of selected
station
Displays the detailed information on the selected station.
(
 Page 7-10, Section 7.3 (2))
 button
Displays the "Communication Test" screen.
(
 Page 7-13, Section 7.3 (3))
 button
Displays the "Link start/stop" screen.
(
 Page 7-15, Section 7.3 (4))
 button
Displays the "Logging" screen.
(
 Page 7-16, Section 7.3 (5))
 button
Closes the "CC IE Control Network diagnostics result" screen.
Change module
Change station
Change station
Start monitoring
Stop monitoring
Communication test
Link start/stop
Logging
Close

<!-- page: 187 -->
**CC IE CONTROL UTILITY**
# 7

**(1)** **Network information**

The link status and station status of the network are displayed.

**Figure 7.6 Network information display**

**Table 7.4 Description of Network information display**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Module|Displays the module on the network, which is being diagnosed.<br>The number corresponds to one of Slots 1 to 4 on the "Module information" screen.|
|Network No.|Displays the network No. of the network being diagnosed.|
|Total no. of stations|Displays the total number of connected and reserved stations.|
|I/O master station|Displays the station No. of the I/O master station on the network being diagnosed.|
|Link scan time|Displays the current link scan time. (In increments of ms)|
|Icons|Displays each station status or inter-station status.<br>(<br> Page 7-8, Section 7.3 (1) (a))|
|button<br>Prev|Switches the screen when the total number of stations is 61 or more.|
|button<br>Next||

##### 7.3 Diagnostics Result Screen 7 - 7

<!-- page: 188 -->
**CC IE CONTROL UTILITY**
# 7

(a) Icons

Each icon represents its station status or inter-station status.

1)

2)

3)

4)

**Figure 7.7 Displaying each station status and inter-station status**

1) Station No.
Station No. of each CC-Link IE Controller Network module is displayed.

2) Connected
This word is shown for the station connected to the CC IE Control utility (own
station).

3) Icons
The meanings of the icons are listed below.

**Table 7.5 Descriptions of icons**

|Icon|Description|
|---|---|
||Normally operating station|
||Faulty station<br>Although cyclic transmission is performed, a fault has occurred on any of the following:<br>•CC-Link IE Controller Network module<br>•CC-Link IE Controller Network interface board<br>•Cable|
||Faulty station (Cyclic station is stopped.)|
||Disconnected station (black)|
||Reserved station (gray)|
||Selected station (an icon in a green frame)<br>•To select, click a station icon, or move the focus with the left and right arrow keys and<br>press the space key.<br>•The detailed information is displayed in "Network device status of selected station".<br>•Disconnected or reserved stations are not selectable.|
||Being focused (an icon in a dotted line frame)<br>•To make it selected, press the space key.<br>•Disconnected or reserved stations are not selectable.|
||Communication error<br>•Selecting the station next to a faulty station will display the detailed information in the<br>"Network device status of selected station" area.|

4) Present control station and Specified control station
Present control station: Station that is actually operating as a control station
Specified control station: Control station that is set with a parameter

##### 7 - 8 7.3 Diagnostics Result Screen

<!-- page: 189 -->
**CC IE CONTROL UTILITY**
# 7

(b) Position of a disconnected station

1) If the station has obtained normal connection information
The disconnected station is displayed in the position where it was connected
when it was normal.

**Figure 7.8 When the disconnected station has obtained normal connection information**

Conditions and timing for normal connection information acquisition
When all of the following conditions are met, normal connection information is
stored in a CC-Link IE Controller Network module.

                        - All stations are in data link status. (Cyclic transmission status of each

station (SB00B0) is off.)
                        - No loopback station (Loopback status (SB0065) is off.)
                        - No station has a parameter error. (Parameter status of each station

(SB00E0) is off.)
                        - The number of actually connected stations is the same as the total

number of stations (except reserved stations) set on the control station.
If all the above conditions are met again after any of them was not met, the
normal connection information will be updated.

###### **POINT**

(1) For acquisition of normal connection information, there are restrictions on the

version of the CC-Link IE Controller Network module that is directly
connected to CC IE Control utility.
Check the version of the CC-Link IE Controller Network module.

CC-Link IE Controller Network Reference Manual
(2) After acquisition of normal connection information, if the network configuration

is changed with a cable or station disconnected, the changes cannot be
displayed correctly.
Update the information as instructed below.
(If the network has an error, however, normal connection information cannot
be obtained, and the condition is displayed as it is.)

                        - Set Normal connection information refresh instruction (SB000C) to on.

CC-Link IE Controller Network Reference Manual
                        - Power off and then on, or reset the connected station.
                        - Take corrective actions to set all stations into normal states.
(3) If a station that is not included in the normal connection information is added,

it is displayed on the IN side of the CC IE Control utility connected station.

2) If the station has not obtained normal connection information
A disconnected station is displayed on the IN side of the CC IE Control utility
connected station.

**Figure 7.9 When the disconnected station has not obtained normal connection information**
##### 7.3 Diagnostics Result Screen 7 - 9

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 190 -->
**CC IE CONTROL UTILITY**
# 7

**(2)** **Network device status of selected station**

The detailed information of a selected station is displayed.

**Figure 7.10 Network device status of selected station**

**Table 7.6 Description of Network device status of selected station**

|Item|Display|Description|
|---|---|---|
|Group No.||Displays the group No. of the selected station.<br>(Range: 0 to 32)|
|Mode||Displays the mode of the selected station.<br>(Display item: "Online", "Line test")|
|Operating status||Normal operation|
|Operating status||Error (data link continued) (yellow)|
|Operating status||Error (data link stopped) (red)|
|LEDs of selected station<br>network device||Displays the operating status of the selected station.<br>(<br> Page 7-11, Section 7.3 (2) (a))|
|Communication status||In data link|
|Communication status||Cable disconnection|
|Communication status||Communication error (other than cable disconnection)|
|Communication status||Module error (CC-Link IE Controller Network parameter error or<br>transient transmission error)|
|Error details button|, etc.|Displayed in the faulty area.<br>(<br> Page 7-12, Section 7.3 (2) (b))|

##### 7 - 10 7.3 Diagnostics Result Screen

<!-- page: 191 -->
**CC IE CONTROL UTILITY**
# 7

(a) LEDs of the selected station network device

The operating status of the selected station is displayed.

**Figure 7.11 LEDs of the selected station network device**

**Table 7.7 Description of LEDs of the selected station network device**

|LED|LED status|Description|
|---|---|---|
|RUN|On, green|In normal operation|
|RUN|Off|Hardware fault or watchdog timer error|
|MODE|On, green|Online mode|
|MODE|Flashing, green|Test mode|
|MODE|Off|Offline mode|
|SD|On, green|Sending data|
|SD|Off|Not yet sending data|
|ERR.|On, red|•Received data are erroneous. (Receive frame error)<br>•A certain level frame error has occurred between stations.<br>•Control station or station No. is duplicated.<br>•Cables are disconnected or incorrectly connected between OUT and IN.<br>•Network parameters are corrupted, or some settings (reserved station setting, total number of<br>stations, network No., etc.) are inconsistent between control and normal stations.|
|ERR.|Off|Normal status|
|PRM|On, green|Operating as a control station|
|PRM|Off|Operating as a normal station|
|D LINK|On, green|In data link (cyclic transmission operated)|
|D LINK|Flashing, green|In data link (cyclic transmission stopped)|
|D LINK|Off|Not yet in data link (being disconnected)|
|RD|On, green|Receiving data|
|RD|Off|Not yet receiving data|
|EXT.PW*1|On, green|External power is being supplied|
|EXT.PW*1|Off|External power not yet supplied|

                      - 1 Displayed only when the module is equipped with an external power supply.

##### 7.3 Diagnostics Result Screen 7 - 11

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 192 -->
**CC IE CONTROL UTILITY**
# 7

(b) Error details button

Clicking the button displays the "Error details" screen.
The detailed information, error factor, and troubleshooting tips are displayed.

**Figure 7.12 Error details screen**

##### 7 - 12 7.3 Diagnostics Result Screen

<!-- page: 193 -->
**CC IE CONTROL UTILITY**
# 7

**(3)** **Communication Test screen**

The route from the own station to the specified destination is displayed on this screen,
and whether transient transmissions can be performed correctly or not is checked.
Upon completion of the communication test, the test result is displayed.
If an error occurs, take actions according to the error message.

**Figure 7.13 Communication Test screen**

**Table 7.8 Description of Communication Test screen**

|Item||Description|
|---|---|---|
|Communication test details<br>Network No.<br>Station No.<br>Length<br>Communication count<br>W.D.T.<br> button<br>Execute test||Set the destination and communication data.|
|Communication test details<br>Network No.<br>Station No.<br>Length<br>Communication count<br>W.D.T.<br> button<br>Execute test|Network No.|Set a network No. of the destination.<br>(Default:1, Setting range: 1 to 239)|
|Communication test details<br>Network No.<br>Station No.<br>Length<br>Communication count<br>W.D.T.<br> button<br>Execute test|Station No.|Set a station No. of the destination.<br>(Default: 1, Setting range: 0 (I/O master station), 1 to 120 (control/normal station))|
|Communication test details<br>Network No.<br>Station No.<br>Length<br>Communication count<br>W.D.T.<br> button<br>Execute test|Length|Set a communication data length.<br>(Default: 100, Setting range: 1 to 900)|
|Communication test details<br>Network No.<br>Station No.<br>Length<br>Communication count<br>W.D.T.<br> button<br>Execute test|Communication count|Specify how many times the communication is to be made.<br>(Default: 1, Setting range: 1 to 100)|
|Communication test details<br>Network No.<br>Station No.<br>Length<br>Communication count<br>W.D.T.<br> button<br>Execute test|W.D.T.|Set a timeout time for the communication test (in units of seconds).<br>(Default: 5, Setting range: 1 to 100)|
|Communication test details<br>Network No.<br>Station No.<br>Length<br>Communication count<br>W.D.T.<br> button<br>Execute test|button<br>Execute test|Executes the communication test.|
|Communication test result<br><<Outward>> tab<br><<Inward>> tab<br>Network No.<br>Station No.||Displays the destination and communication data.|
|Communication test result<br><<Outward>> tab<br><<Inward>> tab<br>Network No.<br>Station No.|<<Outward>> tab|Displays the numbers of the networks and stations that are on the route from the source station<br>(connected station) to the specified destination.|
|Communication test result<br><<Outward>> tab<br><<Inward>> tab<br>Network No.<br>Station No.|<<Inward>> tab|Displays the numbers of the networks and stations that are on the route back from the specified<br>destination to the source station (connected station).|
|Communication test result<br><<Outward>> tab<br><<Inward>> tab<br>Network No.<br>Station No.|Network No.|Displays the network No. of the turn-around point on the way from the source station (connected<br>station) to the specified destination.<br>(Range: 1 to 239)<br>|
|Communication test result<br><<Outward>> tab<br><<Inward>> tab<br>Network No.<br>Station No.|Station No.|Displays the station No. of the turn-around point on the way from the source station (connected<br>station) to the specified destination).<br>(Range: 0 to 120)|

(To the next page)

##### 7.3 Diagnostics Result Screen 7 - 13

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 194 -->
**CC IE CONTROL UTILITY**
# 7

**Table 7.8 Description of Communication Test screen (continued)**

|Item||Description|
|---|---|---|
|Own station<br>Network No.<br>Station No.||Displays the information on the own (connected) station.|
|Own station<br>Network No.<br>Station No.|Network No.|Displays the network No. of the own (connected) station.|
|Own station<br>Network No.<br>Station No.|Station No.|Displays the station No. of the own (connected9 station.|
|Communication information<br>Communication count<br>Communication time||Displays the communication information.|
|Communication information<br>Communication count<br>Communication time|Communication count|Displays how many times the communication has been made.<br>(Range: 1 to 100)|
|Communication information<br>Communication count<br>Communication time|Communication time|Displays the communication time. (In increments of 100ms)<br>(Range: 0 or greater)|
|Destination<br>Network No.<br>Station No.||Displays the information on the destination.|
|Destination<br>Network No.<br>Station No.|Network No.|Displays the network No. that was entered in the Target settings.|
|Destination<br>Network No.<br>Station No.|Station No.|Displays the station No. that was entered in the Target settings.|
|button<br>Close||Closes the "Communication Test" screen.|

On the default screen, only the communication test setting area is displayed as
below.

**Figure 7.14 Default Communication Test screen**

##### 7 - 14 7.3 Diagnostics Result Screen

<!-- page: 195 -->
**CC IE CONTROL UTILITY**
# 7

**(4)** **Link start/stop screen**

From this screen, data link of the specified station can be started or stopped.

**Figure 7.15 Link start/stop screen**

**Table 7.9 Description of Link start/stop screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|Network information<br>Network<br>Type<br>Network No.<br>Group No.<br>Station No.||Displays the information on the selected network (own station).|
|Network information<br>Network<br>Type<br>Network No.<br>Group No.<br>Station No.|Network|Displays the name of the selected network (own station).<br>(Display item: "CC IE Control" (fixed))|
|Network information<br>Network<br>Type<br>Network No.<br>Group No.<br>Station No.|Type<br>|Displayed the station type of the selected network (own station).<br>(Display item: "Controller network control station", "Controller network normal station")<br>|
|Network information<br>Network<br>Type<br>Network No.<br>Group No.<br>Station No.|Network No.|Displays the network No. of the selected network (own station).|
|Network information<br>Network<br>Type<br>Network No.<br>Group No.<br>Station No.|Group No.|Displays the group No. of the selected network (own station).|
|Network information<br>Network<br>Type<br>Network No.<br>Group No.<br>Station No.|Station No.|Displays the station No. of the selected network (own station).|
|Status of all stations<br>Selected/non-selected<br>Station No.<br>Link status<br>Group<br>Type||Displays the information on each station that is connected to the selected network (own station).|
|Status of all stations<br>Selected/non-selected<br>Station No.<br>Link status<br>Group<br>Type|Selected/non-selected|Select a station to start or stop the link.<br>By right-clicking on each information area in "Status of all stations", a pop-up menu appears.<br>From the pop-up menu, the displayed status can be changed.<br>(Default: Not checked (Link start or stop))|
|Status of all stations<br>Selected/non-selected<br>Station No.<br>Link status<br>Group<br>Type|Station No.|Displays station No. on the specified network.<br>Reserved station numbers are not displayed.<br>(Range: 1 to 120)|
|Status of all stations<br>Selected/non-selected<br>Station No.<br>Link status<br>Group<br>Type|Link status|Displays the link status of a station on the specified network.<br>(Display item: "Linking (blue)", "Suspended (red)")|
|Status of all stations<br>Selected/non-selected<br>Station No.<br>Link status<br>Group<br>Type|Group|Displays the group No. of a station on the specified network.<br>(Range: 0 to 32)|
|Status of all stations<br>Selected/non-selected<br>Station No.<br>Link status<br>Group<br>Type|Type|Displays the type of a station on the specified network.<br>(Display item: "Control station", "Normal station")|
|Link start/stop<br> button<br>Execute||Specify the link start or stop.<br>When "Forced start" is selected, the link can be started from a station other than the stop-requested station.<br>(Default: "Start")|
|Link start/stop<br> button<br>Execute|button<br>Execute|Executes the operation selected in the Link start/stop setting for the selected station.|
|button<br>Close||Closes the "Link start/stop" screen.|

##### 7.3 Diagnostics Result Screen 7 - 15

<!-- page: 196 -->
**CC IE CONTROL UTILITY**
# 7

**(5)** **Logging screen**

Transmission pass switching and transient transmission error logs can be monitored,
and error information can be cleared.

<<Monitoring details>> tab <<Clear error>> tab

**Figure 7.16 Logging screen**

**Table 7.10 Description of Logging screen**

|Item||Description|
|---|---|---|
|Connected station<br>Network No.<br>Group No.<br>Station No.||Displays the information on the connected stations.|
|Connected station<br>Network No.<br>Group No.<br>Station No.|Network No.|Displays the network No. of the connected station.<br>(Range: 1 to 239)|
|Connected station<br>Network No.<br>Group No.<br>Station No.|Group No.|Displays the group No. of the connected station.<br>(Range: 0 to 32)|
|Connected station<br>Network No.<br>Group No.<br>Station No.|Station No.|Displays the station No. of the connected station.<br>(Range: 1 to 120)|

##### 7 - 16 7.3 Diagnostics Result Screen

(To the next page)

<!-- page: 197 -->
**CC IE CONTROL UTILITY**
# 7

**Table 7.10 Description of Logging screen (continued)**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|||Description|
|---|---|---|---|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|||Displays logs in the Transmission path switch and Transient transmission error areas.|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time||Up to 100 transmission path switch logs can be displayed.<br>If more than 100 logs have occurred, the oldest log will be deleted to record the latest log.|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time|Loop status|Displays the information on the transmission lines on the entire network.<br>(Display item: "Normal", "Loopback", "Error in all stations")|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time|Loopback station IN|Displays the station No. of the station where an IN-side loopback has occurred.<br>(Range: 1 to 120)|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time|Loopback station OUT|Displays the station No. of the station where an OUT-side loopback has occurred.<br>(Range: 1 to 120)|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time|Date/time|Displays the date and time at which the transmission path was switched.|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time||Displays up to 100 transient transmission error logs.<br>If more than 100 logs have occurred, the oldest log will be deleted to record the latest log.|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time|Error code|Displays error codes.<br>For details of the error codes, refer to the CC-Link IE Controller Network Reference Manual.|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time|Target network|When a transient transmission error has occurred, the network No. of the error-detected station<br>is displayed.<br>(Range: 1 to 239)|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time|Target station No.|When a transient transmission error has occurred, the station No. of the error-detected station<br>is displayed.<br>(Range: 1 to 120)|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time|Date/time|Displays the date and time at which the transient transmission error occurred.|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|button<br>Save error log||Saves the <<Monitoring details>> tab data to a CSV file.<br>Select a CSV file format by clicking the<br> button.<br>(<br> Page 7-19, Section 7.3 (6))<br>•Drive/Path: Specify where the CSV file is saved.<br>•File name: Specify a name for the CSV file to be saved.(*.csv)<br>Browse|
|<<Monitoring details>> tab<br>Transmission path switch<br>Loop status<br>Loopback station IN<br>Loopback station OUT<br>Date/time<br>Transient transmission error<br>Error code<br>Target network<br>Target station No.<br>Date/time<br> button<br> button<br> button<br>Save error log<br>Start monitoring<br>Stop monitoring|button<br> button<br>Start monitoring<br>Stop monitoring||Starts or stops the on-screen Logging monitoring.<br>During monitoring, the<br> button is enabled.<br>While monitoring is stopped, the<br> button is enabled.<br>When a utility communication error has occurred, the<br> and<br> <br>buttons will be disabled.<br>Start monitoring<br>Start monitoring<br>Start monitoring<br>Stop monitoring|

(To the next page)

##### 7.3 Diagnostics Result Screen 7 - 17

<!-- page: 198 -->
7 - 18
7.3 Diagnostics Result Screen

7
CC IE CONTROL UTILITY
Table 7.10 Description of Logging screen (continued)
Item
Description
<<Clear error>> tab
Clears the errors.
Clear communication error counter
The communication error counter can be cleared to zeros.
(Default: Checked (Clears to 0))
Clear IN side transmission error
counter
The areas for detected IN-side line errors (SW0068, SW0069, SB006E, SB0140, SW0074, and
SW0140 to SW0147) can be cleared to zeros.
(Default: Checked (Clears to 0))
Clear OUT side transmission error
counter
The areas for detected OUT-side line errors (SB006F, SB0150, SW006A, SW006B, SW0084,
and SW0150 to SW0157) can be cleared to zeros.
(Default: Checked (Clears to 0))
Clear loop switching counter
The areas for path switch detection of the own station (SB008E, SB0160, SW006E, and
SW0160 to SW0167) can be cleared to zeros.
(Default: Checked (Clears to 0))
Clear transient transmission error
The areas for transient transmission errors of the own station (SB008F, SB0170, SW006F, and
SW0170 to SW0177) cam be cleared to zeros.
(Default: Checked (Clears to 0))
 button
Clears the selected information.
 button
Closes the "Logging" screen.
The 17th and later logs displayed are deleted when this screen is closed.
To save all of the displayed logs, click the "Save error log" button.
Clear error info.
Close

<!-- page: 199 -->
**CC IE CONTROL UTILITY**
# 7

**(6)** **Specifications of the error log file**

A file format can be selected in "Files of type" on the following screen.

To save the file, go back to the error log save screen by clicking the Open button
after selecting the format.

**Figure 7.17 Open screen**

To use the text data of the SB/SW save file in a user program etc, select "Error Log
File(*.csv)" when saving.

To use them on Microsoft [® ] Excel etc., select "Error Log File[Form2](*.csv)" when
saving.

(a) For Transmission path switch

The following data are saved in an error log file for transmission path switch.

                     - Loop status
                     - Loopback station No. (IN side)
                     - Loopback station No. (OUT side)
                     - Date and time
The following is an example error log file for transmission path switch.

When "Error Log File(*.csv)" is selected When "Error Log File[Form2](*.csv)" is selected

**Figure 7.18 Examples of error log files (Transmission path switch)**

(b) For Transient transmission error

The following data are saved in an error log file for transient transmission errors.

               - Error code
              - Network No.
               - Station No.
              - Date and time
The following is an example error log file for transient transmission errors.

When "Error Log File(*.csv)" is selected When "Error Log File[Form2](*.csv)" is selected

**Figure 7.19 Examples of error log files (Transient transmission error)**

##### **1** **2** **3** **4** **5** **6** **7** **8**

Only the logs displayed in the <<Monitoring details>> tab can be saved in an error

log file by clicking the Save error log button.

##### 7.3 Diagnostics Result Screen 7 - 19

<!-- page: 200 -->
**CC IE CONTROL UTILITY**
# 7

###### 7.4 Online Operation Tab

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

The CC-Link IE Controller Network parameters can be read, written, or verified from this
tab.

**(1)** **Precautions for the Online operation tab**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) During reset

Communications are not available while the C Controller module is being reset.
Start communications after the reset is complete.

(c) The drive to which parameters are written

When writing parameters from each of the utilities to the following C Controller
module, write them to the same drive.

                      - Q12DCCPU-V whose serial No. (first five digits) is "12042" or later
If the parameters are written to different drives, those of the drive, which include C
Controller setting parameters, will take effect.

**(2)** **Online operation tab**

**Figure 7.20 Online operation tab**

**Table 7.11 Description of Online operation tab**

|Item|Description|
|---|---|
|Target drive|Set a target drive for reading, writing, or verifying parameters.*1<br>This setting is not available for the Q06CCPU-V(-B).<br>(Default: Parameter boot drive)|

- 1 For the drives to which parameters can be written (user memory), refer to the C Controller Module

User's Manual (Hardware Design, Function Explanation).

(To the next page)

##### 7 - 20 7.4 Online Operation Tab

<!-- page: 201 -->
7
CC IE CONTROL UTILITY
7.4 Online Operation Tab

7 - 21
1
OVERVIEW
2
INSTALLATION AND
UNINSTALLATION OF
SOFTWARE PACKAGE
3
COMMON UTILITY
OPERATIONS
4
C CONTROLLER
SETTING UTILITY
5
CC-LINK UTILITY
6
MELSECNET/H UTILITY
7
CC IE CONTROL UTILITY
8
DEVICE MONITORING
UTILITY
Remark
Reading, writing, and verification are available while the C Controller module is
connected online to the development environment (personal computer).
Table 7.11 Description of Online operation tab (continued)
Item
Description
Read parameters
 button
Reads CC-Link IE Controller Network parameters from the C Controller module.
Write parameters
 button
Writes CC-Link IE Controller Network parameters to the C Controller module.
The written parameters take effect when the C Controller module is powered off and then on or is
reset.
Parameters can be written only when "Write authority" is selected in Connection settings. If "Write
authority" is not selected, select it in the Connection settings screen before writing parameters.
(
 Page 3-5, Section 3.5)
Verify parameters
 button
Check for consistency between the CC-Link IE Controller Network parameters of the C Controller
module and those set in CC IE Control utility.
The verification results are shown in a message box.
If a mismatch is found, a message appears and prompts the user to save the results to a file.
(
 Page 7-22, Section 7.4 (3))
Parameter settings
Target settings
Online operation
Module information
Read
Write
Verify

<!-- page: 202 -->
**CC IE CONTROL UTILITY**
# 7

**(3)** **Verification results file**

If a mismatch is found, a message appears and prompts the user to save the results
to a file.

To save a verification results file, click the Yes button and enter appropriate data on
the following screen.
The verification results file is saved in text format.
For "Save as" operations, refer to the following.

Page 3-14, Section 3.8

**Figure 7.21 Save As screen**

The following is an example of a verification results file.

The default folder for saving a verification results file is
"C:\MELSEC\CCPU\Param" (when SW3PVC-CCPU has been installed in
"C:\MELSEC").

##### 7 - 22 7.4 Online Operation Tab

<!-- page: 203 -->
**CC IE CONTROL UTILITY**
# 7

###### 7.5 Parameter Settings Tab

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

Parameters of the CC-Link IE Controller Network module can be set in this tab.

**(1)** **Precautions for the Parameter settings tab**

(a) Link device refresh cycle and Routing parameter

"Link device refresh cycle" and "Routing parameter" are parameters common to
MELSECNET/H.
When some of the set values written from MELSECNET/H utility are different from

those set in this utility, clicking the Write button in <<Online operation>> will
display the following dialog box.

**Figure 7.22 Dialog box**

**(2)** **Parameter settings tab**

**Figure 7.23 Parameter settings tab**

**Table 7.12 Description of Parameter settings tab**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Number of modules|<br>Set the number of CC-Link IE Controller Network modules that are to be controlled by the C<br>Controller module.<br>Selecting "(Blank)" means no setting (Setting cleared).<br>(Default: "(Blank)")|

##### 7.5 Parameter Settings Tab 7 - 23

<!-- page: 204 -->
**CC IE CONTROL UTILITY**
# 7

**Table 7.12 Description of Parameter settings tab (continued)**

|Item||Description|
|---|---|---|
|Link device refresh cycle||Set a refresh cycle for link devices. (In increments of ms)<br>When using both the CC-Link IE Controller Network and MELSECNET/H network, set the same<br>value as the value set in MELSECNET/H utility.<br>To enable the "Block data assurance per station" setting (<br> Page 7-33, Section 7.5 (7)), enter<br>10ms or more for "Link device refresh cycle", and set refresh parameters.<br>Setting 0 for "Link device refresh cycle" disables any refresh with all refresh parameter settings<br>deleted, and disables the<br> button.<br>(Default: 100, Setting range: 0, 10 to 1000)<br>For further details, refer to the C Controller Module User's Manual (Hardware Design, Function<br>Explanation).<br>Refresh parameters|
|button<br>Routing parameter||Displays the "Routing parameter settings" screen. (<br> Page 7-25, Section 7.5 (3))|
|Target module||Select a module to configure. (Default: 1)<br>The numbers for this item will be automatically rearranged in ascending order of start I/O numbers<br>when saving the parameter setting file or when switching the tab.|
|Start I/O No.||Set a start I/O No. of a CC-Link IE Controller Network module.<br>(Setting range: 0 to FE0H (The set value must be unique, and not duplicated with the one for<br>another CC-Link IE Controller Network module.))|
|Channel No.||Set a channel No. of a CC-Link IE Controller Network module.<br>The set value is used to open the channel from Device monitoring utility or a user program<br>(MELSEC data link functions).<br>Channel No. must be unique, and not duplicated with the one for another CC-Link IE Controller<br>Network module.|
|button<br>Default||Sets the operation settings, network range assignments, and refresh parameters to default values.|
|button<br>Check||Checks for any setting error.|
|button<br>Refresh parameters||Displays the "Refresh parameter settings" screen. (<br> Page 7-27, Section 7.5 (4))<br>To enable the Block data assurance per station" setting (<br> Page 7-33, Section 7.5 (7)), enter<br>10ms or more for "Link device refresh cycle", and set refresh parameters.|
|button<br>Network range assignment||Displays the "Network range assignment" screen. (<br> Page 7-29, Section 7.5 (5))<br>When "CC IE Control (Control station)" is selected for "Network type", this button is enabled.|
|Operation settings<br>Network type<br>Mode<br>Network No.<br>Group No.<br>Station No.||Specify the CC-Link IE Controller Network module operation.|
|Operation settings<br>Network type<br>Mode<br>Network No.<br>Group No.<br>Station No.|Network type|Set a type of the CC-Link IE Controller Network module.<br>(Default: "CC IE Control (Control station)")|
|Operation settings<br>Network type<br>Mode<br>Network No.<br>Group No.<br>Station No.|Mode|Set a mode of the CC-Link IE Controller Network module.<br>"Line test" can be set when "CC IE Control (Control station)" is selected for "Network type".<br>(Default: "Online")|
|Operation settings<br>Network type<br>Mode<br>Network No.<br>Group No.<br>Station No.|Network No.|Set a network No. of the CC-Link IE Controller Network module.<br>(Default: 1, Setting range: 1 to 239)|
|Operation settings<br>Network type<br>Mode<br>Network No.<br>Group No.<br>Station No.|Group No.|Set a group No. of the CC-Link IE Controller Network module.<br>(Default: 0, Setting range: 0 to 32)|
|Operation settings<br>Network type<br>Mode<br>Network No.<br>Group No.<br>Station No.|Station No.|Set a station No. of the CC-Link IE Controller Network module.<br>(Default: 1, Setting range: 1 to 120)|

##### 7 - 24 7.5 Parameter Settings Tab

<!-- page: 205 -->
**CC IE CONTROL UTILITY**
# 7

**(3)** **Routing parameter settings screen**

The transfer target network, relay network, and relay station can be specified on this
screen.

###### **POINT**

1. The CC-Link IE Controller Network module controlled by a C Controller
module cannot be a relay station that is supposed to act as a bridge.
As a relay station, use a CC-Link IE Controller Network module controlled by
a programmable controller CPU with which multiple network systems can be
constructed.
2. Common routing parameters must be used for the following channels.
Different settings for each channel No. are not allowed.

                          - CC-Link IE Controller Network (Channel No.151 to 154)
                          - MELSECNET/H (Channel No.51 to 54)

**Figure 7.24 Routing parameter settings screen**

**Table 7.13 Description of Routing parameter settings screen**

|Item|Description|
|---|---|
|Transfer target network No.|Set a transfer target network No.<br>(Default: "(Blank)", Setting range: 1 to 239)|
|Relay network No.|Set a relay network No.<br>(Default: "(Blank)", Setting range: 1 to 239)|
|Relay station No.|Set a relay station No.<br>(Default: "(Blank)", Setting range: 1 to 120)|

(To the next page)

##### 7.5 Parameter Settings Tab 7 - 25

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 206 -->
7 - 26
7.5 Parameter Settings Tab

7
CC IE CONTROL UTILITY
Table 7.13 Description of Routing parameter settings screen (continued)
Item
Description
Max. size of transient transmission via
other network No.
For each channel No, set the maximum size of transient transmission data sent from a user
program via another network (No.)
Channel No.151 to
Channel No.154
For each channel, set the maximum size of transient transmission data sent to another network
(No.) via a CC-Link IE Controller Network module.
Only when all of the relay and target stations of the transient transmission are MELSEC-Q series
network modules, select 960 words.
Select 480 words if a module other than the MELSEC-Q series network modules is included in the
relay and target stations. Setting 960 words in this case may truncate some of the data, disabling
normal transient transmission.
(Default: 480 words)
 button
Clears the "Transfer target network No.", "Relay network No.", and "Relay station No." settings.
 button
Checks the "Transfer target network No.", "Relay network No.", and "Relay station No." settings.
 button
Saves the settings and closes the "Routing parameter settings" screen.
 button
Closes the "Routing parameters settings" screen without saving the settings.
Clear
Check
End
Cancel

<!-- page: 207 -->
**CC IE CONTROL UTILITY**
# 7

**(4)** **Refresh parameter settings screen**

Refresh parameters are set on this screen.

**Figure 7.25 Refresh parameter settings screen**

**Table 7.14 Description of Refresh parameter settings screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item||Description|
|---|---|---|
|Assignment method||How to enter the device range data can be switched between Points/Start and Start/End styles.<br>(Default: "Start/End")|
|Link side<br>Device name<br>Points<br>Start<br>End||Set refresh parameters of the module selected on the "Parameter settings" tab.<br>Up to 64 refresh parameters can be set.<br>Since duplicated device setting is not allowed, prevent any overlapped settings.|
|Link side<br>Device name<br>Points<br>Start<br>End|Device name|Set a link device name to be refreshed.<br>(Default:<br> Page 7-28, Section 7.5 (4) (a), Setting range:<br> Page 7-28, Section 7.5 (4) (b))|
|Link side<br>Device name<br>Points<br>Start<br>End|Points|Set points of the link device to be refreshed.<br>(Default:<br> Page 7-28, Section 7.5 (4) (a), Setting range:<br> Page 7-28, Section 7.5 (4) (c))|
|Link side<br>Device name<br>Points<br>Start<br>End|Start|<br> <br> <br>Set the start No. of the link device to be refreshed.<br>(Default:<br> Page 7-28, Section 7.5 (4) (a), Setting range:<br> Page 7-28, Section 7.5 (4) (c))|
|Link side<br>Device name<br>Points<br>Start<br>End|End|Set the end No. of the link device to be refreshed.<br>(Default:<br> Page 7-28, Section 7.5 (4) (a), Setting range:<br> Page 7-28, Section 7.5 (4) (c))|
|CPU side<br>Device name<br>Points<br>Start<br>End||Displays refresh parameters of the CPU module.<br>Data corresponding to respective "Link side" settings are shown.|
|CPU side<br>Device name<br>Points<br>Start<br>End|Device name|Displays the name of the device whose data are refreshed onto the CPU module.<br>(Range:<br> Page 7-28, Section 7.5 (4) (b))|
|CPU side<br>Device name<br>Points<br>Start<br>End|Points|Displays the points of the device whose data are refreshed onto the CPU module.<br>The points is the same as those shown in "Points" of "Link side".|
|CPU side<br>Device name<br>Points<br>Start<br>End|Start|Displays the start No. of the device whose data are refreshed onto the CPU module.<br>The start No. is the same as that shown in "Start" of "Link side".|
|CPU side<br>Device name<br>Points<br>Start<br>End|End|Displays the end No. of the device whose data are refreshed onto the CPU module.<br>The end No. is the same as that shown in "END" of "Link side".|
|button<br>Default||Resets the "Link side" and "CPU side" settings back to defaults.|
|button<br>Check||Checks the "Link side" and "CPU side" settings for errors.|
|button<br>End||Saves the settings and closes the "Refresh parameter settings" screen.|
|button<br>Cancel||Closes the "Refresh parameter settings" screen without saving the settings.|

##### 7.5 Parameter Settings Tab 7 - 27

<!-- page: 208 -->
**CC IE CONTROL UTILITY**
# 7

(a) Default values for "Device name", "Points", "Start", and "End"

The following table lists the default values for "Device name", "Points", "Start", and
"End".

**Table 7.15 Default values for "Device name", "Points", "Start", and "End"**

|Device name|Points|Start|
|---|---|---|
|LB|32768|0000|
|LW|131072|00000|

(b) "Device names" on "Link side" and "CPU side"

The following table lists the setting range for "Device name" of "Link side" and
"CPU side" "Device name" displays.

**Table 7.16 "Device names" on "Link side" and "CPU side"**

|"Link side" setting range|"CPU side" display|
|---|---|
|LX|LX buffer|
|LY|LY buffer|
|LB|LB buffer|
|LW|LW buffer|

(c) Setting ranges for the link side "Points", "Start", and "End"

The following table lists the setting ranges for the link side "Points", "Start", and
"End".
(These setting ranges apply to all of "Trans.1" to "Trans.64".)

**Table 7.17 Setting ranges for the link side "Points", "Start", and "End"**

|Device name|Points/Start/End|Setting range|
|---|---|---|
|LX|Points|16 to 8192*1|
|LX|Start|0000 to 1FF0*1|
|LX|End|000F to 1FFF*2|
|LY|Points|16 to 8192*1|
|LY|Start|0000 to 1FF0*1|
|LY|End|000F to 1FFF*2|
|LB|Points|16 to 32768*1|
|LB|Start|0000 to 7FF0*1|
|LB|End|000F to 7FFF*2|
|LW|Points|1 to 131072|
|LW|Start|00000 to 1FFFF|
|LW|End|00000 to 1FFFF|

                      - 1 Only a multiple of 16 can be set for "Points" and "Start" of LX, LY, and LB.
                      - 2 Only (a multiple of 16 minus 1) can be set for "End" of LX, LY, and LB.

##### 7 - 28 7.5 Parameter Settings Tab

<!-- page: 209 -->
**CC IE CONTROL UTILITY**
# 7

**(5)** **Network range assignment screen**

For each station, set cyclic transmission ranges of LB, LW, LX, and LY.

**Figure 7.26 Network range assignment screen**

**Table 7.18 Description of Network range assignment screen**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Total stations|Set the total number of stations (including control stations) on the network.<br>(Default: 2)|
|Assignment method|How to enter the device range data can be switched between Points/Start and Start/End styles.<br>(Default: "Start/End")|
|Monitoring time|Set a monitoring time for the link scan time. (In increments of ms)<br>(Default: 2000, Setting range: 5 to 2000)|
|Switch screens|Select a link device for which network ranges are assigned.<br>(Default: "LB/LW settings (1)")|
|Points|Set the number of link device points assigned to the target station.<br>This setting is available when "Points/Start" is selected for "Assignment method".<br>(Default: "(Blank)", Setting range:<br> Page 7-30, Section 7.5 (5) (a))|
|Start|Set the start No. of the link device, which is assigned to the target station.<br>(Default: "(Blank)", Setting range:<br> Page 7-30, Section 7.5 (5) (a))|
|End|Set the end No. of the link device, which is assigned to the target station.<br>This setting is available when "Start/End" is selected for "Assignment method".<br>(Default: "(Blank)", Setting range:<br> Page 7-30, Section 7.5 (5) (a))|
|<br>button<br>Specify I/O master station|Specifies the selected station as an I/O master station of the link device (LX/LY), or cancels the setting.<br>This button can be used when "LX/LY settings (1)" or "LX/LY settings (2)" is selected for "Switch screens".|
|<br>button<br>Specify reserved station|Specifies the selected station as a reserved station, or cancels the setting.|
|button<br>Equal assignment|Displays the "Equal assignment" screen. (<br> Page 7-31, Section 7.5 (6))|
|<br> button <br> <br>Supplementary settings|<br> <br> Displays the "Supplementary settings" screen. (<br> Page 7-33, Section 7.5 (7))|
|<br> button<br> <br>Clear|<br> <br>Erases the "Points", "Start", and "End" settings, and sets "Total stations" and "Monitoring time" back to<br>defaults.|
|button<br>Check|Checks the "Points", "Start", "End", "Total stations", and "Monitoring time" settings for errors.|
|button<br>End|Saves the settings and closes the "Network range assignment" screen.|
|button<br>Cancel|Closes the "Network range assignment" screen without saving the settings.|

##### 7.5 Parameter Settings Tab 7 - 29

<!-- page: 210 -->
**CC IE CONTROL UTILITY**
# 7

(a) Setting ranges for Network range assignment

The following are the setting ranges for Network range assignment.

**Table 7.19 Setting ranges for Network range assignment**

                      - 1 Only a multiple of 16 can be set for "Points" and "Start" of LX, LY, and LB.
                      - 2 Only (a multiple of 16 minus 1) can be set for "End" of LX, LY, and LB.

##### 7 - 30 7.5 Parameter Settings Tab

<!-- page: 211 -->
**CC IE CONTROL UTILITY**
# 7

**(6)** **Equal assignment screen**

The link device points of all stations can be equally assigned to each station.
The Start and End stations for equal assignment can be set within (Total link stations (Start station No. - 1)).

(a) When "LB/LW settings (1)" or "LB/LW settings (2)" is set for "Switch screens" in

"Network range assignment"

**Figure 7.27 Equal assignment screen (for LB/LW settings (1))**

**Table 7.20 Description of Equal assignment screen (for LB/LW settings (1) or LB/LW settings (2))**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|||Description|
|---|---|---|---|
|Identical point assignment|||Equally assigns the entered points to link devices of each station. (In increments of 16 points)<br>(Default: "(Blank)", Setting range: 16 or greater)|
|button<br>OK|||Executes equal assignment according to the settings, and closes the "Equal assignment" screen.|
|button<br>Cancel|||Closes the "Equal assignment" screen without executing equal assignment.|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment|||Equally divides the entered points and assigns them to link devices of each station.<br>|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned||Set data for equal assignment of LB (1) or LB (2).|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Start station|Specify the start station.<br>(Default: "(Blank)", Setting range: 1 to ("Total stations" setting))<br>"Total stations" is set on the "Network range assignment" screen. (<br> Page 7-29, Section 7.5<br>(5))|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|End station|Specify the end station.<br>(Default: "(Blank)", Setting range: (Start station" setting) to ("Total stations" setting))<br>"Total stations" is set on the "Network range assignment" screen. (<br> Page 7-29, Section 7.5<br>(5))|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Start No.|Set the start No. of the link device.<br>(Default: "(Blank)", Setting range:<br> Page 7-30, Section 7.5 (5) (a))|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment|LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Total points assigned|Set the total link device points.<br>(Default: "(Blank)", Setting range:<br> Page 7-30, Section 7.5 (5) (a))|
|Equal assignment<br>LB equal assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>LW equal assignment|LW equal assignment||Set data for equal assignment of LW (1) or LW (2).<br>Set respective items as in "LB equal assignment".|

##### 7.5 Parameter Settings Tab 7 - 31

<!-- page: 212 -->
**CC IE CONTROL UTILITY**
# 7

(b) When "LX/LY settings (1)" or "LX/LY settings (2)" is set for "Switch screens" in

"Network range assignment"

**Figure 7.28 Equal assignment screen (for LX/LY settings (1))**

**Table 7.21 Description of Equal assignment screen (for LX/LY settings (1) or LX/LY settings (2))**

|Item|||Description|
|---|---|---|---|
|Identical point assignment|||Equally assigns the entered points to link devices of each station. (In increments of 16 points)<br>Note that no points are assigned to any I/O master station. (<br> Page 7-29, Section 7.5 (5))<br>(Default: "(Blank)", Setting range: 16 or greater)|
|button<br>OK|||Executes equal assignment according to the settings, and closes the "Equal assignment" screen.|
|button<br>Cancel|||Closes the "Equal assignment" screen without executing equal assignment.|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|||Equally divides the entered points and assigns them to link devices of each station.|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned||Set data for equal assignment of LY (1) or LY (2).|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Start station|Specify the start station.<br>(Default: "(Blank)", Setting range: 1 to ("Total stations" setting))<br>"Total stations" is set on the "Network range assignment" screen. (<br> Page 7-29, Section 7.5<br>(5))|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|End station|Specify the end station.<br>(Default: "(Blank)", Setting range: ("Start station" setting) to ("Total stations" setting))<br>"Total stations" is set on the "Network range assignment" screen. (<br> Page 7-29, Section 7.5<br>(5))|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Start No.|Set the start No. of the link device.<br>(Default: "(Blank)", Setting range:<br> Page 7-30, Section 7.5 (5) (a))|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned|Total points assigned|Set the total link device points.<br>(Default: "(Blank)", Setting range:<br> Page 7-30, Section 7.5 (5) (a))|
|Equal assignment<br>M station to L station equal<br>assignment<br>Start station<br>End station<br>Start No.<br>Total points assigned<br>L station to M station equal<br>assignment|L station to M station equal<br>assignment||Set data for equal assignment of LX (1) or LX (2).<br>Set respective items as in "M station to L station equal assignment".|

##### 7 - 32 7.5 Parameter Settings Tab

<!-- page: 213 -->
**CC IE CONTROL UTILITY**
# 7

**(7)** **Supplementary settings screen**

The Supplementary settings screen is useful for advanced applications.
Use the default settings normally.

**Figure 7.29 Supplementary settings screen**

**Table 7.22 Description of Supplementary settings screen**

|Item||Description|
|---|---|---|
|Constant scan||Constant scan is a feature provided for keeping a fixed link scan time.<br>Set a value if variation in link scan time undesirable. (In increments of ms)<br>(Default: "(Blank)", Setting range: 1 to 500, "(Blank)")|
|Block data assurance per station||Select this to assure the station-based link data consistency in cyclic transmissions.*1<br>No interlock program is needed for operation of multiple word data if this item is selected.<br>Note that this function*1 is available only for link device refresh processing between a C Controller<br>module and a CC-Link IE Controller Network module.<br>When selecting this item, make sure the following parameters are set.<br>•"Link device refresh cycle" on the "Parameter settings" tab<br>(<br> Page 7-23, Section 7.5 (2))<br>•Refresh parameters on the "Refresh parameter settings" tab<br>(<br> Page 7-27, Section 7.5 (4))<br>(Default: Checked (Allow))|
|Transient settings<br>Constant scan time assurance <br>Max. number of transients per<br>station||Set execution conditions for transient transmissions.|
|Transient settings<br>Constant scan time assurance <br>Max. number of transients per<br>station|Constant scan time assurance|Set whether or not to assure the constant scan time. (<br> Page 7-33, Section 7.5 (7) (a))<br>(Default: Checked (Enabled))|
|Transient settings<br>Constant scan time assurance <br>Max. number of transients per<br>station|Max. number of transients per<br>station|Set the number of transient transmissions that one station can execute during one link scan.<br>(Default: 2, Setting range: 1 to 10)|
|button<br>End||Saves the settings and closes the "Supplementary settings" screen.|
|button<br>Cancel||Closes the "Supplementary settings" screen without saving the settings.|

                 - 1 A two-word (32-bit) link data, such as a present value of a positioning module, may be divided into

two one-word data (new 16-bit data and old 16-bit data) at a timing of cyclic transmission. This
function prevents this situation from occurring.
Set link device refresh processing between a C Controller module and a CC-Link IE Controller

(a) Link scan operations by the Constant scan time assurance setting

**Table 7.23 Link scan operations by Constant scan time assurance setting**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Constant scan time assurance|Link scan operation|
|---|---|
|Selected|•Link scan time is kept constant.<br>•Link scan time is longer compared with the deselected setting.<br>•The larger the "Max. number of transients per station" value is, the longer the link scan time will<br>become.|
|Deselect|•Link scan time varies when a transient transmission is requested.<br>•The larger the "Max. number of transients per station" value is, the larger the link scan time<br>variation will become.|

##### 7.5 Parameter Settings Tab 7 - 33

<!-- page: 214 -->
**CC IE CONTROL UTILITY**
# 7

###### 7.6 Target Settings Tab

Logical station No. can be set on this tab.
When the target station is on a multiple CPU system, a logical station No. is used for
accessing a programmable controller CPU that is controlled by another CPU.
For the access in the following section, however, the logical station No. setting is not
required.

Page 7-36, "7.6 (4) Access that does not require a logical station No. setting"

**(1)** **Precautions for the Target settings tab**

Set a programmable controller CPU for "Target CPU".

**(2)** **Target settings tab**

**Figure 7.30 Target settings tab**

**Table 7.24 Description of Target settings tab**

|Item||Description|
|---|---|---|
|Target module||Select a module to configure.<br>(Default: "Slot 1")|
|Logical station No.<br>Network No.<br>Station No.<br>Target CPU<br> button<br>Set||Specify a logical station No. of the module selected for "Target module".<br>(Default: 65, Setting range: 65 to 239)<br>Logical station No. is a logical number that is specified as "station No." in Device monitoring utility or<br>user programs (MELSEC data link functions).|
|Logical station No.<br>Network No.<br>Station No.<br>Target CPU<br> button<br>Set|Network No.|Set a network No. of a CC-Link IE Controller Network module or MELSECNET/H module that is<br>controlled by a multiple CPU system.<br>(Default: 1, Setting range: 1 to 239)|
|Logical station No.<br>Network No.<br>Station No.<br>Target CPU<br> button<br>Set|Station No.|Set a station No. of a CC-Link IE Controller Network module or MELSECNET/H module that is<br>controlled by a multiple CPU system.<br>(Default: 1, Setting range: 1 to 120)|
|Logical station No.<br>Network No.<br>Station No.<br>Target CPU<br> button<br>Set|Target CPU|Set an access target CPU (CPU No. used in the multiple CPU system).<br>(Default: 1, Setting range: 1 to 4)|
|Logical station No.<br>Network No.<br>Station No.<br>Target CPU<br> button<br>Set|button<br>Set|<br>Registers the set or modified data (Logical station No., Network No., Station No., and Target CPU) to<br>the Target list.|

##### 7 - 34 7.6 Target Settings Tab

<!-- page: 215 -->
**CC IE CONTROL UTILITY**
# 7

**Table 7.24 Description of Target settings tab (continued)**

**(3)** **Access example**

When the settings in the following screen are applied in the below system, a CC-Link
IE Controller Network module controlled by a C Controller module can access CPU
No. 4 via another CC-Link IE Controller Network module (controlled by CPU No.2,
network No.1) by using logical station No."65".
The access is also available by opening channel No.151 and setting 65 for the station
No. in Device monitoring utility or a user program (MELSEC data link functions).

C Controller
module

**Figure 7.31 System configuration**

       - 1 When CPU No.4 cannot configure a multiple CPU system, access to CPU No. 4 is not available by

using the logical No.

The following is the target setting for the above access.

**Figure 7.32 Target settings tab setting**

##### 7.6 Target Settings Tab 7 - 35

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 216 -->
**CC IE CONTROL UTILITY**
# 7

**(4)** **Access that does not require a logical station No. setting**

In the following cases, use the station No. of a CC-Link IE Controller Network module
on other station.
The logical station number setting is not required.

**Figure 7.33 Access that does not require a logical station No. setting**

##### 7 - 36 7.6 Target Settings Tab

<!-- page: 217 -->
**CC IE CONTROL UTILITY**
# 7

###### 7.7 System Menu

**(1)** **System menu**

To open the system menu of CC IE Control utility, use any of the following four
methods:

                    - Right-click on the title bar.

                    - Click the ( ) icon on the title bar.

                    - Press the [Alt] key and then the [ ] key.

                    - Right-click the icon ( ) on the task bar while pressing the [Shift] key.

**Figure 7.34 System menu**

**Table 7.25 Description of System menu**

|Item|Description|
|---|---|
|Move, Minimize, and Close|Refer to the Microsoft® Windows® manual.|
|Specify CPU type|Specifies a C Controller module to which parameters are set or to be monitored. (<br> Page 3-4,<br>Section 3.4)<br>This item is not selectable while monitoring is active.|
|C Controller setting utility|Starts C Controller setting utility. (<br> Page 4-1, CHAPTER 4)<br>If CC IE Control utility is connected online, this utility is started with the same target being<br>connected.|
|Device monitoring utility|Starts Device monitoring utility. (<br> Page 8-1, CHAPTER 8)<br>If CC IE Control utility is connected online, this utility is started with the same target being<br>connected.|
|Version information|Opens the "Version information" screen. (<br> Page 7-38, Section 7.7 (2))|

##### 7.7 System Menu 7 - 37

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 218 -->
**CC IE CONTROL UTILITY**
# 7

**(2)** **Version information screen**

Version information of the CC IE Control utility is displayed.

**Figure 7.35 Version information screen (Example: Version 3.02C)**

**Table 7.26 Description of Version information screen**

##### 7 - 38 7.7 System Menu

<!-- page: 219 -->
**CC IE CONTROL UTILITY**
# 7

###### 7.8 Precautions

**(1)** **Parameter details**

For details of respective parameters, refer to the CC-Link IE Controller Network
Reference Manual.

**(2)** **Simultaneous use of utilities**

Up to eight CC IE Control utilities can be used simultaneously.

**(3)** **Written parameters**

Parameters written to the C Controller module take effect when the C Controller
module is powered off and then on or is reset.

**(4)** **Tabs available to operate offline**

When CC IE Control utility connection is offline, data can be set only in the Parameter
settings and the Target settings tab.

**(5)** **Terminating Microsoft** [® ] **Windows** [®]

Do not terminate Microsoft [® ] Windows [®] while CC IE Control utility is running.

Terminate CC IE Control utility first and then Microsoft [® ] Windows [®] .

**(6)** **Connection during script file processing**

Connection from utility to a C Controller module may not be available during
processing a script file (while the RUN LED is flashing).
If the RUN LED remains flashing, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation) and troubleshoot the problem.

**(7)** **Time required for connection from each utility to the C Controller**

**module**
The following time is required for the C Controller module to connect to each utility
after power-on or reset.

     - When executing a script file, "STARTUP.CMD":

Upon completion of the RUN LED flashing.
     - When not executing a script file, "STARTUP.CMD":

Fifteen (15) seconds after completion of start or reset.
Do not attempt a connection before the above time has elapsed after completion of
power-on or reset.
Changing "Priority" to a larger value in the Option tab of C Controller setting utility
increases the time after which the C Controller module can be connected.

##### 7.8 Precautions 7 - 39

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 220 -->
**DEVICE MONITORING UTILITY**
# 8

#### CHAPTER 8 DEVICE MONITORING UTILITY

###### 8.1 Device Monitoring Utility Function List

**Table 8.1 Device monitoring utility function list**

|Name|Description|Applicability||Reference<br>page|
|---|---|---|---|---|
|**Name**|**Description**|**Q12DCCPU-V**|**Q06CCPU-V**||
|Connection setting|Sets the connection target of Device monitoring utility.|||Page 3-5|
|Batch monitoring|Monitors only one specified device.|||Page 8-2|
|16-point register<br>monitoring|Monitors up to five bit devices and one word device at the same time.|||Page 8-4|
|Setting monitoring<br>target|Sets a network for which Device monitoring utility is used.|||Page 8-6|
|Setting device to be<br>monitored|Sets the device(s) to be monitored.|||Page 8-7|
|Word device value<br>change|Changes the specified word device data.|||Page 8-8|
|Continuous word<br>device value change|Changes the specified points of word device data to the specified data.|||Page 8-10|
|ON/OFF of bit device|Turns on or off the specified bit device.|||Page 8-12|
|Changing the format|Changes the display format for device monitoring.|||Page 8-14|
|Start/stop monitoring|Starts or stops monitoring by Device monitoring utility.|||Page 8-15|
|Numerical pad|Enters numerical data by a mouse.|||Page 8-16|

: Applicable, : Applicable but partially restricted, : N/A

##### 8 - 1 8.1 Device Monitoring Utility Function List

<!-- page: 221 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.2 Batch Monitoring

Only one specified device can be monitored.

**(1)** **Precautions for batch monitoring**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) CC-Link module monitoring

When monitoring has been performed to the CC-Link module (specified as own
station) where the block data assurance per station is enabled, cyclic data are will
be automatically refreshed.

However, data are automatically refreshed only when monitoring has been
performed within the range set in "Station information settings" for the master
station.
The range set in "Station information settings" can be confirmed by "Slave station
offset, size information" (buffer memory address: 3E0H to 5DFH) of the CC-Link
module.
For details of the block data assurance per station, refer to the C Controller
Module User's Manual (Hardware Design, Function Explanation).

Note also that the write (send) area of the link refresh devices (the buffer memory)
will not be refreshed when monitoring has been performed.

##### 8.2 Batch Monitoring 8 - 2

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 222 -->
**DEVICE MONITORING UTILITY**
# 8

**(2)** **Selected menu items**

From the menu bar, select [Menu] [Batch monitoring].
(The above procedure is available only when 16-point register monitoring is active.
Batch monitoring is displayed immediately after start of Device monitoring utility.)

7, Section 8.5)

**(3)** **Display screen**

1)

2) 3)

**Figure 8.1 Batch monitoring**

**Table 8.2 Description of Batch monitoring screen**

|Item|Description|
|---|---|
|1) Device information|Displays the current device status.<br>Changing display format (<br> Page 8-14, Section 8.9)|
|2) Network status|Displays the status of the currently specified network.<br>Network setting (<br> Page 8-6, Section 8.4)|
|3) Display format|The following items describe devices shown on the display.<br>•Device type (word device or bit device)<br>•Display format<br>•Display format for a SPG device (special direct buffer register or intelligent<br>function module buffer memory)<br>(only when monitoring a SPG device)<br>Changing device type (<br> Page 8-7, Section 8.5)<br>Changing display format (<br> Page 8-14, Section 8.9)|

##### 8 - 3 8.2 Batch Monitoring

<!-- page: 223 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.3 16-Point Register Monitoring

Up to five bit devices and one word device can be monitored at the same time.

**(1)** **Precautions for 16-point register monitoring**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) CC-Link module monitoring

When monitoring has been performed to the CC-Link module (specified as own
station) where the block data assurance per station is enabled, cyclic data will be
automatically refreshed.

However, data are automatically refreshed only when monitoring has been
performed within the range set in "Station information settings" for the master
station.
The range set in "Station information settings" can be confirmed by "Slave station
offset, size information" (buffer memory address: 3E0H to 5DFH) of the CC-Link
module.
For details of the block data assurance per station, refer to the C Controller
Module User's Manual (Hardware Design, Function Explanation).

Note also that the write (send) area of the link refresh devices (the buffer memory)
will not be refreshed when monitoring has been performed.

##### 8.3 16-Point Register Monitoring 8 - 4

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 224 -->
8 - 5
8.3 16-Point Register Monitoring

8
DEVICE MONITORING UTILITY
(2) Selected menu items
From the menu bar, select [Menu]
[16-point monitoring].
(The above procedure is available only when batch monitoring is active.)
Select [Setting]
[Device settings] and set the device to be monitored. (
 Page 8-
7, Section 8.5)
(3) Display screen
Figure 8.2 16-point register monitoring
Table 8.3 Description of 16-point register monitoring
Item
Description
1) Device information
Displays the current device status.
Changing display format (
 Page 8-14, Section 8.9)
2) Network status
Displays the status of the currently specified network.
Network setting (
 Page 8-6, Section 8.4)
3) Display format
Displays the device type (word device or bit device) and display format.
Changing device type (
 Page 8-7, Section 8.5)
Changing display format (
 Page 8-14, Section 8.9)
1)
2)
3)

<!-- page: 225 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.4 Setting Monitoring Target

Set a network for which Device monitoring utility is used.
Set the network at startup of Device monitoring utility.

**(1)** **Precautions for network setting**

When the own station is selected in "Network settings", network No."0" and station
No."255" are displayed in the network status area.

**(2)** **Selected menu items**

From the menu bar, select [Setting] [Network settings].

**(3)** **Dialog box**

**Figure 8.3 Network settings dialog box**

**Table 8.4 Description of Network settings dialog box**

##### **1** **2** **3** **4** **5** **6** **7** **8**

|Item|Description|
|---|---|
|Channel|Select a channel.<br>(<br> Page 10-1, Section 10.1, Page 10-9, Section 10.10)|
|Network settings|Select Own or Other station, and set network No. and station No.<br>(<br> Page 10-1, Section 10.1, Page 10-10, Section 10.11)|

##### 8.4 Setting Monitoring Target 8 - 6

<!-- page: 226 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.5 Setting Device to Be Monitored

Set the device to be monitored.

**(1)** **Precautions for device setting**

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

(a) Devices available for 16-point register monitoring

Only the randomly accessible devices can be monitored by 16-point register
monitoring.
If random access is not allowed for the specified device, a device type error (-3)
will occur.
For random accessibility of each device, refer to the following.

Page 10-17, Section 10.13

**(2)** **Selected menu items**

From the menu bar, select [Setting] [Device settings].

**(3)** **Dialog box**

Batch monitoring 16-point register monitoring

**Figure 8.4 Device settings dialog box**

**Table 8.5 Description of Device settings dialog box**

|Item|Description|
|---|---|
|Device type|Set the type (<br> Page 10-12, Section 10.12), block No., and network No. of<br>the device to be monitored.|
|Device No.|Set the start No. of the device to be monitored.<br>(HEX: Hexadecimal, DEC: Decimal, OCT: Octal)|
|Register device list|Lists the registered devices.|
|button<br>Set|Registers the device type and device No. settings, and adds the information in<br>the Register device list.|
|button<br>Change|Changes the registered data of the selected device.|
|button<br>Delete|Deletes the registered data of the selected device from the Register device list.|

##### 8 - 7 8.5 Setting Device to Be Monitored

<!-- page: 227 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.6 Changing Word Device Values

Data of the specified word device can be changed.

**(1)** **Precautions for changing word device values**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) CC-Link module monitoring

When devices has been written to a CC-Link module (specified as own station)
where the block data assurance per station is enabled, cyclic data will be
automatically refreshed.

However, data are automatically refreshed only when device writing has been
performed within the range set in "Station information settings" for the master
station.
The range set in "Station information settings" can be confirmed by "Slave station
offset, size information" (buffer memory address: 3E0H to 5DFH) of the CC-Link
module.
For details of the block data assurance per station, refer to the C Controller
Module User's Manual (Hardware Design, Function Explanation).

Note also that the read (receive) area of the link refresh devices (the buffer
memory) will not be refreshed when devices have been written.

##### 8.6 Changing Word Device Values 8 - 8

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 228 -->
**DEVICE MONITORING UTILITY**
# 8

**(2)** **Selected menu items**

From the menu bar, select [Write device] [Data change].

**(3)** **Dialog box**

**Figure 8.5 Data change dialog box**

**Table 8.6 Description of Data change dialog box**

##### 8 - 9 8.6 Changing Word Device Values

<!-- page: 229 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.7 Continuously Changing Word Device Values

The specified points of word device data can be changed to the specified data.

**(1)** **Precautions for continuous change of word device values**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) CC-Link module monitoring

When devices have been written to a CC-Link module (specified as own station)
where the block data assurance per station is enabled, cyclic data will be
automatically refreshed.

However, data are automatically refreshed only when device writing has been
performed within the range set in "Station information settings" for the master
station.
The range set in "Station information settings" can be confirmed by "Slave station
offset, size information" (buffer memory address: 3E0H to 5DFH) of the CC-Link
module.
For details of the block data assurance per station, refer to the C Controller
Module User's Manual (Hardware Design, Function Explanation).

Note also that the read (receive) area of the link refresh devices (the buffer
memory) will not be refreshed when devices have been written.

##### 8.7 Continuously Changing Word Device Values 8 - 10

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 230 -->
**DEVICE MONITORING UTILITY**
# 8

**(2)** **Selected menu items**

From the menu bar, select [Write device] [Continuous data change].

**(3)** **Dialog box**

**Figure 8.6 Continuous data change dialog box**

**Table 8.7 Description of the Continuous data change dialog box**

|Item|Description|
|---|---|
|Device type|Set the type, block No., and network No. of the device whose data are changed.<br>(<br> Page 10-12, Section 10.12)|
|Device No.|Set the start No. of the device whose data are changed.<br>(HEX: Hexadecimal, DEC: Decimal, OCT: Octal)|
|Setting data|Set the data to be changed continuously.<br>(HEX: Hexadecimal, DEC: Decimal)|
|Points|Set the points for which data are to be changed continuously.<br>(HEX: Hexadecimal, DEC: Decimal, OCT: Octal)|

##### 8 - 11 8.7 Continuously Changing Word Device Values

<!-- page: 231 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.8 Tuning On and Off Bit Device

The specified bit device can be turned on and off.

**(1)** **Precaution for turning on and off the bit device**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) CC-Link module monitoring

When devices have been written to a CC-Link module (specified as own station)
where the block data assurance per station is enabled, cyclic data will be
automatically refreshed.

However, data are automatically refreshed only when device writing has been
performed within the range set in "Station information settings" for the master
station.
The range set in "Station information settings" can be confirmed by "Slave station
offset, size information" (buffer memory address: 3E0H to 5DFH) of the CC-Link
module.
For details of the block data assurance per station, refer to the C Controller
Module User's Manual (Hardware Design, Function Explanation).

Note also that the read (receive) area of the link refresh devices (the buffer
memory) will not be refreshed when devices have been written.

##### 8.8 Tuning On and Off Bit Device 8 - 12

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 232 -->
**DEVICE MONITORING UTILITY**
# 8

**(2)** **Selected menu**

From the menu bar, select [Write device] [Set (Reset) bit device].

**(3)** **Dialog box**

**Figure 8.7 Set bit device dialog box**

**Table 8.8 Description of the Set (reset) bit device dialog box**

##### 8 - 13 8.8 Tuning On and Off Bit Device

<!-- page: 233 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.9 Changing the Display Format

The display format in device monitoring can be changed.
Note that the menu options for Batch monitoring and 16-point register monitoring are
different.

**(1)** **Selected menu**

After selecting the [display switch] on the menu bar, select the display format of Word
device, Bit device, or SPG device (special direct buffer register and intelligent function
module buffer memory).

**Figure 8.8 Data Format menu**

**Table 8.9 Display format**

|Item|Description|
|---|---|
|Word device|Selects the numeric format and units of displays for values to be monitored.|
|Bit device|Selects the numeric format, units of displays, and order of the bits for values<br>to be monitored.|
|SPG device display format|Selects the numeric format for the following values when a SPG device is<br>monitored.<br>Start I/O No./16|

##### 8.9 Changing the Display Format 8 - 14

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 234 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.10 Start and Stop Monitoring

The Start monitoring and Stop monitoring buttons of Device monitoring utility are
operated on this screen.

The Start monitoring and Stop monitoring buttons become operable after completing
the Device setting.

**(1)** **Operation**

Monitoring can be started and stopped by using the Start monitoring and

Stop monitoring

**(2)** **Screen**

buttons.

**Figure 8.9 Screen for monitoring start and stop**

**Table 8.10 Description of buttons**

|Item|Description|
|---|---|
|button and<br> button<br>Start monitoring<br>Stop monitoring|Starts or stops monitoring.<br>"*" flashes in the bottom right of the button during monitoring.<br>These buttons are disabled in the offline status.|

##### 8 - 15 8.10 Start and Stop Monitoring

<!-- page: 235 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.11 Numerical Pad

From the menu bar, select [Option] [Numerical pad] so that device values can be entered
using the Numerical pad.

_1_ Click the "Device No." entry field.

_2_ As the Numerical pad appears, enter a numerical value
using buttons.

Then click the OK button.

_3_ The numerical value is entered.

##### 8.11 Numerical Pad 8 - 16

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 236 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.12 Other Operations

Double-clicking the device No. on the screen during monitoring enables to change word
device data and to turn on and off bit devices.

**(1)** **Precautions for changing the word device and bit device**

(a) When a utility communication error has occurred

When a utility communication error has occurred during connection, set the
connection target again in the Connection settings so that the communication can
be restarted.

(b) CC-Link module monitoring

When devices have been written to a CC-Link module (specified as own station)
where the block data assurance per station is enabled, cyclic data will be
automatically refreshed.

However, data are automatically refreshed only when device writing has been
performed within the range set in "Station information settings" for the master
station.
The range set in "Station information settings" can be confirmed by "Slave station
offset, size information" (buffer memory address: 3E0H to 5DFH) of the CC-Link
module.

For details of the block data assurance per station, refer to the C Controller
Module User's Manual (Hardware Design, Function Explanation).

Note also that the read (receive) area of the link refresh devices (the buffer
memory) will not be refreshed when devices have been written.

##### 8 - 17 8.12 Other Operations

<!-- page: 237 -->
**DEVICE MONITORING UTILITY**
# 8

**(2)** **Changing a word device**

The following describes how to change a word device.

_1_ Double-click the word device No. of which value is to be
changed.

_2_ As the dialog box shown on the left appears, enter any
given values.

Click the Execute button.

_3_ To accept the change, click the Yes button in the dialog

box shown on the left.

To cancel the change, click the No button.

**(3)** **Changing a bit device**

The following describes how to turn on and off a bit device.
Note that this operation is available only when the display format is set to "Vertical".

_1_ Double-click the bit device No. of which value is to be
changed.

_2_ To accept the change, click the Yes button in the dialog

box shown on the left.

To cancel the change, click the No button.

##### 8.12 Other Operations 8 - 18

##### **1** **2** **3** **4** **5** **6** **7** **8**

<!-- page: 238 -->
**DEVICE MONITORING UTILITY**
# 8

###### 8.13 Precautions

**(1)** **Connection during script file processing**

Connection from utility to a C Controller module may not be available during
processing a script file (while the RUN LED is flashing).
If the RUN LED remains flashing, refer to the C Controller Module User's Manual
(Hardware Design, Function Explanation) and troubleshoot the problem.

**(2)** **Time required for connection from each utility to the C Controller**

**module**
The following time is required for the C Controller module to connect to each utility
after power-on or reset.

                    - When executing the script file, "STARTUP.CMD":

Upon completion of the RUN LED flashing.
                    - When not executing the script file, "STARTUP.CMD":

Fifteen (15) seconds after completion of start or reset.
Do not attempt a connection before the above time has elapsed after completion of
power-on or reset.
Changing "Priority" to a larger value in the Option tab of C Controller setting utility
increases the time after which the C Controller module can be connected.

**(3)** **When accessing Q24DHCCPU-V/-VG**

The accessible range of B device in Device monitoring utility is within 0 to 65534.

##### 8 - 19 8.13 Precautions

<!-- page: 239 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

#### CHAPTER 9 PROGRAMMING USING BUS INTERFACE FUNCTIONS

When applying program examples introduced in this chapter into actual systems, fully
examine the applicability, and confirm that they will not cause system control problems.

###### 9.1 Outline of Bus Interface Functions

To access and control programmable controllers and each module in a user program,
functions provided by SW3PVC-CCPU must be used.

**(1)** **The following indicates features of bus interface functions.**

1) Input and output control of I/O modules controlled by the C Controller module.

2) Access to the buffer memories of the intelligent function modules controlled by
the C Controller module.
(X/Y access, buffer memory access, and wait for an interrupt event from an
intelligent function module or an interrupt module are available)

3) Linkage between the programmable controller CPU and the Motion CPU that
are in the same system as the C Controller module.

4) Message exchange with the following modules or personal computers via CCLink IE Controller Network module(s) or MELSECNET/H module(s) controlled
by the C Controller module.

                          - C Controller module (another station)
                          - Programmable controller CPU (another station)
                          - Personal computer equipped with MELSECNET/H board (only via

MELSECNET/H module(s))

5) Access to link devices of the CC-Link IE Controller Network module or
MELSECNET/H module controlled by the C Controller module.

6) Start of a routine from the user watchdog timer error interrupt.

7) Remote RUN/STOP/PAUSE control of the C Controller module.

8) Registration of the event log to the event history file.

9) Mounting and unmounting of the CompactFlash card.

10)Shutdown of the standard ROM.

11)Setting and reading of the clock data.

12)Writing data to or reading data from the battery-backed-up RAM.

##### 9.1 Outline of Bus Interface Functions 9 - 1

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 240 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

The system illustration below represents a system image based on the features described
on the previous page.

**Figure 9.1 Bus interface function image**

**Table 9.1 Access targets of bus interface functions**

|Arrow|No. given<br>Access target<br>above|Remarks|
|---|---|---|
||Input module/output module<br>1)<br>•<br>•|Input (X): Reading enabled<br>Output (Y): Reading and writing enabled|
||Intelligent function module<br>2)<br>R|eading from and writing to buffer memory enabled|
||Programmable controller CPU/MotionCPU<br>3)||
||CC-Link IE Controller Network module (another station), or<br>MELSECNET/H module (another station)<br>4)||
||CC-Link IE Controller Network module (own station), or<br>MELSECNET/H module (host station)<br>5)||
||C Controller module<br>6) to 12)<br>T<br>•<br>•<br>•|he following operations are available.<br>Remote RUN/STOP/PAUSE<br>Setting and reading clock data<br>Reading from and writing to battery-backed-up RAM|

##### 9 - 2 9.1 Outline of Bus Interface Functions

<!-- page: 241 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

###### 9.2 Bus Interface Function List

**(1)** **Bus interface function list**

**Table 9.2 Bus interface function list**

1)Q12DCCPU-V 2)Q06CCPU-V 3)Q06CCPU-V-B

##### **9** **10** **11** **12** **13** **A** **I**

|Category|Function name|Function|Availability|||
|---|---|---|---|---|---|
|**Category**|**Function name**|**Function**|**1)**|**2)**|**3)**|
|Open/close|QBF_Open|Opens a bus.||||
|Open/close|QBF_Close|Closes a bus.||||
|I/O access|QBF_X_In_BitEx|Reads a single point in the input signal (X).||||
|I/O access|QBF_X_In_WordEx|Reads input signal (X) in 1-word units.||||
|I/O access|QBF_Y_Out_BitEx|Outputs a single point in the output signal (Y).||||
|I/O access|QBF_Y_Out_WordEx|Outputs output signal (Y) in 1-word units.||||
|I/O access|QBF_Y_In_BitEx|Reads a single point in the output signal (Y).||||
|I/O access|QBF_Y_In_WordEx|Reads output signal (Y) in 1-word units.||||
|CPU shared<br>memory/buffer<br>memory access|QBF_ToBuf|Writes data to the CPU shared memory of the<br>specified module and the buffer memory of the<br>intelligent function module (To instruction).||||
|CPU shared<br>memory/buffer<br>memory access|QBF_FromBuf|Reads data from the CPU shared memory of the<br>specified module and the buffer memory of the<br>intelligent function module (From instruction).||||
|Link device<br>refresh|QBF_RefreshLinkDevice|Refreshes the CC-Link module link device.||||
|Link device<br>access|QBF_WriteLinkDevice|Writes data to link devices of a CC-Link IE Controller<br>Network module (own station) or MELSECNET/H<br>module (own station).||||
|Link device<br>access|QBF_ReadLinkDevice|Reads data from link devices of a CC-Link IE<br>Controller Network module (own station) or<br>MELSECNET/H module (own station).||||
|Message<br>communication|QBF_SEND|Sends messages to another station via CC-Link IE<br>Controller Network module or MELSECNET/H<br>module.<br>(Equivalent to SEND instruction of CC-Link IE<br>Controller Network module or MELSECNET/H<br>module.)||||
|Message<br>communication|QBF_RECV|Receives messages from another station via CC-Link<br>IE Controller Network module or MELSECNET/H<br>module.<br>(Equivalent to RECV instruction of CC-Link IE<br>Controller Network module or MELSECNET/H<br>module.)||||
|Acquisition of<br>module<br>information|QBF_UnitInfo|Reads module configuration information.||||
|WDT control|QBF_StartWDT|Sets an interval of WDT and starts up the user WDT.||||
|WDT control|QBF_ResetWDT|Resets the user WDT.||||
|WDT control|QBF_StopWDT|Stops the user WDT.||||
|WDT control|QBF_EntryWDTInt|Registers a routine for the user WDT error interrupt.||||

: Available, : N/A
(To the next page)

##### 9.2 Bus Interface Function List 9 - 3

<!-- page: 242 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**Table 9.2 Bus interface function list (continued)**

1)Q12DCCPU-V 2)Q06CCPU-V 3)Q06CCPU-V-B

|Category|Function name|Function|Availability|||
|---|---|---|---|---|---|
|**Category**|**Function name**|**Function**|**1)**|**2)**|**3)**|
|Timer event<br>control|QBF_EntryTimerEvent|Registers timer events.||||
|Timer event<br>control|QBF_WaitTimerEvent|Waits for an occurrence of a timer event.||||
|Acquisition of<br>module status<br>information|QBF_ReadStatusEx|Reads the status information (LED, error, etc.) of C<br>Controller module.||||
|User LED control|QBF_ControlLED|Controls USER LED of C Controller module.||||
|User LED control|QBF_Control7SegLED|Controls the 7-segment LED of C Controller module.||||
|CPU operating<br>status control|QBF_Reset*1|Resets the bus master CPU (CPU No.1).||||
|CPU operating<br>status control|QBF_Control|Controls remote operations (RUN/STOP/PAUSE) for<br>the C Controller module.||||
|CPU operating<br>status control|QBF_ControlEx|Controls remote operations (RUN/STOP/PAUSE) for<br>specified CPU.||||
|Event registration|QBF_RegistEventLog|Registers event logs in the event history file.||||
|CF card mount/<br>unmount|QBF_MountCfCard|Mounts a CompactFlash card. (Q06CCPU-V only)||||
|CF card mount/<br>unmount|QBF_UnmountCfCard|Unmounts a CompactFlash card. (Q06CCPU-V only)||||
|Standard ROM<br>shutdown|QBF_ShutdownRom|Sets C Controller module to power-off-available<br>condition. (Shuts down the standard ROM.)||||
|Clock data|QBF_SetTime|Sets up clock data.||||
|Clock data|QBF_GetTime|Reads clock data.||||
|Battery backed-up<br>RAM access|QBF_WriteSRAM|Writes data to the battery-backed-up RAM.||||
|Battery backed-up<br>RAM access|QBF_ReadSRAM|Reads data from the battery-backed-up RAM.||||
|Interrupt event<br>control|QBF_WaitUnitEvent|Waits for an interrupt event notification from an<br>intelligent function module or an interrupt module.||||
|Interrupt event<br>control|QBF_WaitEvent|Waits for an interrupt event notification from another<br>CPU.||||
|Interrupt event<br>control|QBF_GINT|Issues an interrupt to another CPU.<br>(Equivalent to the S(P). GINT instruction of<br>programmable controller CPU.)||||
|Interrupt event<br>control|QBF_EntryMultiCPUSyncInt|Registers a routine so that it can be called when a<br>multiple CPU synchronization interrupt occurs.||||
|Interrupt event<br>control|QBF_EnableMultiCPUSyncInt|Enables the routine registered for the multiple CPU<br>synchronization interrupt.||||
|Interrupt event<br>control|QBF_DisableMultiCPUSyncInt|Disables the routine registered for the multiple CPU<br>synchronization interrupt.||||

: Available, : N/A

                      - 1 For precautions on remote RESET during writing a user file, refer to the C Controller Module User's

Manual (Hardware Design, Function Explanation).

(To the next page)

##### 9 - 4 9.2 Bus Interface Function List

<!-- page: 243 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**Table 9.2 Bus interface function list (continued)**

1)Q12DCCPU-V 2)Q06CCPU-V 3)Q06CCPU-V-B

##### **9** **10** **11** **12** **13** **A** **I**

|Category|Function name|Function|Availability|||
|---|---|---|---|---|---|
|**Category**|**Function name**|**Function**|**1)**|**2)**|**3)**|
|Interrupt event<br>control|QBF_EntryCpuInt|Registers an interrupt so that the routine can be called<br>when the interrupt is issued from another CPU.|*2|||
|Interrupt event<br>control|QBF_EnableCpuInt|Enables the routine registered for an interrupt from<br>another CPU.|*2|||
|Interrupt event<br>control|QBF_DisableCpuInt|Disables the routine registered for an interrupt from<br>another CPU.|*2|||
|Interrupt event<br>control|QBF_EntryUnitInt|Registers an interrupt so that the routine can be called<br>when the interrupt is issued from an intelligent function<br>module or an interrupt module.|*2|||
|Interrupt event<br>control|QBF_EnableUnitInt|Enables the routine registered for an interrupt from an<br>intelligent function module or an interrupt module.|*2|||
|Interrupt event<br>control|QBF_DisableUnitInt|Disables the routine registered for an interrupt from an<br>intelligent function module or an interrupt module.|*2|||
|Ladder program<br>control|QBF_ControlProgram|Controls execution type of a ladder program.||||
|Motion CPU<br>control (program<br>start)|QBF_MotionSFCS|Requests to start the specified Motion SFC program.<br>(Equivalent to S(P).SFCS instruction of programmable<br>controller CPU.)||||
|Motion CPU<br>control<br>(operations)|QBF_MotionSVST|Requests to start the specified servo program.<br>(Equivalent to S(P).SVST instruction of programmable<br>controller CPU.)||||
|Motion CPU<br>control<br>(operations)|QBF_MotionCHGA|Requests to change the current value of the specified<br>axis.<br>(Equivalent to S(P).CHGA instruction of programmable<br>controller CPU.)||||
|Motion CPU<br>control<br>(operations)|QBF_MotionCHGV|Requests to change the speed of the specified axis.<br>(Equivalent to S(P).CHGV instruction of programmable<br>controller CPU.)||||
|Motion CPU<br>control<br>(operations)|QBF_MotionCHGT|Requests to change the torque limit value of the<br>specified axis.<br>(Equivalent to S(P).CHGT instruction of programmable<br>controller CPU.)||||
|Motion device<br>access|QBF_MotionDDWR|Writes data to the Motion CPU devices.<br>(Equivalent to S(P).DDWR instruction or D(P).DDWR<br>instruction of programmable controller CPU.)||||
|Motion device<br>access|QBF_MotionDDRD|Reads data from the Motion CPU devices.<br>(Equivalent to S(P).DDRD instruction or D(P).DDRD<br>instruction of programmable controller CPU.)||||
|C Controller<br>module's internal<br>user or system<br>device access|QBF_WriteDevice|Writes data to the internal user or system devices of<br>the C Controller module.|*2|||
|C Controller<br>module's internal<br>user or system<br>device access|QBF_ReadDevice|Reads data from the internal user or system devices of<br>the C Controller module.|*2|||
|C Controller<br>module's internal<br>user or system<br>device access|QBF_SetDevice|Sets the internal user or system devices (bit devices) of<br>the C Controller module.|*2|||
|C Controller<br>module's internal<br>user or system<br>device access|QBF_ResetDevice|Resets the internal user or system devices (bit devices)<br>of the C Controller module.|*2|||
|Error clear|QBF_ClearError|Clears an error.|*2|||

                      - 2 Not available for the following C Controller module.

                     - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

: Available, : N/A

##### 9.2 Bus Interface Function List 9 - 5

<!-- page: 244 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(2)** **Bus interface function for ISR list**

**Table 9.3 Bus interface function for ISR**

1)Q12DCCPU-V 2)Q06CCPU-V 3)Q06CCPU-V-B

I/O access

CPU shared

memory

User LED control

Battery-backed
up RAM access

|Function name|Function|||
|---|---|---|---|
|**Function name**|**Function**|**1)**|**2)**|
|QBF_X_In_Word_ISR|Reads input signal (X) in 1-word units.|||
|QBF_Y_Out_Word_ISR|Outputs output signal (Y) in 1-word units.|||
|QBF_Y_In_Word_ISR|Reads output signal (Y) in 1-word units.|||
|QBF_ToBuf_ISR|Writes data to the CPU shared memory of a specified<br>module and a buffer memory*1 in an intelligent function<br>module (To instruction).|||
|QBF_FromBuf_ISR|Reads data from the CPU shared memory of a<br>specified module and a buffer memory*1 in an<br>intelligent function module (From instruction).|||
|QBF_ControlLED_ISR|Controls USER LED of C Controller module.|||
|QBF_Control7SegLED_ISR|Controls the 7-segment LED of the C Controller<br>module.|||
|QBF_WriteSRAM_ISR|Writes data to the battery backup RAM (user area).|||
|QBF_ReadSRAM_ISR|Reads data from the battery backup RAM (user area).|||

: Available, : N/A

                      - 1 For the following C Controller module, intelligent function modules cannot be accessed (reading

and writing).

                     - Q12DCCPU-V with serial number (first five digits) "12041" or earlier.
(To the next page)

##### 9 - 6 9.2 Bus Interface Function List

<!-- page: 245 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**Table 9.3 Bus interface function for ISR (continued)**

1)Q12DCCPU-V 2)Q06CCPU-V 3)Q06CCPU-V-B

|Category|Function name|Function|Availability|||
|---|---|---|---|---|---|
|**Category**|**Function name**|**Function**|**1)**|**2)**|**3)**|
|Interrupt event<br>control|QBF_EnableMultiCPUSyncInt_IS<br>R|Enables a routine registered for a multiple CPU<br>synchronization interrupt.||||
|Interrupt event<br>control|QBF_DisableMultiCPUSyncInt_I<br>SR|Disables a routine registered for a multiple CPU<br>synchronization interrupt.||||
|Interrupt event<br>control|QBF_EnableCpuInt_ISR|Enables a routine registered for an interrupt from<br>another CPU.|*2|||
|Interrupt event<br>control|QBF_DisableCpuInt_ISR|Disables a routine registered for an interrupt from<br>another CPU.|*2|||
|Interrupt event<br>control|QBF_EnableUnitInt_ISR|Enables a routine registered for an interrupt from an<br>intelligent function module or an interrupt module.|*2|||
|Interrupt event<br>control|QBF_DisableUnitInt_ISR|Disables a routine registered for an interrupt from an<br>intelligent function module or an interrupt module.|*2|||
|C Controller's<br>internal user or<br>system device<br>access|QBF_WriteDevice_ISR|Writes data to the internal user or system devices of<br>the C Controller module.|*2|||
|C Controller's<br>internal user or<br>system device<br>access|QBF_ReadDevice_ISR|Reads data from the internal user or system devices of<br>the C Controller module.<br>|*2|||
|C Controller's<br>internal user or<br>system device<br>access|QBF_SetDevice_ISR|Sets the internal user or system devices (bit devices)<br>of the C Controller module.|*2|||
|C Controller's<br>internal user or<br>system device<br>access|QBF_ResetDevice_ISR|Resets the internal user or system devices (bit<br>devices) of the C Controller module.|*2|||

: Available, : N/A

   - 2 Not available for the following C Controller module.

     - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

###### **POINT**

For details of the bus interface functions, refer to the Bus Interface Function HELP
of SW3PVC-CCPU.

##### 9.2 Bus Interface Function List 9 - 7

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 246 -->
9 - 8
9.3 Programming Procedure

9
PROGRAMMING USING BUS INTERFACE
FUNCTIONS
9.3
Programming Procedure
This section provides the procedure for programming using the bus interface functions or
MELSEC data link functions.
Figure 9.2 Programming procedure
Q12DCCPU-V
Q06CCPU-V
Q06CCPU-V-B
No
Yes
Complete the settings of a C Controller module.
Check that the image file in the system memory of the
development environment (personal computer)
matches with that of the C Controller module.
Install Workbench or Tornado into the development
environment (personal computer).
Activate Workbench or Tornado on the development
environment (personal computer), and create a
project of the user program.
Is debugging completed?
End
Start
Complete the settings for bus interface functions and
MELSEC data link functions.
Create an user program using the bus interface
functions and MELSEC data link functions.
Debug the user program with Workbench or Tornado.
Write the user program created into the standard RAM,
standard ROM, or CompactFlash card.
Create the script file "STARTUP.CMD", and write it into
the standard RAM, standard ROM, or CompactFlash
card.
For the Q12DCCPU-V, back up the file in the standard
RAM since the file may be cleared when the battery life
has expired.
Error codes of bus interface
functions and MELSEC
data link functions
Manual for Workbench or Tornado
C Controller Module User's Manual
(Hardware Design, Function Explanation)
Page 9-31, Section 9.7
Page 9-9, Section 9.4
Page 9-9, Section 9.4
Page 9-23, Section 9.5,
Page 9-26, Section 9.6,
Page 10-5, Section 10.5,
Page 10-9, Section 10.6
HELP for each function
Page 9-46, Section 9.8
Page 9-51, Section 9.9
Page 9-31, Section 9.7
Page 9-46, Section 9.8,
Page 12-1, CHAPTER 12

<!-- page: 247 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

###### 9.4 Creating and Compiling a New Project of User Program

9.4.1 For the Q12DCCPU-V

This section explains:

9-16, Section 9.4.1 (3))
This section explains the procedures of when Wind River Workbench is used. When using
CW Workbench, refer to the CW Workbench Operating Manual.

**(1)** **How to create a new project**

_1_ Start Wind River Workbench.

_2_ Select [File] [New] [VxWorks Downloadable Kernel
Module Project] from the menu bar.

_3_ Enter a project name in "Project name" and click the

##### **9** **10** **11** **12** **13** **A** **I**

Next>

button.

(To the next page)

##### 9.4 Creating and Compiling a New Project of User Program 9 - 9

_9.4.1 For the Q12DCCPU-V_

<!-- page: 248 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_4_ Click the Next> button. (No setting is necessary.)

_5_ Click the Next> button. (No setting is necessary.)

_6_ Select "SH7750gnule" and click the Finish button.

REFERENCE

To set the release mode, deselect "Debug Mode".

(To the next page)

##### 9 - 10 9.4 Creating and Compiling a New Project of User Program

_9.4.1 For the Q12DCCPU-V_

<!-- page: 249 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_7_ Right-click on the created project on the "Project Navigator"
window and select [Properties] from the menu.

_8_ Open the <<Build Paths>> tab by selecting "Build
Properties" in the tree on the left side of the screen.
Add the settings of the include files for each function to

##### **9** **10** **11** **12** **13** **A** **I**

(To the next page)

"Include paths:" and click the OK button.

REFERENCE

Use "/" as a delimiter of the folder path.
"\" cannot be used.
Add "-IC:/MELSEC/CCPU/DVx/Include" to the setting of the
include file. (When SW3PVC-CCPU is installed to
"C:\MELSEC")

_9_ Select [File] [New] [File] from the menu bar.

##### 9.4 Creating and Compiling a New Project of User Program 9 - 11

_9.4.1 For the Q12DCCPU-V_

<!-- page: 250 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_10_ Enter the file name of the source file in the "File name:" field

and click the Finish button.

_11_ Edit the source file and include the following include files.
Bus interface function: "QbfFunc.h"
MELSEC communication function: "Mdfunc.h"

(Completed)

##### 9 - 12 9.4 Creating and Compiling a New Project of User Program

_9.4.1 For the Q12DCCPU-V_

<!-- page: 251 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(2)** **How to compile**

###### **POINT**

The following operations are required for compiling.

_1_ Right-click on the source file to be compiled on the "Project
Navigator" window and select [Refresh] from the menu.

_2_ Right-click on the project to be compiled on the "Project
Navigator" window and select [Rebuild Project] from the
menu.

(To the next page)

##### 9.4 Creating and Compiling a New Project of User Program 9 - 13

_9.4.1 For the Q12DCCPU-V_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 252 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_3_ Click the Generate Includes button.

_4_ Click the Next> button. (No setting is necessary.)

_5_ Click the Next> button. (No setting is necessary.)

(To the next page)

##### 9 - 14 9.4 Creating and Compiling a New Project of User Program

_9.4.1 For the Q12DCCPU-V_

<!-- page: 253 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_6_ Select only "SH7750gnule" to "Modify include search paths

##### **9** **10** **11** **12** **13** **A** **I**

(Completed)

for selected build specs:" and click the Finish button.

_7_ Compiling process appears on the "Build Console" window
as shown on the left.

_8_ When compiling is finished, user programs that are
executable in the C Controller module are generated.
The user programs are not generated if an error occurred
during compiling.
The user programs are saved with the following folder and
file names.

_9_ Folder: <Folder where the project is
saved>\SH7750gnule_DEBUG

_10_ File name: <Project name>.out

REFERENCE

In the release mode, the user programs are saved in the
folder where the project is saved.

##### 9.4 Creating and Compiling a New Project of User Program 9 - 15

_9.4.1 For the Q12DCCPU-V_

<!-- page: 254 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(3)** **How to check the endian format (memory layout) of the execution file**

(a) Checking method

The endian format of the execution file can be checked by the objdumpsh
command of VxWorks.
Execute the objdumpsh command on the VxWorks Development Shell from the

development environment (personal computer) as follows: [*1]

objdumpsh -p Execution file name [Enter]

                    - 1 Start VxWorks Development Shell from "Wind River" in Windows Start.

(b) Checking result

The checking result is indicated as below.

elf32-sh : Big endian

##### 9 - 16 9.4 Creating and Compiling a New Project of User Program

_9.4.1 For the Q12DCCPU-V_

<!-- page: 255 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

9.4.2 For the Q06CCPU-V(-B)

The following information is provided in this section.

9-22, Section 9.4.2 (3))

**(1)** **How to create a new project**

The screens shown in this section are of the Q06CCPU-V.

For the Q06CCPU-V-B, refer to REFERENCE .

_1_ Start Tornado.
When the work space automatically opens, proceed to step

7 .

If not, perform the following operations.

_2_ Select [File] [New Project] from the menu bar.

_3_ Select "Create downloadable application modules for

VxWorks" and click the OK button.

_4_ Enter "Name", "Location", and "Workspace" and then click

##### **9** **10** **11** **12** **13** **A** **I**

(To the next page)

the Next> button.

##### 9.4 Creating and Compiling a New Project of User Program 9 - 17

_9.4.2 For the Q06CCPU-V(-B)_

<!-- page: 256 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_5_ Select "A toolchain" and select the setting corresponding to
the modules below in the pull-down menu and click the

Next> button.

Q06CCPU-V: SH7750gnule (Little endian)
Q06CCPU-V-B: SH7750gnu (Big endian)

REFERENCE

This setting defines the endian format. The program does
not run if the setting with a different endian format is
selected.

_6_ Check that the settings of "Workspace" and "Tool Chain" are

valid and then click the Finish button.

_7_ Open the <<Builds>> tab on the "Workspace" window.

(To the next page)

##### 9 - 18 9.4 Creating and Compiling a New Project of User Program

_9.4.2 For the Q06CCPU-V(-B)_

<!-- page: 257 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_8_ Double-click the ( ) icon to display the lower item.

_9_ Right-click "SH7750gnule" and select [Properties] from the
menu.

REFERENCE

For the Q06CCPU-V-B, right-click "SH7750gnu" and select

[Properties] from the menu bar.

(To the next page)

##### 9.4 Creating and Compiling a New Project of User Program 9 - 19

_9.4.2 For the Q06CCPU-V(-B)_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 258 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_10_ Open the <<C/C++ compiler>> tab. In the center text area
on the screen, add the folder settings where the include files
of the bus interface functions and MELSEC data link

functions are installed, and click the OK button.

IMPORTANT

Use "/" as a delimiter of the folder path.
"\" cannot be used.

For the include file setting, add the following according to
the model.(When the SW3PVC-CCPU is installed to
"C:\MELSEC")
Q06CCPU-V: "-IC:/Melsec/CCPU/Vx/Include"
Q06CCPU-V-B: "-IC:/Melsec/CCPU/VxB/Include"

_11_ Select [File] [New] from the menu bar.

_12_ Select "C/C++ Source File", enter the source file name into

"File name", and click the OK button.

_13_ A screen to edit the source file appears.
Include "QbfFunc.h" when using the bus interface functions.
Include "MdFunc.h" when using the MELSEC
communication functions.

(Completed)

##### 9 - 20 9.4 Creating and Compiling a New Project of User Program

_9.4.2 For the Q06CCPU-V(-B)_

<!-- page: 259 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(2)** **How to compile**

###### **POINT**

The following operations are required for compiling.

_1_ In the <<Files>> tab on the "Workspace" window, right-click
on the source file name to be compiled, and select

[Dependencies] from the menu.

_2_ Check the source file name to be compiled, and click the

##### **9** **10** **11** **12** **13** **A** **I**

OK

button.

(To the next page)

_3_ Select [Build] [Rebuild All] from the menu bar.

##### 9.4 Creating and Compiling a New Project of User Program 9 - 21

_9.4.2 For the Q06CCPU-V(-B)_

<!-- page: 260 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(From the previous page)

_4_ Compiling process appears on the screen as shown on the
left.

_5_ When compiling is finished, user programs that can be
executed in the C Controller module are generated.

_6_ The user programs are not generated if an error occurred
during compiling.

_7_

_8_ The user programs are saved with the following folder and
file names.

_9_ Folder: <Folder where the project is saved>\SH7750gnule

_10_ File name: <Project name>.out

REFERENCE

For the Q06CCPU-V-B, user programs are generated in the
"SH7750gnu" folder.

(Completed)

**(3)** **How to check the endian format (memory layout) of the execution file**

(a) Checking method

The endian format of the execution file can be checked by the objdumpsh
command of VxWorks.
Execute the objdumpsh command on the command prompt from the development

environment (personal computer) as follows: [*1]

objdumpsh -p Execution file name [Enter]

                      - 1 To use the objdumpsh command, execute the following file and set environment variable.

<Tornado InstallDir> \host\x86-win32\bin\torVars.bat
(<Tornado InstallDir> is a folder where Tornado has been installed.)

|Checking result The checking result is indicated as below.||
|---|---|
|Execution file name:<br>file format elf32-shl||
||elf|

elf32-sh : Big endian

##### 9 - 22 9.4 Creating and Compiling a New Project of User Program

_9.4.2 For the Q06CCPU-V(-B)_

<!-- page: 261 -->
9
PROGRAMMING USING BUS INTERFACE
FUNCTIONS
9.5 Programming Flow for Bus Interface Functions

9 - 23
9
PROGRAMMING USING
BUS INTERFACE
FUNCTIONS
10
PROGRAMMING USING
MELSEC DATA LINK
FUNCTIONS
11
PROGRAMMING USING
VxWorks API
FUNCTIONS
12
SAMPLE PROGRAMS
13
EVENT NUMBER LIST
A
I
9.5
Programming Flow for Bus Interface Functions
(1) Programming flow
The following flowchart shows the procedure for programming using the bus interface
functions.
Figure 9.3 Bus interface function programming flow
Q12DCCPU-V
Q06CCPU-V
Q06CCPU-V-B
Register a routine to the user watchdog
timer error interrupt.
(QBF_EntryWDTInt function)
Open the bus. (QBF_Open function)
Task start
Has error occurred?
No (Normal)
Yes (Error occurrence)
Set and start the watchdog timer.
(QBF_StartWDT function)
Control the module by using bus interface
functions.
Acquire the information of the C Controller
module. (QBF_ReadStatusEx function)
Reset the watchdog timer.
(QBF_ResetWDT function)
Set the watchdog timer for the user program
to monitor the hardware, user program
runaway, and processing overtime.
This process can be skipped when
monitoring is not necessary.
*1
Error notification
Task end
Stop the watchdog timer.
(QBF_StopWDT function)
Deregister the routine of the user watchdog
timer error interrupt.
(QBF_EntryWDTInt function)
Close the bus. (QBF_Close function)
*1
*1
*1
*1

<!-- page: 262 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

The following flowchart shows the outline in the case of a user watchdog timer error
interrupt.

Specify "1" (ISR) for the argument of the
function, "sFlg" since starting from inerrupt
routine (interrupt program).

**Figure 9.4 User watchdog timer error interrupt programming outline**

**(2)** **Precautions for using the bus interface functions**

(a) Programming precautions

1) Open/close processing
Perform the bus open and close processing (QBF_Open function/QBF_Close
functions) only once at the beginning and end of the program respectively.
Communication performance will decrease if open/close is repeated at each
communication.

2) Simultaneous processing of bus interface functions
Bus interface functions are serialized in the C Controller module for
processing.
When the MELSEC data link function are requested simultaneously in multiple
tasks, one of the task starts its processing and the other tasks will have to wait
until the processing is complete.

3) User watchdog timer error interrupt
When using the bus interface functions on multiple tasks, register the routine
for the user watchdog timer error interrupt from one of the tasks.

4) Clock setting
When setting the clock of the C Controller module, confirm that both the
QBF_WaitEvent and QBF_WaitUnitEvent functions are not in process.

5) Remote STOP/PAUSE and bus interface function execution result
When the operation status of the C Controller module is remote STOP or
remote PAUSE, the execution result of the following operations by the user
program will be STOP/PAUSE error.

                         - Output (Y) (QBF_Y_OutBitExfunction, QBF_Y_OutWordEx function)
                         - Buffer memory writing (QBF_ToBuf function)

Y output and buffer memory writing can be executed from the <<Module
monitoring>> tab of the C Controller setting utility.

6) The sequence program control function (QBF_ControlProgram function) can
be executed only to the High Performance model QCPU.

7) For tasks that use bus interface funtions, do not use a mutual-exclusion
semaphore that specifies the SEM_INVERSION_SAFE option.

##### 9 - 24 9.5 Programming Flow for Bus Interface Functions

<!-- page: 263 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(b) Precautions for own station device access via CC-Link module

When accessing via a CC-Link module, create a user program that provides
interlocks to enable write to/read from the own station device.
Data become effective only when the following conditions are satisfied.

                     - Module error (Xn0) is off (normal)
                     - Module ready (XnF) is on (operable)
                     - Own data link status (Xn1) is on (in data link)

Write to/read from the own station is terminated normally irrespective of the above
conditions.

(c) Precautions for host station device access via MELSECNET/H module

When accessing via MELSECNET/H module, create a user program that provides
interlocks to enable writing to/reading from the host station device.
Data become valid only when the following conditions are satisfied.

                     - Module status (SB20) is off (normal)
                      - Baton pass status of host station (SB47) is off (normal)
                     - Data link status of host station (SB49) is off (in data link)

Write to/read from the host station is terminated normally irrespective of the above
conditions.

(d) Precautions for own station device access via CC-Link IE Controller Network

module
When accessing via CC-Link IE Controller Network module, create a user
program that provides interlocks to enable write to/read from the own station
device.
Data become effective only when the following conditions are satisfied.

                     - Data link status of own station (SB49) is off (in data link)
                     - Data link status (the bit corresponding to the communication targets in SWB0

to B7 which is read from the own station) is off (normal)

Write to/read from the own station is terminated normally irrespective of the above
conditions.

##### 9.5 Programming Flow for Bus Interface Functions 9 - 25

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 264 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

###### 9.6 Precautions for Functions

This section provides precautions for the bus interface function and MELSEC data link
function.

**(1)** **Endian format (Memory layout)**

There are two types of models for the Q06CCPU-V(-B), which are in little endian
format (memory layout) and in big endian format.
Create user programs in either little or big endian that is appropriate to the model
used.
(Set the compiler by selecting "A toolchain" when creating a project on Tornado.

**(2)** **Execution type priority**

Set the priority of a task for executing the FTP user program as described below.

(a) When access is not made via FTP during user program execution

Set the priority of the user program task to 100 or more (100 to 255).
If the priority is set within 0 to 99, the system may not operate properly.

(b) When access is made via FTP during user program execution

The actual FTP processing (task) of the C Controller module is performed at the
priority of 200.
When accessing via FTP during user program execution, perform programming
as described below.

                       - Set the priority of the user program task within 201 to 255.
                       - When setting the priority of the user program task within 100 to 200, insert

wait processing (such as taskDalay) in the user program to enable the actual
FTP processing.

**(3)** **User program execution**

Execute a user program by starting a task from the script file.

The system may malfunction if the user program is executed without a task being
started.

**(4)** **When communicating from utility while a user program is running**

If a communication from utility may affect the user program, lower the task priority of
utility communication than that of the user program.

##### 9 - 26 9.6 Precautions for Functions

<!-- page: 265 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(5)** **To communicate with a target device by Ethernet communication**

**(excluding utility communications)**
Check the port number being used in the C Controller module by using the VxWorksstandard "inetstatShow" command.
Do not use any port number that has already been used. Normal communication may
not be available if used.

Execute the "inetstatShow" command as follows:

[For the Q12DCCPU-V]
Use the Telnet tool.

[For the Q06CCPU-V(-B)]
Execute from the Tornado Shell.

Example) When using the Telnet tool on the Q12DCCPU-V

**Figure 9.5 When using Telnet tool on the Q12DCCPU-V**

**(6)** **When writing a file from the user program by the Q06CCPU-V(-B)**

Do not write a file to the standard ROM.
Write it to a CompactFlash card, network device (such as FTP/NFS/netDrv driver) file,
or RAM disk.
For details of network devices and RAM disks, refer to the manual for VxWorks.

**(7)** **CompactFlash card replacement**

Refer to the C Controller Module User's Manual (Hardware Design, Function
Explanation) when replacing the CompactFlash card while the power is on.

12)

##### 9.6 Precautions for Functions 9 - 27

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 266 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(8)** **When the operation status is changed from RUN to STOP/PAUSE**

When the operation status of the C Controller module is changed from RUN to STOP/
PAUSE, the user program task does not stop.
Use the QBF_Read StatusEx function when splitting the user program processing
according to the operation status of the C Controller module.

**(9)** **When a user watchdog timer cannot be reset**

A user watchdog timer error occurs when the user watchdog timer cannot be reset
due to some reasons such as user program runaway.
When a user watchdog timer has occurred, perform the following.

                    - Increase the WDT time set by the QBF_StartWDT function.
                    - Lower the CPU utilization of tasks that require high utilization.

Or set them not to operate.
                    - Review the user program.
After the above operations, reset the C Controller system.
For resetting, refer to the C Controller Module User's Manual (Hardware Design,
Function Explanation).

**(10)Relation between system tasks and the system watchdog timer, user**

**watchdog timer, and link device refresh cycles**
When using any of the following functions, set a sufficiently long time for each of the
system watchdog timer, user watchdog timer, and link device refresh cycles.

                    - Shell command
                    - Workbench/Tornado connection
                    - File access
                    - Mount/unmount of CompactFlash card
                    - Ethernet communications
                    - NFS server communication
If any of the above is used, CPU utilization for a system task with high priority may
increase and a system watchdog timer error, a user watchdog timer error, and link
refresh timeout may occur more frequently.
For the link refresh timeout, the rate of occurrence may also increase when bus
interface driver processing (connections with peripheral devices or communication
with an intelligent function module, etc.) is used.

**(11)IP address setting**

The IP address of the C Controller module cannot be set from the user program.
Set it in the <<Online operation>> tab of C Controller setting utility.

##### 9 - 28 9.6 Precautions for Functions

<!-- page: 267 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(12)Power off and reset during writing a user file**

Data corruption or file system error may occur if the C Controller system is powered of
or is reset (including remote RESET) during writing data to the user file in the
standard RAM, standard ROM, or CompactFlash card.
To power off or reset the C Controller system, perform the following first.

(a) When writing data to a file in the standard RAM or standard ROM

CHAPTER 12)

(b) When writing data to a file in a CompactFlash card

Close the file where data are being written, and unmount the CompactFlash card.

For halting the CompactFlash card processing, refer to the C Controller Module
User's Manual (Hardware Design, Function Explanation)

**(13)Login user**

The login user settings are cleared and return to default when the C Controller module
is powered off or is reset.
To retain the login user settings, describe a registration (adding/deleting) of the
settings in a script file.

Describe either of the following in the script file.

                   - Directly describe the login user operation commands (loginUserAdd function or

loginUserDelete function).
                   - Provide a description that starts the user program task for login user operation.
For login user settings, refer to the C Controller Module User's Manual (Hardware
Design, Function Explanation).

**(14)VxWorks real-time process applications**

The C Controller module does not support applications running in VxWorks real-time
process.
Create a user program as an application based on the VxWorks kernel.

##### 9.6 Precautions for Functions 9 - 29

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 268 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(15)Functions that can be used in the interrupt routine (interrupt program) of**

**the Q12DCCPU-V**
The following functions can be used in the interrupt routine (interrupt program) of the
Q12DCCPU-V.

                    - Bus interface function for ISR
                    - QBF_RegistEventLog
                    - QBF_WriteSRAM
                    - QBF_ReadSRAM
Do not use bus interface functions and MELSEC data link functions other than the
above in the interrupt routine (interrupt program). Using any of those functions may
cause the operating system to run away.
When using the functions offered by the operating system, understand the restrictions
on Interrupt Service Routine of VxWorks 6.4.
For the restrictions on Interrupt Service Routine of VxWorks 6.4, refer to VxWorks
Kernel Programmer's Guide 6.4.

**(16)Functions that can be used in the interrupt routine (interrupt program)**

**registered by the QBF_EntryWDTInt function when using the Q06CCPU-**
**V(-B)**
The following functions can be used in the interrupt routine (interrupt program)
registered by the QBF_EntryWDTInt function when using the Q06CCPU-V(-B).

                    - QBF_RegistEventLog
                    - QBF_WriteSRAM
                    - QBF_ReadSRAM
Do not use bus interface functions other than the above or MELSEC data link
functions in the interrupt routine (interrupt program). Using any of those functions may
cause the operating system to run away.
When using the functions offered by the operating system, understand the restrictions
on Interrupt Service Code of VxWorks 5.4.
For the restrictions on Interrupt Service Code of VxWorks 5.4, refer to VxWorks
Kernel Programmer's Guide 5.4.

##### 9 - 30 9.6 Precautions for Functions

<!-- page: 269 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

###### 9.7 Precautions for Program Debugging

9.7.1 For Q12DCCPU-V

**(1)** **Specifying a VxWorks image file and IP address**

To debug the user program, specify the following for Workbench.

     - IP address of the C Controller module
     - The same VxWorks image file as that of the C Controller module

Development environment

(a) Specifying method

1) Check that the VxWorks image file in the system memory of the development
environment (personal computer) is identical with that of the C Controller
module.

2) Start Workbench.

3) Right-click on the "Target Manager" window.
Select [New] [Connection] to open the "New Connection" dialog box.

4) Select "Wind River VxWorks 6.x Target Server Connection" and click the

##### **9** **10** **11** **12** **13** **A** **I**

Next>

button.

##### 9.7 Precautions for Program Debugging 9 - 31

_9.7.1 For Q12DCCPU-V_

<!-- page: 270 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

5) Set "Backend settings" as follows.

**Table 9.4 Backend settings**

6) Select the "File" radio button in the "Kernel image" field and click the
button.

Browse

7) Select "*" in "Files of type" to select the VxWorks image file and click the

Finish

button.

For the folder where the VxWorks image file is stored, refer to the following.

Page 9-33, Section 9.7.1 (1) (b)

##### 9 - 32 9.7 Precautions for Program Debugging

_9.7.1 For Q12DCCPU-V_

<!-- page: 271 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(b) VxWorks image file

VxWorks image files are required to be copied from C Controller module to the
development environment (personal computer) by FTP.

1) VxWorks image file storage source
VxWorks image files are stored in the following system drive of C Controller
module.

**Table 9.5 VxWorks image file storage source**

|Model|File|
|---|---|
|Q12DCCPU-V<br>(Basic mode)|\SYSTEMROM\OS_IMAGEFILE\Q12DCCPU-V_XXXXX-Y*1|
|Q12DCCPU-V<br>(Extended mode)|\SYSTEMROM\OS_IMAGEFILE\Q12DCCPU-V_XXXXX-Y_ModeEX*1|

                    - 1 XXXXX: First five digits of the serial No. of the C Controller module

Y  : Function version of the C Controller module
For the checking method of the serial No. and function version, refer to the following manuals.
Q12DCCPU-V(Basic mode):

C Controller Module User's Manual (Hardware Design, Function Explanation)
Q12DCCPU-V(Extended mode):

Setting/Monitoring Tools for the C Controller Module Operating Manual

2) VXWorks image file copy destination
Copy the VxWorks image files from C Controller module to the development

**Table 9.6 Example of VXWorks image file copy destination**

|Model|File|
|---|---|
|Q12DCCPU-V<br>(Basic mode)|C:\MELSEC\CCPU\DVx\Tools\|
|Q12DCCPU-V<br>(Extended mode)||

3) When VxWorks image files are not identical
When the VxWorks image file of the development environment (personal
computer) is not identical with that of the C Controller module, copy the image
file from the C Controller module to the development environment (personal

###### **POINT**

When the VxWorks image files in the C Controller module and in Workbench are
not identical, a system watchdog timer error may occur in the C Controller
module.
In addition, debugging cannot be performed normally.

##### **9** **10** **11** **12** **13** **A** **I**

For other debugging methods, refer to the manual for Workbench.

##### 9.7 Precautions for Program Debugging 9 - 33

_9.7.1 For Q12DCCPU-V_

<!-- page: 272 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(2)** **Precautions for Telnet connection**

If the line is disconnected during use of Telnet, it cannot be reconnected until TCP
connection including the Telnet on the C Controller module side is timed out.
If this occurs, reconnect it after timeout.

The timeout time for the C Controller module side Telnet (TCP) connection can be
changed by setting the values in the calculation formula by the following setting
methods.

[Calculation formula]
Timeout time is determined by the following calculation formula.

net.inet.tcp.keepidle: Time from line disconnection to the first retry (ms)

Initial value for C Controller module: 22000

Initial value for VxWorks: 7200000
net.inet.tcp.keepintvl: Retry interval (ms)

Initial value for C Controller module: 1000

Initial value for VxWorks: 75000

                      - 1 The number of retries cannot be changed.

[Setting method]
The following explains how to set the initial value to 30 seconds.

                    - Setting while the C Controller module is in operation

1) Connect the line to the C Controller module with the Telnet tool.
2) Execute the following two Sysct1() commands with the Telnet tool to set the
timeout time to the initial value.

Sysctl("net.inet.tcp.keepidle = 22000")

Sysctl("net.inet.tcp.keepintvl = 1000")
3) Close the Telnet connection.

                    - Setting at the timing of starting C Controller module

1) Describe the following two Sysct1() commands on the script file,
"STARTUP.CMD".

Sysctl("net.inet.tcp.keepidle = 22000")

Sysctl("net.inet.tcp.keepintvl = 1000")
2) Write the above script file, "STARTUP.CMD" to a CompactFlash card, and
insert it into the C Controller module.
3) Upon start of the C Controller module, the timeout time is set to the initial
value.

##### 9 - 34 9.7 Precautions for Program Debugging

_9.7.1 For Q12DCCPU-V_

<!-- page: 273 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(3)** **Precautions for executing a Shell command from Workbench Shell or**

**the Telnet tool**

1) When executing a Shell command from Workbench Shell
When executing a Shell command from Workbench Shell, pay attention to the
following since the entered Shell commands operate on the task of priority 1 in
the C Controller module.

                        - Only alphanumeric characters and special characters can be used.
                        - Some commands, such as those exclusively using the CPU module and

those including characters other than alphanumeric characters and
special characters, may be regarded as a command causing a watchdog
timeout error, a control code (such as "CTRL + X"), or being garbled. As a
result, a system error, such as a system watchdog timer error, or stop may
occur in the C Controller module. Pay full attention to the command when
entering it.
                        - Some commands (example: the status-indicating Show command) may

disable an interrupt for a long time.
During the time, processing called from an interrupt routine (interrupt
program) (example: bus interface functions for ISR) is not executed.
Interrupts that are expected to occur at fixed intervals, such as multiple
CPU synchronous interrupt, may delay. When executing a command, pay
attention to the above.

A VxWorks message may appear on Shell during connecting from Shell to the
C Controller module.
For messages of VxWorks, refer to the manual for VxWorks or Workbench.

2) When executing the Shell command from the Telnet tool
Make one to one connection between the Telnet tool and the C Controller
module.
Connection cannot be made from multiple Telnet tools to the same C
Controller module.
When exchanging the Telnet tool with another, first close the connection with
the currently used Telnet tool, and then connect the line to the C Controller
module from another Telnet tool.

##### 9.7 Precautions for Program Debugging 9 - 35

_9.7.1 For Q12DCCPU-V_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 274 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

The Shell commands entered by the Telnet tool of the development
environment (personal computer) operate on the task of priority 1 in the C
Controller module.
Pay full attention to the command when entering it.

When using a Shell command, pay attention to the following.

                         - Only alphanumeric characters and special characters can be used.
                         - Some commands, such as those exclusively using the CPU module and

those including characters other than alphanumeric characters and
special characters, may be regarded as a command causing a watchdog
timeout error, a control code (such as "CTRL + X"), or being garbled. As a
result, a system error, such as a system watchdog timer error, or stop may
occur in the C Controller module. Pay full attention to the command when
entering it.
                         - Some commands (example: the status-indicating Show command) may

disable an interrupt for a long time.
During the time, processing called from an interrupt routine (interrupt
program) (example: bus interface functions for ISR) is not executed.
Interrupts that are expected to occur at fixed intervals, such as multiple
CPU synchronous interrupt, may delay. When executing a command, pay
attention to the above.

A VxWorks message may appear on the Telnet tool screen during a Telnet
connection to the C Controller module.
For messages of VxWorks, refer to the manual for VxWorks or Workbench.

3) When executing the Shell command from Workbench Shell or the Telnet tool
                         - Execution of VxWorks reboot command

Do not reboot VxWorks by executing the reboot function or pressing the

CTRL + X keys. [*1]

If VxWorks is rebooted, the C Controller module does not start properly.
Reset it in the C Controller module.
For resetting, refer to the C Controller Module User's Manual (Hardware
Design, Function Explanation).

                      - 1 Do not enter characters other than alphanumeric characters or special characters in Shell either

since they may be regarded as a control code.

                         - Execution of command without argument specified

If a command that requires an argument is executed without any
argument specified, 0 is substituted for the argument. A system error or
stop (such as a system watchdog timer error) may occur in the C
Controller module depending on the command (example: command that
occupies CPU processing).
Before executing a command, confirm the specifications and specified
argument of the command.

Example)
Do not execute the "close" command without an argument. If executed,
the resource reserved in the VxWorks system will be closed.

##### 9 - 36 9.7 Precautions for Program Debugging

_9.7.1 For Q12DCCPU-V_

<!-- page: 275 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(4)** **Precautions for debugging from Workbench**

(a) When downloading by specifying the user program from Workbench

A system error or stop (such as a system watchdog timer error) may occur in the
C Controller module during downloading if the program is too large.
When a system error or stop (such as a system watchdog timer error) has
occurred, take either of the following measures.

                     - Increase the value of "WDT (watchdog timer) setting" on the System settings

tab of the C Controller setting utility.
                     - Load the program in the C Controller module before debugging.

An interrupt to the C Controller module may be disabled during debugging.
During the time, processing called from an interrupt routine (interrupt program)
(example: bus interface functions for ISR) is not executed.
Interrupts that are expected to occur at fixed intervals, such as multiple CPU
synchronous interrupt, may delay. For debugging from Workbench, pay attention
to the above.

(b) When restarting the C Controller module

Before restarting the C Controller module, disconnect the connection with
Workbench.
Failure to do so may cause an error in the C Controller module.

##### 9.7 Precautions for Program Debugging 9 - 37

_9.7.1 For Q12DCCPU-V_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 276 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

9.7.2 For the Q06CCPU-V(-B)

**(1)** **Specifying a VxWorks image file**

To debug the user program, specify the same VxWorks image file as that of the C
Controller module for Tornado.

Development environment

(a) Specifying method of VxWorks image file

1) Check that the VxWorks image file in the system memory of the development
environment (personal computer) is identical with that of the C Controller
module.

2) Start Tornado.

3) Select [Tools] [Target Server] [Configure] to open the "Configure Target
Servers" dialog box.

4) Select "Core File and Symbols" in the "Target Server Properties" pull-down
menu.

5) Select the "File" radio button and specify the storage location of the VxWorks
image file to the text box.
For the VXWorks image file copy destination, refer to the following section.

6) Click the OK button.

##### 9 - 38 9.7 Precautions for Program Debugging

_9.7.2 For the Q06CCPU-V(-B)_

<!-- page: 277 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

The following screen provides an example of specifying the VxWorks image
file whose serial No. (first five digits) and the function version is "09051" and
"B" respectively.

4)

5)

**Figure 9.6 VxWorks image file specification**

(b) VxWorks image file

VxWorks image files are required to be copied from C Controller module to the
development environment (personal computer) by FTP.

1) VxWorks image file storage source
VxWorks image files are stored in the following system drive of C Controller
module.

**Table 9.7 VxWorks storage source**

|Model|File|
|---|---|
|Q06CCPU-V|\SYSTEMROM\OS_IMAGEFILE\Q06CCPU-V_XXXXX-Y*1|
|Q06CCPU-V-B|\SYSTEMROM\OS_IMAGEFILE\Q06CCPU-V-B_XXXXX-Y*1|

                    - 1 XXXXX: First five digits of the serial No. of the C Controller module

Y  : Function version of the C Controller module
For the checking method of the serial No. and function version, refer to the C Controller Module
User's Manual (Hardware Design, Function Explanation).

2) VXWorks image file copy destination
Copy the VxWorks image files from C Controller module to the development

**Table 9.8 Example of VXWorks image file copy destination**

3) When VxWorks image files are not identical
When the VxWorks image file in the development environment (personal
computer) is not identical with that of the C Controller module, copy the image
file from the C Controller module to the development environment (personal

###### **POINT**

When the VxWorks image files in the C Controller module and in Workbench are
not identical, a system watchdog timer error may occur in the C Controller module.
In addition, debugging cannot be performed normally.

##### 9.7 Precautions for Program Debugging 9 - 39

_9.7.2 For the Q06CCPU-V(-B)_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 278 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

For other debugging methods, refer to the manual for Tornado.

**(2)** **IP address setting of C Controller module**

To debug the user program by connecting the development environment (personal
computer) with the C Controller module in Ethernet, specify the IP address of the C
Controller module to Tornado.

1) Start Tornado.

2) Select [Tools] [Target Server] [Configure] from the menu bar to open the
"Configure Target Servers" dialog box.

3) Select "Back End" in the "Target Server Properties" pull-down menu.

4) Select "wdbrpc" from the "Available Back Ends" list.

5) In "Target Name/IP Address", set the IP address of the C Controller module to
be connected.
As the IP address for the C Controller module, set the same value as in "IP
address" in the <<Online operation>> tab of the C Controller setting utility.

6) Click the OK button.

4)

**Figure 9.7 IP address setting of the C Controller module**

3)

5)

For other debugging methods, refer to the manual for Tornado.

##### 9 - 40 9.7 Precautions for Program Debugging

_9.7.2 For the Q06CCPU-V(-B)_

<!-- page: 279 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(3)** **Symbol information synchronization setting**

To debug the user program, the symbol information of the C Controller module and
that of the development environment (personal computer) must be synchronized.

1) Start Tornado.

2) Select [Tools] [Target Server] [Configure] to open the "Configure Target
Servers" dialog box.

3) Select "Core File and Symbols" in the "Target Server Properties" pull-down
menu.

4) Check the "Synchronize Target/Host Symbol Tables" checkbox.

5) Click the OK button.

3)

4)

**Figure 9.8 Symbol information synchronization setting**

6) Select [Tools] [Options] from the menu bar to open the "Options" dialog box,
and select the "Tornado Registry" tab.

7) Select the "Remote registry" radio button and specify the IP address or host
name of the development environment (personal computer).

8) Click the OK button.

7)

**Figure 9.9 Development environment (personal computer) IP address setting**

##### 9.7 Precautions for Program Debugging 9 - 41

_9.7.2 For the Q06CCPU-V(-B)_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 280 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

For other debugging methods, refer to the manual for Tornado.

**(4)** **Shell display setting**

To display output information (such as printf) from each task of the C Controller
module, the following setting is required.
Without the following setting, only the output information on the Shell task is
displayed.

1) Start Tornado.

2) Select [Tools] [Target Server] [Configure] to open the "Configure Target
Servers" dialog box.

3) Select "Console and Redirection" in the "Target Server Properties" pull-down
menu.

4) Check the "Redirect Target IO" checkbox.

5) Click the OK button.

4)

3)

**Figure 9.10 Shell display setting**

For other debugging methods, refer to the manual for Tornado.

##### 9 - 42 9.7 Precautions for Program Debugging

_9.7.2 For the Q06CCPU-V(-B)_

<!-- page: 281 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(5)** **Precautions for Telnet connection**

If the line is disconnected during use of Telnet, it cannot be reconnected until TCP
connection including the Telnet on the C Controller module side is timed out.
If this occurs, reconnect it after timeout.

The timeout time for the C Controller module side Telnet (TCP) connection can be
changed by setting the values in the calculation formula by the following setting
methods.

[Calculation formula]
The timeout time is determined by the following calculation formula.

tcp_keepidle: Time from disconnection to the first retry (s)

Initial value: 14400
tcp_keepintvl: Retry interval (in 0.5s units)

Initial value: 150
tcp_keepcnt: Number of retries

Initial value: 8

[Setting method]
The following explains how to set the initial value to 4 hours and 10 minutes.

                   - Setting while the C Controller module is in operation

1) Connect the line to the C Controller module with the Telnet tool.
2) Set the following three external variables with the Telnet tool to change the
timeout time to the initial value.

tcp_keepidle = 14400

tcp_keepintvl = 150

tcp_keepcnt = 8
3) Close the Telnet connection.

                   - Setting at the timing of starting C Controller module

1) Describe the following three external variable settings on the script file,
"STARTUP.CMD".

tcp_keepidle = 14400

tcp_keepintvl = 150

tcp_keepcnt = 8
2) Write the above script file, "STARTUP.CMD" to a CompactFlash card, and
insert it into the C Controller module.
3) Upon start of the C Controller module, the timeout time is set to the initial
value.

##### 9.7 Precautions for Program Debugging 9 - 43

_9.7.2 For the Q06CCPU-V(-B)_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 282 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(6)** **Precautions for executing Shell commands from Tornado Shell or the**

**Telnet tool**

1) When executing the Shell command from Tornado Shell, pay attention to the
following since the entered Shell commands operate on the task of priority 1 in
the C Controller module.

                         - Only alphanumeric characters and special characters can be used.
                         - Some commands, such as those exclusively using the CPU module and

those including characters other than alphanumeric characters and
special characters, may be regarded as a command causing a watchdog
timeout error, a control code (such as "CTRL + X"), or being garbled. As a
result, a system error, such as a system watchdog timer error, or stop may
occur in the C Controller module. Pay full attention to the command when
entering it.

A VxWorks message may appear on the Telnet tool screen during a Telnet
connection to the C Controller module.
For messages of VxWorks, refer to the manual for VxWorks or Tornado.

2) When executing the Shell command from the Telnet tool
Make one-to-one connection between the Telnet tool and the C Controller
module.
Connection cannot be made from multiple Telnet tools to the same C
Controller module.
When exchanging the Telnet tool with another, first close the connection with
the currently used Telnet tool, and then connect the line to the C Controller
module from another Telnet tool.

Pay attention to the following since the Shell commands entered by the Telnet
tool of the development environment (personal computer) operate on the task
of priority 2 in the C Controller module.

When using Shell commands, pay attention to the following.

                         - Only alphanumeric characters and special characters can be used.
                         - Some commands, such as those exclusively using the CPU module and

those including characters other than alphanumeric characters and
special characters, may be regarded as a command causing a watchdog
timeout error, a control code (such as "CTRL + X"), or being garbled. As a
result, a system error, such as a system watchdog timer error, or stop may
occur in the C Controller module. Pay full attention to the command when
entering it.

A VxWorks message may appear on the Telnet tool screen during a Telnet
connection to the C Controller module.
For messages of VxWorks, refer to the manual for VxWorks or Tornado.

##### 9 - 44 9.7 Precautions for Program Debugging

_9.7.2 For the Q06CCPU-V(-B)_

<!-- page: 283 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

3) When executing the Shell command from Tornado Shell or the Telnet tool
                        - Execution of VxWorks reboot command

Do not reboot VxWorks by executing the reboot function or pressing the

CTRL + X keys. [*1]

If VxWorks is rebooted, the C Controller module does not start properly.
Reset it in the C Controller module.
For resetting, refer to the C Controller Module User's Manual (Hardware
Design, Function Explanation).

                    - 1 Do not enter characters other than alphanumeric characters or special characters in Shell either

since they may be regarded as a control code.

                        - Execution of command without argument specified

If a command that requires an argument is executed without any
argument specified, 0 is substituted for the argument. Some commands
may cause a system error or stop (such as a system watchdog timer error)
in the C Controller module. Before executing a command, confirm the
specifications and specified argument of the command.

Example)
Do not execute the close command without the argument specified. If
executed, the resource reserved in the VxWorks system will be closed.

##### 9.7 Precautions for Program Debugging 9 - 45

_9.7.2 For the Q06CCPU-V(-B)_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 284 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

###### 9.8 Program Registration

To register respective file to the C Controller module, write the file to a standard RAM or
standard ROM of the C Controller module or a CompactFlash card.

**Table 9.9 How to write to each drive**

|Writing method|Program storage location||||
|---|---|---|---|---|
|**Writing method**|**Standard**<br>**RAM**|**Standard**<br>**ROM**|**CompactFlash**<br>**card**|**RAM disk**<br>**(When creating**<br>**a RAM disk)**|
|Registration via FTP|||||
|Copy registration from CompactFlash card|||||
|Copy registration from development environment (personal computer) to<br>CompactFlash card|||||

###### **POINT**

: Available, : N/A

Before registering a file to the standard RAM, standard ROM, or a CompactFlash
card, close all the tasks running on the C Controller module.

**(1)** **Registration via FTP**

This section explains file registration to the C Controller module via FTP.

(a) Drives and operations allowed via FTP

The following table indicates the drive names and operations allowed for
registration via FTP.

**Table 9.10 Drives available for FTP**

|Drive|Drive name|Operation|
|---|---|---|
|Standard RAM|/RAM|Write/read available|
|Standard ROM|/ROM|Write/read available|
|CompactFlash card|/CF|Write/read available|
|System drive|/SYSTEMROM|Only read available|
|RAM disk (When creating a RAM disk)*2|/RAMDISK*1|Write/read available|

                      - 1 This drive name is for the sample program (MakeRAMDisk.c).

Do not use "/RAM", "/ROM", "/CF", or "/SYSTEMROM" for a drive name of a RAM disk.
The system may not operate properly if any of the above name is used.

                      - 2 The RAM disk drive name is not displayed in Windows [® ] Explorer for the following C Controller

module.

                     - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

                      - The Q06CCPU-V(-B) with the serial No. (first five digits) "12081" or higher.
For the above C Controller module, enter the drive name directly in the address field of Explorer.

Example) When the RAM disk drive name is "/RAMDISK," enter the following.

ftp://192.168.3.3/RAMDISK

##### 9 - 46 9.8 Program Registration

<!-- page: 285 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(b) Login user when using FTP

The following indicates the login user data (user name, password) when using
FTP.

**Table 9.11 Login user defaults**

For addition or change of the login user etc. other than above, refer to the C
Controller Module User's Manual (Hardware Design, Function Explanation).

(c) Precautions for program registration via FTP

1) Login user setting
The user login setting of the C Controller module is for limiting users and
setting operation of the C Controller module. It does not completely prevent
illegal access from the outside.

2) When security against illegal access from the outside is needed
Take measures at user's discretion when it is necessary to secure the safety of
the C Controller system against illegal access from the outside.

Explanation)

3) When registering by overwriting using FTP
Before registering a file of the C Controller module by overwriting using FTP,
close the file being opened by a user program.
If the registering the file by overwriting without closing them, the registration
may fail.

4) Number of FTP tools that are simultaneously connectable
Up to 10 FTP tools can be simultaneously connected to the C Controller
module.
Connection may become unavailable if the FTP tool is repeatedly used since

Windows [®] Explorer does not immediately disconnect the connection when
terminated.
When a connection is not available in Explorer, perform either of the following.

                        - Terminate Explorer from Windows [® ] Task Manager.
                        - Reconnect 200 seconds after terminating Explorer.
                        - Use the FTP tool other than in Explorer.

##### 9.8 Program Registration 9 - 47

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 286 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

5) Precautions for Internet Explorer6 Service Pack2
                         - When the following dialog box appeared, restart Internet Explorer6

Service Pack2 or use another FTP tool.

**Figure 9.11 Dialog box**

                         - When the file is not displayed in Internet Explorer6 Service Pack2 after

registering it to the C Controller module, update the information by
pressing the [F5] key.
If the file is found not registered, check the free space of the registration
destination.
                         - When too many files are registered into the directory created in the C

Controller module, the total size may not be displayed correctly.
In this case, use another FTP tool.

(d) Registration procedure using FTP

The following indicates an example procedure of a registration of a user program

via FTP using Windows [® ] Explorer.

1) Start Explorer and enter the address of the C Controller module into the
Address bar in the following format.

ftp://<User name>:<Password>@<IP address of the C Controller module>
<Drive name.>

                         - Example) When logging into the standard RAM using the settings for

module initialization of the Q12DCCPU-V
ftp://target:password@192.168.3.3/RAM

##### 9 - 48 9.8 Program Registration

<!-- page: 287 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

2) The screen display after logging in to the C Controller module is as follows.

**Figure 9.12 Connection via FTP**

3) After logging in to the C Controller module, perform write and read just as
normal file operations in Explorer.

**Figure 9.13 File operation**

###### **POINT**

1. Other than Explorer, registration via FTP is available by Internet Explorer and
the FTP command which is started up from command prompt.

(For error messages of Internet Explorer, go to Microsoft [®] Help and Support,
enter keyword such as "Internet Explorer" and "FTP", and check the
information.)
2. If registration by FTP fails when using Internet Explorer7, use other FTP tools
such as Explorer.

##### 9.8 Program Registration 9 - 49

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 288 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(2)** **Copy registration from a CompactFlash card to the standard RAM**

The following explains copy registration of the files in the CompactFlash card to the
standard RAM of the C Controller module.
This operation is not available on the Q06CCPU-V(-B).
This operation allows to easily register the same user programs to multiple C
Controller modules.
In the following copy registration procedure, an example with "STARTUP.CMD" is
used as a script file for installation into the standard RAM.

(a) Copy registration procedure from CompactFlash card to standard RAM

1) Install the CompactFlash card into the development environment (personal
computer) and write the following files to it.

**Table 9.12 Written file list**

|File name|Description|
|---|---|
|STARTUP.CMD|Script file for installation into the standard RAM|
|STARTUP.RAM|Script file to be used in the standard RAM|
|********.out|User program to be used in the standard RAM|

2) Remove CompactFlash card from the development environment (personal
computer), and install it in the C Controller module.

3) Power on the C Controller module.

4) The installation script file "STARTUP.CMD" in the CompactFlash card is
started and each file in the CompactFlash card is copied to the standard RAM
of the C Controller module.

5) When copying is completed, the "sysLedSet" command is executed, and "FF"
is displayed in the 7-segment LED.

6) After confirming that "FF" is displayed in the 7-segment LED, power off the C
Controller module and remove the CompactFlash card.

7) When the C Controller module is powered on, the script file copied into the
standard RAM is started and a user program is executed.

(b) Program example of script file for installation into standard RAM

1)

2)

3)

1)

2)

3)

The user program "project.out" in the CompactFlash card is copied as
the user program "project.out" of the standard RAM.

The script file for standard RAM "STARTUP.ROM" in the
CompactFlash card is copied as the script file "STARTUP.CMD" of
the standard RAM.

Describe the command "sysLedSet(0xFF)" at the end of the
installation script file for confirmation of the completion of the copy.

**Figure 9.14 Program example of a script file for installation**

##### 9 - 50 9.8 Program Registration

<!-- page: 289 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

###### 9.9 Creating a Script File "STARTUP.CMD"

**(1)** **Definition of script file**

"STARTUP.CMD" is a script file of a user program which starts in booting up of the C
Controller module, and it contains the loading location, startup order, parameter
setting, etc. of the user program.

Standard RAM/

##### **9** **10** **11** **12** **13** **A** **I**

Describe the loading location,
startup order, etc. of the user
program.

A file specified in STARTUP.CMD

**Figure 9.15 Script file is stored into the standard RAM or standard ROM**

**(2)** **Precautions for creating a script file**

(a) Restrictions on command description

In the script file, only one command can be described in one line.

For the Q06CCPU-V(-B), up to 128 characters can be specified in one command
(in one line).
If more than 128 characters are specified, the following stop error occurs.

        - Other (error code: 2502, CAN'T EXE.PRG.)

13-5, CHAPTER 13 (6))

(b) Argument that can be specified for one command.

Up to 12 arguments can be specified for one command.

(c) When C++ function is executed in a script file

Describe the function declaration part of C++ source code as follows.

extern "C" { Function declaration part }

(d) At user program start

Describe a command that starts the task (priority 100 to 255) when the user
program is executed.
The system may malfunction if the user program is executed without the task
being started.

(e) Description of comment statement

To describe a comment statement, describe "//" at the beginning of a command
(line).
The line where "//" has been described is handled as a comment statement.
No restrictions are applied on the number of characters in a comment statement.
##### 9.9 Creating a Script File "STARTUP.CMD" 9 - 51

<!-- page: 290 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(f) Task activation

Always specify the VX_FP_TASK option for the third argument of taskSpawn
when activating a task that:

                      - Performs floating-point operations.
                     - Calls a function that returns a floating-point value.
                     - Calls a function that takes a floating-point value as an argument.
If the above task is activated without the VX_FP_TASK option specified, the
operating system may run away.

Use the following value when specifying a VX_FP_TASK option for the third
argument of taskSpawn in a script file.

**Table 9.13 VX_FP_TASK values**

|C Controller module|VX_FP_TASK value|
|---|---|
|Q12DCCPU-V|0x1000000|
|Q06CCPU-V(-B)|0x8|

Example) When activating the "funcA" function with the VX_FP_TASK option specified:

< For the Q12DCCPU-V>

taskSpawn("taskA",100,0x1000000,20000,funcA,0,0,0,0,0,0,0)
<For the Q06CCPU-V(-B)>

taskSpawn("taskA",100,0x8,20000,funcA,0,0,0,0,0,0,0)

For details on the VX_FP_TASK option, refer to the following.

Manuals for VxWorks

1. Depending on the description in the script file, the following operation can be
performed from the CompactFlash card to the standard RAM or standard
ROM (excluding the Q06CCPU-V-B).

                          - Copy registration of a program to the standard RAM or standard ROM

User's Manual (Hardware Design, Function Explanation))
2. Commands described in a script file are identical with those described in the

3. The RUN LED of the C Controller module flashes while the script file
(command) is in process.
4. For precautions for the user program, refer to the following.

Page 9-23, "9.5 Programming Flow for Bus Interface Functions"

Page 9-26, "9.6 Precautions for Functions"

Page 10-5, "10.5 MELSEC Data Link Function Programming Flow"
In the script file, describe commands used for login user setting (addition/
change) and user program task start as necessary.
For login user, refer to the C Controller Module User's Manual (Hardware
Design, Function Explanation).
6. For the sample program of the script file, refer to the following.

Page 12-1, "CHAPTER 12 SAMPLE PROGRAMS"

##### 9 - 52 9.9 Creating a Script File "STARTUP.CMD"

<!-- page: 291 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(3)** **Script file storage location**

The script file can be stored into the standard RAM, standard ROM, and
CompactFlash card.

(a) Script file storage location

Store the script file in the root directory.

                      - Standard RAM

Root directory of standard RAM "/RAM"
                      - Standard ROM

Root directory of standard ROM "/ROM"
                     - CompactFlash card

Root directory of CompactFlash card "/CF"

(b) When a script file is stored into either the standard RAM or standard ROM and

CompactFlash card
When a script file is stored into either the standard RAM or standard ROM and
CompactFlash card, the one in the CompactFlash card is started by priority. (The
script file in the standard RAM or standard ROM is ignored.)

For example, the script file used for maintenance can be processed by installing
the Compact Flash card with a maintenance script file stored, even when the
script file in the standard RAM or standard ROM is used for system operation.

Script file of CompactFlash card is started with priority!

**Figure 9.16 Example of the use when script files are stored in both locations**

##### 9.9 Creating a Script File "STARTUP.CMD" 9 - 53

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 292 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(4)** **Example of script file description**

The following provides an example of describing the script file to start user programs
on the Q12DCCPU-V.

(a) When loading the user program from the script file in the standard RAM

The following is an example of loading a user program ("fileA.out", "fileB.out") in
the standard RAM from the script file in the standard RAM.

<Stored files>

*1 "funcA" function already included in fileA.out
*2 "funcB" function already included in fileB.out

<Task settings>

1)
2)
3)
4)

1) The "fileA.out" file is loaded from the standard RAM "DirA" directory.
2) The "fileB.out" file is loaded from the standard RAM "DirB" directory.
3) The "funcA" function is generated under the default task name (t1).
4) The "funcB" function is generated under the task name "taskB".

**Figure 9.17 Example of script file description (loaded from standard RAM)**

###### **POINT**

Since the maximum number of arguments to be specified for one command is 12,
up to seven arguments can be given to the function entry specified in taskSpawn
(funcB in the above example).
The task will not start if eight or more arguments are specified for the function
entry specified in task Spawn (funcB in the above example).

##### 9 - 54 9.9 Creating a Script File "STARTUP.CMD"

<!-- page: 293 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

(b) When loading the user program from the script file in CompactFlash card

The following provides an example of loading user programs ("fileA.out",
"fileB.out") in the standard RAM and CompactFlash card from the script file in the
CompactFlash card.

<Stored files>

##### **9** **10**

<Task settings>

##### **11** **12**

*2 "funcB" function already included in fileB.out

1)
2)
3)
4)

1) The "fileA.out" file is loaded from the CompactFlash card "DirA" directory.
2) The "fileB.out" file is loaded from the standard RAM "DirB" directory.
3) The "funcA" function is generated under the default task name (t1).
4) The "funcB" function is generated under the task name "taskB".

**Figure 9.18 Example of script file description (loaded from CompactFlash card)**

###### **POINT**

Since the maximum number of arguments to be specified for one command is 12,
up to seven arguments can be given to the function entry specified in taskSpawn
(funcB in the above example).
The task will not start if eight or more arguments are specified for the function
entry specified in task Spawn (funcB in the above example).

##### 9.9 Creating a Script File "STARTUP.CMD" 9 - 55

##### **13** **A** **I**

<!-- page: 294 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

###### 9.10 Device Types for Bus Interface Functions

The device types used for the bus interface functions can be specified either by the code
number or device name indicated in this section.

**(1)** **Motion CPU dedicated device types**

The motion CPU dedicated device types can be specified in the argument sDevType
of the QBF_MotionDDWR, QBF_MotionDDRD function.

**Table 9.14 Motion CPU dedicated device types**

|Device type|||Device|
|---|---|---|---|
|**Code specification**||**Device name**<br>**specification*1**||
|**Dec.**|**Hex.**|||
|1|1H|QBFDev_MCPU_X|Input (X)|
|2|2H|QBFDev_MCPU_Y|Output (Y)|
|3|3H|QBFDev_MCPU_L|Latch relay (L)*2|
|4|4H|QBFDev_MCPU_M|Internal relay (M)|
|5|5H|QBFDev_MCPU_SM|Special relay (SM)*3|
|6|6H|QBFDev_MCPU_F|Annunciator (F)|
|13|DH|QBFDev_MCPU_D|Data register (D)|
|14|EH|QBFDev_MCPU_SD|Special register (SD)*4|
|23|17H|QBFDev_MCPU_B|Link relay (B)|
|24|18H|QBFDev_MCPU_W|Link register (W)|
|61|3DH|QBFDev_MCPU_MR|Motion register (#)|

                      - 1 The device name specification (macro) is defined in the include file "QbfFunc.h" of the bus

                      - 2 For the Q172DCPU and Q173DCPU, L (latch relay) cannot be used.
                      - 3 When SM (special relay) is specified in sDevType, the ulDevNo specification is as follows.

[When using the Q172DCPU or Q173DCPU]
0 to 1999 (SM2000 to SM2255 are SM compatibility areas in the Motion CPU other than the
Q172DCPU and Q173DCPU.)

[When using the Motion CPU other than the Q172DCPU and Q173DCPU]
0 and higher (corresponds to M9000 and higher areas in the Motion CPU)
                      - 4 When SD (special register) is specified in sDevType, the ulDevNo specification is as follows.

[When using the Q172DCPU or Q173DCPU]
0 to 1999 (SD2000 to SD2255 are SD compatibility areas in the Motion CPU other than the
Q172DCPU and Q173DCPU.)

[When using the Motion CPU other than the Q172DCPU and Q173DCPU]
0 and higher (corresponds to M9000 and higher areas in the Motion CPU)

##### 9 - 56 9.10 Device Types for Bus Interface Functions

<!-- page: 295 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(2)** **Device types for accessing CC-Link IE Controller Network modules or**

**MELSECNET/H modules**
Specify the device type for accessing a CC-Link IE Controller Network module or
MELSECNET/H module with the argument QBF_WriteLinkDevice or
QBF_ReadLinkDevice function.
In the user program, either of the following two link device accessing methods can be
selected by specifying the device.

(a) Internal buffer access

**Table 9.15 Device types for internal buffer access**

|Device type|||Device|
|---|---|---|---|
|**Code specification**||**Device name**<br>**specification*1**||
|**Dec.**|**Hex.**|||
|1|1H|QBFDev_LXBuf|Link input internal buffer (LX buffer)|
|2|2H|QBFDev_LYBuf|Link output internal buffer (LY buffer)|
|23|17H|QBFDev_LBBuf|Link relay internal buffer (LB buffer)|
|24|18H|QBFDev_LWBuf|Link register internal buffer (LW buffer)|

                    - 1 The device name specification (macro) is defined in the include file "QbfFunc.h" of the bus

(b) Direct access

**Table 9.16 Device types for internal direct access**

|Device type|||Device|
|---|---|---|---|
|**Code specification**||**Device name**<br>**specification*1**||
|**Dec.**|**Hex.**|||
|1000|3E8H|QBFDev_LX|Direct link input (LX)|
|2000|7D0H|QBFDev_LY|Direct link output (LY)|
|23000|59D8H|QBFDev_LB|Direct link relay (LB)*2|
|24000|5DC0H|QBFDev_LW|Direct link register (LW)*2|
|25000|61A8H|QBFDev_LSB|Direct link special relay (SB)|
|28000|6D60H|<br>QBFDev_LSW|<br>Direct link special register (SW)|

                    - 2 Only CC-Link IE Controller Network modules can access to the areas of LB4000 and higher and

LW4000 and higher.

##### 9.10 Device Types for Bus Interface Functions 9 - 57

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 296 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

**(3)** **Device types for internal user or system device access**

The device type for access to the internal user device or the internal system device
can be specified with an argument, sDevType, of the following functions.

                    - QBF_WriteDevice
                    - QBF_ReadDevice
                    - QBF_SetDevice
                    - QBF_ResetDevice
                    - QBF_WriteDevice_ISR
                    - QBF_ReadDevice_ISR
                    - QBF_SetDevice_ISR
                    - QBF_ResetDevice_ISR

**Table 9.17 Device types for internal user or system device access**

||e|
|---|---|
||**Device name**<br>**specification*1**|
|**Hex.**||
|4H|QBFDev_CCPU_M|
|5H|QBFDev_CCPU_SM|
|DH|QBFDev_CCPU_D|
|EH|QBFDev_CCPU_SD|

                      - 1 The device name specification (macro) is defined in the include file "QbfFunc.h" of the bus

##### 9 - 58 9.10 Device Types for Bus Interface Functions

<!-- page: 297 -->
**PROGRAMMING USING BUS INTERFACE**
**FUNCTIONS**
# 9

###### **POINT**

1. Use the internal link device buffers (LX buffer, LY buffer, LB buffer, and LW
buffer) by setting the following items and refresh them with link devices (LX,
LY, LB, and LW).

**Table 9.18 Setting link device refresh cycle and ranges**

##### **9** **10**

2. The link devices (SB, SW) are accessible only by direct access.
The internal link device buffers cannot be used for access since the setting of
the CC IE Control utility or MELSECNET/H utility (setting of link device
refresh cycle and ranges) does not enable the refresh.

##### **11** **12**

For the link device accessing method, refer to the C Controller Module User's
Manual (Hardware Design, Function Explanation).

##### 9.10 Device Types for Bus Interface Functions 9 - 59

##### **13** **A** **I**

<!-- page: 298 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

#### CHAPTER 10 PROGRAMMING USING MELSEC DATA LINK FUNCTIONS

When applying program examples introduced in this chapter into actual systems, fully
examine the applicability, and confirm that they do not cause system control problems.

###### 10.1 Outline of MELSEC Data Link Functions

To access and control a programmable controller CPU and each module in a user
program, the functions provided by SW3PVC-CCPU must be used.

**(1)** **The following indicates features of bus interface functions.**

1) Access to the programmable controller CPU that is in the same system as the
C Controller module.

2) Access to the programmable controller on another station via CC-Link
module(s) controlled by the C Controller module.

3) Access to the programmable controller on another station via CC-Link
module(s) or MELSECNET/H module(s) controlled by the C Controller module.

4) Message exchange with the following modules or personal computers via CCLink IE Controller Network module(s) or MELSECNET/H module(s) controlled
by the C Controller module.

                          - C Controller module (another station)
                          - Programmable controller (another station)
                          - Personal computer equipped with MELSECNET/H board (only via

MELSECNET/H module(s))

##### 10 - 1 10.1 Outline of MELSEC Data Link Functions

<!-- page: 299 -->
10
PROGRAMMING USING MELSEC DATA LINK
FUNCTIONS
10.1 Outline of MELSEC Data Link Functions

10 - 2
9
PROGRAMMING USING
BUS INTERFACE
FUNCTIONS
10
PROGRAMMING USING
MELSEC DATA LINK
FUNCTIONS
11
PROGRAMMING USING
VxWorks API
FUNCTIONS
12
SAMPLE PROGRAMS
13
EVENT NUMBER LIST
A
I
The system illustration below represents a system image based on the features described
on the previous page.
Figure 10.1 MELSEC data link function image
CC-Link IE Controller Network or
MELSECNET/H
Programmable
controller CPU
CC-Link module
1)
2)
I/O modules
Q06CCPU-V
Motion CPU
Programmable
controller CPU
Intelligent function module
CC-Link module
Programmable
controller CPU
3) to 4)
CC-Link
CC-Link IE Controller
Network module or
MELSECNET/H module

<!-- page: 300 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.1 Access targets of MELSEC data link functions**

|Arrow|Access target|No.<br>given<br>above|Communication<br>path|Setting of Device monitoring<br>utility||Remarks|
|---|---|---|---|---|---|---|
|**Arrow**|**Access target**|**No.**<br>**given**<br>**above**|**Communication**<br>**path**|**Channel name**|**Station**||
||Programmable controller<br>CPU|1)|Q series<br>bus|12: Q series bus interface|Other<br>sta.||
||C Controller module||Q series<br>bus|12: Q series bus interface|Own<br>sta.|Only CPU shared memory<br>accessible|
||CC-Link module (own<br>station)||CC-Link|8n: CC-Link<br>(Channel No.8n)*1|Own<br>sta.||
||Programmable controller<br>CPU<br>(other station)|2)|CC-Link|8n: CC-Link<br>(Channel No.8n)*1|Other<br>sta.|Station No.: 0 to 63 (access to<br>control CPU of other station CC-Link<br>module)|
||Programmable controller<br>CPU<br>(other station in multiple<br>CPU system)|2)|CC-Link|8n: CC-Link<br>(Channel No.8n)*1|Other<br>sta.|Station No.: 65 to 239*2<br>(access to CPU that does not control<br>other station CC-Link module)|
||MELSECNET/H<br>module (host station)||MELSECNET/H|5n: MELSECNET/H<br>(Channel No.5n)*3|Own<br>sta.||
||CC-Link IE Controller<br>Network module (own<br>station)||CC-Link IE<br>Controller<br>Network|15n: CC-Link IE Controller<br>Network<br>(Channel No.15n)*4|||
||Programmable controller<br>(other station)|3), 4)|MELSECNET/H|5n: MELSECNET/<br>H(Channel No.5n)*3|Other<br>sta.|Station No.: 1 to 64<br>(access to control CPU of other<br>station MELSECNET/H module)|
||Programmable controller<br>(other station)|3), 4)|CC-Link IE<br>Controller<br>Network|15n: CC-Link IE Controller<br>Network<br>(Channel No.15n)*4||Station No.: 1 to 120<br>(access to control CPU of other<br>station CC-Link IE Controller<br>Network module)|
||Programmable controller<br>CPU (other station in<br>multiple CPU system)|3), 4)|MELSECNET/H|5n: MELSECNET/H<br>(Channel No.5n)*3|Other<br>sta.|Station No.: 65 to 239*5(access to<br>CPU that does not control other<br>station MELSECNET/H module)|
||Programmable controller<br>CPU (other station in<br>multiple CPU system)|3), 4)|CC-Link IE<br>Controller<br>Network|15n: CC-Link IE Controller<br>Network<br>(Channel No.15n)*4||Station No.: 65 to 239*6(access to<br>CPU that does not control other<br>station CC-Link IE Controller<br>Network)|

                      - 1 "n" indicates the last digit of the channel No. set in the CC-Link utility.
                      - 2 The logical station No. must be set in the <<Target settings>> tab of the CC-Link utility to access

the CPU that does not control other station CC-Link module.
                      - 3 "n" indicates the last digit of the channel No. set in the MELSECNET/H utility.
                      - 4 "n" indicates the last digit of the channel No. set in the CC IE Control utility.
                      - 5 The logical station No. must be set in the <<Target settings>> tab of the MELSECNET/H utility to

access the CPU that does not control the other station MELSECNET/H module.
                      - 6 The logical station No. must be set in the <<Target settings>> tab of the CC IE Control utility to

access the CPU that does not control the other station CC-Link IE Controller Network module.

##### 10 - 3 10.1 Outline of MELSEC Data Link Functions

<!-- page: 301 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

###### 10.2 MELSEC Data Link Function List

**Table 10.2 MELSEC data link function list**

1)Q12DCCPU-V 2)Q06CCPU-V

|Category|Function name|Description|Availability||
|---|---|---|---|---|
|**Category**|**Function name**|**Description**|**1)**|**2)**|
|Open/close|mdOpen|Opens a communication line.|||
|Open/close|mdClose|Closes a communication line.|||
|Remote control|mdControl|Remote operations (RUN/STOP/PAUSE) of the programmable<br>controller CPU.|||
|CPU model read|mdTypeRead|Reads the model name of the programmable controller CPU.|||
|Device access|mdSend|•Batch writes devices.<br>•Sends messages (SEND function)|||
|Device access|mdSendEx|Batch writes devices. (Extended function)|||
|Device access|mdReceive|•Batch reads devices.<br>•Receives messages. (RECV function)|||
|Device access|mdReceiveEx|Batch reads devices. (Extended function)|||
|Device access|mdDevSet|Sets bit devices.|||
|Device access|mdDevSetEx|Sets bit devices. (Extended function)|||
|Device access|mdDevRst|Resets bit devices.|||
|Device access|mdDevRstEx|Resets bit devices. (Extended function)|||
|Device access|mdRandR|Reads devices randomly.|||
|Device access|mdRandREx<br>|Reads devices randomly. (Extended function)<br>|||
|Device access|mdRandW|Writes devices randomly.|||
|Device access|mdRandWEx|Writes devices randomly. (Extended function)|||
|Initialize|mdInit|Refreshes the programmable controller device address table.|||

###### **POINT**

: Available, : N/A

##### **9** **10** **11** **12** **13** **A** **I**

For details of the MELSEC data link functions, refer to the MELSEC data link
function HELP of SW3PVC-CCPU.

###### 10.3 Programming Procedure

For details of programming procedures, refer to the following.

Page 9-8, "9.3 Programming Procedure"

##### 10.2 MELSEC Data Link Function List 10 - 4

<!-- page: 302 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

###### 10.4 Creating a New Project of User Program and Compiling

For details of creating a new project of user program and compiling, refer to the following.

Page 9-9, "9.4 Creating and Compiling a New Project of User Program"

###### 10.5 MELSEC Data Link Function Programming Flow

**(1)** **Programming flow**

The following flowchart shows the procedure for programming using the MELSEC
data link functions.

**3** )

1) 1

2) 2

4

4), 5)

1) 1

For details of precautions for each process, refer to the following.

Page 10-6, "10.5 (2) (a) Precautions for programming"

**Figure 10.2 Programming using MELSEC data link functions**

##### 10 - 5 10.4 Creating a New Project of User Program and Compiling

<!-- page: 303 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**(2)** **Precautions for using MELSEC data link functions**

(a) Precautions for programming

1) Opening and closing of communication lines ( 1 )
Opening and closing of a communication line (mdOpen and mdClose
functions) is allowed only once each at the start (task start) and the end (task
end) of the user program task.
Repeating opening and closing for every communication degrades
communication performance.

2) Execution time for initial execution ( 2 )
When a device is added, the function collects information of the programmable
controller in detail at first execution, which increases the execution time.
To avoid the increase, make dummy access to each target in advance.

3) MELSEC data link function execution in multiple tasks ( 3 )
The MELSEC data link functions cannot be simultaneously processed in
multiple tasks within the C Controller module.
When processing by the MELSEC data link function are requested
simultaneously in multiple tasks, one of the tasks starts its processing and the
other tasks will be in waiting status since the processing is performed one at a
time.

Create a program that completes all preparatory processing ( 3 ) first and

then execute the main processing( 4 ).

4) Accessing to other station ( 4 )
When accessing other station from the C Controller module via any of the
following, one of the communication processing starts and the others will be in
the waiting status.

                          - Q series bus interface
                          - CC-Link IE Controller Network module
                         - MELSECNET/H module
                          - CC-Link module
Note that if one communication processing times out, the other communication
processing may time out.

##### 10.5 MELSEC Data Link Function Programming Flow 10 - 6

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 304 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(b) Precautions for accessing to CC-Link module own station devices and other

station programmable controller devices.
When accessing via CC-Link module, provide interlocks according to the link
states of the own and other stations.

1) Access to own station device
Create a user program that provides interlocks to enable write to/read from the
own station device.
Data take effect only when the following conditions are satisfied.

                         - Module error (Xn0) is off (normal)
                          - Own station link status (Xn1) is off (in data link)
                         - Module ready (XnF) is on (operable)

Write to/read from the own station is terminated normally irrespective of the
above conditions.

2) Transient access to other stations (other station programmable controller CPU
remote operation and device access)
Create a user program that allows to access under the following conditions, in
addition to the interlocks for own station device access.

                          - Data link status of the access target station (Bits corresponding to a

communication target station of SW80 to 83, which are read from the own
station) is off (normal communication).

(c) Precautions for access to MELSECNET/H module host station devices and other

station programmable controller devices
When accessing via MELSECNET/H module, provide interlocks according to the
link status of the host station.

1) Access to host station device
Create a user program that provides interlocks to enable write to/read from the
host station devices.
Data take effect only when the following conditions are satisfied.

                          - Module status (SB20) is off (normal)
                          - Baton pass status of the host station (SB47) is off (normal)
                          - Data link status of the host station (SB49) is off (in data link)

Write to/read from the host station is terminated normally irrespective of the
above conditions.

2) Transient access to other stations (other station programmable controller CPU
remote operation and device access)
Create a user program that makes access when any of the following conditions
is satisfied, in addition to the interlocks for the host station device access.

                          - Baton pass status of the access target station (Bits corresponding to a

communication target station of SW70 to 73, which are read from the host
station) is off (normal communication).
                         - Data link status (Bits corresponding to the communication target station of

SW74 to 77, which are read from the host station) is off (normal
communication).

##### 10 - 7 10.5 MELSEC Data Link Function Programming Flow

<!-- page: 305 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(d) Precautions for access to CC-Link IE Controller Network module own station

devices and other station programmable controller devices
When accessing via a CC-Link IE Controller Network module, provide interlocks
according to the link status of the own station.

1) Access to own station devices
Create a user program that provides interlocks to enable write to/read from the
own station device.
Data take effect only when the following conditions are satisfied.

                          - Data link status of own station (SB49) is off (in data link)
                         - Data link status (Bits corresponding to the communication target station of

SWB0 to B7, which are read from the own station) is off (normal
communication).
Write to/read from the own station is terminated normally irrespective of the
above conditions.

2) Transient access to other stations (other station programmable controller CPU
remote operation and device access)
Create a user program that allows to access under the following conditions, in
addition to the interlocks for own station device access.

                          - Baton pass status of own station (SB47) is off (normal)
                         - Baton pass status of the access target station (Bits corresponding to the

communication target station of SWA0 to A7, which are read from the own
station) is off (normal communication)

(e) Other precautions

1) Time out value setting for MELSEC data link function
When either of the following problems occur, change the communication
timeout value for the MELSEC data link function in C Controller setting utility.

                         - Frequent communication timeouts due to line congestion.

Increase the timeout value
                          - To allow communication timeout at shorter timing

Decrease the timeout value

When the above problems do not occur, operate by default setting.

**Figure 10.3 MD function communication timeout value setting screen**

##### 10.5 MELSEC Data Link Function Programming Flow 10 - 8

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 306 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

###### 10.6 Precautions for the MELSEC Data Link Function

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

For details of precautions for the MELSEC data link function, refer to the following.

Page 9-26, "9.6 Precautions for Functions"

###### 10.7 Precautions for Program Debugging

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

For details of precautions for program debugging, refer to the following.

Page 9-31, "9.7 Precautions for Program Debugging"

###### 10.8 Program Registration

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

For details of program registration, refer to the following.

Page 9-46, "9.8 Program Registration"

###### 10.9 Creating a Script File "STARTUP.CMD"

For details of creating a script file "STARTUP.CMD", refer to the following.

Page 9-51, "9.9 Creating a Script File "STARTUP.CMD""

###### 10.10 Channel

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

**Table 10.3 Channels used for MELSEC data link functions**

|No.|Channel name|Description|
|---|---|---|
|12|Q series bus interface|Used when communication is performed via a bus.|
|51 to 54|MELSECNET/H<br>(Channel No.51 to 54)|Used when communication is performed via a MELSECNET/H module controlled by the C<br>Controller module.<br>Channel No. is set for each target module in the <<Parameter settings>> tab of<br>MELSECNET/H utility. (<br> Page 6-27, Section 6.6)|
|81 to 88|CC-Link<br>(Channel No.81 to 88)|Used when communication is performed via CC-Link module controlled by the C<br>Controller module.<br>Channel No. is set for each target module in the <<Parameter settings>> tab of CC-Link<br>utility. (<br> Page 5-11, Section 5.5)|
|151 to 154|CC-Link IE Controller Network<br>(Channel No.151 to 154)|Used when communication is performed via CC-Link IE Controller Network module<br>controlled by the C Controller module.<br>Channel No. is set for each target module in the <<Parameter settings>> tab of CC IE<br>Control utility. (<br> Page 7-23, Section 7.5)|

##### 10 - 9 10.6 Precautions for the MELSEC Data Link Function

<!-- page: 307 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

###### 10.11 Station No. Setting for MELSEC Data Link Functions

**(1)** **Functions other than extended functions**

**Table 10.4 Functions other than extended functions**

##### **9** **10** **11** **12** **13** **A** **I**

|Communication|Station No. specification|
|---|---|
|Q series bus interface|Own station: 255 (FFH)*1<br>Other station: 1 (CPU No.1), 2 (CPU No.2), 3 (CPU No.3), 4 (CPU No.4)|
|CC-Link IE Controller Network|Own station: 255 (FFH)<br>Other station:<br> Page 10-10, Section 10.11 (1) (a)|
|MELSECNET/H|Host station: 255 (FFH)<br>Other station:<br> Page 10-10, Section 10.11 (1) (a)|
|CC-Link|Own station: 255 (FFH)<br>Other station: 0 (0H) to 63 (3FH), 65 (41H) to 239 (EFH)<br> <br> Page 10-11, Section 10.11 (1) (b)|

   - 1 Transmission to the C Controller module (own station) using a MELSEC data link function may take

a longer time than the one using a bus interface function.
Use bus interface functions when creating a user program for which performance quality is
required (such as a control program).

(a) Station No. setting for CC-Link IE Controller Network module (other station) and

MELSECNET/H (other station)

Network No.

1(1H) to 239(EFH): When specifying the other station in the local network or a station in other network

(When making a send request to CC-Link IE Controller Network, MELSECNET/H or
MELSECNET/10)

Station No., group No. or all stations

1(1H) to 120(78H)   : Other stations

129(81H) to 160(A0H): Group No.1 to 32

Group No.1 to 9 (129(81H) to 137(89H)) are used in the MELSECNET/10 mode when the
target CPU is the QnACPU.

240(F0H)     : All stations
(Available only when the SEND function (mdSend) is used.)

<Logical station No. setting method>

Set "0" in the upper byte (network No.) and a logical station No. in the lower byte (station No.).

<Setting range of logical station No.>

Set it in the target settings of the MELSECNET/H utility, CC IE Control utility.
65 (41H) to 239 (EFH): MELSECNET/H communication
65 (41H) to 239 (EFH): CC-Link IE Controller Network communication

**Figure 10.4 Station No. setting for CC-Link IE Controller Network module and MELSECNET/H module**

##### 10.11 Station No. Setting for MELSEC Data Link Functions 10 - 10

<!-- page: 308 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(b) Station No. setting for CC-Link module (other station)

Network No.

0: CC-Link

Station No.

0(0H) to 63(3FH) : Other station

<Logical station No. setting method>

Set "0" in the upper byte (network No.) and a logical station No. in
the lower byte (station No.).

<The setting range of logical station No.>

Set it in the target settings of the CC-Link utility.
65 (41H) to 239 (EFH): CC-Link communication

**Figure 10.5 Station No. setting for CC-Link module**

Station No. 64 cannot be specified for the CC-Link (other station).
When the own station No. is 64, the other station cannot be specified. (Access is
allowed only to the own station.)
Specify the station No. other than 64.

**(2)** **Extended functions**

**Table 10.5 Extended function**

|Communication|Network No. specification|Station No. specification|
|---|---|---|
|Q series bus interface|0(0H)|Own station: 255(FFH)*4<br>Other station: 1 (CPU No.1), 2 (CPU No.2),<br>                       3 (CPU No.3), 4 (CPU No.4)|
|CC-Link IE Controller Network, or MELSECNET/H|Own (host) station: 0(0H)<br>Other station: 1(1H) to 239(EFH)<br>Logical station: 0(0H)|Own (Host) station: 255(FFH)<br>Other station: 1(1H) to 120(78H)*1<br>Logical station: 65(41H) to 239(EFH)*2|
|CC-Link|0(0H)|Own station: 255(FFH)<br>Other station: 0(0H) to 63(3FH)*3<br>Logical station: 65(41H) to 239(EFH)*2|

                      - 1 65(41H) to 120(78H) can be specified for other station on a CC-Link IE Controller Network.

                      - 3 For CC-Link (other station), station No. 64 cannot be specified.

When the own station No. is 64, other station cannot be specified. (Access is allowed only to the
own station.)
Specify the station No. other than 64.
                      - 4 Transmission to the C Controller module (own station) using a MELSEC data link function may take

a longer time than the one using a bus interface function.
Use bus interface functions when creating a user program for which performance quality is
required (such as a control program).

##### 10 - 11 10.11 Station No. Setting for MELSEC Data Link Functions

<!-- page: 309 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

###### 10.12 Device Types for the MELSEC Data Link Function

Device type used for the MELSEC data link functions can be specified either by code
numbers or device names.

**(1)** **Common device types**

**Table 10.6 Common device types of MELSEC data link functions**

##### **9** **10** **11** **12** **13** **A** **I**

|Device type|||Device|
|---|---|---|---|
|**Code**||**Device name*1**||
|**DEC.**|**HEX.**|||
|1|1H|DevX|X|
|2|2H|DevY|Y|
|3|3H|DevL|L|
|4|4H|DevM|M|
|5|5H|DevSM|SM(special relay), SB(link special relay for MELSECNET/H, CC-Link IE<br>Controller Network, and CC-Link)|
|6|6H|DevF|F|
|7|7H|DevTT|T (contact)|
|8|8H|DevTC|T (coil)|
|9|9H|DevCT|C (contact)|
|10|AH|DevCC|C (coil)|
|11|BH|DevTN|T (current value)|
|12<br>|CH<br>|DevCN<br>|C (current value)<br>|
|13|DH|DevD|D|
|14|EH|DevSD|SD (special register), SW(link special register for MELSECNET/H, CC-Link IE<br>Controller Network, and CC-Link)|
|15|FH|DevTM|T (main setting)|
|16|10H|DevTS|T (sub setting 1)|
|16002|3E82H|DevTS2|T (sub setting 2)|
|16003|3E83H|DevTS3|T (sub setting 3)|
|17|11H|DevCM|C (main setting)|
|18|12H|DevCS|C (sub setting 1)|
|18002|4652H|DevCS2|C (sub setting 2)|
|18003|4653H|DevCS3|C (sub setting 3)|
|19|13H|DevA|A|
|20|14H|DevZ|Z*2|
|21|15H|DevV|V (index register)|
|22|16H|DevR|R (file register)*2|
|220|00DCH|DevZR|ZR (file register)*2|
|22000 to 22256|55F0H to 56F0H|DevER(0) to<br>DevER(256)|ER (extended file register)<br>Argument value of device name (0 to 256*2) is Block No.|
|23|17H|DevB|B|
|24|18H|DevW|W|
|25|19H|DevQSB|Q/QnA link special relay (within Q/QnACPU)|
|26|1AH|DevSTT|Retentive timer (contact)|
|27|1BH|DevSTC|Retentive timer (coil)|
|* 1 The device name specification (macro) is defined in this function's include file "MdFunc.h". (<br>||||

Page 9-9, Section 9.4)
                  - 2 Even if a non-existing device is specified in mdRandR or mdRandREx functions, they complete

normally. (The read data is "-1".)

(To the next page)

##### 10.12 Device Types for the MELSEC Data Link Function 10 - 12

<!-- page: 310 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.6 Common device types of MELSEC data link functions (continued)**

|Device type|||Device|
|---|---|---|---|
|**Code**||**Device name***1||
|**DEC.**|**HEX.**|||
|28|1CH|DevQSW|Q/QnA link special register (within Q/QnACPU)|
|30|1EH|DevQV|Q/QnA edge relay (within Q/QnACPU)|
|35|23H|DevSTN|Retentive timer (current value)|
|101|65H|DevMAIL|Q/QnA SEND function (with arrival confirmation) and RECV function|
|102|66H|DevMAILNC|Q/QnA SEND function (no arrival confirmation)|
|1001 to 1255|3E9H to 4E7H|DevLX(1) to<br>DevLX(255)|Direct link input (other station side)<br>Argument value of device name (1 to 255*2) is Network No.|
|2001 to 2255|7D1H to 8CFH|DevLY(1) to<br>DevLY(255)|Direct link output (other station side)<br>Argument value of device name (1 to 255*2) is Network No.|
|23001 to 23255|59D9H to<br>5AD7H|DevLB(1) to<br>DevLB(255)|Direct link relay (other station side)<br>Argument value of device name (1 to 255*2) is Network No.|
|24001 to 24255|5DC1H to<br>5EBFH|DevLW(1) to<br>DevLW(255)|Direct link register (other station side)<br>Argument value of device name (1 to 255*2) is Network No.|
|25001 to 25255|61A9H to 62A7H|DevLSB(1) to<br>DevLSB(255)|Direct link special relay (other station side)<br>Argument value of device name (1 to 255*2) is Network No.|
|28001 to 28255|6D61H to 6E5FH|DevLSW(1) to<br>DevLSW(255)|Direct link special register (other station side)<br>Argument value of device name (1 to 255*2) is Network No.|
|29000 to 29255|7148H to 7247H|DevSPG(0) to<br>DevSPG(255)|Special direct buffer register,<br>Intelligent function module buffer memory<br>Argument value of device name (1 to 255*2) is start I/O No. divided by 16|
|31000 to 31255|7918H to 7A17H|DevEM(0) to<br>DevEM(255)|EM (shared device)*3<br>Argument value of device name (0 to 255*2) is Block No.|
|32000 to 32255|7D00H to<br>7DFFH|DevED(0) to<br>DevED(255)|ED (shared device)*3<br>Argument value of device name (0 to 255*2) is Block No.|
|* 1 The device name specification (macro) is defined in this function's include file "MdFunc.h". (<br>||||

Page 9-9, Section 9.4)
                      - 2 Even if a non-existing device is specified in mdRandR or mdRandREx functions, they complete

normally. (The read data is "-1".)
                      - 3 Available for accessing other station's personal computers. (Only when the communication target

is on Microsoft R Windows NT R Workstation 4.0 where MX Links (SW2D5F-CSKP or later) is
running).

##### 10 - 13 10.12 Device Types for the MELSEC Data Link Function

<!-- page: 311 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**(2)** **Dedicated device types for Q series bus interface**

**Table 10.7 Q series bus interface dedicated device types**

|Device types|||Device|
|---|---|---|---|
|**Code**||**Device name*1**||
|**DEC.**|**HEX.**|||
|501|1F5H|DevSPB1|CPU shared memory (area for CPU No.1)*2|
|502|1F6H|DevSPB2|CPU shared memory (area for CPU No.2)*2|
|503|1F7H|DevSPB3|CPU shared memory (area for CPU No.3)*2|
|504|1F8H|DevSPB4|CPU shared memory (area for CPU No.4)*2|
|* 1 The device name specification (macro) is defined in this function's include file "MdFunc.h". (<br>||||

Page 9-9, Section 9.4)
                      - 2 The device cannot be used in the mdRandR, mdRandREx, mdRandW, mdRandWEx, mdDevSet,

mdDevSetEx, mdDevRst, or mdDevRstEx function.

**(3)** **Device types for accessing the CC-Link modules**

**Table 10.8 Device types for accessing CC-Link module**

|Device type|||Device|
|---|---|---|---|
|**Code**<br><br>||**Device name*1**||
|**DEC.**|**HEX.**|||
|1|1H|DevX|Own station RX*5|
|2|2H|DevY|Own station RY*5|
|5|5H|DevSM|Own station SB (link special relay for CC-Link)*3|
|14|EH|DevSD|Own station SW (link special register for CC-Link)*4|
|25|19H|DevQSB|Own station SB (link special relay for CC-Link)*3|
|28|1CH|DevQSW|Own station SW (link special register for CC-Link)*4|
|33|21H|DevMRB|Own station random access buffer|
|36|24H|DevWw|Own station link register (for sending)*5|
|37|25H|DevWr|Own station link register (for receiving)*5|
|50|32H|DevSPB|Own station buffer memory*5|
|-32768|8000H|DevRBM|Other station buffer memory*2|
|-32736|8020H|DevRAB|Other station random access buffer*2|
|* 1 The device name specification (macro) is defined in this function's include file "MdFunc.h". (<br>||||

Page 9-9, Section 9.4)
                      - 2 The device cannot be used in the mdRandR, mdRandREx, mdRandW, mdRandWEx, mdDevSet,

mdDevSetEx, mdDevRst, or mdDevRstEx functions.
                      - 3 These (DevSM, DevQSB) are the same device.
                      - 4 These (DevSD, DevQSW) are the same device.
                      - 5 Note that maximum of one scan time may delay when the block data assurance per station

function is enabled and the link device is continuously accessed (mdSend, mdSendEx(1),
mdReceive(1), mdReceiveEx, mdDevSet, mdDevSetEx, mdDevRst, mdDevRstEx). (This is the
same behavior when the auto refresh method is selected as CC-Link refreshing method in the
QBF_ToBuf and QBF_FromBuf functions.)
Moreover, block data assurance per station cannot be used in dReadR, mdRandREx, mdReadW,
and mdRandWEx functions.
For details, refer to the following.
For block data assurance per station, refer to the C Controller Module User's Manual (Hardware
Design, Function Explanation).
For the MELSEC data link functions, refer to the HELP of the MELSEC data link function.

(To the next page)

##### 10.12 Device Types for the MELSEC Data Link Function 10 - 14

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 312 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.8 Device types for accessing CC-Link module (continued)**

|Device type|||Device|
|---|---|---|---|
|**Code**||**Device name*1**||
|**DEC.**|**HEX.**|||
|-32735|8021H|DevRX|Other station RX|
|-32734|8022H|DevRY|Other station RY|
|-32732|8024H|DevRW|Other station link register*2|
|-32669|8063H|DevSB|Other station SB (link special relay for CC-Link)|
|-32668|8064H|DevSW|Other station SW (link special register for CC-Link)*2|
|* 1 The device name specification (macro) is defined in this function's include file, "MdFunc.h". (<br>||||

Page 9-9, Section 9.4)
                      - 2 The device cannot be used in the mdRandR, mdRandREx, mdRandW, mdRandWEx, mdDevSet,

mdDevSetEx, mdDevRst, or mdDevRstEx functions.

**(4)** **Device types for accessing CC-Link IE Controller Network modules or**

**MELSECNET/H modules**
In a user program, link device access methods and message send/receive can be
selected by specifying a device.

(a) Internal buffer access

**Table 10.9 Device types for internal buffer access**

|Device Type|||Device|
|---|---|---|---|
|**Code**||**Device name*1**||
|**DEC.**|**HEX.**|||
|1|1H|DevX|Own station link input internal buffer (LX buffer)|
|2|2H|DevY|Own station link output internal buffer (LY buffer)|
|23|17H|DevB|Own station link relay internal buffer (LB buffer)|
|24|18H|DevW|Own station link register internal buffer (LW buffer)|
|* 1 The device name specification (macro) is defined in this function's include file, "MdFunc.h". (<br>||||

Page 9-9, Section 9.4)

(b) Direct access

**Table 10.10 Device types for direct access**

|Device Type|||Device|
|---|---|---|---|
|**Code**||**Device name*1**||
|**DEC.**|**HEX.**|||
|5|5H|DevSM|Own station direct link special relay (SB)*2|
|14|EH|DevSD|Own station direct link special register (SW)*3|
|25|19H|DevQSB|Own station direct link relay (SB)*2|
|28|1CH|DevQSW|Own station direct link register (SW)*3|
|1000|3E8H|DevLX(0)|Own station direct link input (LX)|
|2000|7D0H|DevLY(0)|Own station direct link output (LY)|
|23000|59D8H|DevLB(0)|Own station direct link relay (LB)*4|
|24000|5DC0H|DevLW(0)|Own station direct link register (LW)*4|
|25000|61A8H|DevLSB(0)|Own station direct link special relay (SB)*2|
|28000|6D60H|DevLSW(0)|Own station direct link special register (SW)*3|
|* 1 The device name specification (macro) is defined in this function's include file, "MdFunc.h". (<br>||||

Page 9-9, Section 9.4)
                      - 2 These (DevSM, DevQSB, and DevLSB(0)) are the same device.
                      - 3 These (DevSD, DevQSW, and DevLSW(0)) are the same device.
                      - 4 Only for CC-Link IE Controller Network modules, access can be made to areas of LB4000 and

higher and LW4000 and higher.

##### 10 - 15 10.12 Device Types for the MELSEC Data Link Function

<!-- page: 313 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(c) Message send/receive

**Table 10.11 Device types for message send receive**

||e|
|---|---|
||**Device name*1**|
|**HEX.**||
|65H|DevMAIL|
|66H|DevMAILNC|

                      - 1 The device name specification (macro) is defined in this function's include file, "MdFunc.h". (
Page 9-9, Section 9.4)

###### **POINT**

1. Use the internal link device buffers (LX buffer, LY buffer, LB buffer, and LW
buffer) by setting the following items and refresh them with link devices (LX,
LY, LB, and LW).

**Table 10.12 Setting link device refresh cycle and ranges**

|Network|Item|Reference page|
|---|---|---|
|CC-Link IE Controller<br>Network|Link device refresh cycle|Page 7-23, Section 7.5 (2)|
|CC-Link IE Controller<br>Network|Refresh parameters|Page 7-27, Section 7.5 (4)|
|MELSECNET/H|Link device refresh cycle|Page 6-27, Section 6.6 (2)|
|MELSECNET/H|Refresh parameters|Page 6-33, Section 6.6 (4)|

2. The link devices (SB and SW) are accessible only by direct access.
Access by using internal link device buffers cannot be made since the settings
(link device refresh cycle and ranges) of the CC IE Control utility and
MELSECNET/H utility cannot perform link device refresh.

##### **9** **10** **11** **12** **13** **A** **I**

For the link device accessing method, refer to the C Controller Module User's
Manual (Hardware Design, Function Explanation).

##### 10.12 Device Types for the MELSEC Data Link Function 10 - 16

<!-- page: 314 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

###### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

This section explains accessible ranges and devices for the following accesses.

**Table 10.13 Access list**

|Access route|Reference page|
|---|---|
|Bus|Page 10-17|
|CC-Link|Page 10-23|
|MELSECNET/H|Page 10-29|
|CC-Link IE Controller Network|Page 10-38|

10.13.1 Access via a bus

**(1)** **Accessible range**

Via a bus connection, access to the following is allowed.

                     - Own station (Own station (C Controller module))
                    - Other station (Programmable controller CPU or C Controller module)

CPU No.1 CPU No.2 CPU No.3

**Figure 10.6 Range accessible via a bus**

**(2)** **Accessible devices**

(a) How to read the table

1) Batch and random of devices

**Table 10.14 Batch and random**

|Item in the table|Description|
|---|---|
|Batch|•Batch write (mdSend, mdSendEx functions)<br>•Batch read (mdReceive, mdReceiveEx functions)|
|Random|•Random write (mdRandW, mdRandWEx functions)<br>•Random read (mdRandR, mdRandREx functions)<br>•Bit set (mdDevSet, mdDevSetEx functions)<br>Only bit devices can access.<br>•Bit reset (mdDevRst, mdDevRstEx functions)<br>Only bit devices can access.|

##### 10 - 17 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.1 Access via a bus_

<!-- page: 315 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(b) Accessible device range for accessing own CPU

**Table 10.15 Accessible devices for accessing own CPU**

|Device||Device type<br>(Device name specification)|Access target|
|---|---|---|---|
|**Device**||**Device type**<br>**(Device name specification)**|**Own station (C Controller module)**|
|X|Batch|DevX|*1|
|X|Random|||
|Y|Batch|DevY|*1|
|Y|Random|||
|M*2|Batch|DevM|*1, *3|
|M*2|Random|||
|SM (special relay), SB|Batch|DevSM|*1|
|SM (special relay), SB|Random|||
|D*2|Batch|DevD|*1, *3|
|D*2|Random|||
|SD (special register), SW|Batch|DevSD|*1|
|SD (special register), SW|Random|||
|Special direct buffer register,<br>Intelligent function module<br>buffer memory|Batch|DevSPG(0) to DevSPG(255)|*1|
|Special direct buffer register,<br>Intelligent function module<br>buffer memory|Random|||
|CPU shared memory*4,*5|Batch|DevSPB1 (for CPU No.1),<br>DevSPB2 (for CPU No.2),<br>DevSPB3 (for CPU No.3),<br>DevSPB4 (for CPU No.4)||
|CPU shared memory*4,*5|Random|||

: Accessible : Inaccessible

 - 1 The following C Controller module is not accessible.

   - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V

10-4, Section 10.2)

 - 4 The CPU shared memory is accessible only when multiple CPU setting has been done.

 - 5 Specify the device No.10000 (2710H) or later for accessing to the Multiple CPU high speed

transmission area.

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 18

_10.13.1 Access via a bus_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 316 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(c) Accessible device range for accessing other CPU

**Table 10.16 Accessible devices for accessing other CPU**

|Device||Device type<br>(Device name specification)|Access target||
|---|---|---|---|---|
|**Device**||**Device type**<br>**(Device name specification)**|**Programmable controller**<br>**CPU**|**C Controller**<br>**module**|
|X|Batch|DevX||*1|
|X|Random||||
|Y|Batch|DevY||*1|
|Y|Random||||
|L|Batch|DevL|||
|L|Random||||
|M*2|Batch|DevM|*3|*1,*4|
|M*2|Random||||
|SM (special relay), SB (link<br>special relay for MELSECNET/<br>H, CC-Link IE Controller<br>Network and CC-Link)|Batch|DevSM||*1,*4|
|SM (special relay), SB (link<br>special relay for MELSECNET/<br>H, CC-Link IE Controller<br>Network and CC-Link)|Random||||
|F|Batch|DevF|||
|F|Random||||
|T (contact)|Batch|DevTT|||
|T (contact)|Random||||
|T (coil)|Batch|DevTC|||
|T (coil)|Random||||
|C (contact)|Batch|DevCT|||
|C (contact)|Random||||
|C (coil)|Batch|DevCC|||
|C (coil)|Random||||
|T (current value)|Batch|DevTN|||
|T (current value)|Random||||
|C (current value)|Batch|DevCN|||
|C (current value)|Random||||
|D*2|Batch|DevD|*5|*1,*4|
|D*2|Random||||
|SD (special register), SW (link<br>special register for<br>MELSECNET/H, CC-Link IE<br>Controller Network and CC-<br>Link)|Batch|DevSD||*1,*4|
|SD (special register), SW (link<br>special register for<br>MELSECNET/H, CC-Link IE<br>Controller Network and CC-<br>Link)|Random||||

: Accessible : Inaccessible

                      - 1 The following C Controller module is not accessible.

                     - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

                - Q06CCPU-V

10-4, Section 10.2)
                      - 3 The following C Controller module cannot access the internal relay (M) of device No.32768 (8000H)

or higher.

                - Q06CCPU-V

                      - 5 The following C Controller module cannot access the extended data register (D).

                      - Q06CCPU-V with serial number (first five digits) "10011" or earlier
(To the next page)

##### 10 - 19 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.1 Access via a bus_

<!-- page: 317 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.16 Accessible devices for accessing other CPU (continued)**

##### **9** **10** **11** **12** **13** **A** **I**

|Device||Device type<br>(Device name<br>specification)|Access target||
|---|---|---|---|---|
|**Device**||**Device type**<br>**(Device name**<br>**specification)**|**Programmable controller**<br>**CPU**|**C Controller module**|
|T (main setting)|Batch|DevTM|||
|T (main setting)|Random||||
|T (sub setting 1)|Batch|DevTS|||
|T (sub setting 1)|Random||||
|T (sub setting 2)|Batch|DevTS2|||
|T (sub setting 2)|Random||||
|T (sub setting 3)|Batch|DevTS3|||
|T (sub setting 3)|Random||||
|C (main setting)|Batch|DevCM|||
|C (main setting)|Random||||
|C (sub setting 1)|Batch|DevCS|||
|C (sub setting 1)|Random||||
|C (sub setting 2)|Batch|DevCS2|||
|C (sub setting 2)|Random||||
|C (sub setting 3)|Batch|DevCS3|||
|C (sub setting 3)|Random<br>||||
|A|Batch|DevA|||
|A|Random||||
|Z|Batch|DevZ|||
|Z|Random||||
|V (index register)|Batch|DevV|||
|V (index register)|Random||||
|R (file register)|Batch|DevR|*6||
|R (file register)|Random||||
|ZR (file register)*2|Batch|DevZR|||
|ZR (file register)*2|Random||||
|ER (extended file register)|Batch|DevER(0) to DevER(256)|||
|ER (extended file register)|Random||||
|B*2|Batch|DevB|*7|*9,*10|
|B*2|Random||||
|W*2|Batch|DevW|*8|*9|
|W*2|Random||||
|Q/QnA link special relay (within<br>Q/QnACPU)|Batch|DevQSB|||
|Q/QnA link special relay (within<br>Q/QnACPU)|Random||||

: Accessible : Inaccessible

 - 2 When accessing to the device of No.32768 (8000H) or higher, use an extended function.

 - 6 For the access, use ZR (file register) or ER (extended file register).
 - 7 The following C Controller module cannot access the link relay (B) of device No.32768 (8000H) or

higher.

   - Q06CCPU-V
 - 8 The following C Controller module cannot access the extended link register (W).

   - Q06CCPU-V with serial number (first five digits) "10011" or earlier
 - 9 Only the following C Controller module is accessible.

   - Q12DCCPU-V (Extended mode)

   - Q24DHCCPU-V with serial number (first five digits) "14081" or later

  - Q24DHCCPU-VG
 - 10 BFFFFH or later cannot be accessed.

(To the next page)

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 20

_10.13.1 Access via a bus_

<!-- page: 318 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.16 Accessible devices for accessing other CPU (continued)**

|Device||Device type<br>(Device name<br>specification)|Access target||
|---|---|---|---|---|
|**Device**||**Device type**<br>**(Device name**<br>**specification)**|**Programmable controller**<br>**CPU**|**C Controller module**|
|Retentive timer (contact)|Batch|DevSTT|||
|Retentive timer (contact)|Random||||
|Retentive timer (coil)|Batch|DevSTC|||
|Retentive timer (coil)|Random||||
|Q/QnA link special register<br>(within Q/QnACPU)|Batch|DevQSW|||
|Q/QnA link special register<br>(within Q/QnACPU)|Random||||
|Q/QnA edge relay (within Q/<br>QnACPU)|Batch|DevQV|||
|Q/QnA edge relay (within Q/<br>QnACPU)|Random||||
|Own station random access<br>buffer|Batch|DevMRB|||
|Own station random access<br>buffer|Random||||
|Retentive timer (current value)|Batch|DevSTN|||
|Retentive timer (current value)|Random||||
|Own station link register<br>(for sending)|Batch|DevWw|||
|Own station link register<br>(for sending)|Random||||
|Own station link register<br>(for receiving)|Batch|DevWr|||
|Own station link register<br>(for receiving)|Random||||
|Own station buffer memory|Batch|DevSPB|||
|Own station buffer memory|Random||||
|Direct link input (other station<br>side)|Batch|DevLX(1) to DevLX(255)||*1|
|Direct link input (other station<br>side)|Random||||
|Direct link output (other station<br>side)|Batch|DevLY(1) to DevLY(255)||*1|
|Direct link output (other station<br>side)|Random||||
|Direct link relay (other station<br>side)|Batch|DevLB(1) to DevLB(255)||*1|
|Direct link relay (other station<br>side)|Random||||
|Direct link register (other station<br>side)*2|Batch|DevLW(1) to DevLW(255)||*1|
|Direct link register (other station<br>side)*2|Random||||
|Direct link special relay (other<br>station side)|Batch|DevLSB(1) to DevLSB(255)||*1|
|Direct link special relay (other<br>station side)|Random||||
|Direct link special register<br>(other station side)|Batch|DevLSW(1) to DevLSW(255)||*1|
|Direct link special register<br>(other station side)|Random||||
|Special direct buffer register,<br>Intellligent function module<br>buffer memory|Batch|DevSPG(0) to DevSPG(255)||*1|
|Special direct buffer register,<br>Intellligent function module<br>buffer memory|Random||||

: Accessible : Inaccessible

- 1 The following C Controller module is not accessible.

  - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

  - Q06CCPU-V

- 2 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

(To the next page)

##### 10 - 21 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.1 Access via a bus_

<!-- page: 319 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.16 Accessible devices for accessing other CPU (continued)**

##### **9** **10** **11** **12** **13** **A** **I**

**Device**

Other station random access

buffer

**C Controller module**

||Device type<br>(Device name<br>specification)||
|---|---|---|
||**Device type**<br>**(Device name**<br>**specification)**|**Programmable controller**<br>**CPU**|
|Batch|DevRBM||
|Random|||
|Batch|DevRAB||
|Random|||
|Batch|DevRX||
|Random|||
|Batch|DevRY||
|Random|||
|Batch|DevRW||
|Random|||
|Batch|DevSB||
|Random|||
|Batch|DevSW||
|Random|||
|Batch|DevSPB1 (for CPU No.1),<br>DevSPB2 (for CPU No.2),<br>DevSPB3 (for CPU No.3),<br>DevSPB4 (for CPU No.4)||
|Random|||

: Accessible : Inaccessible

Other station SB (link special

relay for CC-Link)

Other station SW (link special

relay for CC-Link)

CPU shared memory [*6,*7]

 - 6 The CPU shared memory is accessible only when multiple CPU setting has been done. (
Page 4-41, Section 4.10)
 - 7 Specify the device number 10000 (2710H) or and higher for accessing to the multiple CPU high

speed transmission area.

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 22

_10.13.1 Access via a bus_

<!-- page: 320 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

10.13.2 Access via CC-Link

**(1)** **Accessible range**

The following accesses are allowed via CC-Link.

                     - Master station where the CC-Link module is connected
                     - Local station where the CC-Link module is connected
                     - C Controller module
                     - PC CPU module
                     - Intelligent device station of CC-Link
                    - Personal computer with the CC-Link board is installed

Own station (master or local station

controlled by C Controller module) Other station programmable controller CPU,

###### **POINT**

When the own station is station No.64, access to another station is not allowed.
Access is allowed only to the own station.

##### 10 - 23 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.2 Access via CC-Link_

<!-- page: 321 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**(2)** **Accessible devices**

(a) How to read the table

1) Batch and random of devices

**Table 10.17 Batch and random of devices**

|Item in the table|Description|
|---|---|
|Batch|•Batch write (mdSend, mdSendEx functions)<br>•Batch read (mdReceive, mdReceiveEx functions)|
|Random|•Random write (mdRandW, mdRandWEx functions)<br>•Random read (mdRandR, mdRandREx functions)<br>•Bit set (mdDevSet, mdDevSetEx functions)<br>Only bit devices can access.<br>•Bit reset (mdDevRst, mdDevRstEx functions)<br>Only bit devices can access.|

2) Access targets for accessing other station

**Table 10.18 Access targets for accessing other station**

|No.|Access target|
|---|---|
|1)<br>|A1NCPU<br>|
|2)|A0J2HCPU, A1S(H)CPU, A1SJ(H)CPU, A2NCPU(-S1), A2S(H)CPU|
|3)|A2ACPU(-S1), A2UCPU(-S1), A2USCPU(-S1), A2USHCPU-S1|
|3)|Q02(H)CPU-A, Q06HCPU-A|
|4)|A3NCPU, A3ACPU, A3UCPU|
|5)|A4UCPU|
|6)|Q2ACPU(-S1), Q3ACPU, Q4ACPU, Q4ARCPU, Q2ASCPU(-S1), Q2ASHCPU(-S1)|
|6)|Q00JCPU, Q00CPU, Q01CPU|
|6)|Q02(H)CPU, Q06HCPU, Q12HCPU, Q25HCPU|
|6)|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|
|6)|Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, Q03UDCPU, Q04UDHCPU, Q06UDHCPU,<br>Q10UDHCPU, Q13UDHCPU, Q20UDHCPU, Q26UDHCPU, Q03UDECPU, Q04UDEHCPU,<br>Q06UDEHCPU, Q10UDEHCPU, Q13UDEHCPU, Q20UDEHCPU, Q26UDEHCPU,<br>Q50UDEHCPU, Q100UDEHCPU, Q03UDVCPU, Q04UDVCPU, Q06UDVCPU, Q13UDVCPU,<br>Q26UDVCPU|
|7)|C Controller module that controls a CC-Link module,<br>PC CPU module that controls a CC-Link module,<br>Personal computer with a CC-Link board,<br>Intelligent device station on CC-Link|
|8)|L02CPU, L26CPU-BT|

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 24

_10.13.2 Access via CC-Link_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 322 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(b) Accessible devices for accessing own station

**Table 10.19 Accessible devices for accessing own station**

|Device||Device type<br>(Device name specification)|Accessibility|
|---|---|---|---|
|Own station RX|Batch|DevX||
|Own station RX|Random|||
|Own station RY|Batch|DevY||
|Own station RY|Random|||
|Own station SB (link special<br>relay for CC-Link)|Batch|DevSM||
|Own station SB (link special<br>relay for CC-Link)|Random|||
|Own station SW (link special<br>register for CC-Link)|Batch|DevSD||
|Own station SW (link special<br>register for CC-Link)|Random|||
|Own station link register (for<br>sending)|Batch|DevWw||
|Own station link register (for<br>sending)|Random|||
|Own station link register (for<br>receiving)|Batch|DevWr||
|Own station link register (for<br>receiving)|Random|||
|Own station buffer memory|Batch|DevSPB||
|Own station buffer memory|Random|||
|Own station random access<br>buffer|Batch|DevMRB||
|Own station random access<br>buffer|Random|||

(c) Accessible devices for accessing other station

**Table 10.20 Accessible devices for accessing other station**

: Accessible : Inaccessible

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)*1|
|X|Batch|DevX|||||||*2||
|X|Random||||||||||
|Y|Batch|DevY|||||||*2||
|Y|Random||||||||||
|L|Batch|DevL|||||||||
|L|Random||||||||||
|M*3,*4|Batch|DevM|||||||*2,*5||
|M*3,*4|Random||||||||||
|SM (special relay), SB (link special<br>relay for MELSEC/H, CC-Link IE<br>Controller Network, and CC-Link)|Batch|DevSM|||||||*2,*5||
|SM (special relay), SB (link special<br>relay for MELSEC/H, CC-Link IE<br>Controller Network, and CC-Link)|Random||||||||||
|F|Batch|DevF|||||||||
|F|Random||||||||||
|T (contact)|Batch|DevTT|||||||||
|T (contact)|Random||||||||||
|T (coil)|Batch|DevTC|||||||||
|T (coil)|Random||||||||||

                      - 1 The following C Controller module is not accessible.

: Accessible : Inaccessible

                      - Q06CCPU-V with serial number (first five digits) "10101" or earlier
                      - 2 The following C Controller module is not accessible.

                      - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

                - Q06CCPU-V

                      - 3 When accessing to the device of No.32768 (8000H) or higher, use an extended function. (
Page 10-4, Section 10.2)
                      - 4 The following C Controller module cannot access the internal relay (M) of device No.32768 (8000H)

or higher.

                - Q06CCPU-V

(To the next page)

##### 10 - 25 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.2 Access via CC-Link_

<!-- page: 323 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.20 Accessible devices for accessing other station (continued)**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)*1|
|C (contact)|Batch|DevCT|||||||||
|C (contact)|Random||||||||||
|C (coil)|Batch|DevCC|||||||||
|C (coil)|Random||||||||||
|T (current value)|Batch|DevTN|||||||||
|T (current value)|Random||||||||||
|C (current value)|Batch|DevCN|||||||||
|C (current value)|Random||||||||||
|D*3,*6|Batch|DevD|||||||*2,*5||
|D*3,*6|Random||||||||||
|SD (special register), SW (link special<br>register for MELSECNET/H and CC-<br>Link)|Batch|DevSD|||||||*2,*5||
|SD (special register), SW (link special<br>register for MELSECNET/H and CC-<br>Link)|Random||||||||||
|T (main setting)|Batch|DevTM|||||||||
|T (main setting)|Random||||||||||
|T (sub setting 1)|Batch|DevTS|||*7||||||
|T (sub setting 1)|Random||||||||||
|T (sub setting 2)|Batch|DevTS2|||||||||
|T (sub setting 2)|Random||||||||||
|T (sub setting 3)|Batch|DevTS3|||||||||
|T (sub setting 3)|Random||||||||||
|C (main setting)|Batch|DevCM|||||||||
|C (main setting)|Random||||||||||
|C (sub setting 1)|Batch|DevCS|||*7||||||
|C (sub setting 1)|Random||||||||||
|C (sub setting 2)|Batch|DevCS2|||||||||
|C (sub setting 2)|Random||||||||||
|C (sub setting 3)|Batch|DevCS3|||||||||
|C (sub setting 3)|Random||||||||||
|A|Batch|DevA|||||||||
|A|Random||||||||||
|Z|Batch|DevZ|||||||||
|Z|Random||||||||||

- 1 The following C Controller module is not accessible.

##### **9** **10** **11** **12** **13** **A** **I**

   - Q06CCPU-V with serial number (first five digits) "10101" or earlier
 - 2 The following C Controller module is not accessible.

   - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V

 - 3 When accessing to the device of No.32768 (8000H) or higher, use an extended function. (
Page 10-4, Section 10.2)

 - 6 The following C Controller module cannot access the extended data register (D).

   - Q06CCPU-V with serial number (first five digits) "10011" or earlier
 - 7 Access is not allowed for the A2ACPU(-S1).

(To the next page)

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 26

_10.13.2 Access via CC-Link_

<!-- page: 324 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.20 Accessible devices for accessing other station (continued)**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)*1|
|V (index register)|Batch|DevV|||||||||
|V (index register)|Random||||||||||
|R (file register)|Batch|DevR||||||*8|||
|R (file register)|Random||||||||||
|ZR (file register)*3|Batch|DevZR||||||*9|||
|ZR (file register)*3|Random||||||||||
|ER (extended file register)|Batch|DevER(0) to DevER(256)||||||*9|||
|ER (extended file register)|Random||||||||||
|B*3,*10|Batch|DevB|||||||*12,*13||
|B*3,*10|Random||||||||||
|W*3,*11|Batch|DevW|||||||*12||
|W*3,*11|Random||||||||||
|Q/QnA link special relay (within<br>Q/QnACPU)|Batch|DevQSB|||||||||
|Q/QnA link special relay (within<br>Q/QnACPU)|Random||||||||||
|Retentive timer (contact)|Batch|DevSTT|||||||||
|Retentive timer (contact)|Random||||||||||
|Retentive timer (coil)|Batch|DevSTC|||||||||
|Retentive timer (coil)|Random||||||||||
|Q/QnA link special register<br>(within Q/QnACPU)|Batch|DevQSW|||||||||
|Q/QnA link special register<br>(within Q/QnACPU)|Random||||||||||
|Q/QnA edge relay (within Q/<br>QnACPU)|Batch|DevQV|||||||||
|Q/QnA edge relay (within Q/<br>QnACPU)|Random||||||||||
|Own station random access<br>buffer|Batch|DevMRB|||||||||
|Own station random access<br>buffer|Random||||||||||
|Retentive timer (current value)|Batch|DevSTN|||||||||
|Retentive timer (current value)|Random||||||||||
|Own station link register<br>(for sending)|Batch|DevWw|||||||||
|Own station link register<br>(for sending)|Random||||||||||
|Own station link register<br>(for receiving)|Batch|DevWr|||||||||
|Own station link register<br>(for receiving)|Random||||||||||
|Own station buffer memory|Batch|DevSPB|||||||||
|Own station buffer memory|Random||||||||||
|Q/QnA SEND function (with<br>arrival confirmation)|Batch|DevMAIL|||||||||
|Q/QnA SEND function (with<br>arrival confirmation)|Random||||||||||
|Q/QnA SEND function (no<br>arrival confirmation)|Batch|DevMAILNC|||||||||
|Q/QnA SEND function (no<br>arrival confirmation)|Random||||||||||

: Accessible : Inaccessible

                      - 1 The following C Controller module is not accessible.

                      - Q06CCPU-V with serial number (first five digits) "10101" or earlier

                      - 3 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

                      - 8 For the access, use ZR (file register) or ER (extended file register).
                      - 9 Access is not allowed for the Q00JCPU.
                   - 10 The following C Controller module cannot access the link relay (B) of device No.32768 (8000H) or

higher.

                - Q06CCPU-V
                   - 11 The following C Controller module cannot access the extended link register (W).

                      - Q06CCPU-V with serial number (first five digits) "10011" or earlier
                   - 12 Only the following C Controller module is accessible.

                 - Q12DCCPU-V (Extended mode)

                     - Q24DHCCPU-V with serial number (first five digits) "14081" or later

               - Q24DHCCPU-VG
                  - 13 BFFFFH or later cannot be accessed.

(To the next page)

##### 10 - 27 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.2 Access via CC-Link_

<!-- page: 325 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.20 Accessible devices for accessing other station (continued)**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)*1|
|Direct link input (Other station<br>side)|Batch|DevLX(1) to DevLX(255)|||||||*2||
|Direct link input (Other station<br>side)|Random||||||||||
|Direct link output (Other station<br>side)|Batch|DevLY(1) to DevLY(255)|||||||*2||
|Direct link output (Other station<br>side)|Random||||||||||
|Direct link relay (Other station<br>side)|Batch|DevLB(1) to DevLB(255)|||||||*2||
|Direct link relay (Other station<br>side)|Random||||||||||
|Direct link register (Other<br>station side)*3|Batch|DevLW(1) to DevLW(255)|||||||*2||
|Direct link register (Other<br>station side)*3|Random||||||||||
|Direct link special relay (Other<br>station side)|Batch|DevLSB(1) to DevLSB(255)|||||||*2||
|Direct link special relay (Other<br>station side)|Random||||||||||
|Direct link special register<br>(Other station side)|Batch|DevLSW(1) to DevLSW(255)|||||||*2||
|Direct link special register<br>(Other station side)|Random||||||||||
|Special direct buffer register,<br>Intelligent function module<br>buffer memory|Batch|DevSPG(0) to DevSPG(255)|||||||*2||
|Special direct buffer register,<br>Intelligent function module<br>buffer memory|Random||||||||||
|Other station buffer memory*14|Batch|DevRBM|||||||||
|Other station buffer memory*14|Random||||||||||
|Other station random access<br>buffer*14|Batch|DevRAB|||||||||
|Other station random access<br>buffer*14|Random||||||||||
|Other station RX*14|Batch|DevRX|||||||||
|Other station RX*14|Random||||||||||
|Other station RY*14|Batch|DevRY|||||||||
|Other station RY*14|Random||||||||||
|Other station link register*14|Batch|DevRW|||||||||
|Other station link register*14|Random||||||||||
|Other station SB (Link special<br>relay for CC-Link)*14|Batch|DevSB|||||||||
|Other station SB (Link special<br>relay for CC-Link)*14|Random||||||||||
|Other station SW (Link special<br>register for CC-Link)*14|Batch|DevSW|||||||||
|Other station SW (Link special<br>register for CC-Link)*14|Random||||||||||

: Accessible : Inaccessible

 - 1 The following C Controller module is not accessible.

   - Q06CCPU-V with serial number (first five digits) "10101" or earlier
 - 2 The following C Controller module is not accessible.

   - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V

 - 3 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

 - 14 Indicates the access to the buffer memory of a CC-Link module (intelligent device station) installed

with each CPU module.
Access is not allowed to multiple CPU systems (when the logical station number is specified).

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 28

_10.13.2 Access via CC-Link_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 326 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

10.13.3 Access via MELSECNET/H

**(1)** **Accessible range**

(a) How to read the table

The items from [1.Connected network] to [4.Target CPU] in Table 10.22
correspond to the numbers indicated in the figure below.

**Figure 10.8 Accessible range via MELSECNET/H**

The numbers in the [4.Target CPU] column indicate the modules or boards for
personal computer as in the table below.

**Table 10.21 Routing target CPU**

|No.|CPU type|
|---|---|
|1)|C Controller module, PC CPU module|
|2)|MELSECNET/H board (personal computer)|
|3)|CC-Link IE Controller Network interface board (personal computer)|

##### 10 - 29 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.3 Access via MELSECNET/H_

<!-- page: 327 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(b) Accessible range for own station and [2.Connected station CPU]

The own station and [2.Connected station CPU] are all accessible.

(c) Accessible range for [4.Target CPU]

**Table 10.22 Accessibility table**

|1.Connected<br>network|2.Connected<br>station CPU|3.Relayed<br>network|4.Target CPU||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**1.Connected**<br>**network**|**2.Connected**<br>**station CPU**|**3.Relayed**<br>**network**|**QCPU**||**QnA**<br>**CPU**|**ACPU**|**1)**|**Board for**<br>**personal**<br>**computer**||**LCPU**|
|**1.Connected**<br>**network**|**2.Connected**<br>**station CPU**|**3.Relayed**<br>**network**|**Q mode**|**A mode**||||**2)**|**3)**||
|MELSECNET/H|QCPU<br>(Q mode)|CC-Link IE Controller<br>Network*1|||||*4,*5||||
|MELSECNET/H|QCPU<br>(Q mode)|CC-Link IE Field<br>Network|||||||||
|MELSECNET/H|QCPU<br>(Q mode)|MELSECNET/H*2|||||||||
|MELSECNET/H|QCPU<br>(Q mode)|MELSECNET/10*3|||||||||
|MELSECNET/H|QCPU<br>(Q mode)|MELSECNET(II)|||||||||
|MELSECNET/H|QCPU<br>(Q mode)|Ethernet|||||||||
|MELSECNET/H|QCPU<br>(Q mode)|Computer link|||||||||
|MELSECNET/H|QCPU<br>(Q mode)|CC-Link|||||||||
|MELSECNET/H|C Controller<br>module*6|CC-Link IE Controller<br>Network|||||||||
|MELSECNET/H|C Controller<br>module*6|CC-Link IE Field<br>Network|||||||||
|MELSECNET/H|C Controller<br>module*6|MELSECNET/H|||||||||
|MELSECNET/H|C Controller<br>module*6|MELSECNET/10|||||||||
|MELSECNET/H|C Controller<br>module*6|MELSECNET(II)|||||||||
|MELSECNET/H|C Controller<br>module*6|Ethernet|||||||||
|MELSECNET/H|C Controller<br>module*6|Computer link|||||||||
|MELSECNET/H|C Controller<br>module*6|CC-Link|||||||||

: Accessible : Inaccessible

##### **9** **10** **11** **12** **13** **A** **I**

 - 1 Only when all the CPU module connected and relay stations are Universal model QCPU, a CC
Link IE Controller Network module of station number 65 or higher can be accessed.
 - 2 Access is allowed when the MELSECNET/H module of the connected station is in the MELSECNET/

H mode.
 - 3 Access is allowed when the MELSECNET/H module of the connected station is in the MELSECNET/

10 mode.
 - 4 The following C Controller module cannot access the C Controller module allocated to [4. Target

CPU].

   - Q06CCPU-V with serial number (first five digits) "10011" or earlier
 - 5 Access is not allowed to PC CPU modules.
 - 6 The following C Controller module is not accessible.

   - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V
(To the next page)

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 30

_10.13.3 Access via MELSECNET/H_

<!-- page: 328 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.22 Accessibility table (continued)**

|1.Connected<br>network|2.Connected<br>station CPU|3.Relayed<br>network|4.Target CPU||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|**1.Connected**<br>**network**|**2.Connected**<br>**station CPU**|**3.Relayed**<br>**network**|**QCPU**||**QnA**<br>**CPU**|**ACPU**|**1)**|**Board for**<br>**personal**<br>**computer**||**LCPU**|
|**1.Connected**<br>**network**|**2.Connected**<br>**station CPU**|**3.Relayed**<br>**network**|**Q mode**|**A mode**||||**2)**|**3)**||
|MELSECNET/10|QCPU<br>(Q mode)|CC-Link IE Controller<br>Network*1|||||*4,*5||||
|MELSECNET/10|QCPU<br>(Q mode)|CC-Link IE Field<br>Network|||||||||
|MELSECNET/10|QCPU<br>(Q mode)|MELSECNET/H|||||*5||||
|MELSECNET/10|QCPU<br>(Q mode)|MELSECNET/10|||||*5||||
|MELSECNET/10|QCPU<br>(Q mode)|MELSECNET(II)|||||||||
|MELSECNET/10|QCPU<br>(Q mode)|Ethernet|||||||||
|MELSECNET/10|QCPU<br>(Q mode)|Computer link|||||||||
|MELSECNET/10|QCPU<br>(Q mode)|CC-Link|||||||||
|MELSECNET/10|QnACPU|CC-Link IE Controller<br>Network|||||||||
|MELSECNET/10|QnACPU|CC-Link IE Field<br>Network|||||||||
|MELSECNET/10|QnACPU|MELSECNET/H|||||||||
|MELSECNET/10|QnACPU|MELSECNET/10|||||*5||||
|MELSECNET/10|QnACPU|MELSECNET(II)|||||||||
|MELSECNET/10|QnACPU|Ethernet|||||||||
|MELSECNET/10|QnACPU|Computer link|||||||||
|MELSECNET/10|QnACPU|CC-Link|||||||||
|MELSECNET/10|QCPU<br>(A mode),<br>ACPU|CC-Link IE Controller<br>Network|||||||||
|MELSECNET/10|QCPU<br>(A mode),<br>ACPU|CC-Link IE Field<br>Network|||||||||
|MELSECNET/10|QCPU<br>(A mode),<br>ACPU|MELSECNET/H|||||||||
|MELSECNET/10|QCPU<br>(A mode),<br>ACPU|MELSECNET/10|||||*5||||
|MELSECNET/10|QCPU<br>(A mode),<br>ACPU|MELSECNET(II)|||||||||
|MELSECNET/10|QCPU<br>(A mode),<br>ACPU|Ethernet|||||||||
|MELSECNET/10|QCPU<br>(A mode),<br>ACPU|Computer link|||||||||
|MELSECNET/10|QCPU<br>(A mode),<br>ACPU|CC-Link|||||||||
|MELSECNET/10|C Controller<br>module*6|CC-Link IE Controller<br>Network|||||||||
|MELSECNET/10|C Controller<br>module*6|CC-Link IE Field<br>Network|||||||||
|MELSECNET/10|C Controller<br>module*6|MELSECNET/H|||||||||
|MELSECNET/10|C Controller<br>module*6|MELSECNET/10|||||||||
|MELSECNET/10|C Controller<br>module*6|MELSECNET(II)|||||||||
|MELSECNET/10|C Controller<br>module*6|Ethernet|||||||||
|MELSECNET/10|C Controller<br>module*6|Computer link|||||||||
|MELSECNET/10|C Controller<br>module*6|CC-Link|||||||||

: Accessible : Inaccessible

                      - 1 Only when all the CPU module connected and relay stations are Universal model QCPU, a CC
Link IE Controller Network module of station number 65 or higher can be accessed.
                      - 4 The following C Controller module cannot access the C Controller module allocated to [4. Target

CPU].

                      - Q06CCPU-V with serial number (first five digits) "10011" or earlier
                      - 5 Access is not allowed to PC CPU modules.
                      - 6 The following C Controller module is not accessible.

                     - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

                - Q06CCPU-V

##### 10 - 31 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.3 Access via MELSECNET/H_

<!-- page: 329 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**(2)** **Accessible devices**

(a) How to read the table

1) Batch and random of devices

**Table 10.23 Batch and random of devices**

|Item in the table|Description|
|---|---|
|Batch|•Batch write (mdSend, mdSendEx functions)<br>•Batch read (mdReceive, mdReceiveEx functions)|
|Random|•Random write(mdRandW, mdRandWEx functions)<br>•Random read(mdRandR, mdRandREx functions)<br>•Bit set(mdDevSet, mdDevSetEx functions)<br>Only bit devices can access.<br>•Bit reset(mdDevRst, mdDevRstEx functions)<br>Only bit devices can access.|

2) Access target for accessing other station

**Table 10.24 Access target for accessing other station**

|No.|Access target|
|---|---|
|1)<br>|A1NCPU<br>|
|2)|A0J2HCPU, A1S(H)CPU, A1SJ(H)CPU, A2NCPU(-S1), A2S(H)CPU|
|3)|A2ACPU(-S1), A2UCPU(-S1), A2USCPU(-S1), A2USHCPU-S1|
|3)|Q02(H)CPU-A, Q06HCPU-A|
|4)|A3NCPU, A3ACPU, A3UCPU|
|5)|A4UCPU|
|6)|Q2ACPU(-S1), Q3ACPU, Q4ACPU, Q4ARCPU, Q2ASCPU(-S1), Q2ASHCPU(-S1)|
|6)|Q00JCPU, Q00CPU, Q01CPU|
|6)|Q02(H)CPU, Q06HCPU, Q12HCPU, Q25HCPU|
|6)|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|
|6)|Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, Q03UDCPU, Q04UDHCPU, Q06UDHCPU,<br>Q10UDHCPU, Q13UDHCPU, Q20UDHCPU, Q26UDHCPU, Q03UDECPU, Q04UDEHCPU,<br>Q06UDEHCPU, Q10UDEHCPU, Q13UDEHCPU, Q20UDEHCPU, Q26UDEHCPU,<br>Q50UDEHCPU, Q100UDEHCPU, Q03UDVCPU, Q04UDVCPU, Q06UDVCPU, Q13UDVCPU,<br>Q26UDVCPU|
|7)|C Controller module that controls a CC-Link IE Controller Network module,<br>C Controller module that controls a MELSECNET/H module,<br>PC CPU module that controls a MELSECNET/H module,<br>Personal computer with a CC-Link IE Controller Network interface board,<br>Personal computer with a MELSECNET/H board|
|8)|L02CPU, L26CPU-BT|

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 32

_10.13.3 Access via MELSECNET/H_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 330 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(b) Accessible devices for accessing own station

**Table 10.25 Accessible devices for accessing own station**

|Device||Device type (Device name<br>specification)|Accessibility|
|---|---|---|---|
|Own station input internal<br>buffer (LX buffer)|Batch|DevX||
|Own station input internal<br>buffer (LX buffer)|Random|||
|Own station output internal<br>buffer (LY buffer)|Batch|DevY||
|Own station output internal<br>buffer (LY buffer)|Random|||
|Own station link relay internal<br>buffer (LB buffer)|Batch|DevB||
|Own station link relay internal<br>buffer (LB buffer)|Random|||
|Own station link register<br>internal buffer (LW buffer)|Batch|DevW||
|Own station link register<br>internal buffer (LW buffer)|Random|||
|Q/QnA RECV function|Batch|DevMAIL||
|Q/QnA RECV function|Random|||
|Own station direct link input<br>(LX)|Batch|DevLX(0)||
|Own station direct link input<br>(LX)|Random|||
|Own station direct link output<br>(LY)|Batch|DevLY(0)||
|Own station direct link output<br>(LY)|Random|||
|Own station direct link relay<br>(LB)|Batch|DevLB(0)||
|Own station direct link relay<br>(LB)|Random|||
|Own station direct link register<br>(LW)|Batch|DevLW(0)||
|Own station direct link register<br>(LW)|Random|||
|Own station direct link special<br>relay (SB)|Batch|DevSB(0)||
|Own station direct link special<br>relay (SB)|Random|||
|Own station direct link special<br>register (SW)|Batch|DevSW(0)||
|Own station direct link special<br>register (SW)|Random|||

: Accessible : Inaccessible

##### 10 - 33 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.3 Access via MELSECNET/H_

<!-- page: 331 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(c) Accessible devices for accessing other station

**Table 10.26 Accessible devices for accessing other station**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)|
|X|Batch|DevX|||||||*1||
|X|Random||||||||||
|Y|Batch|DevY|||||||*1||
|Y|Random||||||||||
|L|Batch|DevL|||||||||
|L|Random||||||||||
|M*2,*3|Batch|DevM|||||||*1,*4||
|M*2,*3|Random||||||||||
|SM (special relay), SB (link<br>special relay for MELSECNET/<br>H, CC-Link IE Controller<br>Network and CC-Link)|Batch|DevSM|||||||*1||
|SM (special relay), SB (link<br>special relay for MELSECNET/<br>H, CC-Link IE Controller<br>Network and CC-Link)|Random||||||||||
|F|Batch|DevF|||||||||
|F|Random||||||||||
|T (contact)|Batch|DevTT|||||||||
|T (contact)|Random||||||||||
|T (coil)|Batch|DevTC|||||||||
|T (coil)|Random||||||||||
|C (contact)|Batch<br>|DevCT|||||||||
|C (contact)|Random||||||||||
|C (coil)|Batch|DevCC|||||||||
|C (coil)|Random||||||||||
|T (current value)|Batch|DevTN|||||||||
|T (current value)|Random||||||||||
|C (current value)|Batch|DevCN|||||||||
|C (current value)|Random<br>||||||||||
|D*2,*5|Batch|DevD|||||||*1,*4||
|D*2,*5|Random||||||||||
|SD (special register), SW (link<br>special register for<br>MELSECNET/H, CC-Link IE<br>Controller Network and CC-<br>Link)|Batch|DevSD|||||||*1||
|SD (special register), SW (link<br>special register for<br>MELSECNET/H, CC-Link IE<br>Controller Network and CC-<br>Link)|Random||||||||||

: Accessible : Inaccessible

  - 1 The following C Controller module is not accessible.

    - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V

  - 2 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

  - 3 The following C Controller module cannot access the internal relay (M) of device No.32768 (8000H)

or higher.

   - Q06CCPU-V

  - 5 The following C Controller module cannot access the extended data register (D).

    - Q06CCPU-V with serial number (first five digits) "10011" or earlier
(To the next page)

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 34

_10.13.3 Access via MELSECNET/H_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 332 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.26 Accessible devices for accessing other station (continued)**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)|
|T (main setting)|Batch|DevTM|||||||||
|T (main setting)|Random||||||||||
|T (sub setting 1)|Batch|DevTS|||*6||||||
|T (sub setting 1)|Random||||||||||
|T (sub setting 2)|Batch|DevTS2|||||||||
|T (sub setting 2)|Random||||||||||
|T (sub setting 3)|Batch|DevTS3|||||||||
|T (sub setting 3)|Random||||||||||
|C (main setting)|Batch|DevCM|||||||||
|C (main setting)|Random||||||||||
|C (sub setting 1)|Batch|DevCS|||*6||||||
|C (sub setting 1)|Random||||||||||
|C (sub setting 2)|Batch|DevCS2|||||||||
|C (sub setting 2)|Random||||||||||
|C (sub setting 3)|Batch|DevCS3|||||||||
|C (sub setting 3)|Random||||||||||
|A|Batch|DevA|||||||||
|A|Random||||||||||
|Z|Batch|DevZ|||||||||
|Z|Random||||||||||
|V (index register)|Batch|DevV|||||||||
|V (index register)|Random||||||||||
|R (file register)|Batch|DevR||||||*7|||
|R (file register)|Random||||||||||
|ZR (file register)*2|Batch|DevZR||||||*8|||
|ZR (file register)*2|Random||||||||||
|ER (extended file register)|Batch|DevER(0) to DevER(256)||||||*8|||
|ER (extended file register)|Random||||||||||
|B*2,*9|Batch|DevB|||||||*11,*12||
|B*2,*9|Random||||||||||
|W*2,*10|Batch|DevW|||||||*11||
|W*2,*10|Random||||||||||
|Q/QnA link special relay (within<br>Q/QnACPU)|Batch|DevQSB|||||||||
|Q/QnA link special relay (within<br>Q/QnACPU)|Random||||||||||

: Accessible : Inaccessible

                      - 2 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

                      - 6 Access is not allowed for the A2ACPU(-S1).
                      - 7 For the access, use ZR (file register) or ER (extended file register).
                      - 8 Access is not allowed for the Q00JCPU.
                      - 9 The following C Controller module cannot access the link relay (B) of device No.32768 (8000H) or

higher.

                - Q06CCPU-V
                   - 10 The following C Controller module cannot access the extended link register (W).

                      - Q06CCPU-V with serial number (first five digits) "10011" or earlier
                   - 11 Only the following C Controller module is accessible.

                 - Q12DCCPU-V (Extended mode)

                     - Q24DHCCPU-V with serial number (first five digits) "14081" or later

               - Q24DHCCPU-VG
                  - 12 BFFFFH or later cannot be accessed.

(To the next page)

##### 10 - 35 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.3 Access via MELSECNET/H_

<!-- page: 333 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.26 Accessible devices for accessing other station (continued)**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)|
|Retentive timer (contact)|Batch|DevSTT|||||||||
|Retentive timer (contact)|Random||||||||||
|Retentive timer (coil)|Batch|DevSTC|||||||||
|Retentive timer (coil)|Random||||||||||
|Q/QnA link special register (within<br>Q/QnACPU)|Batch|DevQSW|||||||||
|Q/QnA link special register (within<br>Q/QnACPU)|Random||||||||||
|Q/QnA edge relay (within Q/<br>QnACPU)|Batch|DevQV|||||||||
|Q/QnA edge relay (within Q/<br>QnACPU)|Random||||||||||
|Own station random access buffer|Batch|DevMRB|||||||||
|Own station random access buffer|Random<br>||||||||||
|Retentive timer (current value)|Batch|DevSTN|||||||||
|Retentive timer (current value)|Random||||||||||
|Own station link register (for<br>sending)|Batch|DevWw|||||||||
|Own station link register (for<br>sending)|Random||||||||||
|Own station link register (for<br>receiving)|Batch|DevWr|||||||||
|Own station link register (for<br>receiving)|Random||||||||||
|Own station buffer memory|Batch|DevSPB|||||||||
|Own station buffer memory|Random||||||||||
|Q/QnA SEND function (with arrival<br>confirmation)*13|Batch|DevMAIL|||||||*14||
|Q/QnA SEND function (with arrival<br>confirmation)*13|Random||||||||||
|Q/QnA SEND function (no arrival<br>confirmation)*13|Batch|DevMAILNC|||||||*14||
|Q/QnA SEND function (no arrival<br>confirmation)*13|Random||||||||||
|Direct link input (other station side)|Batch|DevLX(1) to DevLX(255)|||||||*1||
|Direct link input (other station side)|Random||||||||||
|Direct link output (other station<br>side)|Batch|DevLY(1) to DevLY(255)|||||||*1||
|Direct link output (other station<br>side)|Random||||||||||
|Direct link relay (other station side)|Batch|DevLB(1) to DevLB(255)|||||||*1||
|Direct link relay (other station side)|Random||||||||||
|Direct link register (other station<br>side)*2|Batch|DevLW(1) to DevLW(255)|||||||*1||
|Direct link register (other station<br>side)*2|Random||||||||||
|Direct link special relay (other<br>station side)|Batch|DevLSB(1) to DevLSB(255)|||||||*1||
|Direct link special relay (other<br>station side)|Random||||||||||
|Direct link special register (other<br>station side)|Batch|DevLSW(1) to DevLSW(255)|||||||*1||
|Direct link special register (other<br>station side)|Random||||||||||
|Special direct buffer register,<br>Intelligent function module buffer<br>memory|Batch|DevSPG(0) to DevSPG(255)|||||||||
|Special direct buffer register,<br>Intelligent function module buffer<br>memory|Random||||||||||
|Other station buffer memory|Batch|DevRBM|||||||||
|Other station buffer memory|Random||||||||||

  - 1 The following C Controller module is not accessible.

: Accessible : Inaccessible

##### **9** **10** **11** **12** **13** **A** **I**

    - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V

 - 2 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

 - 13 This function is used to send messages to a network module on the other station via a

MELSECNET/H module.
Access is not allowed to a multiple CPU system (when the logical station numbers are specified).
 - 14 Access is not allowed for MELSECNET/H modules (PC CPU modules) and CC-Link IE Controller

Network interface boards (personal computers).

(To the next page)

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 36

_10.13.3 Access via MELSECNET/H_

<!-- page: 334 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.26 Accessible devices for accessing other station (continued)**

Device

||Device type<br>(Device name specification)||||||||
|---|---|---|---|---|---|---|---|---|
||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|
|Batch|DevRAB||||||||
|Random|||||||||
|Batch|DevRX||||||||
|Random|||||||||
|Batch|DevRY||||||||
|Random|||||||||
|Batch|DevRW||||||||
|Random|||||||||
|Batch|DevSB||||||||
|Random|||||||||
|Batch|DevSW||||||||
|Random|||||||||

: Accessible : Inaccessible

Other station random access
buffer

Other station RX

Other station RY

Other station link register

Other station SB (link special relay
for CC-Link)

Other station SW (link special
register for CC-Link)

##### 10 - 37 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.3 Access via MELSECNET/H_

<!-- page: 335 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

10.13.4 Access via CC-Link IE Controller Network

**(1)** **Accessible range**

(a) How to read the table

The items from [1.Connected network] to [4.Target CPU] in the Accessibility table
correspond to the numbers indicated in the figure below.

##### **9** **10**

**Figure 10.9 Accessible range via CC-Link IE Controller Network**

The numbers in the [4.Target CPU] column indicate the modules or boards for
personal computer as in the table below.

**Table 10.27 Routing target CPU**

|No.|CPU type|
|---|---|
|1)|C Controller module, PC CPU module|
|2)<br>|MELSECNET/H board (personal computer)<br>|
|3)|CC-Link IE Controller Network interface board (personal computer)|

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 38

_10.13.4 Access via CC-Link IE Controller Network_

##### **11** **12**

##### **13** **A** **I**

<!-- page: 336 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(b) Accessible range for own station and [2.Connected station CPU]

The own station and [2.Connected station CPU] are all accessible.

(c) Accessible range for [4.Target CPU]

**Table 10.28 Accessibility table**

|1.Connected<br>network|2.Connected<br>station CPU|3.Relayed network|4.Target CPU||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|1.Connected<br>network|2.Connected<br>station CPU|3.Relayed network|QCPU||QnACPU|ACPU|1)|Board for personal<br>computer||LCPU|
|1.Connected<br>network|2.Connected<br>station CPU|3.Relayed network|Q mode|A mode||||2)|3)||
|CC-Link IE<br>Controller<br>Network|QCPU (Q mode)|CC-Link IE Controller<br>Network*1|*2||||*3,*4||||
|CC-Link IE<br>Controller<br>Network|QCPU (Q mode)|CC-Link IE Field<br>Network|||||||||
|CC-Link IE<br>Controller<br>Network|QCPU (Q mode)|MELSECNET/H|*2||||*4||||
|CC-Link IE<br>Controller<br>Network|QCPU (Q mode)|MELSECNET/10|*2||||*4||||
|CC-Link IE<br>Controller<br>Network|QCPU (Q mode)|MELSECNET(II)|||||||||
|CC-Link IE<br>Controller<br>Network|QCPU (Q mode)|Ethernet|||||||||
|CC-Link IE<br>Controller<br>Network|QCPU (Q mode)|Computer link|||||||||
|CC-Link IE<br>Controller<br>Network|QCPU (Q mode)|CC-Link|||||||||
|CC-Link IE<br>Controller<br>Network|C Controller<br>module*5|CC-Link IE Controller<br>Network|||||||||
|CC-Link IE<br>Controller<br>Network|C Controller<br>module*5|CC-Link IE Field<br>Network|||||||||
|CC-Link IE<br>Controller<br>Network|C Controller<br>module*5|MELSECNET/H|||||||||
|CC-Link IE<br>Controller<br>Network|C Controller<br>module*5|MELSECNET/10|||||||||
|CC-Link IE<br>Controller<br>Network|C Controller<br>module*5|MELSECNET(II)|||||||||
|CC-Link IE<br>Controller<br>Network|C Controller<br>module*5|Ethernet|||||||||
|CC-Link IE<br>Controller<br>Network|C Controller<br>module*5|Computer link|||||||||
|CC-Link IE<br>Controller<br>Network|C Controller<br>module*5|CC-Link|||||||||

: Accessible : Inaccessible
  - 1 Only when all the CPU module on the connected and relay stations are Universal model QCPU, a

CC-Link IE Controller Network module of station number 65 or higher can be accessed.
  - 2 Access is not allowed when the connected station CPU is the Q00CPU or Q01CPU.
  - 3 The following C Controller module cannot access the C Controller module allocated to [4. Target

CPU].

    - Q06CCPU-V with serial number (first five digits) "10011" or earlier
  - 4 Access is not allowed to the PC CPU modules.
  - 5 The following C Controller module is not accessible.

    - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V

##### 10 - 39 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.4 Access via CC-Link IE Controller Network_

<!-- page: 337 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**(2)** **Accessible devices**

(a) How to read the table

1) Batch and random of devices

**Table 10.29 Batch and random of devices**

|Item in the table|Description|
|---|---|
|Batch|•Batch write (mdSend, mdSendEx functions)<br>•Batch read (mdReceive, mdReceiveEx functions)|
|Random|•Random write(mdRandW, mdRandWEx functions)<br>•Random read(mdRandR, mdRandREx functions)<br>•Bit set(mdDevSet, mdDevSetEx functions)<br>Only bit devices can access.<br>•Bit reset(mdDevRst, mdDevRstEx functions)<br>Only bit devices can access.|

2) Access target for accessing other station

**Table 10.30 Access target for accessing other station**

|No.|Access target|
|---|---|
|1)<br>|A1NCPU<br>|
|2)|A0J2HCPU, A1S(H)CPU, A1SJ(H)CPU, A2NCPU(-S1), A2S(H)CPU|
|3)|A2ACPU(-S1), A2UCPU(-S1), A2USCPU(-S1), A2USHCPU-S1|
|3)|Q02(H)CPU-A, Q06HCPU-A|
|4)|A3NCPU, A3ACPU, A3UCPU|
|5)|A4UCPU|
|6)|Q2ACPU(-S1), Q3ACPU, Q4ACPU, Q4ARCPU, Q2ASCPU(-S1), Q2ASHCPU(-S1)|
|6)|Q00JCPU, Q00CPU, Q01CPU|
|6)|Q02(H)CPU, Q06HCPU, Q12HCPU, Q25HCPU|
|6)|Q02PHCPU, Q06PHCPU, Q12PHCPU, Q25PHCPU|
|6)|Q00UJCPU, Q00UCPU, Q01UCPU, Q02UCPU, Q03UDCPU, Q04UDHCPU, Q06UDHCPU,<br>Q10UDHCPU, Q13UDHCPU, Q20UDHCPU, Q26UDHCPU, Q03UDECPU, Q04UDEHCPU,<br>Q06UDEHCPU, Q10UDEHCPU, Q13UDEHCPU, Q20UDEHCPU, Q26UDEHCPU,<br>Q50UDEHCPU, Q100UDEHCPU, Q03UDVCPU, Q04UDVCPU, Q06UDVCPU, Q13UDVCPU,<br>Q26UDVCPU|
|7)|C Controller module that controls a CC-Link IE Controller Network module,<br>C Controller module that controls a MELSECNET/H module,<br>PC CPU module that controls a MELSECNET/H module,<br>Personal computer with a CC-Link IE Controller Network interface board,<br>Personal computer with a MELSECNET/H board|
|8)|L02CPU, L26CPU-BT|

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 40

_10.13.4 Access via CC-Link IE Controller Network_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 338 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(b) Accessible devices for accessing own station

**Table 10.31 Accessible devices for accessing own station**

|Device||Device type (Device name<br>specification)|Accessibility|
|---|---|---|---|
|Own station input internal<br>buffer (LX buffer)|Batch|DevX||
|Own station input internal<br>buffer (LX buffer)|Random|||
|Own station output internal<br>buffer (LY buffer)|Batch|DevY||
|Own station output internal<br>buffer (LY buffer)|Random|||
|Own station link relay internal<br>buffer (LB buffer)|Batch|DevB||
|Own station link relay internal<br>buffer (LB buffer)|Random|||
|Own station link register<br>internal buffer (LW buffer)|Batch|DevW||
|Own station link register<br>internal buffer (LW buffer)|Random|||
|Q/QnA RECV function|Batch|DevMAIL||
|Q/QnA RECV function|Random|||
|Own station direct link input<br>(LX)|Batch|DevLX(0)||
|Own station direct link input<br>(LX)|Random|||
|Own station direct link output<br>(LY)|Batch|DevLY(0)||
|Own station direct link output<br>(LY)|Random|||
|Own station direct link relay<br>(LB)|Batch|DevLB(0)||
|Own station direct link relay<br>(LB)|Random|||
|Own station direct link register<br>(LW)*1|Batch|DevLW(0)||
|Own station direct link register<br>(LW)*1|Random|||
|Own station direct link special<br>relay (SB)|Batch|DevSB(0)||
|Own station direct link special<br>relay (SB)|Random|||
|Own station direct link special<br>register (SW)|Batch|DevSW(0)||
|Own station direct link special<br>register (SW)|Random|||

: Accessible : Inaccessible

                      - 1 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

##### 10 - 41 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.4 Access via CC-Link IE Controller Network_

<!-- page: 339 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

(c) Accessible devices for accessing other station

**Table 10.32 Accessible devices for accessing other station**

##### **9** **10** **11** **12** **13** **A** **I**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)|
|X|Batch|DevX|||||||*1||
|X|Random||||||||||
|Y|Batch|DevY|||||||*1||
|Y|Random||||||||||
|L|Batch|DevL|||||||||
|L|Random||||||||||
|M*2,*3|Batch|DevM|||||||*1,*4||
|M*2,*3|Random||||||||||
|SM (special relay), SB (link<br>special relay for<br>MELSECNET/H, CC-Link IE<br>Controller Network and CC-<br>Link)|Batch|DevSM|||||||*1||
|SM (special relay), SB (link<br>special relay for<br>MELSECNET/H, CC-Link IE<br>Controller Network and CC-<br>Link)|Random||||||||||
|F|Batch|DevF|||||||||
|F|Random||||||||||
|T (contact)|Batch|DevTT|||||||||
|T (contact)|Random||||||||||
|T (coil)|Batch|DevTC|||||||||
|T (coil)|Random||||||||||
|C (contact)|Batch|DevCT|||||||||
|C (contact)|Random||||||||||
|C (coil)|Batch|DevCC|||||||||
|C (coil)|Random||||||||||
|T (current value)|Batch|DevTN|||||||||
|T (current value)|Random||||||||||
|C (current value)|Batch|DevCN|||||||||
|C (current value)|Random||||||||||
|D*2,*5|Batch|DevD|||||||*1,*4||
|D*2,*5|Random||||||||||
|SD (special register), SW<br>(link special register for<br>MELSECNET/H, CC-Link IE<br>Controller Network and CC-<br>Link)|Batch|DevSD|||||||<br>*1||
|SD (special register), SW<br>(link special register for<br>MELSECNET/H, CC-Link IE<br>Controller Network and CC-<br>Link)|Random||||||||||

 - 1 The following C Controller module is not accessible.

   - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V

 - 2 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

 - 3 The following C Controller module cannot access the internal relay (M) of device No.32768 (8000H)

or higher.

   - Q06CCPU-V

 - 5 The following C Controller module cannot access the extended data register (D).

   - Q06CCPU-V with serial number (first five digits) "10011" or earlier
(To the next page)

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 42

_10.13.4 Access via CC-Link IE Controller Network_

<!-- page: 340 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.32 Accessible devices for accessing other station (continued)**

|Device||Device type<br>(Device name<br>specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name<br>specification)|1)|2)|3)|4)|5)|6)|7)|8)|
|T (main setting)|Batch|DevTM|||||||||
|T (main setting)|Random||||||||||
|T (sub setting 1)|Batch|DevTS|||*6||||||
|T (sub setting 1)|Random||||||||||
|T (sub setting 2)|Batch|DevTS2|||||||||
|T (sub setting 2)|Random||||||||||
|T (sub setting 3)|Batch|DevTS3|||||||||
|T (sub setting 3)|Random||||||||||
|C (main setting)|Batch|DevCM|||||||||
|C (main setting)|Random||||||||||
|C (sub setting 1)|Batch|DevCS|||*6||||||
|C (sub setting 1)|Random||||||||||
|C (sub setting 2)|Batch|DevCS2|||||||||
|C (sub setting 2)|Random||||||||||
|C (sub setting 3)|Batch|DevCS3|||||||||
|C (sub setting 3)|Random||||||||||
|A|Batch|DevA|||||||||
|A|Random||||||||||
|Z|Batch|DevZ|||||||||
|Z|Random||||||||||
|V (index register)|Batch|DevV|||||||||
|V (index register)|Random||||||||||
|R (file register)|Batch|DevR||||||*7|||
|R (file register)|Random||||||||||
|ZR (file register)*2|Batch|DevZR||||||*8|||
|ZR (file register)*2|Random||||||||||
|ER (extended file register)|Batch|DevER(0) to DevER(256)||||||*8|||
|ER (extended file register)|Random||||||||||
|B*2, *9|Batch|DevB|||||||*11,*12||
|B*2, *9|Random||||||||||
|W*2, *10|Batch|DevW|||||||*11||
|W*2, *10|Random||||||||||
|Q/QnA link special relay (within Q/<br>QnACPU)|Batch|DevQSB|||||||||
|Q/QnA link special relay (within Q/<br>QnACPU)|Random||||||||||

 - 1 The following C Controller module is not accessible.

: Accessible : Inaccessible

                     - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

                - Q06CCPU-V
                      - 2 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

                      - 6 Access is not allowed for the A2ACPU(-S1).
                      - 7 For the access, use ZR (file register) or ER (extended file register).
                      - 8 Access is not allowed for the Q00JCPU.
                      - 9 The following C Controller module cannot access the link relay (B) of device No.32768 (8000H) or higher.

                - Q06CCPU-V
                   - 10 The following C Controller module cannot access the extended link register (W).

                      - Q06CCPU-V with serial number (first five digits) "10011" or earlier
                   - 11 Only the following C Controller module is accessible.

                 - Q12DCCPU-V (Extended mode)

                     - Q24DHCCPU-V with serial number (first five digits) "14081" or later

               - Q24DHCCPU-VG
                  - 12 BFFFFH or later cannot be accessed.

(To the next page)

##### 10 - 43 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.4 Access via CC-Link IE Controller Network_

<!-- page: 341 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.32 Accessible devices for accessing other station (continued)**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)|
|Retentive timer (contact)|Batch|DevSTT|||||||||
|Retentive timer (contact)|Random||||||||||
|Retentive timer (coil)|Batch|DevSTC|||||||||
|Retentive timer (coil)|Random||||||||||
|Q/QnAlink special register<br>(within Q/QnACPU)|Batch|DevQSW|||||||||
|Q/QnAlink special register<br>(within Q/QnACPU)|Random||||||||||
|Q/QnA edge relay (within Q/<br>QnACPU)|Batch|DevQV|||||||||
|Q/QnA edge relay (within Q/<br>QnACPU)|Random||||||||||
|Own station random access<br>buffer|Batch|DevMRB|||||||||
|Own station random access<br>buffer|Random||||||||||
|Retentive timer (current value)|Batch|DevSTN|||||||||
|Retentive timer (current value)|Random||||||||||
|Own station link register<br>(for sending)|Batch|DevWw|||||||||
|Own station link register<br>(for sending)|Random||||||||||
|Own station link register<br>(for receiving)|Batch|DevWr|||||||||
|Own station link register<br>(for receiving)|Random||||||||||
|Own station buffer memory|Batch|DevSPB|||||||||
|Own station buffer memory|Random||||||||||
|Q/QnA SEND function (with<br>arrival confirmation)*13|Batch|DevMAIL|||||||*14||
|Q/QnA SEND function (with<br>arrival confirmation)*13|Random||||||||||
|Q/QnA SEND function (no<br>arrival confirmation)*13|Batch|DevMAILNC|||||||*14||
|Q/QnA SEND function (no<br>arrival confirmation)*13|Random||||||||||
|Direct link input (other station)|Batch|DevLX(1) to DevLX(255)|||||||*1||
|Direct link input (other station)|Random||||||||||
|Direct link output (other station)|Batch|DevLY(1) to DevLY(255)|||||||*1||
|Direct link output (other station)|Random||||||||||
|Direct link relay (other station)|Batch|DevLB(1) to DevLB(255)|||||||*1||
|Direct link relay (other station)|Random||||||||||
|Direct link register (other<br>station)*2|Batch|DevLW(1) to DevLW(255)|||||||*1||
|Direct link register (other<br>station)*2|Random||||||||||
|Direct link special relay (other<br>station)|Batch|DevLSB(1) to DevLSB(255)|||||||*1||
|Direct link special relay (other<br>station)|Random||||||||||
|Direct link special register (other<br>station)|Batch|DevLSW(1) to DevLSW(255)|||||||*1||
|Direct link special register (other<br>station)|Random||||||||||
|Special direct buffer register,<br>Intelligent function module<br>buffer memory|Batch|DevSPG(0) to DevSPG(255)|||||||*1||
|Special direct buffer register,<br>Intelligent function module<br>buffer memory|Random||||||||||

: Accessible : Inaccessible

   - 1 The following C Controller module is not accessible.

    - Q12DCCPU-V with serial number (first five digits) "12041" or earlier

   - Q06CCPU-V
   - 2 When accessing to the device of number 32768 (8000H) or higher, use an extended function.

  - 13 This function is used to send messages to a network module on the other station via a CC-Link IE

Controller Network module.
Access is not allowed to a multiple CPU system (when the logical station numbers are specified).
  - 14 Access is not allowed for MELSECNET/H modules (PC CPU modules) and CC-Link IE Controller

Network interface boards (personal computers).

(To the next page)

##### 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function 10 - 44

_10.13.4 Access via CC-Link IE Controller Network_

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 342 -->
**PROGRAMMING USING MELSEC DATA LINK**
**FUNCTIONS**
# 10

**Table 10.32 Accessible devices for accessing other station (continued)**

|Device||Device type<br>(Device name specification)|Access target||||||||
|---|---|---|---|---|---|---|---|---|---|---|
|Device||Device type<br>(Device name specification)|1)|2)|3)|4)|5)|6)|7)|8)|
|Device|Batch|DevRBM|||||||||
|Device|Random||||||||||
|Device|Batch|DevRAB|||||||||
|Device|Random||||||||||
|Device|Batch|DevRX|||||||||
|Device|Random||||||||||
|Device|Batch|DevRY|||||||||
|Device|Random||||||||||
|Device|Batch|DevRW|||||||||
|Device|Random||||||||||
|Device|Batch|DevSB|||||||||
|Device|Random||||||||||
|Device|Batch|DevSW|||||||||
|Device|Random||||||||||

: Accessible : Inaccessible

##### 10 - 45 10.13 Accessible Ranges and Devices of the MELSEC Data Link Function

_10.13.4 Access via CC-Link IE Controller Network_

<!-- page: 343 -->
**[PROGRAMMING USING VxWorks API FUNCTIONS]**
# 11

#### CHAPTER 11 PROGRAMMING USING VxWorks API FUNCTIONS

For the component list and information checking method of the VxWorks component
implemented in the C Controller module, refer to the following.

Page APPX-1, "Appendix 1 VxWorks Component List"

For each component functionality and VxWorks API functions, refer to the manual for
VxWorks.

**(1)** **Sample program using VxWorks functions**

Installing SW3PVC-CCPU registers the sample programs of the following functions.

                     - The Connect function between C Controller module and GOT (Microcomputer

connection)
                     - The RAM disk function

**(2)** **Precautions for using VxWorks API functions**

(a) Changing the system clock rate

The C Controller module supports system clock rate of 60 to 1000. (Default: 60)
When changing the system clock rate, use the sysClkRateSet function.
For setting and changing the system clock rate, refer to the manual for VxWorks.

**(3)** **Precautions for the Wind River Systems product**

We, Mitsubishi, make no warranty for the Wind River Systems product and will not be
liable for any problems and damages caused by the Wind River Systems product
during use of the C Controller module. For the problems or specifications of the Wind
River Systems product, refer to the corresponding manual or consult Wind River
Systems, Inc.
Contact information is available on the following website.
www.windriver.com

##### **11 - 1**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 344 -->
**[PROGRAMMING USING VxWorks API FUNCTIONS]**
# 11

#### **Memo**

##### **11 - 2**

<!-- page: 345 -->
**[SAMPLE PROGRAMS]**
# 12

#### CHAPTER 12 SAMPLE PROGRAMS

Sample programs are provided as a reference used in creating user programs.
Please use the sample programs at user's own discretion.

**(1)** **Sample programs for the Q12DCCPU-V**

Sample programs for the Q12DCCPU-V are installed in
"C:\MELSEC\CCPU\CCPUTOOL\Sample\DVx" (When SW3PVC-CCPU has been
installed in "C:\MELSEC".).
For opening sample programs, refer to the following.

Page 12-5, Section 12.1

**Table 12.1 Registered sample programs**

|Folder name||File name|Description of sample program|
|---|---|---|---|
|GOTtest||GOTtest.c|For connection to GOT.|
|MDtest|DevAccess\DevAcc<br>essChanCCIEC|DevAccessChanC<br>CIEC.c|For access to the following modules using MELSEC data link functions<br>•A CC-Link IE Controller Network module (own station) controlled by the C<br>Controller module.<br>•CC-Link IE Controller Network modules or programmable controller CPUs on<br>other stations via a CC-Link IE Controller Network module controlled by the C<br>Controller module.|
|MDtest|DevAccess\DevAcc<br>essChanCCL|DevAccessChanC<br>CL.c|For access to the following modules using MELSEC data link functions<br>•A CC-Link module (own station) controlled by the C Controller module.<br>•CC-Link modules or programmable controller CPUs on other stations via a CC-<br>Link module controlled by the C Controller module.|
|MDtest|DevAccess\DevAcc<br>essChanMNH|DevAccessChanM<br>NH.c|For access to the following modules using MELSEC data link functions<br>•A MELSECNET/H module (host station) controlled by the C Controller module.<br>•MELSECNET/H modules or programmable controller CPUs on other stations via<br>a MELSECNET/H module controlled by the C Controller module.|
|MDtest|DevAccess\DevAcc<br>essChanQBF|DevAccessChanQ<br>BF.c|<br>For access to the following module using MELSEC data link functions<br>•CPU No.1 mounted together with the C Controller module in a multiple CPU<br>system.|

##### **12 - 1**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 346 -->
**[SAMPLE PROGRAMS]**
# 12

**Table 12.1 Registered sample programs (continued)**

|Folder name||File name|Description of sample program|
|---|---|---|---|
|Others|CCIEField\<br>LocalStation|LocalStation.c|For performing cyclic transmission with the master station in the CC-Link IE Field<br>Network (local station).|
|Others|CCIEField\<br>MasterStation_Loc<br>alStation|MasterStation_Loc<br>alStation.c|For performing cyclic transmission with the local station in the CC-Link IE Field<br>Network (master station).|
|Others|CCIEField\<br>MasterStation_Rem<br>oteIO|MasterStation_Re<br>moteIO.c|For performing cyclic transmission with the intelligent device station in the CC-<br>Link IE Field Network (master station).|
|Others|CFTaskPrioritySet.c|CFTaskPrioritySet.<br>c|For priority (default: 50) change of the system task (XBD service task) which<br>operates when accessing to a CompactFlash card.|
|Others|FTPGet.c||For FTP communications|
|Others|MakeRAMDisk.c||For RAM disk creation|
|Others|QD75Status.c||For 1-shot monitoring of the positioning module status (current feed value, axis<br>error No., and axis warning No.)|
|Others|QPParamSet.c||For automatic transfer of the parameter file created in GX Configurator-QP to a<br>positioning module|
|Others|SntpTimeSet.c||For setting clock data by acquiring the data from the SNTP server computer|
|QBFtest|CFChange|CFChange.c|For unmounting a CompactFlash card when X0 turns on|
|QBFtest|EntryWDTInt|EntryWDTInt.c|For user watchdog timer error interrupt registration|
|QBFtest|MotionLink\<br>MotionLink|MotionLink.c|The linkage with the Motion CPU is utilized for this sample program.|
|QBFtest|MotionLink\<br>MotionSyncInt|MotionSyncInt.c|For execution of the interrupt process synchronizing with the multiple CPU high<br>speed transmission with either the Q172DCPU or Q173DCPU.|
|QBFtest|QBFMessage|QBFMessage.c|For sending messages via MELSECNET/H|
|Script|LoginUserRegist|STARTUP.CMD|Sample script file for login user registration|
|Script|ParamBackUp|STARTUP.CMD|Sample script file for parameter backup|
|Script|ParamRestore|STARTUP.CMD|Sample script file for parameter restoration|
|Script|RAMFormat|STARTUP.CMD|Sample script file for standard RAM formatting|

##### **12 - 2**

<!-- page: 347 -->
**[SAMPLE PROGRAMS]**
# 12

**(2)** **Sample programs for the Q06CCPU-V(-B)**

Sample programs for the Q06CCPU-V(-B) are installed in
"C:\MELSEC\CCPU\CCPUTOOL\Sample\Vx" (When SW3PVC-CCPU has been
installed in "C:\MELSEC".).
For opening sample programs, refer to the following.

Page 12-5, Section 12.1

**Table 12.2 Registered sample programs**

##### **9** **10** **11** **12** **13** **A** **I**

|Folder name||File name|Description of sample program|
|---|---|---|---|
|GOTtest||GOTtest.c|For connection to GOT|
|MDtest|DevAccess\<br>DevAccessChanC<br>CIEC|DevAccessChanC<br>CIEC.c|For access to the following modules using MELSEC data link functions<br>For the Q06CCPU-V-B, this sample program cannot be used.<br>•A CC-Link IE Controller Network module (own station) controlled by the C<br>Controller module.<br>•CC-Link IE Controller Network modules or programmable controller CPUs on<br>other stations via a CC-Link IE Controller Network module controlled by the C<br>Controller module.|
|MDtest|DevAccess\<br>DevAccessChanC<br>CL|DevAccessChanC<br>CL.c|For access to the following modules using MELSEC data link functions<br>For the Q06CCPU-V-B, this sample program cannot be used.<br>•A CC-Link module (own station) controlled by the C Controller module.<br>•CC-Link modules and programmable controller CPUs on other stations via a CC-<br>Link module controlled by the C Controller module.|
|MDtest|DevAccess\<br>DevAccessChanM<br>NH|DevAccessChanM<br>NH.c|For access to the following modules using MELSEC data link functions<br>For the Q06CCPU-V-B, this sample program cannot be used.<br>•A MELSECNET/H module (host station) controlled by the C Controller module.<br>•MELSECNET/H modules and programmable controller CPUs on other stations<br>via a MELSECNET/H module controlled by the C Controller module.|
|MDtest|DevAccess\<br>DevAccessChanQ<br>BF|DevAccessChanQ<br>BF.c|<br>For access to the following module using MELSEC data link functions<br>For the Q06CCPU-V-B, this sample program cannot be used.<br>•CPU No.1 configuring a multiple CPU system with the C Controller module.|

##### **12 - 3**

<!-- page: 348 -->
**[SAMPLE PROGRAMS]**
# 12

**Table 12.2 Registered sample programs (continued)**

|Folder name||File name|Description of sample program|
|---|---|---|---|
|Others|CCIEField\<br>LocalStation|LocalStation.c|For performing cyclic transmission with the master station in the CC-Link IE Field<br>Network (local station).|
|Others|CCIEField\<br>MasterStation_Loc<br>alStation|MasterStation_Loc<br>alStation.c|For performing cyclic transmission with the local station in the CC-Link IE Field<br>Network (master station).|
|Others|CCIEField\<br>MasterStation_Rem<br>oteIO|MasterStation_Re<br>moteIO.c|For performing cyclic transmission with the intelligent device station in the CC-<br>Link IE Field Network (master station).|
|Others|FTPGet.c||For FTP communication|
|Others|MakeRAMDisk.c||For RAM disk creation|
|Others|QD75Status.c||For 1-shot monitoring of the positioning module status (current feed value, axis<br>error No., and axis warning No.)|
|Others|QPParamSet.c||For automatic transfer of the parameter file created in GX Configurator-QP to a<br>positioning module|
|Others|SntpTimeSet.c||For setting clock data by acquiring the data from the SNTP server computer|
|QBFtest|CFChange|CFChange.c|For unmounting a CompactFlash card when X0 turns on<br>For the Q06CCPU-V-B, this sample program cannot be used.|
|QBFtest|EntryWDTInt|EntryWDTInt.c|For user watchdog timer error interrupt registration|
|QBFtest|MotionLink|MotionLink.c|The linkage with the Motion CPU is used for this sample program.|
|QBFtest|QBFMessage|QBFMessage.c|For sending messages via MELSECNET/H|
|QBFtest|Shutdown|ROMShutdown.c|For shutting down the standard ROM when X0 turns on|
|Script|LoginUserRegist|STARTUP.CMD|Sample script file for login user registration|
|Script|ParamBackUp|STARTUP.CMD|Sample script file for parameter backup|
|Script|ParamRestore|STARTUP.CMD|Sample script file for parameter restoration|
|Script|ROMFormat|STARTUP.CMD|Sample script file for standard ROM formatting|

##### **12 - 4**

Sample programs which cannot be used in the C Controller module contain the
notification message as shown below.

**/**************************************************************************/**
**/*** Sample program ***/**
**/*** When X0 is ON, unmount the CF card. ***/**
**/*** Note) ***/**
**/*** This sample program cannot be used because ***/**
**/*** Q06CCPU-V-B does not support CF card interface. ***/**
**/*** If the following functions are executed, unsupported ***/**
**/*** communications path error (19203 [0x4B03]) will be ***/**
**/*** returned. ***/**

**Figure 12.1 A sample program which cannot be used in the Q06CCPU-V-B**

<!-- page: 349 -->
**[SAMPLE PROGRAMS]**
# 12

###### 12.1 Procedure for Opening Sample Programs

This section describes the procedure for opening sample programs when SW3PVC-CCPU
is installed in "C:\MELSEC".

When installing SW3PVC-CCPU in folders other than "C:\MELSEC", create a new project
with reference to the following procedure. Copying the contents of the sample program to
the source file enables the compiling.

Page 9-9, Section 9.4

**(1)** **Procedure for opening the sample program for the Q12DCCPU-V**

The following windows are those of Wind River Workbench, but the procedure is the
same when CW Workbench is used.

_1_ Start Workbench.

_2_ Select the [File] [Import].

(To the next page)

##### 12.1 Procedure for Opening Sample Programs 12 - 5

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 350 -->
**[SAMPLE PROGRAMS]**
# 12

(From the previous page)

(Completed)

_3_ Select "General" "Existing Projects into Workplace", and

click the Next> button.

_4_ Specify a directory name to "Select root directory" which the
source file of the sample program are stored.
Confirm the sample program in "Projects" is selected, and

click the Finish button.

_5_ Double click the file name of the sample program with
imported project so that the sample program is opened to
use.

##### 12 - 6 12.1 Procedure for Opening Sample Programs

<!-- page: 351 -->
**[SAMPLE PROGRAMS]**
# 12

**(2)** **Procedure for opening the sample program for the Q06CCPU-V(-B)**

_1_ Start Tornado.
When Workspace is opened automatically, perform

procedure of 7 or later.
When Workspace is not opened automatically, perform the
following operations continuously.

_2_ Select the [File] [New Project] from the menu bar.

_3_ Select "Create downloadable application modules for

VxWorks", and click the OK button.

_4_ Enter the "Name", "Location", and "Workspace", and click

the Next> button.

_5_ Select "A toolchain", a setting corresponding to the machine

##### **9** **10** **11** **12** **13** **A** **I**

from a pull down menu shown below, and click the
button.
Q06CCPU-V: SH7750gnule (Little endian)
Q06CCPU-V-B: SH7750gnu (Big endian)

REFERENCE

Next>

(To the next page)

An endian format will be decided by this setting. When other
setting is selected by the endian format, the program does
not operate.

##### 12.1 Procedure for Opening Sample Programs 12 - 7

<!-- page: 352 -->
**[SAMPLE PROGRAMS]**
# 12

(From the previous page)

(To the next page)

_6_ After confirming the setting of "Workspace", "Project", and

"Tool Chain" are correct, click the Finish button.

_7_ Select the "File" "Add Project to Workspace".

_8_ Select the file whose extension is wpi in the same folder of

the sample program, and click the Add button.

_9_ For the Q06CCPU-V, the sample program can be opened
from the project added to Workspace.
For the Q06CCPU-V-B, operate the following procedures.

##### 12 - 8 12.1 Procedure for Opening Sample Programs

<!-- page: 353 -->
**[SAMPLE PROGRAMS]**
# 12

(From the previous page)

(To the next page)

_10_ Open the <<Build>> tab of "Workspace" window.

_11_ Double click the icon ( ) to display the following items.

_12_ Right click "SH7750gnu" and select "Set 'SH7750gnu' as
Active Build" from the menu bar.

##### 12.1 Procedure for Opening Sample Programs 12 - 9

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 354 -->
**[SAMPLE PROGRAMS]**
# 12

(From the previous page)

(Completed)

_13_ The sample program can be opened from the project when
opening the <<Files>> tab of the "Workspace" window.

##### 12 - 10 12.1 Procedure for Opening Sample Programs

<!-- page: 355 -->
**[EVENT NUMBER LIST]**
# 13

#### CHAPTER 13 EVENT NUMBER LIST

Q12DCCPU-V Q06CCPU-V Q06CCPU-V-B

When an event such as an error occurs in the C Controller system, information required to
correct errors such as an event No. is displayed on the Event history tab. When an event
has occurred, check the event No. in the following procedure and take corrective actions.

###### **POINT**

When more than one event occur, take corrective actions for each event in
chronological order.

1) Open the "Detailed event information" screen by double-clicking on a event to

Section 4.3 (3))

**Figure 13.1 Detailed event information screen**

2) When "Application" is shown in the "Event type" field, it indicates that the event
was registered by the user program (QBF_RegistEventLog function). Take
corrective actions determined by user.

3) The following "Event type" indicate that the event has occurred in the C
Controller system.

                          - System (Info.)
                          - System (Warning)
                          - System (Err.)
Check "source" and "event No." on the Detailed event information screen, and
take corrective actions referring to the following table.

**Table 13.1 Source list**

|Source|Data type|Reference<br>page|
|---|---|---|
|MQbfDrv|Bus interface driver (bus part) related|Page 13-2|
|MXwdkDrv|Bus interface driver (system part) related|Page 13-3|
|MUtlIfQbf|Utility communication interface (bus interface part) related|Page 13-3|
|MUtlIfMd|Utility communication interface (MELSEC communication<br>part) related|Page 13-4|
|MUtlIfCom|Utility communication interface (common part) related|Page 13-4|
|MMain|C Controller module main part related|Page 13-5|
|MFDrv|Flash ROM and standard RAM related|Page 13-5|
|MCfDrv|CompactFlash card related|Page 13-7|
|MEtherDrv|Ethernet related|Page 13-8|

##### **13 - 1**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 356 -->
**[EVENT NUMBER LIST]**
# 13

**(1)** **When the source is "MQbfDrv"**

When taking corrective actions of corresponding error code, refer to HELP of C
Controller setting utility.

**Table 13.2 Corrective actions**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|C000011EH|System(Err.)|Failed to allocate memory required for the<br>driver start-up.|Increase the system memory.<br>Reduce the memory usage of other programs.|
|C0000127H|System(Err.)|SYSTEM WDT ERROR occurred.|Take corrective actions for error code 5000.|
|C0000131H|System(Err.)|USER WDT ERROR occurred.|Take corrective actions for error code 5001.|
|C0000201H|System(Err.)|AC/DC DOWN occurred.|Take corrective actions for error code 1500.|
|C0000202H|System(Err.)|CONTROL-BUS.ERR. occurred.|Take corrective actions for error code 1413,<br>1414, 1415, and 1416.|
|C0000204H|System(Err.)|UNIT VERIFY ERR. occurred.|Take corrective actions for error code 2000.|
|C0000206H|System(Err.)|FUSE BREAK OFF occurred.|Take corrective actions for error code 1300.|
|C0000207H|System(Err.)|SP.UNIT DOWN occurred.|Take corrective actions for error code 1401 and<br>1403.|
|C0000208H|System(Err.)|CONTROL-BUS.ERR. occurred.|Take corrective actions for error code 1412.|
|C0000209H|System(Err.)|SP.UNIT LAY ERR. occurred.|Take corrective actions for error code 2100,<br>2103, 2106, 2107, 2108, 2120, 2121, 2122,<br>2124, 2125, 2126, and 2150.|
|C000020AH|System(Err.)|PARAMETER ERROR occurred.|Take corrective actions for error code 3000,<br>3001, 3010, 3012, 3014, 3015, and 3016.|
|C000020BH|System(Err.)|An error occurred during module<br>initialization.<br>(Only the first error is displayed.)|Take corrective actions corresponding to the<br>error code displayed in the event information.|
|C000020EH|System(Err.)|A CPU module built-in battery error<br>occurred.|Take corrective actions for error code 1600.|
|C0000210H|System(Err.)|MULTI CPU DOWN occurred.|Take corrective actions for error code 7000 and<br>7002.|
|C0000211H|System(Err.)|MULTI EXE.ERROR occurred.|Take corrective actions for error code 7010,<br>7011, and 7013.|
|C0000212H|System(Err.)|MULTI CPU ERROR occurred.|Take corrective actions for error code 7020.|
|C0000213H|System(Err.)|SP.PARAMETER ERROR occurred.|Take corrective actions for error code 3300,<br>3301, 3302, and 3303.|
|C0000214H|System(Err.)|LINK PARAMETER ERROR occurred.|Take corrective actions for error code 3100,<br>3101, 3102, 3103, 3104, 3105, and 3107.|
|C0000215H|System(Err.)|I/O INT.ERROR occurred.|Take corrective actions for error code 1310.|
|C0000216H|System(Err.)|MAIN CPU DOWN occurred.|Take corrective actions for error code 1000 and<br>1009.|
|C0000217H|System(Err.)|A momentary stop occurred.|Take corrective actions for error code 1500.|
|C0000218H|System(Err.)|LINK REFRESH TIME OVER occurred.|Take corrective actions for error code 5012.|
|C0000219H|System(Err.)|SINGLE PS.DOWN occurred.|Take corrective actions for error code 1510.|
|C000021AH|System(Err.)|SINGLE PS.ERROR occurred.|Take corrective actions for error code 1520.|
|C000021BH|System(Err.)|MULTI-C.BUS.ERR. occurred.|Take corrective actions for error code 1430,<br>1431, 1432, 1433, 1434, 1435, 1436, 1437,<br>and 1439.|
|C000021CH|System(Err.)|CPU LAY ERROR occurred.|Take corrective actions for error code 7036.|

##### **13 - 2**

<!-- page: 357 -->
**[EVENT NUMBER LIST]**
# 13

**(2)** **When the source is "MXwdkDrv"**

**Table 13.3 Corrective action**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|40000000H|System(Info.)|The clock data of the C Controller module<br>have been set.<br>This event occurs when:<br>•Clock data was set by executing the<br>QBF_SetTime function.<br>•Clock data was set by C Controller setting<br>utility.<br>•Clock data was set by peripheral devices<br>such as GOT and MX Component.||
|C0000001H|System(Err.)|An exceptional error occurred.|Reexamine the user program by checking the<br>event detail information (such as error details,<br>task names, and program counters). Check the<br>operation methods of Workbench or Tornado<br>as well.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|40000002H|System(info.)|The clock data were corrected by the clock<br>synchronization function.<br>This event is registered when a clock data<br>difference from a CPU No. 1 is detected after<br>enabling the Clock synchronization function.||

**(3)** **When source is "MUtlIfQbf"**

**Table 13.4 Corrective action**

##### **9** **10** **11** **12** **13** **A** **I**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|C0000000H|System(Err.)|An illegal packet error occurred.|Check the port No. used and change it if<br>necessary.<br>Change the IP address.|
|C0000001H|System(Err.)|An instruction error occurred.|Check the utility and the C Controller module<br>versions.|
|C0000002H|System(Err.)|A socket generation error occurred.|Restart the C Controller module.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000003H|System(Err.)|A port acquisition error occurred.|Check the port No. used.<br>Check for overlap between the C Controller<br>module ports.|
|C0000004H|System(Err.)|A bind error occurred.|Restart the C Controller module.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|

##### **13 - 3**

<!-- page: 358 -->
**[EVENT NUMBER LIST]**
# 13

**(4)** **When source is "MUtlIfMd"**

**Table 13.5 Corrective action**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|C0000000H|System(Err.)|An illegal packet error occurred.|Check the port No. used and change it if<br>necessary.<br>Change the IP address.|
|C0000001H|System(Err.)|An instruction error occurred.|Check the utility and C Controller module<br>versions.|
|C0000002H|System(Err.)|A socket generation error occurred.|Restart the C Controller module.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.<br>A port acquisition error occurred.|
|C0000003H|System(Err.)|A port acquisition error occurred.|Check the port No. used.<br>Check for overlap between the C Controller<br>module ports.|
|C0000004H|System(Err.)|A bind error occurred.|Restart the C Controller module.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|

**(5)** **When the source is "MUtlIfCom"**

**Table 13.6 Corrective action**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|C0000000H|System(Err.)|An illegal packet error occurred.|Check the port No. used and change it if<br>necessary.<br>Change the IP address.|
|C0000001H|System(Err.)|An instruction error occurred.|Check the utility and C Controller module<br>versions.|
|C0000002H|System(Err.)|A socket generation error occurred.|Restart the C Controller module.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000003H|System(Err.)|A port acquisition error occurred.|Check the port No. used.<br>Check for overlap between the C Controller<br>module ports.|
|C0000004H|System(Err.)|A bind error occurred.|Restart the C Controller module.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|

##### **13 - 4**

<!-- page: 359 -->
**[EVENT NUMBER LIST]**
# 13

**(6)** **When the source is "MMain"**

When taking corrective actions for an error code, refer to HELP of C Controller setting
utility.

**Table 13.7 Corrective action**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|C0000110H|System(Err.)|A script execution error occurred.|A system error in the C Controller module is<br>possible.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000111H|System(Err.)|•One of commands (lines) in the script file<br>has more than 129 characters.<br>•The command in the script file cannot be<br>executed.<br>(An error exists in the syntax, or the<br>command does not exist.)<br>(A stop error occurs in the C Controller<br>module [CPU error code 2502] and the<br>module stops execution of the script<br>command.)|Take corrective actions for error code 2502.|
|C0000330H|System(Err.)|Failed to access LAN.|The parameter file (IP address setting area)<br>does not exist. Using the C Controller setting<br>utility, set the IP address or write the<br>parameters.<br>A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|

**(7)** **When the source is "MFDrv"**

When taking corrective actions for an error code, refer to HELP of C Controller setting
utility.

**Table 13.8 Corrective action**

##### **9** **10** **11** **12** **13** **A** **I**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|80000000H|System(Warning)|•Q12DCCPU-V<br>The standard ROM drive was illegally<br>accessed.<br>•Q06CCPU-V(-B)<br>The number of standard ROM drive "/ROM"<br>deletions exceeded 100 thousand times.|•Q12DCCPU-V<br>It might be a breakdown of the C Controller<br>module.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.<br>•Q06CCPU-V(-B)<br>Change the writing media from the standard<br>ROM drive to the CompactFlash card "/CF", or<br>replace the C Controller module.|
|C0000400H|System(Err.)|A standard ROM drive "/ROM" format error<br>occurred.|Reformat the standard ROM drive "/ROM".|
|C0000401H|System(Err.)|Usage of the battery backup RAM exceeded<br>the capacity|<br>A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|

##### **13 - 5**

<!-- page: 360 -->
**[EVENT NUMBER LIST]**
# 13

**Table 13.8 Corrective action (continued)**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|80000406H|System(Warning)|A timeout occurred during writing to file in the<br>standard ROM drive "/ROM".|Write the file again if the file was not written<br>correctly.<br>If this event occurs frequently, reexamine the<br>user program (processing, task priority, etc.)<br>that runs on the C Controller module.|
|C0000408H|System(Err.)|A battery backup RAM error was detected.|Check if an interrupt ruotine (interrupt program)<br>is writing data into the same SRAM area.<br>If the error persists, a system error in the C<br>Controller module is probable. Please consult<br>your local Mitsubishi service center or<br>representative, explaining the details of the<br>problem.|
|C0000409H|System(Err.)|An internal ROM ("/ROM","/SYSTEMROM")<br>error was detected.|A system error in the C Controller module is<br>probable. Please consult your local Mitsubishi<br>service center or representative, explaining the<br>details of the problem.|
|C000040AH|System(Err.)|MAIN CPU DOWN occurred.|It refers to the Error Code 1000.|
|C0000410H|System(Err.)|A standard RAM drive "/RAM" format error<br>occurred.|Reformat the standard RAM drive "/RAM".<br>When this event is generated even if it formats<br>it again, it might be a breakdown of the C<br>Controller module. Please consult your local<br>Mitsubishi service center or representative,<br>explaining the details of the problem.|
|C0000416H|System(Err.)|A standard RAM drive "/RAM" error was<br>detected.|It refers to the Error Code 1106.|
|C0000417H|System(Err.)|RAM ERROR occurred.|It refers to the Error Code 1106.|

##### **13 - 6**

<!-- page: 361 -->
**[EVENT NUMBER LIST]**
# 13

**(8)** **When the source is "MCfDrv"**

**Table 13.9 Corrective action**

##### **9** **10** **11** **12** **13** **A** **I**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|C0000480H|System(Err.)|The CompactFlash card is not responding.|The CompactFlash Card is pulled out once,<br>and it inserts it again.<br>Replace the CompactFlash card.|
|C0000481H|System(Err.)|An error occurred while obtaining the<br>CompactFlash card drive information.|The CompactFlash Card is pulled out once,<br>and it inserts it again.<br>Replace the CompactFlash card.|
|C0000482H|System(Err.)|An error occurred while reading master boot<br>record (MBR).|The CompactFlash Card is pulled out once,<br>and it inserts it again.<br>Reformat the CompactFlash card on a<br>personal computer, etc.<br>Replace the CompactFlash card.|
|C0000483H|System(Err.)|The master boot record (MBR) cannot be<br>recognized in this format.|Reformat the CompactFlash card on a<br>personal computer, etc.<br>Replace the CompactFlash card.|
|C0000490H|System(Err.)|A resource shortage error occurred.|Check the utilization of the memory, provide a<br>free space, and execute again.|
|C0000491H|System(Err.)|A CF driver initialization error occurred.|A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000492H|System(Err.)|A device name registration error occurred.|A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000493H|System(Err.)|A block No. error occurred.|A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|

##### **13 - 7**

<!-- page: 362 -->
**[EVENT NUMBER LIST]**
# 13

**(9)** **When the source is "MEtherDrv"**

**Table 13.10 Corrective action**

|Event No.|Event type|Event|Corrective action|
|---|---|---|---|
|C0000200H|System(Err.)|An initialization parameter error occurred.|A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000201H|System(Err.)|A resource shortage error occurred.|A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000202H|System(Err.)|An END or MIB-II structure initialization error<br>occurred.|A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000203H|System(Err.)|An interrupt registration error occurred.|A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|
|C0000210H|System(Err.)|An MII clock stop was detected.|A system error in the C Controller is possible<br>cause.<br>Please consult your local Mitsubishi service<br>center or representative, explaining the details<br>of the problem.|

##### **13 - 8**

<!-- page: 363 -->
**APPENDICES**

#### APPENDICES

###### Appendix 1 VxWorks Component List

This section describes the components implemented in the C Controller module and how
to check information of the components.

**(1)** **VxWorks component list**

(a) For the Q12DCCPU-V

The following list shows the components implemented in the C Controller module.

**Table APPX.1 VxWorks component list**

|Component|Macro|
|---|---|
|Address Space Allocator Show Routines|INCLUDE_ADR_SPACE_SHOW|
|address space shell commands|INCLUDE_ADR_SPACE_SHELL_CMD|
|ANSI assert|INCLUDE_ANSI_ASSERT|
|ANSI ctype|INCLUDE_ANSI_CTYPE|
|ANSI errno to erro string conversion function|INCLUDE_ANSI_STRERROR|
|ANSI locale|INCLUDE_ANSI_LOCALE|
|ANSI math|INCLUDE_ANSI_MATH|
|ANSI stdio|INCLUDE_ANSI_STDIO|
|ANSI stdio extensions|INCLUDE_ANSI_STDIO_EXTRA|
|ANSI stdlib|INCLUDE_ANSI_STDLIB|
|ANSI string|INCLUDE_ANSI_STRING|
|ANSI string duplication function|INCLUDE_ANSI_STRDUP|
|ANSI time|INCLUDE_ANSI_TIME|
|application initialization|INCLUDE_USER_APPL|
|arpLib|INCLUDE_ARP_API|
|Attach END to IPv4<br>|INCLUDE_IPATTACH<br>|
|AUX clock|INCLUDE_AUX_CLK|
|basic memory allocator|INCLUDE_MEM_MGR_BASIC|
|basic MMU|INCLUDE_MMU_BASIC|
|basic network support|INCLUDE_NETWORK|
|Basic PPP Components*1|INCLUDE_BASIC_PPP|
|binary semaphore creation routine|INCLUDE_SEM_BINARY_CREATE|
|binary semaphores|INCLUDE_SEM_BINARY|
|Boot parameter process|INCLUDE_NET_BOOT|
|BPF Support|INCLUDE_BPF|
|BSD socket support|INCLUDE_BSD_SOCKET|
|BSP Memory Configuration|INCLUDE_MEMORY_CONFIG|
|buffer manager|INCLUDE_BUF_MGR|
|built-in symbol table|INCLUDE_STANDALONE_SYM_TBL|
|c line interpreter|INCLUDE_SHELL_INTERP_C|
|C++ symbol demangler|INCLUDE_CPLUS_DEMANGLER|
|C++ compiler support routines|INCLUDE_CPLUS_LANG|
|C++ core runtime|INCLUDE_CPLUS|
|C++ iostream and other standard library facilities|INCLUDE_CPLUS_IOSTREAM|

                      - 1 The following C Controller module cannot be used.

                      - The Q12DCCPU-V with the serial No. (first five digits) "12041" or higher.
(To the next page)

_Appendix 1 VxWorks Component List_
##### **[APPX][ - 1]**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 364 -->
**APPENDICES**

**Table APPX.1 VxWorks component list (continued)**

|Component|Macro|
|---|---|
|cache support|INCLUDE_CACHE_SUPPORT|
|command line interpreter|INCLUDE_SHELL_INTERP_CMD|
|coprocessor|INCLUDE_COPROCESSOR|
|coprocessor show routine|INCLUDE_COPROCESSOR_SHOW|
|Core NFS client|INCLUDE_CORE_NFS_CLIENT|
|counting semaphore creation routine|INCLUDE_SEM_COUNTING_CREATE|
|counting semaphores|INCLUDE_SEM_COUNTING|
|Create Basic PPP Framework*1|INCLUDE_PPP_FRAMEWORK|
|debug shell commands|INCLUDE_DEBUG_SHELL_CMD|
|debugging facilities|INCLUDE_DEBUG|
|Device Manager|INCLUDE_DEVICE_MANAGER|
|DHCP client show routines|INCLUDE_DHCPC_SHOW|
|DHCP client timestamp setup|INCLUDE_DHCPC_LEASE_GET|
|DHCP Core files|INCLUDE_DHCP_CORE|
|DHCPv4 boot-time client|INCLUDE_DHCPC_BOOT|
|DHCPv4 client common library|INCLUDE_DHCPC_SHARE|
|DHCPv4 Client Lease Verification/Assignment|INCLUDE_DHCPC_LEASE_TEST|
|DHCPv4 client timestamp storage|INCLUDE_DHCPC_LEASE_SAVE|
|DHCPv4 runtime client|INCLUDE_DHCPC|
|DNS resolver|INCLUDE_DNS_RESOLVER|
|DNS resolver debug output|INCLUDE_DNS_RESOLVER_DEBUG|
|DOS File System Consistency Checker|INCLUDE_DOSFS_CHKDSK|
|DOS File System FAT12/16/32 Handler|INCLUDE_DOSFS_FAT|
|DOS File System Old Directory Format Handler|INCLUDE_DOSFS_DIR_FIXED|
|DOS File System VFAT Directory Handler|INCLUDE_DOSFS_DIR_VFAT|
|DOS File System Volume Fomatter Module|INCLUDE_DOSFS_FMT|
|DOS filesystem backward-compatibility|INCLUDE_DOSFS|
|dosfs File System Main Module (dosFs2)|INCLUDE_DOSFS_MAIN|
|doubly linked lists|INCLUDE_DLL|
|ED&R shell commands|INCLUDE_EDR_SHELL_CMD|
|ED&R show routines|INCLUDE_EDR_SHOW|
|enable caches|INCLUDE_CACHE_ENABLE|
|enable guard pages for kernel task stacks|INCLUDE_PROTECT_TASK_STACK|
|enable non-executable kernel task stacks|INCLUDE_TASK_STACK_NO_EXEC|
|END driver polled statistics support|INCLUDE_END_POLLED_STATS|
|END interface support|INCLUDE_END|
|error status table|INCLUDE_STAT_SYM_TBL|
|Ethernet interface support|INCLUDE_ETHERNET|
|Event Reporting Framework|INCLUDE_ERF|
|exception handling|INCLUDE_EXC_HANDLING|
|exception show routines|INCLUDE_EXC_SHOW|
|exception task|INCLUDE_EXC_TASK|
|Extended Block Device|INCLUDE_XBD|
|extended object library|INCLUDE_OBJ_OPEN|
|File System and Disk Utilities|INCLUDE_DISK_UTIL|
|File System Event Utilities|INCLUDE_FS_EVNET_UTIL|
|File System Monitor|INCLUDE_FS_MONITOR|
|file system shell commands|INCLUDE_DISK_UTIL_SHELL_CMD|
|file upload path initialization|INCLUDE_WVUPLOAD_FILE|

                      - 1 The following C Controller module cannot be used.

                     - The Q12DCCPU-V with the serial No. (first five digits) "12041" or higher.
(To the next page)

##### APPX - 2 Appendix 1 VxWorks Component List

<!-- page: 365 -->
**APPENDICES**

**Table APPX.1 VxWorks component list (continued)**

|Component|Macro|
|---|---|
|floating point show routine|INCLUDE_WH_FP_SHOW|
|formatted IO|INCLUDE_FORMATTED_IO|
|formatted output routines|INCLUDE_FORMATTED_OUT_BASIC|
|fpp formatting for printf|INCLUDE_FLOATING_POINT|
|FTP client|INCLUDE_FTP|
|full featured memory allocator|INCLUDE_MEM_MGR_FULL|
|General BSP macros|INCLUDE_BSP_MACROS|
|get name info|INCLUDE_GETNAMEINFO|
|get serv by name|INCLUDE_GETSERVBYNAME|
|GNU compiler support routines<br>|INCLUDE_GNU_INTRINSICS<br>|
|GTF support|INCLUDE_GTF|
|gtf_timer_start|INCLUDE_GTF_TIMER_START|
|handle show routines|INCLUDE_HANDLE_SHOW|
|hardware fpp support|INCLUDE_HW_FP|
|hash library|INCLUDE_HASH|
|high resolution timestamping|INCLUDE_TIMESTAMP|
|Highly Reliable File System|INCLUDE_HRFS|
|host table|INCLUDE_HOST_TBL|
|Host/target breakpoint synchronization|INCLUDE_WDB_BP_SYNC|
|host/target modules and symbols synchronization|INCLUDE_WDB_MDL_SYM_SYNC|
|ICMP show routines*1|INCLUDE_ICMP_SHOW|
|ICMP v4|INCLUDE_ICMPV4|
|IF|INCLUDE_IF|
|ifIndex Initialization|INCLUDE_IFINDEX|
|IGMP v2/v3|INCLUDE_IGMP|
|Include Protocol Framework*1|INCLUDE_PROTOCOL_FRAMEWORK|
|inetLib|INCLUDE_INETLIB|
|initialize system symbol table|INCLUDE_SYM_TBL_INIT|
|IO system|INCLUDE_IO_SYSTEM|
|IP v4|INCLUDE_IPV4|
|IPv4 interface address library|INCLUDE_IFLIB|
|Job Queue support|INCLUDE_JOB_QUEUE|
|job task|INCLUDE_JOB_TASK|
|kernel|INCLUDE_KERNEL|
|link BufPool|INCLUDE_LINKBUFPOOL|
|linked list library|INCLUDE_LSTLIB|
|logical set library|INCLUDE_SET|
|loopback interface support|INCLUDE_LOOPBACK|
|mapped files shell commands|INCLUDE_MAPPED_FILES_SHOW_SHELL_CMD|
|md5|INCLUDE_NET_MD5|
|memory allocator info routines|INCLUDE_MEM_MGR_INFO|
|memory show routine|INCLUDE_MEM_SHOW|
|message logging|INCLUDE_LOGGING|
|message queue creation and deletion library|INCLUDE_MESSAGE_Q_CREATE_DELETE|
|message queue info routines|INCLUDE_MESSAGE_Q_INFO|
|message queue show routine<br>|INCLUDE_MSG_Q_SHOW<br>|
|message queues|INCLUDE_MESSAGE_Q|
|MIB2 ICMP Management APIs|INCLUDE_MIB2_ICMP|
|MIB2 IF Counter Instrumentation|INCLUDE_MIB2_IF|

                      - 1 The following C Controller module cannot be used.

                     - The Q12DCCPU-V with the serial No. (first five digits) "12041" or higher.
(To the next page)

_Appendix 1 VxWorks Component List_
##### **[APPX][ - 3]**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 366 -->
**APPENDICES**

**Table APPX.1 VxWorks component list (continued)**

|Component|Macro|
|---|---|
|MIB2 TCP Management APIs|INCLUDE_MIB2_TCP|
|MIB2 UDP Management APIs|INCLUDE_MIB2_UDP|
|MMU global map|INCLUDE_MMU_GLOBAL_MAP|
|module manager|INCLUDE_MODULE_MANAGER|
|mutex semaphore creation routine|INCLUDE_SEM_MUTEX_CREATE|
|mutex semaphores|INCLUDE_SEM_MUTEX|
|MUX support|INCLUDE_MUX|
|netBufLib|INCLUDE_NETBUFLIB|
|netBufPool|INCLUDE_NETBUFPOOL|
|NetDrv for remote IO|INCLUDE_NET_DRV|
|netstat|INCLUDE_NETSTAT|
|netstat for IPv4|INCLUDE_NETSTAT_IPV4|
|network boot device configuration|INCLUDE_NET_BOOT_CONFIG|
|Network Daemon Support|INCLUDE_NET_DAEMON|
|network device netmask setup|INCLUDE_NETMASK_GET|
|Network function binding|INCLUDE_NET_FUNCBIND|
|network init|INCLUDE_NET_INIT|
|Network interface show routines|INCLUDE_NET_IF_SHOW|
|network remote I/O access|INCLUDE_NET_REM_IO|
|Network route show routines|INCLUDE_NET_ROUTE_SHOW|
|Network route show snprintf buffering|INCLUDE_NET_ROUTE_SHOW_SNPRINTF|
|Network Stack Memory Pool Configuration|INCLUDE_NET_POOL|
|NETWORK SYSCTL|INCLUDE_NET_SYSCTL|
|NFS client All|INCLUDE_NFS_CLIENT_ALL|
|NFS server|INCLUDE_CORE_NFS_SERVER|
|NFS server All|INCLUDE_NFS_SERVER_ALL|
|NFS server V2|INCLUDE_NFS2_SERVER|
|NFS server V3|INCLUDE_NFS3_SERVER|
|NFS v2 client|INCLUDE_NFS2_CLIENT|
|NFS v3 client|INCLUDE_NFS3_CLIENT|
|non-blocking message logging|INCLUDE_NBIO_LOG|
|object management|INCLUDE_OBJ_LIB|
|object management ownership|INCLUDE_OBJ_OWNERSHIP|
|old route|INCLUDE_OLDROUTE|
|persistent error log|INCLUDE_EDR_ERRLOG|
|persistent memory|INCLUDE_EDR_PM|
|PING client|INCLUDE_PING|
|pipes|INCLUDE_PIPES|
|pool allocation library|INCLUDE_POOL|
|POSIX advisory file locking|INCLUDE_POSIX_ADVISORY_FILE_LOCKING|
|POSIX AIO driver|INCLUDE_POSIX_AIO_SYSDRV|
|POSIX asynchronous IO|INCLUDE_POSIX_AIO|
|POSIX clocks|INCLUDE_POSIX_CLOCKS|
|POSIX directory utilities|INCLUDE_POSIX_DIRLIB|
|POSIX ftruncate|INCLUDE_POSIX_FTRUNC|
|POSIX Memory Mapped Files for RTPs|INCLUDE_POSIX_MAPPED_FILES|
|POSIX message queue show routine|INCLUDE_POSIX_MQ_SHOW|
|POSIX message queues|INCLUDE_POSIX_MQ|
|POSIX mman|<br>INCLUDE_POSIX_MEM|

##### APPX - 4 Appendix 1 VxWorks Component List

<!-- page: 367 -->
**APPENDICES**

**Table APPX.1 VxWorks component list (continued)**

|Component|Macro|
|---|---|
|POSIX process scheduling|INCLUDE_POSIX_SCHED|
|POSIX PSE52 support for RTPs|INCLUDE_RTP_POSIX_PSE52|
|POSIX scheduling policies SCHED_FIFO/SCHED_RR/<br>SCHED_OTHER support in RTPs|INCLUDE_PX_SCHED_DEF_PLICIES|
|POSIX semaphore|INCLUDE_POSIX_SEM|
|POSIX semaphore show routine|INCLUDE_POSIX_SEM_SHOW|
|POSIX Shared Memory Objects|INCLUDE_POSIX_SHM|
|POSIX signal|INCLUDE_POSIX_SIGNALS|
|POSIX thread CPU-time clock|INCLUDE_POSIX_THREAD_CPUTIME|
|POSIX thread scheduler in RTPs|INCLUDE_POSIX_PTHREAD_SCHEDULER|
|POSIX threads|INCLUDE_POSIX_PTHREADS|
|POSIX timers|INCLUDE_POSIX_TIMERS|
|process shell commands|INCLUDE_RTP_SHELL_CMD|
|process show shell commands|INCLUDE_RTP_SHOW_SHELL_CMD|
|Pseudo terminal driver|INCLUDE_PTYDRV|
|public hostname setup|INCLUDE_NET_HOST_SETUP|
|RAM Disk|INCLUDE_RAM_DISK|
|RAM disk driver|INCLUDE_RAMDRV|
|random|INCLUDE_KERN_RANDOM|
|raw filesystem|INCLUDE_RAWFS|
|RAW v4|INCLUDE_RAWV4|
|rBuff library|INCLUDE_RBUFF|
|read the bootline|INCLUDE_BOOT_LINE_INIT|
|Remote Command|INCLUDE_REMLIB|
|Reverse ARP client|INCLUDE_RARP|
|ring buffers|INCLUDE_RING_BUF|
|route|INCLUDE_ROUTE|
|route_storage|INCLUDE_ROUTE_STORAGE|
|Routing Socket|INCLUDE_ROUTING_SOCKET|
|RPC|INCLUDE_RPC|
|RTP|INCLUDE_RTP|
|RTP Hook Support|INCLUDE_RTP_HOOKS|
|RTP Show|INCLUDE_RTP_SHOW|
|RTP Startup Facility: User-defined code|INCLUDE_RTP_APPL_USER|
|run static initializers|INCLUDE_CTORS_DTORS|
|select|INCLUDE_SELECT|
|semaphore deletion routines|INCLUDE_SEM_DELETE|
|semaphore info routines|INCLUDE_SEM_INFO|
|semaphore show routine|INCLUDE_SEM_SHOW|
|SH-4A 32-Bit Address Extended Mode|INCLUDE_SH4A_EXTENDED_32BIT_SUPPORT|
|shared data region support in RTPs or kernel|INCLUDE_SHARED_DATA|
|Shared Data Show|INCLUDE_SHARE_DATA_SHOW|
|shared data show shell commands|INCLUDE_SHARED_DATA_SHOW_SHELL_CMD|
|shared library commands|INCLUDE_SHL_SHELL_CMD|
|Shared Library Show|INCLUDE_SHL_SHOW|
|shared library support in RTPs|INCLUDE_SHL|
|shell banner|INCLUDE_SHELL_BANNER|
|Show routines for memory mapped objects|INCLUDE_MAPPED_FILES_SHOW|
|sigevent notification library|<br>INCLUDE_SIGEVENT|

_Appendix 1 VxWorks Component List_
##### **[APPX][ - 5]**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 368 -->
**APPENDICES**

**Table APPX.1 VxWorks component list (continued)**

|Component|Macro|
|---|---|
|signals|INCLUDE_SIGNALS|
|SIO|INCLUDE_SIO|
|SNTP client|INCLUDE_SNTPC|
|Socket API|INCLUDE_SOCKLIB|
|Socket API System Call support|INCLUDE_SC_SOCKLIB|
|spy|INCLUDE_SPY|
|Stack/Application Logging Utility|INCLUDE_APPL_LOG_UTIL|
|stdio|INCLUDE_STDIO|
|stricmp|INCLUDE_STRICMP|
|strnicmp|INCLUDE_STRNICMP|
|Support for reboot hooks|INCLUDE_REBOOT_HOOKS|
|symbol shell commands|INCLUDE_SYM_SHELL_CMD|
|symbol table show routine|INCLUDE_SYM_TBL_SHOW|
|SYSCTL|INCLUDE_SYSCTL|
|SYSCTL CLI|INCLUDE_SYSCTL_CLI|
|sysctl System Call|INCLUDE_SC_SYSCTL|
|System Call Hook Support|INCLUDE_SYSCALL_HOOKS|
|System clock|INCLUDE_SYSCLK_INIT|
|system debug flag|INCLUDE_EDR_SYSDBG_FLAG|
|System Viewer class instrumentation|INCLUDE_WINDVIEW_CLASS|
|System Viewer library|INCLUDE_WINDVIEW|
|system-defined timestamping|INCLUDE_SYS_TIMESTAMP|
|target loader|INCLUDE_LOADER|
|target loader shell command|INCLUDE_MODULE_SHELL_CMD|
|target symbol table|INCLUDE_SYM_TBL|
|target unloader|INCLUDE_UNLOADER|
|target-resident kernel shell|INCLUDE_SHELL|
|task hook show routine|INCLUDE_TASK_HOOKS_SHOW|
|task hooks|INCLUDE_TASK_HOOKS|
|task shell commands|INCLUDE_TASK_SHELL_CMD|
|task show routine|INCLUDE_TASK_SHOW|
|task variables|INCLUDE_TASK_VARS|
|TCP v4|INCLUDE_TCPV4|
|Telnet server|INCLUDE_TELNET|
|TELNET/FTP password protection|INCLUDE_SECURITY|
|terminal driver|INCLUDE_TTY_DEV|
|terminal driver support|INCLUDE_TYLIB|
|TFTP client|INCLUDE_TFTP_CLIENT|
|timex|INCLUDE_TIMEX|
|TSFS upload path initialization|INCLUDE_WVUPLOAD_TSFSSOCK|
|UDP v4|INCLUDE_UDPV4|
|uipc_domain|INCLUDE_DOMAIN_INIT|
|unix compatible environment variables|INCLUDE_ENV_VARS|
|unloader shell command|INCLUDE_UNLOADER_SHELL_CMD|
|vi-like editing mode|INCLUDE_SHELL_VI_MODE|
|VIO driver|INCLUDE_WDB_VIO|
|virtual memory show shell commands|INCLUDE_VM_SHOW_SHELL_CMD|
|Virtual Root File Sytem|INCLUDE_VRFS|
|VM library show routine|<br>INCLUDE_VM_SHOW|

##### APPX - 6 Appendix 1 VxWorks Component List

<!-- page: 369 -->
**APPENDICES**

**Table APPX.1 VxWorks component list (continued)**

##### **9** **10** **11** **12** **13** **A** **I**

|Component|Macro|
|---|---|
|VxWorks events|INCLUDE_VXEVENTS|
|watchdog timers|INCLUDE_WATCHDOGS|
|watchdog timers creation and deletion library|INCLUDE_WATCHDOGS_CREATE_DELETE|
|WDB agent|INCLUDE_WDB|
|WDB banner|INCLUDE_WDB_BANNER|
|WDB breakpoints|INCLUDE_WDB_BP|
|WDB call functions|INCLUDE_WDB_FUNC_CALL|
|WDB callouts|INCLUDE_WDB_DIRECT_CALL|
|WDB eventpoints|INCLUDE_WDB_EVENTPOINTS|
|WDB events<br>|INCLUDE_WDB_EVENTS<br>|
|WDB exception notification|INCLUDE_WDB_EXC_NOTIFY|
|WDB gopher|INCLUDE_WDB_GOPHER|
|WDB memory access|INCLUDE_WDB_MEM|
|WDB network connection|INCLUDE_WDB_COMM_NETWORK|
|WDB post kernel initialization|INCLUDE_WDB_POST_KERNEL_INIT|
|WDB register access|INCLUDE_WDB_REG|
|WDB RTP breakpoints|INCLUDE_WDB_RTP_BP|
|WDB RTP control support|INCLUDE_WDB_RTP_CONTROL|
|WDB RTP support|INCLUDE_WDB_RTP|
|WDB target server file system|INCLUDE_WDB_TSFS|
|WDB task breakpoints|INCLUDE_WDB_TASK_BP|
|WDB task creation|INCLUDE_WDB_START_NOTIFY|
|WDB task debugging|INCLUDE_WDB_TASK|
|WDB task exit notification|INCLUDE_WDB_EXIT_NOTIFY|
|WDB task hooks|INCLUDE_WDB_TASK_HOOKS|
|WDB task registers|INCLUDE_WDB_TASK_REG|
|WDB tasks|INCLUDE_WDB_CTXT|
|WDB user event|INCLUDE_WDB_USER_EVENT|
|WDB virtual I/O library|INCLUDE_WDB_VIO_LIB|
|XBD Block Device|INCLUDE_XBD_BLK_DEV|
|XBD Disk Partition Handler|INCLUDE_XBD_PART_LIB|
|XBD Ram Drive|INCLUDE_XBD_RAMDRV|
|XDR|INCLUDE_XDR|

_Appendix 1 VxWorks Component List_
##### **[APPX][ - 7]**

<!-- page: 370 -->
**APPENDICES**

(b) For the Q06CCPU-V(-B)

The following list shows the components implemented in the C Controller module.

**Table APPX.2 VxWorks component list**

|Component|Macro|
|---|---|
|ANSI assert|INCLUDE_ANSI_ASSERT|
|ANSI ctype|INCLUDE_ANSI_CTYPE|
|ANSI locale|INCLUDE_ANSI_LOCALE|
|ANSI math|INCLUDE_ANSI_MATH|
|ANSI stdio|INCLUDE_ANSI_STDIO|
|ANSI stdio extensions|INCLUDE_ANSI_STDIO_EXTRA|
|ANSI stdlib|INCLUDE_ANSI_STDLIB|
|ANSI string|INCLUDE_ANSI_STRING|
|ANSI time|INCLUDE_ANSI_TIME|
|API to ARP tables|INCLUDE_ARP_API|
|application initialization|INCLUDE_USER_APPL|
|basic C++ iostreams|INCLUDE_CPLUS_IOSTREAMS|
|basic network support|INCLUDE_NETWORK|
|binary semaphores|INCLUDE_SEM_BINARY|
|BOOT protocol client library|INCLUDE_BOOTP|
|BSD 4.4 TCPv4|INCLUDE_TCP|
|BSD 4.4. UDPv4|INCLUDE_UDP|
|BSD SOCKET|INCLUDE_BSD_SOCKET|
|BSP hardware initialization|INCLUDE_SYSHW_INIT|
|BSP Memory Configuration|INCLUDE_MEMORY_CONFIG|
|buffer manager|INCLUDE_BUF_MGR|
|built-in symbol table|INCLUDE_STANDALONE_SYM_TBL|
|C++ runtime support|INCLUDE_CPLUS|
|C++ standard template library|INCLUDE_CPLUS_STL|
|C++ string i/o|INCLUDE_CPLUS_STRING_IO|
|C++ string type|INCLUDE_CPLUS_STRING|
|C++ symbol demangler|INCLUDE_CPLUS_DEMANGLER|
|cache support|INCLUDE_CACHE_SUPPORT|
|CBIO (Cached Block I/O) Support, cbioLib|INCLUDE_CBIO|
|configure the network boot device|INCLUDE_NETDEV_CONFIG|
|counting semaphores|INCLUDE_SEM_COUNTING|
|DHCP client timestamp removal|INCLUDE_DHCPC_LEASE_CLEAN|
|Disk Cache Handler|INCLUDE_DISK_CACHE|
|Disk Partition Handler|INCLUDE_DISK_PART|
|DNS resolver|INCLUDE_DNS_RESOLVER|
|DOS File System Consistency Checker|INCLUDE_DOSFS_CHKDSK|
|DOS File System FAT12/16/32 Handler|INCLUDE_DOSFS_FAT|
|DOS File System Old Directory Format Handler|INCLUDE_DOSFS_DIR_FIXED|
|DOS File System VFAT Directory Handler|INCLUDE_DOSFS_DIR_VFAT|
|DOS File System Volume Formatter|INCLUDE_DOSFS_FMT|
|DOSFS2 File System Primary Module|INCLUDE_DOSFS_MAIN|
|doubly linked lists|<br>INCLUDE_DLL|

##### APPX - 8 Appendix 1 VxWorks Component List

<!-- page: 371 -->
**APPENDICES**

**Table APPX.2 VxWorks component list (continued)**

|Component|Macro|
|---|---|
|enable caches|INCLUDE_CACHE_ENABLE|
|END attach interface|INCLUDE_END_BOOT|
|END interface support|INCLUDE_END|
|environment variables|INCLUDE_ENV_VARS|
|exception handling|INCLUDE_EXC_HANDLING|
|exception task|INCLUDE_EXC_TASK|
|file upload path initialization|INCLUDE_WVUPLOAD_FILE|
|floating point show routine|INCLUDE_HW_FP_SHOW|
|formatted IO|INCLUDE_FORMATTED_IO|
|fpp formatting for printf<br>|INCLUDE_FLOATING_POINT<br>|
|full C++ iostreams|INCLUDE_CPLUS_IOSTREAMS_FULL|
|full featured memory allocator|INCLUDE_MEM_MGR_FULL|
|hardware fpp support|INCLUDE_HW_FP|
|hash library|INCLUDE_HASH|
|HOST TBL|INCLUDE_HOST_TBL|
|ICMP show routines*1|INCLUDE_ICMP_SHOW|
|ICMPv4|INCLUDE_ICMP|
|IGMPv4|INCLUDE_IGMP|
|initialize network at boot time|INCLUDE_NET_INIT|
|initialize symbol table|INCLUDE_SYM_TBL_INIT|
|IO system|INCLUDE_IO_SYSTEM|
|IPv4|INCLUDE_IP|
|kernel|INCLUDE_KERNEL|
|loopback driver|INCLUDE_LOOPBACK|
|message logging|INCLUDE_LOGGING|
|message queue show routine|INCLUDE_MSG_Q_SHOW|
|message queues|INCLUDE_MSG_Q|
|minimal memory allocator|INCLUDE_MEM_MGR_BASIC|
|module manager|INCLUDE_MODULE_MANAGER|
|mutex semaphores|INCLUDE_SEM_MUTEX|
|network buffer initialization|INCLUDE_NET_SETUP|
|network device name selection|INCLUDE_NETDEV_NAMEGET|
|network device netmask setup<br>|INCLUDE_NETMASK_GET<br>|
|network host setup|INCLUDE_NET_HOST_SETUP|
|network library support|INCLUDE_NET_LIB|
|network mux initialization|INCLUDE_MUX|
|network remote I/O access|INCLUDE_NET_REM_IO|
|NetWork show routines*1|INCLUDE_NET_SHOW|
|NFS client|INCLUDE_NFS|
|NFS mount all|INCLUDE_NFS_MOUNT_ALL|
|NFS server|INCLUDE_NFS_SERVER|
|PING client|INCLUDE_PING|
|pipes|INCLUDE_PIPES|
|POSIX AIO driver|INCLUDE_POSIX_AIO_SYSDRV|
|POSIX asynchronous IO|INCLUDE_POSIX_AIO|
|POSIX clocks<br>|INCLUDE_POSIX_CLOCKS<br>|
|POSIX ftruncate|INCLUDE_POSIX_FTRUNC|
|POSIX message queues|INCLUDE_POSIX_MQ|

                      - 1 The following C Controller module cannot be used.

                      - The Q06CCPU-V(-B) with the serial No. (first five digits) "11101" or higher.
(To the next page)

_Appendix 1 VxWorks Component List_
##### **[APPX][ - 9]**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 372 -->
**APPENDICES**

**Table APPX.2 VxWorks component list (continued)**

|Component|Macro|
|---|---|
|POSIX mman|INCLUDE_POSIX_MEM|
|POSIX scheduler|INCLUDE_POSIX_SCHED|
|POSIX semaphores|INCLUDE_POSIX_SEM|
|POSIX signals|INCLUDE_POSIX_SIGNALS|
|POSIX timers|INCLUDE_POSIX_TIMERS|
|RAM disk driver|INCLUDE_RAMDRV|
|rBuff library|INCLUDE_RBUFF|
|read the bootline|INCLUDE_BOOT_LINE_INIT|
|Remote Procedure Call system|INCLUDE_RPC|
|ring buffers|INCLUDE_RNG_BUF|
|RLOGIN/TELNET password protection|INCLUDE_SECURITY|
|select|INCLUDE_SELECT|
|sequential timestamping|INCLUDE_SEQ_TIMESTAMP|
|shell banner|INCLUDE_SHELL_BANNER|
|signals|INCLUDE_SIGNALS|
|SIO component|INCLUDE_SIO|
|SNTP client|INCLUDE_SNTPC|
|software fpp support|INCLUDE_SW_FP|
|stdio|INCLUDE_STDIO|
|symbol table|INCLUDE_SYM_TBL|
|synchronize host and target symbol tables|INCLUDE_SYM_TBL_SYNC|
|System clock component|INCLUDE_SYSCLK_INIT|
|system startup code|INCLUDE_SYS_START|
|target debugging|INCLUDE_DEBUG|
|target loader|INCLUDE_LOADER|
|target shell|INCLUDE_SHELL|
|target unloader|INCLUDE_UNLOADER|
|task hooks|INCLUDE_TASK_HOOKS|
|task show routine|INCLUDE_TASK_SHOW|
|task variables support library|INCLUDE_TASK_VARS|
|TCP show routines*1|INCLUDE_TCP_SHOW|
|TELNET server|INCLUDE_TELNET|
|terminal driver|INCLUDE_TTY_DEV|
|TFTP client|INCLUDE_TFTP_CLIENT|
|TSFS upload path initialization|INCLUDE_WVUPLOAD_TSFSSOCK|
|UDP show routines*1|INCLUDE_UDP_SHOW|
|utility to measure function execution time|INCLUDE_TIMEX|
|VIO driver|INCLUDE_WDB_VIO|

                      - 1 The following C Controller module cannot be used.

                      - The Q06CCPU-V(-B) with the serial No. (first five digits) "11101" or higher.
(To the next page)

##### APPX - 10 [Appendix 1 VxWorks Component List]

<!-- page: 373 -->
**APPENDICES**

**Table APPX.2 VxWorks component list (continued)**

##### **9** **10** **11** **12** **13** **A** **I**

|Component|Macro|
|---|---|
|watchdog timers|INCLUDE_WATCHDOGS|
|WDB agent|INCLUDE_WDB|
|WDB banner|INCLUDE_WDB_BANNER|
|WDB breakpoints|INCLUDE_WDB_BP|
|WDB call functions|INCLUDE_WDB_FUNC_CALL|
|WDB callouts|INCLUDE_WDB_DIRECT_CALL|
|WDB END driver connection|INCLUDE_WDB_COMM_END|
|WDB eventpoints|INCLUDE_WDB_EVENTPOINTS|
|WDB events|INCLUDE_WDB_EVENTS|
|WDB exception notification<br>|INCLUDE_WDB_EXC_NOTIFY<br>|
|WDB gopher|INCLUDE_WDB_GOPHER|
|WDB hardware fpp support|INCLUDE_WDB_HW_FP|
|WDB memory access|INCLUDE_WDB_MEM|
|WDB register access|INCLUDE_WDB_REG|
|WDB system agent hardware fpp support|INCLUDE_WDB_SYS_HW_FP|
|WDB system debugging|INCLUDE_WDB_SYS|
|WDB target server file system|INCLUDE_WDB_TSFS|
|WDB task breakpoints|INCLUDE_WDB_TASK_BP|
|WDB task creation|INCLUDE_WDB_START_NOTIFY|
|WDB task debugging|INCLUDE_WDB_TASK|
|WDB task exit notification|INCLUDE_WDB_EXIT_NOTIFY|
|WDB task hardware fpp support|INCLUDE_WDB_TASK_HW_FP|
|WDB tasks|INCLUDE_WDB_CTXT|
|WDB user event|INCLUDE_WDB_USER_EVENT|
|WDB virtual I/O library|INCLUDE_WDB_VIO_LIB|
|windview class instrumentation|INCLUDE_WINDVIEW_CLASS|
|windview library|INCLUDE_WINDVIEW|

_Appendix 1 VxWorks Component List_
##### **[APPX][ - 11]**

<!-- page: 374 -->
**APPENDICES**

**(2)** **VxWorks component information checking method**

VxWorks component information can be checked by the following procedure.
VxWorks image cannot be created (changed).

(a) For the Q12DCCPU-V

The following windows are those of Wind River Workbench, but the procedure is
the same when CW Workbench is used.

_1_ Select [Help] [Help Contents] from the menu bar.

_2_ HELP information for Workbench is displayed in a web
browser.

_3_ Enter the string to be searched in the "Search:" combo box

and click the GO button.

_4_ Select the information to review from "Search Result" and
review the component information.

(Completed)

##### APPX - 12 [Appendix 1 VxWorks Component List]

<!-- page: 375 -->
**APPENDICES**

(b) For the Q06CCPU-V(-B)

_1_ Select [File] [New Project] from the menu bar.

_2_ Select "Create a bootable VxWorks image (custom

configured)" and click the OK button.

_3_ Enter "Name", "Location", and "Workspace" and then click

the Next> button.

(To the next page)

##### **9** **10** **11** **12** **13** **A** **I**

_Appendix 1 VxWorks Component List_
##### **[APPX][ - 13]**

<!-- page: 376 -->
**APPENDICES**

(From the previous page)

(To the next page)

_4_ Select "A BSP" and click the Next> button.

_5_ Check that the values in "Workspace", "Project", and "Basis

BSP" are correct and then click the Finish button.

_6_ Open the <<VxWorks>> tab of the "Workspace" window.

##### APPX - 14 [Appendix 1 VxWorks Component List]

<!-- page: 377 -->
**APPENDICES**

(From the previous page)

(Completed)

_7_ Click the ( ) icon to expand the items at this level of the
hierarchy.

_8_ Right-click on "ANSI assert" and select [Properties] from the
menu.

_9_ Check the information of VxWorks components with the
Properties screen displayed.

_Appendix 1 VxWorks Component List_
##### **[APPX][ - 15]**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 378 -->
**APPENDICES**

The VxWorks components can be located by the following procedure.

_1_ Right click to select [Find Object] from the menu.

_2_ Click the Find button.

##### APPX - 16 [Appendix 1 VxWorks Component List]

<!-- page: 379 -->
**APPENDICES**

###### Appendix 2 Precautions for Program Replacement

**(1)** **When the Q06CCPU-V has been replaced with the Q12DCCPU-V**

When porting the programs developed by Tornado to Workbench, refer to the
Migration Guide provided by Wind River Systems, Inc.
The Migration Guide can be downloaded from the website:
(www.windriver.com).

_Appendix 2 Precautions for Program Replacement_
##### **[APPX][ - 17]**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 380 -->
**APPENDICES**

#### **Memo**

##### APPX - 18 [Appendix 2 Precautions for Program Replacement]

<!-- page: 381 -->
#### INDEX

**[A]**

Activating utility ·············································3-2

**[B]**

Basic mode········································· A-24,A-30
Bus interface functions····································9-1

Outline······················································9-1

**[C]**

C Controller setting utility·································4-1

Communication diagnostics tab ···················4-45
Event history tab·········································4-4
Function list ···············································4-1
Importing multiple CPU parameters ··············4-48
I/O assignment settings tab·························4-37
Module information tab·································4-2
Module monitoring tab ·······························4-13
Multiple CPU settings tab ···························4-41
Online operation tab ··································4-21
Reading initial setting file ····························4-48
SRAM monitoring tab···································4-8
System menu···········································4-46
System settings tab ···································4-30
CC IE Control utility ········································7-1

Diagnostics result screen······························7-5
Function list ···············································7-1
Module information tab·································7-2
Online operation tab ··································7-20
Parameter settings tab ·······························7-23
System menu···········································7-37
Target settings tab ····································7-34
CC-Link utility················································5-1

Function list ···············································5-1
Module information tab·································5-2
Online operation tab ····································5-9
Other station monitoring tab ··························5-6
Parameter settings tab ·······························5-11
System menu···········································5-21
Target settings tab ····································5-15
Test tab ··················································5-18
Channel ·····················································10-9
Checking version ·········································3-13
Connection target ··········································3-5
CPU type ·····················································3-4
Creating a new project and compiling·················9-9

Q06CCPU-V(-B) ·······································9-17
Q12DCCPU-V············································9-9

**[D]**

Development environment ·······························2-1
Device monitoring utility ··································8-1

Batch monitoring·········································8-2
Bit device ON/OFF ····································8-12
Changing the display format························8-14
Changing word device values ························8-8

Continuously changing word device values·····8-10
Function list··············································· 8-1
Numerical pad ··········································8-16
Setting device to be monitored ······················ 8-7
Setting monitoring target······························ 8-6
Start and stop monitoring ····························8-15
16-point register monitoring ·························· 8-4
Device Settings Tab······································4-35

**[E]**

Exiting utility················································· 3-3
Extended mode···································· A-24,A-30

**[F]**

FTP···························································9-46

**[G]**

GX Configurator···········································4-49

**[H]**

Help screen·················································3-10

**[I]**

Installation ··················································· 2-4

**[M]**

MELSECNET/H data link function····················10-1

Accessible ranges and devices ··················10-17
Device types ··········································10-12
Outline ····················································10-1
Station No. setting ···································10-10
MELSECNET/H utility····································· 6-1

Error history monitoring tab ·························· 6-9
Function list··············································· 6-1
Module Information Tab······························· 6-2
Online operation tab···································6-25
Other station monitoring tab ························6-14
Parameter settings tab ·······························6-27
System menu ···········································6-42
Target settings tab·····································6-39

**[P]**

Parameter setting file ····································3-14
Program registration ·····································9-46
Programming procedure ································· 9-8

**[S]**

Sample programs·········································12-1

Opening ··················································12-5
Script file ····················································9-51
Shell display setting

Q06CCPU-V(-B) ·······································9-42
Status bar···················································3-16

##### **INDEX - 1**

##### **9** **10** **11** **12** **13** **A** **I**

<!-- page: 382 -->
**[T]**

Title bar······················································3-16

**[U]**

Uninstallation ··············································2-10

**[V]**

VxWorks image file specification ·····················9-31

Q06CCPU-V(-B) ·······································9-38
Q12DCCPU-V ··········································9-31

##### **INDEX - 2**

<!-- page: 383 -->
##### **WARRANTY**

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

<!-- page: 384 -->
### **INFORMATION AND SERVICES**

For further information and services, please contact your local Mitsubishi Electric sales office or representative.

Visit our website to find our locations worldwide.

MITSUBISHI ELECTRIC Factory Automation Global Website

Locations Worldwide

www.MitsubishiElectric.com/fa/about-us/overseas/
### **TRADEMARKS**

Microsoft and Windows are either registered trademarks or trademarks of Microsoft Corporation in the United States and/or

other countries.

Intel and Pentium are either registered trademarks or trademarks of Intel Corporation in the United States and/or other

countries.

CompactFlash is either a registered trademark or a trademark of SanDisk Corporation.

Tornado, VxSim, VxWorks, and Wind River are either registered trademarks or trademarks of Wind River Systems, Inc.

The company names, system names and product names mentioned in this manual are either registered trademarks or

trademarks of their respective companies.

In some cases, trademark symbols such as ' [] ' or ' [] ' are not specified in this manual.
### **COPYRIGHTS**

The screens (screenshots) are used in accordance with the Microsoft Corporation guideline.

<!-- page: 385 -->


<!-- page: 386 -->
SH(NA)-080767ENG-O(2311)KWIX
MODEL: Q12DCCPU-V-U-UP-E
MODEL CODE: 13JZ18

HEAD OFFICE: TOKYO BLDG., 2-7-3, MARUNOUCHI, CHIYODA-KU, TOKYO 100-8310, JAPAN
NAGOYA WORKS: 1-14, YADA-MINAMI 5-CHOME, HIGASHI-KU, NAGOYA 461-8670, JAPAN

When exported from Japan, this manual does not require application to the
Ministry of Economy, Trade and Industry for service transaction permission.

Specifications subject to change without notice.
