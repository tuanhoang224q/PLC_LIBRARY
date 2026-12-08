---
doc_id: fffe91bb6b9e
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_Random_UDInt.pdf
pages: 2
---

<!-- page: 1 -->
**LGF_Random_UDInt**

**Kurzbeschreibung**

Diese Funktion generiert bei jedem Aufruf einen zufälligen Wert. Die Zufallszahl hat
den Datentyp UDINT.

**Baustein**

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|Ret_Val|UDINT|Zufallszahl|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|
|subFunctionStatus|WORD|Status oder Rückgabewert der aufgerufenen FCs und System-<br>bausteine.|

FC LGF_Random_UDInt Ret_Val     error     status     subFunctionStatus

**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|-|
|16#8600|Fehler in Anweisung "RD_SYS_T".|Prüfen Sie den Fehlercode in "subFunctionStatus"|

**Funktionsweise**

Die Funktion generiert zufällige Werte im Bereich 0 ≤ Ret_Val ≤ 4294967295.

**Hintergrundinformation**

Der Zufallswert wird aus den Nanosekunden der aktuellen Systemzeit der CPU
gebildet. Dabei wird die Bytereihenfolge dieses Wertes invertiert und anschließend
in UDINT ungewandelt.

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 2 -->
**Weitere Informationen zu Bibliotheken im TIA Portal:**

      - Themenseite Bibliotheken

[https://support.industry.siemens.com/cs/ww/de/view/109738702](https://support.industry.siemens.com/cs/ww/de/view/109738702)

      - Leitfaden zur Bibliothekshandhabung

[https://support.industry.siemens.com/cs/ww/de/view/109747503](https://support.industry.siemens.com/cs/ww/de/view/109747503)

      - Programmierleitfaden für S7-1200/1500 im Kapitel "Bibliotheken"

[https://support.industry.siemens.com/cs/ww/de/view/81318674](https://support.industry.siemens.com/cs/ww/de/view/81318674)

      - Programmierstyleguide

[https://support.industry.siemens.com/cs/ww/de/view/81318674](https://support.industry.siemens.com/cs/ww/de/view/81318674)

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)
