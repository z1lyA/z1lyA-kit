#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
学术论文检索与带读助手 —— 辅助脚本
功能：
  1) build_queries : 由关键词生成 知网 / 万方 / Web of Science 高级检索表达式
  2) reading_checklist : 生成「带读清单」Markdown 模板（阅读顺序 + 每节引导问题 + 五字段总结模板）

所有规则对应本 skill 的读法与检索方法（详见 SKILL.md）：
  检索式构造与带读清单均以此为唯一依据。
"""
import argparse
import sys
import urllib.parse
import json


def build_queries(keywords, title=None):
    """由关键词构造三大库的高级检索表达式。"""
    kws = [k.strip() for k in keywords if k.strip()]
    if not kws:
        return {}
    # 知网专业检索：SU=('a' * 'b')，* 表示 AND
    cnki = " * ".join(f"SU=('{k}')" for k in kws)
    # 万方高级检索：主题:("a" and "b")
    wanfang = " and ".join(f'主题:("{k}")' for k in kws)
    # Web of Science：TS=("a" AND "b")
    wos = " AND ".join(f'TS=("{k}")' for k in kws)
    return {
        "CNKI(知网)专业检索": cnki,
        "万方高级检索": wanfang,
        "Web of Science": wos,
    }


def reading_checklist(title, keywords):
    """生成带读清单 Markdown（顺序与字段格式对齐 SKILL.md 功能二）。"""
    t = title or "（待填论文题名）"
    kws = "、".join(keywords) if keywords else "（待提取）"
    md = f"""# 带读清单：{t}

> 关键词：{kws}
> 用法：先做开场导读，再按下面顺序**逐节读、每节末答 checkpoint、由用户定节奏**；不一次倒光。

## 开场导读（必做，逐节前先给地图）
- 研究定位 / 家族地图：这篇在领域什么位置？与已读同族论文的层级关系（基础版/描述 vs 推演版/升级；同方向母版 vs 应用篇）
- 方法脊梁一句话：用骨架逻辑串起与已读论文的承接（例如几篇论文共享的某一核心关系式 / 思路）
- 本次路线：建议精读哪些节、哪些仅看结论

## 推荐阅读顺序（本 skill 唯一顺序）
1. **题目** — 推测内容；读完想"换作你如何一句话表达"
2. **摘要** — 四要素表：目的 / 方法 / 结果 / 结论（齐不齐）
3. **关键词** — 属哪类：学科 / 对象 / 方法 / 时段 / 地区
4. **引言（重点）** — 科学问题？**找转折词**看"宏观→最直接相关研究"的不足；并用「引言 6 步框架」反向拆解（背景重要性→A/B/C 分类→B,C 不足→A 类最新不足→本文方案→本文框架）
5. **讨论和结论** — 是否响应引言问题？与摘要一致？是否客观述不足（有无专门 Limitations 节）？
6. **数据和方法** — 技术路线框图？独到方法/手段？数据来源可靠？（对照红线：忌笼统/抄录/罗列常用方法）
7. **过程和结果** — 列图表→看规律→与原作者对比（不贴截图，按方法逐项叙述）
8. **参考文献** — 引领性/经典文献有哪些；与本研究的脉络
（读毕可做总览全文综合：领域方向？启发？漏洞/可拓展空间）

## 三读法判定
- 非常相关 + 重要参考（超越对象）→ 精读
- 前沿、对数据 / 方法 / 理论有启发 → 粗读 / 浏览
- 初学者 / 新手逐字搞清细节；老手迅速提取关键信息；高手直指问题

## 五字段总结模板（读完后填写；硬规则）
- **针对问题**：（最好一句话，清楚优先于硬压成一句）
- **解决方法**：（最好一句话）
- **贡献**：（最好一句话）
- **总结**：（微缩文章：方法骨架 / 数据来源或关键假设 / 核心结论，简练严谨、要点不丢）
- **思考**：（先写「问题描述」→ 再箭头引出 新想法 / 可拓展点 / 可能性；即"前提→想法"，而非只写箭头后）
"""
    return md


def make_link(title, doi=None):
    """生成可点击的文献查看链接：有 DOI 走 doi.org，否则走 Google Scholar 标题检索。"""
    if doi:
        return f"https://doi.org/{doi}"
    return "https://scholar.google.com/scholar?q=" + urllib.parse.quote(title)


def format_lit_list(groups):
    """由分组数据生成「相关文献清单」Markdown（每组含多篇，每篇附 🔗 链接）。
    groups: [{"name": "组名", "papers": [{"no","authors","title","source","year","why","level","doi"}]}]
    """
    out = ["## 二、相关文献清单（按阅读优先级分组，点击 🔗 可快速查看）", ""]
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


def main():
    ap = argparse.ArgumentParser(description="学术论文检索与带读助手 - 辅助脚本")
    ap.add_argument("--keywords", nargs="*", default=[], help="核心关键词，如 --keywords 土地利用 遥感 广州")
    ap.add_argument("--title", default="", help="论文题名（用于带读清单标题 / 单条链接）")
    ap.add_argument("--doi", default="", help="配合 --title 生成单条文献链接（优先 doi.org）")
    ap.add_argument("--json", default="", help="文献清单分组 JSON 路径（--mode list 时使用）")
    ap.add_argument("--mode", choices=["query", "checklist", "all", "list", "link"], default="all")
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

    if args.mode in ("query", "all"):
        queries = build_queries(args.keywords, args.title)
        if not queries:
            print("[提示] 未提供关键词，无法生成检索式。示例：--keywords 土地利用 遥感 广州")
        else:
            for k, v in queries.items():
                print(f"【{k}】\n{v}\n")

    if args.mode in ("checklist", "all"):
        print(reading_checklist(args.title, args.keywords))


if __name__ == "__main__":
    main()
