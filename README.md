# z1lyA-kit · 科研与学习技能箱

一套统一命名为 `zjj-*` 的 AI Agent 技能（skill）集合，分为两条清晰主线：

- **学术研究流水线**：从「面向人的领域探索」出发，经由「面向 AI/脚本的文献批处理」，再到「论文/综述成稿」与「学术汇报 PPT」。
- **通用学习与复盘**：独立于学术流水线之外的自主学习引导与代码项目炼化工具。

---

## 一、学术研究流水线（核心主线）

```mermaid
flowchart LR
    A["① zjj-paper-guide<br/>种子论文带读与领域探索<br/>（面向人）"]
    B["② zjj-lit-pipeline<br/>检索 / 下载 / 抽文 / 笔记 / 索引<br/>（面向 AI 与脚本）"]
    C["③ zjj-academic-writing<br/>文献综述 / 论文 / 文字稿成稿<br/>（纯黑白双模排版 + 自动审计）"]
    D["④ zjj-slidecraft<br/>学术汇报 PPT 制作<br/>（5 档字号 + Morph + 自动审计）"]

    A -- "探索交接卡<br/>（边界 / 检索式 / 种子清单）" --> B
    B -- "notes/*.md + index.csv" --> C
    C -- "定稿结论与图表" --> D
```

> **核心分工**：`zjj-paper-guide` 用于**确认方向之前的探索期**——你带着一篇种子文献逐节读懂、滚雪球拓展、画清家族地图；确认边界与关键词后，再交接给 `zjj-lit-pipeline` 让 AI 和脚本批量建立磁盘文献库，避免没想清楚就盲目跑批处理。

| 阶段 | 技能 | 面向 | 一句话职责 | 目录 / 独立仓库 |
| --- | --- | --- | --- | --- |
| ① 探索与带读 | **zjj-paper-guide** | 人 | 种子文献逐节交互式带读 + 三向滚雪球拓展 + 家族地图 + 产出「探索交接卡」 | [zjj-paper-guide/](zjj-paper-guide/) |
| ② 文献流水线 | **zjj-lit-pipeline** | AI / 脚本 | 批量检索、下载 PDF、双栏重排/OCR 抽文、结构化阅读笔记与机读索引体检 | [zjj-lit-pipeline/](zjj-lit-pipeline/) |
| ③ 写作与成稿 | **zjj-academic-writing** | 人机协同 | 文献综述/论文/文字稿写作规范（`python-docx` + `matplotlib`）+ `.docx` 自动审计 | [zjj-academic-writing/](zjj-academic-writing/) · [独立仓库](https://github.com/z1lyA/zjj-academic-writing) |
| ④ 汇报 PPT | **zjj-slidecraft** | 人机协同 | 阶梯阴影导航栏、5 档字号、防孤标点结论条、Morph 平滑切换 + `.pptx` 自动审计 | [zjj-slidecraft/](zjj-slidecraft/) · [独立仓库](https://github.com/z1lyA/zjj-slidecraft) |

---

## 二、通用学习与复盘技能

以下技能可随时单独使用，不强依赖上面的学术流水线：

| 技能 | 适用场景 | 一句话职责 | 目录 |
| --- | --- | --- | --- |
| **zjj-quick-learn** | 学习新主题 / 备考 / 补基础 | 6 种场景化学习方法引导（阶梯 / 20% / 考官 / 速查表 / 筛选 / 费曼） | [zjj-quick-learn/](zjj-quick-learn/) |
| **zjj-project-distill** | 项目结束 / 复盘 / 准备面试 | 把代码项目炼化为「环境配置 / 项目复盘 / 面试导论」三份文档 | [zjj-project-distill/](zjj-project-distill/) |

---

## 三、安装与使用

克隆本仓库，把需要的技能目录复制到你的 Agent 的 skills 目录（例如 `~/.agents/skills/` 或 `~/.workbuddy/skills/`）：

```bash
git clone https://github.com/z1lyA/z1lyA-kit.git

# 学术研究流水线（4 件套）
cp -r z1lyA-kit/zjj-paper-guide z1lyA-kit/zjj-lit-pipeline z1lyA-kit/zjj-academic-writing z1lyA-kit/zjj-slidecraft ~/.agents/skills/

# 通用学习与复盘（按需复制）
cp -r z1lyA-kit/zjj-quick-learn z1lyA-kit/zjj-project-distill ~/.agents/skills/
```

若只需单独使用写作或 PPT 技能，也可以直接克隆对应独立仓库：

```bash
git clone https://github.com/z1lyA/zjj-academic-writing.git ~/.agents/skills/zjj-academic-writing
git clone https://github.com/z1lyA/zjj-slidecraft.git ~/.agents/skills/zjj-slidecraft
```

---

## 四、仓库结构

```text
z1lyA-kit/
├── zjj-paper-guide/          # 学术流水线①：SKILL.md + scripts/search_helper.py
├── zjj-lit-pipeline/         # 学术流水线②：SKILL.md + scripts/ + templates/
├── zjj-academic-writing/     # 学术流水线③：SKILL.md + scripts/audit_docx.py
├── zjj-slidecraft/           # 学术流水线④：SKILL.md + scripts/slidecraft_base.py
├── zjj-quick-learn/          # 通用学习：SKILL.md
├── zjj-project-distill/      # 项目复盘：SKILL.md
├── LICENSE
└── README.md
```

## License

[MIT](LICENSE)
