---
doc_id: fc01d5bc92ba
source: 00_raw/14_AUTOMATIONDIRECT/_unzipped/EP-MISC-001_DM_fd1ca2bccfaf/daylight saving time_V2.pdf
pages: 1
---

<!-- page: 1 -->
11/8/2021
daylight saving time_V2
BX-DM1E-x
1
THIS INFORMATION PROVIDED BY AUTOMATIONDIRECT.COM TECHNICAL
SUPPORT IS PROVIDED "AS IS" WITHOUT A GUARANTEE OF ANY KIND.

These documents are provided by our technical support department to assist others.
We do not guarantee that the data is suitable for your particular application, nor do we
assume any responsibility for them in your application.
NOP
2
SDT0.DayofWeek -> Sunday = 0

At 2:00am, the second Sunday of the month of March, turn on ST768, which will adjust
the PLC clock.

$Now.Hour
SDT0.Hour
2
$Now.DayOfWeek
SDT0.DayOfWeek
0
$Now.Month
SDT0.Month
3
$Now.Day
SDT0.Day
8
$Now.Day
SDT0.Day
15
$SummerTime
ST768
SET
$SummerTime
ST768
OUT
Spring
Time Change
C0
3
At 2:00am, the first Sunday of the month of November, turn off ST768, which will adjust
the PLC clock.

$Now.Hour
SDT0.Hour
2
$Now.DayOfWeek
SDT0.DayOfWeek
0
$Now.Month
SDT0.Month
11
$Now.Day
SDT0.Day
7
$SummerTime
ST768
RST
$SummerTime
ST768
OUT
Fall
Time Change
C1
4
If the PLC has access to an external timer server, then this rung will refresh the PLC's
internal clock.

If the PLC does not have access to an external timer server, then do not use this rung.

Spring
Time Change
C0
SNTP Client
NETTIME
Device
@IntEthernet
SNTP Server IP Address
216.239.35.0
UDP Port Number
123
Network Timeout (ms)
1000
On Success, Set bit
NetTime_Good
On Error, Set bit
NetTime_Fail
Fall
Time Change
C1
Page 1
$Main
