#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zjj-paper-guide —— 种子论文带读与领域探索辅助脚本
功能：
  1) build_queries     : 由关键词生成 知网 / 万方 / Web of Science 高级检索表达式
  2) reading_checklist : 生成「带读清单」Markdown 模板（固定阅读顺序 + 五字段速记模板）
  3) make_link         : 生成可点击的文献查看链接（DOI 优先，否则 Google Scholar）
  4) format_lit_list   : 由分组 JSON 生成带 🔗 链接的优先级相关文献清单
  5) handoff_card      : 生成交给 zjj-lit-pipeline 的「探索交接卡」模板
"""
import argparse
import json
import urllib.parse


def build_queries(keywords, title=None):
    """由关键词构造三大库的高级检索表达式。"""
    kws = [k.strip() for k in keywords if k.strip()]
    if not kws:
        return {}
    cnki = " * ".join(f"SU=('{k}')" for k in kws)
    wanfang = " and ".join(f'主题:("{k}")' for k in kws)
    wos = " AND ".join(f'TS=("{k}")' for k in kws)
    return {
        "CNKI(知网)专业检索": cnki,
        "万方高级检索": wanfang,
        "Web of Science": wos,
    }


def reading_checklist(title, keywords):
    """生成带读清单 Markdown（对齐 SKILL.md 交互式带读流程）。"""
    t = title or "（待填论文题名）"
    kws = "、".join(keywords) if keywords else "（待提取）"
    return f"""# 带读清单：{t}

> 关键词：{kws}
> 用法：先做开场导读（定位与家族地图），再按下面顺序**逐节读、每节末说两句并等确认**；读完决定是继续滚雪球追读，还是输出交接卡给 `zjj-lit-pipeline`。

## 开场导读（必做）
- 研究定位 / 家族地图：这篇在领域里的位置？与已读同族论文的层级关系（基础版/描述 vs 推演版/升级；母版 vs 应用篇）
- 方法脊梁一句话：用骨架逻辑串起与已读论文的承接
- 本次路线：建议精读哪些节、哪些节只抓结论

## 推荐阅读顺序（唯一默认顺序）
1. **题目** — 据题推测内容；读完想“换作我怎么一句话概括”
2. **摘要** — 四要素表：目的 / 方法 / 结果 / 结论（齐不齐）
3. **关键词** — 归类：学科 / 对象 / 方法 / 时段 / 地区（同步攒检索词）
4. **引言（重点）** — 科学问题？找转折词看“宏观→最直接相关研究”的不足；用「引言 6 步框架」反向拆解
5. **讨论和结论** — 是否响应引言问题？与摘要一致？是否客观述不足（有无专门 Limitations 节）？
6. **数据和方法** — 技术路线框图？新颖方法/差异点？数据来源与可靠性表？
7. **过程和结果** — 列图表 → 看规律 → 与原作者解读对比（文字描述，不贴截图）
8. **参考文献（探索锚点）** — 标出经典源头与近五年关键脉络，作为下一轮滚雪球入口

## 五字段速记模板（单篇收尾）
- **针对问题**：（最好一句话，清楚优先）
- **解决方法**：（最好一句话）
- **贡献**：（最好一句话）
- **总结**：（微缩文章：方法骨架 / 数据来源或关键假设 / 核心结论，凝练不堆分点）
- **思考**：（先写「问题描述」→ 再用箭头引出新想法/可拓展点）
"""


def make_link(title, doi=None):
    """生成可点击的文献查看链接：有 DOI 走 doi.org，否则走 Google Scholar 标题检索。"""
    if doi:
        return f"https://doi.org/{doi}"
    return "https://scholar.google.com/scholar?q=" + urllib.parse.quote(title)


def format_lit_list(groups):
    """由分组数据生成「相关文献清单」Markdown（每篇附 🔗 链接）。"""
    out = ["## 相关文献清单（按探索优先级分组，点击 🔗 查看）", ""]
    for g in groups:
        out.append(f"### {g['name']}")
        for p in g["papers"]:
            link = make_link(p["title"], p.get("doi"))
            level = f" **（{p['level']}）**" if p.get("level") else ""
            why = f" — {p['why']}" if p.get("why") else ""
            out.append(
                f"{p['no']}. **{p['authors']} ({p['year']}).** *{p['title']}* {p['source']}.{level}{why} [🔗 查看]({link})"
            )
        out.append("")
    return "\n".join(out)


def handoff_card(title, keywords):
    """生成交给 zjj-lit-pipeline 批处理的「探索交接卡」模板。"""
    topic = title or "（待填研究主题）"
    kws = "、".join(keywords) if keywords else "（待填核心关键词）"
    queries = build_queries(keywords)
    query_lines = []
    if queries:
        for k, v in queries.items():
            query_lines.append(f"- **{k}**：`{v}`")
    else:
        query_lines.append("- （提供 `--keywords` 可自动生成知网 / 万方 / WoS 检索式）")
    queries_md = "\n".join(query_lines)
    return f"""# 探索交接卡：{topic}

> 用途：完成 `zjj-paper-guide` 探索并确认方向后，将本卡片直接交给 `zjj-lit-pipeline` 执行批量收文、抽文、结构化笔记与建索引。

## 1. 确认后的研究问题与边界
- **核心问题**：
- **子维度 / 分支**：
- **纳入标准**（时间窗 / 尺度 / 要素 / 语言）：
- **排除标准**：

## 2. 定版关键词与检索式
- **关键词池**：{kws}
{queries_md}

## 3. 已筛出的种子与必读文献清单
| 建议 citekey | 题名 / DOI 或链接 | 角色 (seed/core/compare) | 当前深度 (fulltext/abstract/metadata) | 备注 |
| --- | --- | --- | --- | --- |
|  |  | seed |  |  |

## 4. 交给 `zjj-lit-pipeline` 的字段口径建议
- `region` 取值约定：
- `elements` 取值约定：
- `scale` 取值约定：
- `class` 取值约定：
"""


def main():
    ap = argparse.ArgumentParser(description="zjj-paper-guide - 种子论文带读与领域探索辅助脚本")
    ap.add_argument("--keywords", nargs="*", default=[], help="核心关键词，如 --keywords 土地利用 遥感 城市")
    ap.add_argument("--title", default="", help="论文题名或研究主题（用于带读清单 / 交接卡 / 单条链接）")
    ap.add_argument("--doi", default="", help="配合 --title 生成单条文献链接（优先 doi.org）")
    ap.add_argument("--json", default="", help="文献清单分组 JSON 路径（--mode list 时使用）")
    ap.add_argument("--mode", choices=["query", "checklist", "all", "list", "link", "handoff"], default="all")
    args = ap.parse_args()

    if args.mode == "link":
        if not args.title:
            print("[提示] --mode link 需要 --title。")
        else:
            print(make_link(args.title, args.doi or None))
        return

    if args.mode == "list":
        if not args.json:
            print("[提示] --mode list 需要 --json 指向分组 JSON。")
        else:
            with open(args.json, encoding="utf-8") as f:
                data = json.load(f)
            print(format_lit_list(data.get("groups", [])))
        return

    if args.mode == "handoff":
        print(handoff_card(args.title, args.keywords))
        return

    if args.mode in ("query", "all"):
        queries = build_queries(args.keywords, args.title)
        if not queries:
            print("[提示] 未提供关键词，无法生成检索式。示例：--keywords 土地利用 遥感 城市")
        else:
            for k, v in queries.items():
                print(f"【{k}】\n{v}\n")

    if args.mode in ("checklist", "all"):
        print(reading_checklist(args.title, args.keywords))


if __name__ == "__main__":
    main()
