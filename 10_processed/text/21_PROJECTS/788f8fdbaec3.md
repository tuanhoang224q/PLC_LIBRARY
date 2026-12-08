---
doc_id: 788f8fdbaec3
source: 00_raw/21_PROJECTS/DarioArzaba_PLCProgramming/DarioArzaba-PLC-Programming-Projects-Archive-186ddbb/SIEMENS TIA 16 PLC/LGF (RNG Practice)/UserFiles/UserDocumentation/de-DE/Library Types/LGF_MatrixSubtraction.pdf
pages: 2
---

<!-- page: 1 -->
**LGF_MatrixSubtraction**

**Kurzbeschreibung**

Dieser Baustein subtrahiert eine Matrix vom Datentyp ARRAY[*,*] of LREAL von
einer anderen.

𝑎11 ⋯ 𝑎1𝑛

( ⋮ ⋱ ⋮

𝑎𝑚1 ⋯ 𝑎𝑚𝑛

𝑎11 −𝑏11 ⋯ 𝑎1𝑛 −𝑏1𝑛

) = ( ⋮ ⋱ ⋮

𝑎𝑚1 −𝑏𝑚1 ⋯ 𝑎𝑚𝑛 −𝑏𝑚𝑛

) −(

𝑏11 ⋯ 𝑏1𝑛
⋮ ⋱ ⋮
𝑏𝑚1 ⋯ 𝑏𝑚𝑛

)

**Baustein**

ARRAY[*,*] of

ARRAY[*,*] of

ARRAY[*,*] of

||FC LGF_MatrixSubtraction||
|---|---|---|
|<br>|matrix1<br> <br>error<br>matrix2<br> <br>status<br>matrixResult<br> <br> <br> <br> <br>||
|||<br>|

**Ein-/Ausgangsparameter (InOut)**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|matrix1|ARRAY[*,*] of LREAL|Minuend: Von dieser Matrix wird "matrix2" subtrahiert.|
|matrix2|ARRAY[*,*] of LREAL|Subtrahend: Diese Matrix wird von "matrix1" subtrahiert.|
|matrixResult|ARRAY[*,*] of LREAL|Differenz: Die resultierende Matrix|

**Ausgangsparameter**

|Parameter|Datentyp|Beschreibung|
|---|---|---|
|error|BOOL|FALSE: Kein Fehler<br>TRUE: Während der Ausführung des FB ist ein Fehler aufgetreten.|
|status|WORD|16#0000-16#7FFF: Status des FB,<br>16#8000-16#FFFF: Fehleridentifikation (siehe folgende Tabelle).|

Baustein aus Bibliothek LGF
[https://support.industry.siemens.com/cs/ww/de/view/109479728](https://support.industry.siemens.com/cs/ww/de/view/109479728)

<!-- page: 2 -->
**Status- und Fehleranzeigen**

|status|Bedeutung|Abhilfe / Hinweise|
|---|---|---|
|16#0000|Kein Fehler|-|
|16#8200|Untere Grenzen rows(Dim1) der Arrays<br>von Matrix1 und Matrix2 sind<br>unterschiedlich.|Alle Arrays müssen die gleiche untere Grenze<br>haben, z. B. : Array[**0**..2,**0**..2] of LREAL|
|16#8201|Untere Grenzen rows(Dim1) der Arrays<br>von Matrix1 und Result Matrix sind<br>unterschiedlich.|Alle Arrays müssen die gleiche untere Grenze<br>haben, z. B. : Array[**0**..2,**0**..2] of LREAL|
|16#8202|Untere Grenzen columns(Dim2) der<br>Arrays von Matrix1 und Matrix2 sind<br>unterschiedlich.|Alle Arrays müssen die gleiche untere Grenze<br>haben, z. B. : Array[**0**..2,**0**..2] of LREAL|
|16#8203|Untere Grenzen columns(Dim2) der<br>Arrays von Matrix1 und Result Matrix<br>sind unterschiedlich.|Alle Arrays müssen die gleiche untere Grenze<br>haben, z. B. : Array[**0**..2,**0**..2] of LREAL|
|16#8204|Obere Grenzen rows(Dim1) der Arrays<br>von Matrix1 und Matrix2 sind<br>unterschiedlich.|Alle Arrays müssen die gleiche obere Grenze<br>haben, z. B. : Array[**0**..2,**0**..2] of LREAL|
|16#8205|Obere Grenzen rows(Dim1) der Arrays<br>von Matrix1 und Result Matrix sind<br>unterschiedlich.|Alle Arrays müssen die gleiche obere Grenze<br>haben, z. B. : Array[**0**..2,**0**..2] of LREAL|
|16#8206|Obere Grenzen columns(Dim2) der<br>Arrays von Matrix1 und Matrix2 sind<br>unterschiedlich.|Alle Arrays müssen die gleiche obere Grenze<br>haben, z. B. : Array[**0**..2,**0**..2] of LREAL|
|16#8207|Obere Grenzen columns(Dim2) der<br>Arrays von Matrix1 und Result Matrix<br>sind unterschiedlich.|Alle Arrays müssen die gleiche obere Grenze<br>haben, z. B. : Array[**0**..2,**0**..2] of LREAL|

**Funktionsweise**

Der Baustein subtrahiert zwei Matrizen variabler Größe. Die einzelnen Felder der
zwei Matrizen werden gelesen, subtrahiert und anschließend in der Matrix
"matrixResult" ausgegeben.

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
