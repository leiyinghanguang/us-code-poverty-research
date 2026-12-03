param(
  [Parameter(Mandatory=$true)][string]$Pattern,
  [string]$Title = '',
  [int]$Context = 2,
  [int]$Limit = 200
)

$ErrorActionPreference = 'Stop'
$root = Join-Path $PSScriptRoot '..\美国法典全文'
if (-not (Test-Path $root)) { throw "未找到目录: $root" }

if ($Title) {
  $num = '{0:D2}' -f [int]$Title
  $files = Get-ChildItem -Path $root -Filter "Title-$num*.txt"
} else {
  $files = Get-ChildItem -Path $root -Filter 'Title-*.txt'
}

$count = 0
foreach ($f in ($files | Sort-Object Name)) {
  $lines = [IO.File]::ReadAllLines($f.FullName, [Text.Encoding]::UTF8)
  for ($i = 0; $i -lt $lines.Count; $i++) {
    if ($lines[$i] -match $Pattern) {
      $start = [Math]::Max(0, $i - $Context)
      $end = [Math]::Min($lines.Count - 1, $i + $Context)
      Write-Output ("=== {0}:{1} ===" -f $f.Name, ($i + 1))
      for ($j = $start; $j -le $end; $j++) {
        Write-Output $lines[$j]
      }
      Write-Output ''
      $count++
      if ($count -ge $Limit) {
        Write-Output ("已达到上限 {0} 条，使用 -Limit 调整。" -f $Limit)
        return
      }
    }
  }
}
Write-Output ("共 {0} 条匹配。" -f $count)
