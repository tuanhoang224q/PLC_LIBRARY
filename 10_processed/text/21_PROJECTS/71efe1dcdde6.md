---
doc_id: 71efe1dcdde6
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_Boxplot_DInt.pdf
pages: 4
---

<!-- page: 1 -->
**LGF_Boxplot_DInt**

**Kurzbeschreibung**

Wenn Sie sich einen Überblick über bestehende Daten verschaffen wollen, dann
können Sie ein Boxplot-Diagramm verwenden. Ein Boxplot zeigt Ihnen, in welchem
Bereich die Daten liegen und wie sie sich über diesen Bereich verteilen. Ein
Boxplot besteht aus folgenden Kenngrößen:

      - Minimum (kleinster auftretender Wert der Stichprobe)

      - Unteres oder erstes Quartil (unterhalb dieses Wertes liegen 25% der
Stichproben-Werte)

      - Median oder zweites Quartil (unterhalb diesem Wert liegen 50% der
Stichproben-Werte)

      - Oberes oder drittes Quartil (unterhalb diesem Wert liegen 75% der
Stichproben-Werte)

      - Maximum (größter auftretender Wert der Stichprobe)

MIN 2.QUARTIL / MEDIAN MAX

1. QUARTIL 3. QUARTIL

**WinCC-Control**

Zur Visualisierung des Boxplots bietet Ihnen der Siemens Industry Online Support
ein .Net-Control, das Sie in Verbindung mit WinCC Runtime Professional nutzen
[können. Den Download finden Sie unter Beitrags-ID: 81662739.](https://support.industry.siemens.com/cs/ww/de/view/81662739)

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 2 -->
**Baustein**

**Eingangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|execute|BOOL|Aktivierung der Berechnung mit jeder positiven Flanke.|
|rangeOutlier|LREAL|Ausreißererkennung:<br>• <br>0: Ausreißererkennung ist deaktiviert<br>• <br>0-1: Wert ist ungültig<br>• <br>>1: Ausreißererkennung ist aktiviert.|

||FB LGF_Boxplot_DInt|
|---|---|
|<br>|execute<br> <br>error<br>rangeOutlier<br> <br>status<br>values (InOut)<br> <br>subFunctionStatus<br> <br> <br>outlierMax<br> <br> <br>max<br> <br> <br>q75<br> <br> <br>median<br> <br> <br>q25<br> <br> <br>min<br> <br> <br>outlierMin<br> <br> <br>skewness<br> <br> <br>|
|<br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br>||
|<br> <br> <br> <br> <br> <br>||

**Ein-/Ausgangsparameter (InOut)**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|values|ARRAY[*] of DINT|Array, mit dem gerechnet werden soll.|

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|outlierMax|LREAL|Obere Ausreißer in %.|
|max|DINT|Maximaler Wert, der kein Ausreißer ist.|
|q75|LREAL|3.Quartil oder Q75 der Datenreihe.|
|median|LREAL|2.Quartil oder Median der Datenreihe.|
|q25|LREAL|1.Quartil oder Q25 der Datenreihe.|
|min|DINT|Minimaler Wert, der kein Ausreißer ist.|
|outlierMin|LREAL|Untere Ausreißer in %.|
|skewness|LREAL|Schiefe der Datenreihe.|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|
|subFunctionStatus|WORD|Status oder Rückgabewert der aufgerufenen FCs und System-<br>bausteine.|

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 3 -->
**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|-|
|16#7000|Baustein wird nicht bearbeitet|-|
|16#7001|Erster Aufruf des FB.|-|
|16#8200|Negative Array-Grenze nicht zulässig|Prüfen Sie das Array am Eingang.|
|16#8600|Fehler in Anweisung<br>"LGF_ShellSort_DInt".|Prüfen Sie den Fehlercode in "subFunctionStatus".<br>Informationen zu diesem Baustein erhalten Sie in<br>der Doku zu diesem Baustein.|
|16#9101|Der Parameter "rangeOutlier" ist<br>ungültig|Geben Sie dem Parameter "rangeOutlier" einen<br>gültigen Wert:<br>• <br>0: Ausreißererkennung deaktiviert<br>• <br>>1 gültiger Wert.|

**Funktionsweise**

Der Baustein sortiert die Datenreihe und berechnet anschließend die sogenannte
"Fünf-Punkte-Zusammenfassung":

|Kennwert der Fünf-Punkte-Zusammenfassung|Ausgangsparameter des Bausteins|
|---|---|
|Minimum (kleinster auftretender Wert der Stichprobe)|min|
|Unteres oder erstes Quartil (unterhalb dieses Wertes<br>liegen 25% der Stichproben-Werte)|q25|
|Median oder zweites Quartil (unterhalb diesem Wert<br>liegen 50% der Stichproben-Werte)|median|
|Oberes oder drittes Quartil (unterhalb diesem Wert<br>liegen 75% der Stichproben-Werte)|q75|
|Maximum (größter auftretender Wert der Stichprobe)|max|

Der Baustein berechnet, falls die Ausreißererkennung aktiviert ist, zuerst die
Grenzen. Ab diesen Grenzwerten werden die Werte als Ausreißer erkannt :

𝐵𝑜𝑢𝑛𝑑𝑙𝑜𝑤𝑒𝑟 = 𝑞25 −𝑟𝑎𝑛𝑔𝑒𝑂𝑢𝑡𝑙𝑖𝑒𝑟∗ (𝑞75 −𝑞25)

𝐵𝑜𝑢𝑛𝑑𝑢𝑝𝑝𝑒𝑟 = 𝑞75 + 𝑟𝑎𝑛𝑔𝑒𝑂𝑢𝑡𝑙𝑖𝑒𝑟∗ (𝑞75 −𝑞25)

Anschließend berechnet der Baustein neue Werte für die Parameter "max" und
"min", die innerhalb der Ausreißergrenzen liegen. Die Ausreißer werden gezählt
und in Prozent ausgegeben.

Um leichter beurteilen zu können, wie die Daten verteilt sind, berechnet der
Baustein ebenfalls die Schiefe. Die Schiefe liegt zwischen den Werten -1 und 1 mit
folgender Bedeutung:

      - -1: extrem linksschiefe Verteilung

      - 0: symmetrische Verteilung

      - 1: extrem rechtsschiefe Verteilung

Die Elemente des übergebenen Arrays werden vom Baustein aufsteigend sortiert.
Zur Sortierung wird der "LGF_Shellsort_DInt"-Baustein verwendet.

Die Kenngrößen werden folgendermaßen berechnet:

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 4 -->
|Parameter|Formel|
|---|---|
|q25 (1.Quartil)|𝑞25= 𝑥(𝑘) mit𝑘=<br>{[1<br>2~~(~~𝑛+1)]+1}<br>2<br>= <br>𝑛+3<br>4|
|median / q50 (2.Quartil)|𝑞50= 𝑥([𝑛+1]/2)|
|q75 (3.Quartil)|𝑞75= 𝑥(𝑛+1−𝑘) mit𝑛+ 1 −𝑘=<br>3𝑛+1<br>4 <br>n := Anzahl der Stichproben (Größe des Arrays)<br> <br>Ist das Ergebnis des zu ermittelnden Elements (aus dem sich die Quartile<br>ableiten lassen) nicht ganzzahlig, errechnet sich das Quartil aus dem<br>linearen Anteil zwischen den beiden benachbarten Stichproben.|
|skewness|skewness =(𝑞25 + 𝑞75) −2 ∗q50<br>q75 − q25<br> <br>**Hinweis:**Dies ist lediglich eine Näherungsformel.|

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
