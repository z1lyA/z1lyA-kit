# zjj-lit-pipeline · 文献批处理流水线

学术研究流水线的**第 ② 环（面向 AI / 脚本）**，承接 [`zjj-paper-guide`](../zjj-paper-guide/) 的探索结果，服务下游 [`zjj-academic-writing`](../zjj-academic-writing/)。

把学术文献的「检索 → 下载 PDF → 抽文字（含双栏重排与扫描件 OCR）→ 结构化阅读笔记 → 机读索引」固化成可重复的磁盘资产，让后续写作会话**只读笔记与索引，不重读 PDF**。

## 目录结构

```text
zjj-lit-pipeline/
├── README.md
├── SKILL.md                  # 技能主指令（铁律、目录约定、检索/下载/回看契约）
├── scripts/
│   ├── pdf2txt.py            # PDF 转纯文本（双栏栏序重排 + 扫描件 OCR 兜底）
│   └── build_index.py        # 扫描 notes/*.md 生成 index.csv / index.md 并体检
└── templates/
    └── note.md               # 固定 YAML 头与正文小节的阅读笔记模板
```

## 适用场景

- “把这批文献收了” / “建文献库” / “做综述的取证工作” / “整理阅读笔记供写作使用”

## 核心流程

1. **统一 citekey**：`<第一作者姓><年份><短词>`（全小写无空格），贯穿 `pdf/`、`corpus/`、`notes/` 与索引。
2. **检索与下载**：英文走 OpenAlex / Crossref API；中文通过浏览器工具检索知网/万方并严格限速。
3. **抽取正文**：`python scripts/pdf2txt.py --pdf pdf/<citekey>.pdf --out corpus/<citekey>.txt`（扫描件加 `--ocr --dpi 200`）。
4. **结构化笔记**：基于 `templates/note.md` 编写 `notes/<citekey>.md`，诚实标注 `verified`（`fulltext` / `abstract` / `metadata`）。
5. **生成索引与体检**：`python scripts/build_index.py --root .`，产出 `表格/index.csv` 与 `表格/index.md`。

## 依赖

- `scripts/build_index.py` 仅依赖 Python 标准库。
- `scripts/pdf2txt.py` 需要 `pymupdf`；扫描件 OCR 模式需额外安装 `rapidocr-onnxruntime`。

## 安装

把本文件夹复制到你的 Agent 的 skills 目录即可（如 `~/.agents/skills/zjj-lit-pipeline/` 或 `~/.workbuddy/skills/zjj-lit-pipeline/`）。
