param([string]$Root = (Split-Path -Parent $PSScriptRoot), [string]$LibraryRoot = (Split-Path -Parent $PSScriptRoot),
      [string]$Folder = '30_templates\00_conformance', [int]$Expected = 3, [string]$ReportPath = 'tracking\ladder_xml_validation.json')
$ErrorActionPreference='Stop'
$xsd=Join-Path $LibraryRoot '00_raw\17_PLCOPEN\_unzipped\document_6c0ac59e0542\tc6_xml_v201.xsd'
$schema=[System.Xml.Schema.XmlSchemaSet]::new()
[void]$schema.Add('http://www.plcopen.org/xml/tc6_0201',$xsd)
$schema.Compile()
$results=@()
foreach ($file in Get-ChildItem -LiteralPath (Join-Path $Root $Folder) -Recurse -Filter '*.xml') {
 $doc=[System.Xml.XmlDocument]::new()
 $doc.Load($file.FullName)
 $doc.Schemas=$schema
 $doc.Validate($null)
 $results+=@{example=$file.Directory.Name;passed=$true}
 Write-Output "XSD PASS $($file.Directory.Name)"
}
if ($results.Count -ne $Expected) { throw "Expected exactly $Expected XML files under $Folder" }
$report=@{schema='PLCopen TC6 2.01';xsd_sha256=(Get-FileHash -LiteralPath $xsd -Algorithm SHA256).Hash;passed=$results.Count;results=$results;ide_import_tested=$false}
$report | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $Root $ReportPath) -Encoding utf8
