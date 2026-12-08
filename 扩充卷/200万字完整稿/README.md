# 200 万字完整稿（分片存储）

由于企业代理对单次上传有大小限制（约 80–100KB），本目录把
200 万字完整稿按约 80KB 分片存储。分片按文件名排序即为正文顺序。

## 本地还原

在仓库根目录执行（Windows PowerShell）：

```powershell
$parts = Get-ChildItem "扩充卷/200万字完整稿/part*.txt" | Sort-Object Name
$out = "美国法典通读研究——美国法律体系对低收入人群的压榨机制（去重合并·带目录版）.txt"
$fs = [IO.File]::Create($out)
try {
  foreach ($p in $parts) {
    $b = [IO.File]::ReadAllBytes($p.FullName)
    $fs.Write($b, 0, $b.Length)
  }
} finally { $fs.Close() }
```

或使用 Git Bash：

```bash
cat 扩充卷/200万字完整稿/part*.txt > "美国法典通读研究——美国法律体系对低收入人群的压榨机制（去重合并·带目录版）.txt"
```

## 统计

- 分片数：272（part001–part272，见 `manifest.json`）
- 总字符数：10,963,447（含真实英文法条原文）
- 其中汉字：2,304,981

## 说明

主文件（单文件版）超过企业代理的单次上传上限，因此以分片形式
入库。分片拼接后的内容与本地 `final.txt` 一致；如需单文件版，
运行上面的还原命令即可。
