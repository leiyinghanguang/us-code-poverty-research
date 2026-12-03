# 美国法典全文（纯文本）

本目录是 **U.S. Code 全文** 的纯文本版本，按 Title 分文件。

## 来源与版本

- 来源：<https://uscode.house.gov/>
- 发布点：Public Law 119-149（2026-11-23）
- 下载包：`htm_uscAll@119-149.zip`（约 85 MB）
- 转换：`scripts/usc_to_text.py`（去 HTML 标签、解码实体、按 Title 合并）
- 版权：美国政府作品，公有领域（public domain）

## 规模

- 文件数：54 个 Title
- 总字符数：**336,328,295**（约 3.36 亿）
- 总体积：约 323 MB
- 最大单文件：`Title-42.txt`（约 57 MB）

完整统计见 [`INDEX.md`](INDEX.md)。

## 文件命名

```
Title-01.txt   Title 1  — General Provisions
Title-02.txt   Title 2  — The Congress
...
Title-42.txt   Title 42 — The Public Health and Welfare
...
Title-54.txt   Title 54 — National Park Service and Related Programs
```

## 搜索

### PowerShell

```powershell
# 在 Title 42 中搜索 "1382b"
.\scripts\search_usc.ps1 -Pattern "1382b" -Title 42

# 在所有 Title 中搜索
.\scripts\search_usc.ps1 -Pattern "undue hardship"
```

### Git Bash / Linux

```bash
# 在 Title 42 中搜索
./scripts/search_usc.sh 1382b 42

# 在所有 Title 中搜索
./scripts/search_usc.sh "undue hardship"
```

### 直接 grep

```bash
grep -n "1382b" 美国法典全文/Title-42.txt | head
```

## 注意

- 文本包含条文正文、注释、表格等，不只是 Section 正文。
- HTML 转换保留了少量空行与空格，不影响检索。
- 条文可能随公法更新；具体适用以最新官方版本为准。
- 本目录是「原文」，不是法律意见。
