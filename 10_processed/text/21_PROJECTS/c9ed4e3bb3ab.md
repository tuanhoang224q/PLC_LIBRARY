---
doc_id: c9ed4e3bb3ab
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_BitReset.pdf
pages: 1
---

<!-- page: 1 -->
**LGF_BitReset**

**Kurzbeschreibung**

Dieser Baustein setzt ein Bit an vorgegebener Stelle in einer Variablen vom Datentyp DWORD zurück. Anstelle von DWord kann auch Word und Byte verwendet
werden, indem der übergebene Parameter mit z. B. BYTE_TO_DWORD und das
Ergebnis mit DWORD_TO_BYTE konvertiert wird.

**Baustein**

||FC LGF_BitReset||
|---|---|---|
|<br>|value<br> <br>Ret_Val<br>bitNo<br> <br> <br> <br> <br>||
|||<br>|

**Eingangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|value|DWORD|Variable, an der das Bit zurückgesetzt wird.|
|bitNo|USINT|Bitnummer, die im Parameter "value" zurückgesetzt werden soll.|

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|Ret_Val|DWORD|Variable mit zurückgesetztem Bit.|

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
