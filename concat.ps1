# concat.ps1 —— 把 *.partNNN 分片按顺序拼回原文件
# 用法： powershell -File concat.ps1 -Base "扩充卷/卷01_Title7_SNAP_食品券.txt"
param(
  [Parameter(Mandatory=$true)][string]$Base
)
$ErrorActionPreference = 'Stop'
$parts = Get-ChildItem -Path "$Base.part*" | Sort-Object Name
if (-not $parts) { throw "未找到分片: $Base.part*" }
$out = $Base
$fs = [IO.File]::Create($out)
try {
  foreach ($p in $parts) {
    $b = [IO.File]::ReadAllBytes($p.FullName)
    $fs.Write($b, 0, $b.Length)
  }
} finally { $fs.Close() }
$bytes = [IO.File]::ReadAllBytes($out)
$md5 = ([BitConverter]::ToString([System.Security.Cryptography.MD5]::Create().ComputeHash($bytes))).Replace('-','')
Write-Output ("已拼回: $out")
Write-Output ("字节数: " + $bytes.Length)
Write-Output ("MD5: " + $md5)
