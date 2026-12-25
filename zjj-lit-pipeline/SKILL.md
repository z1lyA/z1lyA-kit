---
name: zjj-lit-pipeline
description: 面向 AI 与脚本的文献批处理流水线（学术流水线第②环，承接 zjj-paper-guide，服务下游 zjj-academic-writing）：中英文检索 → 下载 PDF → 抽文字（含扫描件 OCR 与双栏栏序重排）→ 结构化阅读笔记 → 机读索引。当用户已完成领域探索并说"把这批文献收了""建文献库""跑文献流水线""做综述取证""整理阅读笔记供写作使用"时触发。
---

# zjj-lit-pipeline —— 文献批处理流水线

把"检索 → 下载 → 读 → 记 → 索引"固化成可重复的磁盘资产，让后续写作会话**只读笔记与索引，不重读 PDF**。

> **流水线定位（第 ② 环 · 面向 AI/脚本）**：若研究方向与边界尚未确定，建议先用 **`zjj-paper-guide`** 从种子文献做交互式带读与滚雪球探索；确认好关键词、检索式与「探索交接卡」后再进入本技能批处理，产出笔记与索引供 **`zjj-academic-writing`** 成稿与 **`zjj-slidecraft`** 做汇报。

本 skill 提供目录约定、工具脚本与硬规则，可按项目需要配合自定义字段口径与限速规则使用。

---

## 0. 铁律

1. **一个 citekey 贯穿到底**：`<第一作者姓><年份><短词>`，全小写无空格（`qian2026leverage`；中文 `王浩2024协同安全`）。PDF / txt / md / 索引 / 参考文献全用同一个名字，任何环节不改名。
2. **`verified` 必须诚实**：只读了摘要就写 `abstract`，读了全文才写 `fulltext`。**禁止拿摘要冒充全文**——这是整个库唯一会崩的地方。
3. **抽不出字就标 `lowtext` 并报出来**，不要猜内容。
4. **限速**：知网单次 ≤10 篇、篇间隔 ≥8 s、24 h ≤90 篇。风控就停手记录，不硬闯。

---

## 1. 目录（固定在项目根下）

```
<项目>\
├─ pdf\       <citekey>.pdf
├─ corpus\    <citekey>.txt        # 栏序已重排，可直接 grep
├─ notes\     <citekey>.md         # YAML 头 + 固定小节
└─ 表格\      index.csv  index.md  # 由脚本生成，不手改
```

---

## 2. 检索

| 目标 | 通道 | 要点 |
|---|---|---|
| 英文主题检索 | `web_fetch` → `https://api.openalex.org/works?search=<词>&per-page=25&select=id,doi,title,publication_year,primary_location,authorships,cited_by_count` | 免 key；无 key 时按 IP 共享日额度，攒好关键词再查 |
| 题录校验 | `https://api.crossref.org/works/<DOI>` | 拿卷/期/页/作者全名 |
| 中文检索 | `browser-skill`（`bsk_*`）驱动已登录浏览器 → 知网/万方 | 先用 `bsk status` 确认 `browsers connected ≥1` |
| 通用网页搜索 | 视当前 Agent 环境而定（若 `web_search` 不可用） | 用浏览器搜，或走上面两个 API |

知网取题录的省力姿势：结果页勾选若干条 → 「导出/参考文献」→ 读页面文本，比逐篇点开快得多。

---

## 3. 下载

1. 开放获取直链 → `pwsh` 的 `Invoke-WebRequest -OutFile pdf\<citekey>.pdf`。
2. 需登录态 → `browser-skill` 的 `bsk_interact({action:"download", session, target, output:"...\\pdf\\<citekey>.pdf"})`。浏览器原生下载带 cookie 与 Referer，能避开知网「来源应用不正确(01)」。
3. 校验：文件头 `%PDF`、> 20 KB、页数 > 1。不合格删掉重来。

---

## 4. 抽文字

```bash
python scripts/pdf2txt.py --pdf pdf/qian2026leverage.pdf --out corpus/qian2026leverage.txt
# 扫描件（自动判定无文字层 → 需要 --ocr）
python scripts/pdf2txt.py --pdf pdf/xxx.pdf --out corpus/xxx.txt --ocr --dpi 200
```

脚本行为：
- 有文字层：用 `page.get_text("blocks")` 取块 + 坐标，**按栏重排**（双栏页左右分栏、栏内按 y 排序），避免左右栏串行。
- 无文字层：`--ocr` 时渲染 200 dpi → `rapidocr-onnxruntime` 识别 → 同样按框坐标重排。单页约 30 s，只对必要篇目开。
- 输出首行：`# citekey | 标题 | 年份 | 来源 | (ocr)`；末行附 `pages=… chars=… lowtext=…` 供质检。
- 返回码：`0` 正常；`2` 判定需要 OCR 但没给 `--ocr`；`3` 抽取结果过少。

---

## 5. 笔记

用 `templates/note.md` 复制一份到 `notes/<citekey>.md`，**YAML 头字段不许增删改名**（索引脚本按它解析）：

```yaml
citekey, title, year, journal, doi, lang,
region,        # 国家/省域/流域/城市/县域/灌区/格网/全球
elements,      # WEF / WEFC / WEFE / WE / 其他
scale,         # 全球/国家/省域/流域/城市/县域/灌区/格网/像元
data,          # 具体数据集名，不写"统计数据"
methods,       # 方法族名列表，不写论文自造模型名
class,         # 解析 / 核算 / 优化 / 综述
quality,       # high / medium / low
verified       # fulltext / abstract / metadata
```

正文小节固定：一句话结论 / 研究对象与边界 / 数据 / 方法 / 主要发现 / 局限 / 可直接引用的句子（带页码）/ 对当前任务的用处 / 待核。

---

## 6. 索引

```bash
python scripts/build_index.py --root .
```

扫描 `notes/*.md` 的 YAML 头 + `pdf/`、`corpus/` 的实际存在情况，生成 `表格/index.csv` 与 `表格/index.md`，并报告：缺 PDF 的、`verified=abstract` 的、`lowtext` 的、字段缺项的。**每次增改笔记后重跑，别手改索引。**

---

## 7. 回看契约（写作会话怎么用这个库）

```powershell
Select-String -Path notes\*.md -Pattern 'scale: (格网|像元)'
Select-String -Path notes\*.md -Pattern 'methods: .*CGE' -List
Select-String -Path corpus\*.txt -Pattern 'Region-Grid' -List
Get-Content notes\qian2026leverage.md -TotalCount 40
```

顺序永远是：**索引定位 → 笔记取判词 → 必要时才 grep 原文**。不要为了"看看"而重读 PDF。

---

## 8. 常见坑

- **双栏串行**：这是中文期刊最常见的坑，`pdf2txt.py` 已处理；若发现串行，检查该页是否有跨栏标题块（宽度 > 60% 页宽会被判为整栏）。
- **扫描件**：扫描版 PDF 与政策 OCR 原件本身没有文字层，抽不出字是正常的，需改用 `--ocr`，别当失败。
- **rapidocr 首次运行**会下载模型（约十几 MB），耐心等。
- **bsk 版本必须与浏览器扩展协议匹配**：daemon 协议低于扩展的 `min_compatible_protocol` 会被踢（日志 `kicked: … protocol`）。遇到连接失败时，核对并固定与浏览器扩展匹配的 `bsk` 版本。
