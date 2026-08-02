# paper-retriever-reading-guide · 论文检索与带读

学术论文「检索相关文献」与「交互式带读」助手。发一篇 PDF，它帮你：

- **文献检索**：提取种子论文元信息 → 构造知网 / 万方 / WoS 检索式 → 联网检索并给出带链接、标期刊级别的相关文献清单。
- **交互式带读**（核心）：逐节渐进式带读（题目 → 摘要 → 关键词 → 引言 → 讨论结论 → 数据方法 → 过程结果 → 参考文献），每节末抛 checkpoint、说两句再等你确认；最后产出五字段速记 MD。

## 适用场景

- “检索这篇 / 找相关文献” → 检索流程
- “带读这篇 / 带我读 / 导读” → 带读流程

## 依赖

- 仅用 Python 标准库，无需额外安装。
- 大 PDF 抽文可用 `pdfplumber`（`pip install pdfplumber`，可选）。
- 检索 / 联网需 Agent 具备 WebSearch / WebFetch 能力（WorkBuddy 内置）。

## 方法底座

读法与检索方法来自作者本人的科研实践与文献阅读经验沉淀（个人消化笔记），不绑定具体课程格式。

## 安装

把本文件夹复制到你的 Agent 的 skills 目录即可（WorkBuddy 为 `~/.workbuddy/skills/paper-retriever-reading-guide/`）。
