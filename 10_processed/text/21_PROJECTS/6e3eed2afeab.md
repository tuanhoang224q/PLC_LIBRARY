---
doc_id: 6e3eed2afeab
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_GetCalendarDay.pdf
pages: 1
---

<!-- page: 1 -->
**LGF_GetCalendarDay**

**Kurzbeschreibung**

Diese Funktion berechnet aus dem vorgegebenen Datum die Anzahl der Tage, die
seit dem Anfang des Jahres vergangen sind.

**Baustein**

||FC LGF_GetCalendarDay|
|---|---|
|<br>|date<br> <br>Ret_Val<br> <br> <br>error<br> <br> <br>status<br> <br> <br>|
|<br> <br>||
|<br> <br>||
|<br> <br>||

**Eingangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|inDate|DTL|Datum zur Berechnung der Tage seit dem 1. Januar.|

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|Ret_Val|DINT|Vergangene Tage seit 1.Januar.|
|error|BOOL|Fehleranzeige.<br>FALSE: kein Fehler.<br>TRUE: Fehler im Baustein, "status" gibt Fehlercode aus.|
|status|WORD|"status" gibt den Status/Fehlercode aus (siehe folgende Tabelle).|

**Status- und Fehleranzeigen**

|Status|Bedeutung|Abhilfe|
|---|---|---|
|16#0000|Kein Fehler.|-|
|16#8201|Datum am Eingang "inDate" zu unterhalb der<br>unteren Grenze.|Wählen Sie "inDate" größer als 1971-01-01.|

**Funktionsweise**

Die Funktion wird in den Funktionen "LGF_GetCalendarWeek_ISO" und
"LGF_GetCalendarWeek_US" verwendet.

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
