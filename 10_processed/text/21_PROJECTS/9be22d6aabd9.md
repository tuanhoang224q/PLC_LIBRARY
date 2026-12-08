---
doc_id: 9be22d6aabd9
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_TriangleCI.pdf
pages: 3
---

<!-- page: 1 -->
**LGF_TriangleCI**

**Kurzbeschreibung**

Dieser Baustein generiert einen dreieckigen Signalverlauf. Er verwendet dazu den
Zeittakt des aufrufenden **C** yclic **I** nterrupt OB.

**Baustein**

||FB LGF_TriangleCI||
|---|---|---|
|<br>|amplitude<br> <br>value<br>offset<br> <br>error<br>periode<br> <br>status<br>phaseShift<br> <br>subFunctionStatus<br>callOB<br> <br> <br>reset<br> <br> <br> <br> <br>||
|||<br>|

**Eingangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|amplitude|REAL|Amplitude des Signalverlaufs.|
|offset|REAL|Verschiebung des Signalverlaufs in Y-Richtung.|
|periode|UDINT|Periodendauer des Signalverlaufs in [ms]|
|phaseShift|REAL|Phasenverschiebung in [ms]|
|callOB|OB_CYCLIC|Aufrufender Weckalarm-OB (Cyclic interrupt OB)|
|reset|BOOL|Rücksetzen des Signalverlaufs.|

**Hinweis** Änderungen an den Eingangsparametern werden sofort wirksam.

**Ausgangsparameter**

Tabelle **Fehler! Kein Text mit angegebener Formatvorlage im Dokument.** -1: Ausgangsparameter

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|value|REAL|Aktueller Wert des Dreiecksignales.|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|
|subFunctionStatus|WORD|Status oder Rückgabewert der aufgerufenen FCs und System-<br>bausteine.|

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 2 -->
**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|-|
|16#8600|OB am Eingang "callOB" ist nicht<br>projektiert / vorhanden.|Verschalten Sie am Eingang "callOB" den<br>Konstantennamen eines projektierten Weckalarm-OB.|
|16#8601|Fehler in Anweisung "QRY_CINT".|Prüfen Sie den Fehlercode in "subFunctionStatus"|

**Funktionsweise**

Der Baustein berechnet die Werte für einen dreieckigen Signalverlauf, die am
Ausgangsparameter "value" ausgegeben werden.

Die Amplitude "amplitude", die Verschiebung in Y-Richtung "offset", die Periodendauer "periode" und die Phasenverschiebung "phaseShift" können an den
Eingangsparametern vorgegeben werden.

Mit dem Eingangsparameter "reset" wird der Signalverlauf zurückgesetzt. Am
Ausgangsparameter "value" wird der Wert "0" ausgegeben, solange "reset" auf
"TRUE" gesetzt ist.

Der Baustein muss in einem Weckalarm-OB (Cyclic interrupt OB) aufgerufen
werden. Der Zeittakt des aufrufen Weckalarm-OB wird im FB mit der Anweisung
"QRY_CINT" ermittelt. Dazu muss am Eingangsparameter "callOB" der
Konstantenname des aufrufenden Weckalarm-OB verschaltet werden.

Die Anzahl der berechneten Werte des Signalverlaufs pro Periodendauer errechnet
sich folgendermaßen:

𝑃𝑒𝑟𝑖𝑜𝑑𝑒𝑛𝑑𝑎𝑢𝑒𝑟
𝐴𝑛𝑧𝑎ℎ𝑙 𝑊𝑒𝑟𝑡𝑒=
𝑍𝑒𝑖𝑡𝑡𝑎𝑘𝑡 𝑊𝑒𝑐𝑘𝑎𝑙𝑎𝑟𝑚 𝑂𝐵

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 3 -->
Die folgende Abbildung zeigt den Signalverlauf der berechneten Werte.

y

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
