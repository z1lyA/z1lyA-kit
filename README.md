# z1lyA-kit · 科研学习技能箱

一套面向科研与自主学习的 AI Agent 技能（skill）集合，覆盖「读论文 → 学方法 → 炼项目」三条主线。

| 技能 | 一句话简介 | 目录 |
| --- | --- | --- |
| **paper-retriever-reading-guide** | 论文检索 + 交互式带读，逐节渐进、产出五字段速记 | [paper-retriever-reading-guide/](paper-retriever-reading-guide/) |
| **quick-learn** | 6 种场景化学习方法引导（阶梯 / 20% / 考官 / 速查表 / 筛选 / 费曼） | [quick-learn/](quick-learn/) |
| **project-distill** | 把代码项目炼化为「环境配置 / 项目复盘 / 面试导论」三份文档 | [project-distill/](project-distill/) |

## 安装

克隆本仓库，把需要的技能文件夹复制到你的 Agent 的 skills 目录（以 WorkBuddy 为例：`~/.workbuddy/skills/`）：

```bash
git clone https://github.com/z1lyA/z1lyA-kit.git
cp -r paper-retriever-reading-guide quick-learn project-distill ~/.workbuddy/skills/
```

## 仓库结构

```
<repo>/
├── paper-retriever-reading-guide/   # SKILL.md + scripts/
├── quick-learn/                     # SKILL.md
├── project-distill/                 # SKILL.md
├── LICENSE
└── README.md
```

## License

[MIT](LICENSE)
