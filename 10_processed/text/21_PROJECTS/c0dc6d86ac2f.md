---
doc_id: c0dc6d86ac2f
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_RegressionLine.pdf
pages: 2
---

<!-- page: 1 -->
**LGF_RegressionLine**

**Kurzbeschreibung**

Der einfachste Fall einer Regression ist die Regressionsgerade. D. h. der
angenommene Zusammenhang zwischen Ein- und Ausgangssignal ist eine lineare
Gerade.

**Baustein**

ARRAY[*] of

**Ein-/Ausgangsparameter (InOut)**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|values|ARRAY[*] of<br>LGF_typeRegressionLine|Die Datenpunkte werden mit Ihren X- und Y-Werten<br>übergeben.<br>Der Datentyp "LGF_typeRegressionLine" hat den folgenden<br>Aufbau:<br>• <br>x (Real)<br>• <br>y (Real)|

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 2 -->
**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|slope|LREAL|Steigung der Geraden|
|intercept|LREAL|Schnittpunkt mit der Y-Achse|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|

**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|Bearbeitung erfolgreich beendet|
|16#8200|Zu wenig Werte|Der Baustein benötigt mindestens zwei Wertepaare, um eine<br>Regressionsgerade zu berechnen. Vergrößern Sie das Array<br>am Eingangsparameter "values" in der zweiten Dimension.|

**Funktionsweise**

Der Baustein berechnet die Regressionsgerade mit folgender Geradengleichung:

𝑓(𝑥) = 𝑎+ 𝑏∗𝑥

b: Steigung der Gerade

a: Schnittpunkt mit y-Achse

Die Steigung b wird mit folgender Gleichung berechnet:

𝑁 𝑁 𝑁
1 1 1
𝑏= [𝑛∗∑(𝑥] 𝑛∗∑𝑥 [(] 𝑁1 [𝑛][)][2][ ∗𝑦] (𝑛) [(][𝑛] −(∑𝑥(𝑛) ∗∑𝑥(𝑛) [)][) −(∑𝑥] 𝑁1 [(][𝑛][)][ ∗∑𝑦(𝑛))] 𝑁1 )

Der Schnittpunkt mit der Y-Achse wird mit folgender Gleichung berechnet:

𝑁 𝑁
1 1
𝑎= [∑𝑦(𝑛)] −𝑏∗ [∑𝑥(𝑛)]
𝑁 𝑁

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
