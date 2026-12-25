# z1lyA-kit · 科研与学习技能箱

个人沉淀的 AI Agent 技能集合，覆盖学术研究全流程（种子文献探索 → 文献批处理 → 论文/综述成稿 → 学术汇报 PPT）以及自主学习与项目复盘。

## 学术研究流水线

```text
zjj-paper-guide          种子论文带读与领域探索
  │  探索交接卡
  ▼
zjj-lit-pipeline         检索 · 下载 · 抽文 · 笔记 · 索引
  │  notes/ + index.csv
  ▼
zjj-academic-writing     综述 · 论文 · 文字稿成稿（.docx 审计）
  │  定稿与图表
  ▼
zjj-slidecraft           学术汇报 PPT（.pptx 审计）
```

| 技能 | 说明 | 目录 |
| --- | --- | --- |
| **zjj-paper-guide** | 面向研究者：种子论文逐节交互式带读、三向滚雪球检索、家族地图与交接卡生成 | [zjj-paper-guide/](zjj-paper-guide/) |
| **zjj-lit-pipeline** | 面向 AI 与脚本：中英文检索、下载 PDF、双栏重排/OCR 抽文、结构化笔记与索引体检 | [zjj-lit-pipeline/](zjj-lit-pipeline/) |
| **zjj-academic-writing** | 综述、论文与文字稿写作规范（`python-docx` + `matplotlib`）及 `.docx` 自动审计 | [zjj-academic-writing/](zjj-academic-writing/) · [独立仓库](https://github.com/z1lyA/zjj-academic-writing) |
| **zjj-slidecraft** | 阶梯阴影导航栏、5 档字号、防孤标点结论条、Morph 平滑切换及 `.pptx` 自动审计 | [zjj-slidecraft/](zjj-slidecraft/) · [独立仓库](https://github.com/z1lyA/zjj-slidecraft) |

## 学习与项目复盘

| 技能 | 说明 | 目录 |
| --- | --- | --- |
| **zjj-quick-learn** | 6 种场景化学习方法引导（阶梯 / 20% / 考官 / 速查表 / 筛选 / 费曼） | [zjj-quick-learn/](zjj-quick-learn/) |
| **zjj-project-distill** | 将代码项目炼化为「环境配置 / 项目复盘 / 面试导论」三份文档 | [zjj-project-distill/](zjj-project-distill/) |

## 安装

克隆本仓库，按需将技能目录复制到 Agent 的 skills 目录（如 `~/.agents/skills/` 或 `~/.workbuddy/skills/`）：

```bash
git clone https://github.com/z1lyA/z1lyA-kit.git

# 学术研究流水线
cp -r z1lyA-kit/zjj-paper-guide z1lyA-kit/zjj-lit-pipeline z1lyA-kit/zjj-academic-writing z1lyA-kit/zjj-slidecraft ~/.agents/skills/

# 学习与项目复盘
cp -r z1lyA-kit/zjj-quick-learn z1lyA-kit/zjj-project-distill ~/.agents/skills/
```

也可单独克隆以下独立仓库：

```bash
git clone https://github.com/z1lyA/zjj-academic-writing.git ~/.agents/skills/zjj-academic-writing
git clone https://github.com/z1lyA/zjj-slidecraft.git ~/.agents/skills/zjj-slidecraft
```

## 仓库结构

```text
z1lyA-kit/
├── zjj-paper-guide/          # SKILL.md + scripts/search_helper.py
├── zjj-lit-pipeline/         # SKILL.md + scripts/ + templates/
├── zjj-academic-writing/     # SKILL.md + scripts/audit_docx.py
├── zjj-slidecraft/           # SKILL.md + scripts/slidecraft_base.py
├── zjj-quick-learn/          # SKILL.md
├── zjj-project-distill/      # SKILL.md
├── LICENSE
└── README.md
```

## License

[MIT](LICENSE)
