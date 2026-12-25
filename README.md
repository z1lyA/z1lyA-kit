# z1lyA-kit · 科研学习技能箱

一套面向科研与自主学习的 AI Agent 技能（skill）集合，覆盖「收文献 → 读论文 → 学方法 → 写综述/论文 → 做汇报 PPT → 炼项目」完整主线。

| 技能 | 一句话简介 | 目录 |
| --- | --- | --- |
| **lit-pipeline** | 文献流水线：检索 → 下载 PDF → 抽文字（双栏重排/OCR）→ 结构化笔记 → 机读索引 | [lit-pipeline/](lit-pipeline/) |
| **paper-retriever-reading-guide** | 论文检索 + 交互式带读，逐节渐进、产出五字段速记 | [paper-retriever-reading-guide/](paper-retriever-reading-guide/) |
| **quick-learn** | 6 种场景化学习方法引导（阶梯 / 20% / 考官 / 速查表 / 筛选 / 费曼） | [quick-learn/](quick-learn/) |
| **zjj-academic-writing** | 学术写作与成稿范式（`python-docx` + `matplotlib`），双模纯黑白排版 + 自动审计 | [zjj-academic-writing/](zjj-academic-writing/) |
| **zjj-slidecraft** | 学术汇报 PPT 制作范式（`python-pptx`），阶梯阴影导航栏 + 5 档字号 + Morph + 自动审计 | [zjj-slidecraft/](zjj-slidecraft/) |
| **project-distill** | 把代码项目炼化为「环境配置 / 项目复盘 / 面试导论」三份文档 | [project-distill/](project-distill/) |

## 安装

克隆本仓库，把需要的技能文件夹复制到你的 Agent 的 skills 目录（以 WorkBuddy 为例：`~/.workbuddy/skills/`，其他 Agent 如 `~/.agents/skills/`）：

```bash
git clone https://github.com/z1lyA/z1lyA-kit.git
cp -r lit-pipeline paper-retriever-reading-guide quick-learn zjj-academic-writing zjj-slidecraft project-distill ~/.workbuddy/skills/
```

## 仓库结构

```
<repo>/
├── lit-pipeline/                    # SKILL.md + scripts/ + templates/
├── paper-retriever-reading-guide/   # SKILL.md + scripts/
├── quick-learn/                     # SKILL.md
├── zjj-academic-writing/            # SKILL.md + scripts/
├── zjj-slidecraft/                  # SKILL.md + scripts/
├── project-distill/                 # SKILL.md
├── LICENSE
└── README.md
```

## License

[MIT](LICENSE)
