# PowerShell 7.5 or later. No input files or external services.
$ErrorActionPreference = 'Stop'
if (-not (Get-Command ConvertFrom-Json).Parameters.ContainsKey('DateKind')) {
    throw 'This example needs ConvertFrom-Json with -DateKind (PowerShell 7.5+).'
}
$expected = @('2030-02-03T04:05:06Z', '2030-02-03', '007', ' text ', '2030-02-03T04:05:06+08:00', '')
$json = ConvertTo-Json -InputObject @{items=$expected} -Compress
$defaultItems = (ConvertFrom-Json -InputObject $json).items
$literalItems = (ConvertFrom-Json -InputObject $json -DateKind String).items
$changed = 0
if ($literalItems.Count -ne $expected.Count) { throw 'Item count changed.' }
for ($i=0; $i -lt $expected.Count; $i++) {
    if ($defaultItems[$i] -isnot [string] -or $defaultItems[$i] -cne $expected[$i]) { $changed++ }
    if ($literalItems[$i] -isnot [string] -or $literalItems[$i] -cne $expected[$i]) { throw "Value changed at $i" }
}
Write-Output "Default type or value changes: $changed of 6"
Write-Output "String mode: 6 of 6 intact"
