---
doc_id: 86c9feef7c9f
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_ShellSort_UDInt.pdf
pages: 2
---

<!-- page: 1 -->
**LGF_ShellSort_UDInt**

**Kurzbeschreibung**

Dieser Baustein sortiert ein Array vom Typ "UDInt" mit beliebiger Anzahl an
Elementen (max. 1000) aufsteigend oder absteigend.

**Baustein**

ARRAY[*] of

||FB LGF_ShellSort_UDInt|
|---|---|
|<br>|sortDirection<br> <br>error<br>array (InOut)<br> <br>status<br> <br> <br>|

**Eingangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|sortDirection|BOOL|FALSE: aufsteigend sortieren (Standard)<br>TRUE: absteigend sortieren|

**Ein-/Ausgangsparameter (InOut)**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|array|ARRAY[*] of UDINT|Array, das sortiert werden soll.|

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler<br>aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|

**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|-|
|16#8200|Aktualparameter am Eingang<br>"array" hat nur ein Element.|Verschalten Sie am Eingang "array" ein Array mit<br>mindestens zwei Elementen.|
|16#8201|Aktualparameter am Eingang<br>"arrayhat zuviele Elemente.|Verschalten Sie am Eingang "array" ein Array mit<br>weniger als 1000 Elementen.|

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 2 -->
**Funktionsweise**

Der Baustein sortiert nach dem Shell-Sortierverfahren. Beachten Sie, dass die
Ausführungszeit des Bausteins stark davon abhängt, wie viele Elemente das zu
sortierende Array hat. Folgende Übersicht zeigt einige Messwerte des Bausteins in
Abhängigkeit der Anzahl der Array-Elemente.

|Anzahl der<br>Array-Elemente|SIMATIC S7-1212C DC/DC/DC|SIMATIC S7-1516-3 PN/DP|
|---|---|---|
|100|ca. 11-16 ms|ca. 1-2 ms|
|1000|ca. 185-205 ms|ca. 10-12 ms|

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
