---
doc_id: ba92eb0bfb20
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_SmoothByPolynomFC.pdf
pages: 3
---

<!-- page: 1 -->
**LGF_SmoothByPolynomFB / LGF_SmoothByPolynomFC**

**Kurzbeschreibung**

Zur Glättung wird durch fünf Wertepunkte ein Polynom 3. Grades gelegt. Die
Fehlerquadrate der Distanzen zwischen Polynom und realem Wert werden hierbei
minimiert. Aus den so gewonnenen Parametern des Polynoms können die
geglätteten Werte bestimmt werden.

Der Baustein ist als Funktion und als Funktionsbaustein realisiert.

|Funktion (FC)|Funktionsbaustein (FB)|
|---|---|
|Die Funktion berechnet die geglätteten Werte<br>azyklisch.<br>Die Funktion liest ein Array ein, das geglättet wird.<br>Aus N-Messwerten lassen sich N-4 geglättete<br>Messwerte berechnen. Das Ausgabe-Array enthält<br>im Index (0,1,N-1,N) den Wert 0. Allerdings können<br>Ersatzwerte berechnet werden.<br>|Der Funktionsbaustein berechnet die geglätteten<br>Werte zyklisch.<br>Der Funktionsbaustein liest mit jeder positiven<br>Flanke am Eingang "insert" einen Wert ein. Sobald<br>fünf Werte eingelesen wurden, berechnet der<br>Baustein einen geglätteten Wert und gibt diesen<br>aus.|

**Funktionsbaustein (FB)**

||FB LGF_SmoothByPolynomFB|
|---|---|
|<br>|enable<br> <br>smoothedValue<br>insert<br> <br>error<br>value<br> <br>status<br> <br> <br>|

**Eingangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|enable|BOOL|Aktiviert den Baustein. Solange enable "TRUE" ist, kann der Baustein Werte<br>am Parameter "value" übernehmen.|
|insert|BOOL|Übernimmt den Wert am Eingang "value" und gibt einen "smoothedValue" aus,<br>wenn fünf Werte eingelesen wurden.|
|value|LREAL|Wert, der in die Glättung eingehen soll.|

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|smoothedValue|LREAL|Der geglättete Wert.|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 2 -->
**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|Bearbeitung erfolgreich beendet|
|16#7000|Baustein wird nicht bearbeitet|Der Baustein wartet auf die Aktivierung durch den<br>Parameter "enable".|
|16#7001|Erster Aufruf des FB.|-|
|16#7002|Die Bearbeitung ist aktiv.|Nachfolgender Aufruf des FB|
|16#7010|Zu wenig Werte|Der Baustein benötigt fünf Werte, um einen geglätteten<br>Wert zu berechnen. Übergeben Sie weitere Werte mit<br>einer positiven Flanke am Eingang "insert".|

**Funktion (FC)**

ARRAY[*] of

ARRAY[*] of

||FC LGF_SmoothByPolynomFC|
|---|---|
|<br>|values (InOut)<br> <br>error<br>smoothedValues(InOut)<br> <br>status<br> <br> <br>|

**Ein-/Ausgangsparameter (InOut)**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|values|ARRAY[*] of LREAL|Werte, die in die Glättung eingehen sollen.|
|smoothedValues|ARRAY[*] of LREAL|Die geglätteten Werte.|

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|

**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|Bearbeitung erfolgreich beendet|
|16#8400|Ungleiche Arraygrößen|Die Arrays "values" und "smoothedValues" müssen die gleiche<br>Größe besitzen.|
|16#8401|Zu wenig Werte|Der Baustein benötigt fünf Werte, um einen geglätteten Wert zu<br>berechnen. Vergrößern Sie das Array am Eingangsparameter<br>"values". Passen Sie das Array am Ausgangsparameter<br>"smoothedValues" an die neue Größe an.|

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 3 -->
**Funktionsweise**

Das Ausgleichspolynom 3.Grades wird wie folgt berechnet:

𝑦(𝑛)̅̅̅̅̅̅ = [1]

35 [∗(−3 ∗𝑦(𝑛−2) + 12 ∗𝑦(𝑛−1) + 17 ∗𝑦(𝑛) + 12 ∗𝑦(𝑛+ 1) −3]

∗𝑦(𝑛+ 2))

Aus den N-Messwerten lassen sich so N-4 geglättete Messwerte berechnen. Das
Ausgabe-Array enthält im Index (0,1, N-1, N) den Wert 0.

Diese "fehlenden" Werte werden mit den folgenden Formalismen berechnet:

𝑦(𝑛−2)̅̅̅̅̅̅̅̅̅̅̅ = [1]

70 [∗(69 ∗𝑦(𝑛−2) + 4 ∗𝑦(𝑛−1) −6 ∗𝑦(𝑛) + 4 ∗𝑦(𝑛+ 1) −𝑦(𝑛+ 2))]

𝑦(𝑛−1)̅̅̅̅̅̅̅̅̅̅̅ = [2]

70 [∗(2 ∗𝑦(𝑛−2) + 27 ∗𝑦(𝑛−1) + 12 ∗𝑦(𝑛) −8 ∗𝑦(𝑛+ 1) + 2]

∗𝑦(𝑛+ 2))

𝑦(𝑛+ 1)̅̅̅̅̅̅̅̅̅̅̅ = [2]

70 [∗(2 ∗𝑦(𝑛−2) −8 ∗𝑦(𝑛−1) + 12 ∗𝑦(𝑛) + 27 ∗𝑦(𝑛+ 1) + 2]

∗𝑦(𝑛+ 2))

𝑦(𝑛+ 2)̅̅̅̅̅̅̅̅̅̅̅ = [1]

70 [∗(−𝑦(𝑛−2) + 4 ∗𝑦(𝑛−1) −6 ∗𝑦(𝑛) + 4 ∗𝑦(𝑛+ 1) + 69]

∗𝑦(𝑛+ 2))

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
