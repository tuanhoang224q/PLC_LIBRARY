---
doc_id: e2eeed32f7d1
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_CompareVariant.pdf
pages: 2
---

<!-- page: 1 -->
**LGF_CompareVariant**

**Kurzbeschreibung**

Dieser Baustein vergleicht zwei strukturierte (Array, PLC-Datentyp)
Aktualparameter und gibt aus, ob sie dem gleichen Typ entsprechen und gleiche
Werte haben.

**Baustein**

**Ein-/Ausgangsparameter (InOut)**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|variable1|VARIANT|Erste Vergleichsvariable mit beliebigen Datentyp|
|variable2|VARIANT|Zweite Vergleichsvariable mit beliebigen Datentyp|

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|Ret_Val|BOOL|FALSE:<br>Werte der Vergleichsvariablen oder PLC-Datentypen sind<br>unterschiedlich.<br>TRUE: Werte der Vergleichsvariablen sind gleich und PLC-<br>Datentypen sind identisch.|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|
|subFunctionStatus|WORD|Status oder Rückgabewert der aufgerufenen FCs und<br>Systembausteine.|

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 2 -->
**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|-|
|16#8201|Fehler, die Eingabetypen müssen<br>übereinstimmen.|-|
|16#8202|Fehler, die Eingabetypen haben<br>nach der Serialisierung unterschied-<br>liche Längen.|"subFunctionStatus" liefert einen Indikator für die<br>unterschiedliche Länge.|
|16#8601|Fehler in Anweisung "Serialize"<br>"variableA".|Prüfen Sie den Fehlercode in "subFunctionStatus"|
|16#8602|Fehler in Anweisung "Serialize"<br>"variableB".|Prüfen Sie den Fehlercode in "subFunctionStatus"|

**Funktionsweise**

Dieser Baustein vergleicht zwei (strukturierte) Aktualparameter und gibt aus, ob sie
dem gleichen Wert entsprechen.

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
