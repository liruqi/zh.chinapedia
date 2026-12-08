#!/usr/bin/env python
"""列出仍缺中文条目的英文维基数学词条（按被引用次数排序）。

输入是 ``scripts/wiki_refs_collect.py`` 产出的 JSON；输出 JSON + 制表符分隔的 txt。

覆盖判定三路并用，任何一路命中即视为「已有条目」：

1. 文件名 / frontmatter ``title`` 与中文维基标题（去标点后）相同；
2. 首段 ``**中文**（英语：alias）`` 中登记的英文别名出现在首段；
3. 英文标题（含、去括号注释两种写法）整体出现在首段里，兼容开头格式不规范的旧条目。

注意：首段正文含大量 ``[文字](https://…)`` 链接，规范化时**不能**先删除括号内容，
否则会把别名连同链接一起吞掉；只有候选标题才做「去括号」处理。

用法::

    python scripts/wiki_refs_todo.py
    python scripts/wiki_refs_todo.py --refs scratch/wiki_refs.json --docs docs/math --top 40
"""

import argparse
import glob
import json
import os
import re
import sys
import unicodedata

BOLD_EN = re.compile(r"\*\*(.+?)\*\*\s*[（(]\s*英语[：:]\s*(.+?)\s*[)）]")
FRONT = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n", re.S)

MATH_CAT = (
    "mathematic", "number theory", "algebra", "analysis", "geometry",
    "topology", "logic", "statistics", "probability", "combinatorics",
    "functions", "numbers", "equations", "theorems", "conjectures",
    "sequences", "polynomials", "graph theory", "set theory",
    "category theory", "numerical", "cryptograph", "coding theory",
    "dynamical systems", "field theory",
)
PERSON_CAT = (
    "births", "deaths", "living people", "people from", "people of",
    "mathematicians", "number theorists", "scientists", "academics",
    "fellows of", "members of", "presidents of", "alumni",
)
ORG_CAT = (
    "journal", "magazine", "institute", "universit", "college", "school",
    "awards", "prizes", "organizations", "foundations", "societies",
    "books", "textbooks", "publications", "software", "websites",
    "programming language", "proof assistant", "companies",
)
PERSON_DESC = re.compile(
    r"\b(mathematician|physicist|logician|astronomer|scientist|philosopher|"
    r"computer scientist|statistician|economist|engineer|professor|"
    r"born|died)\b",
    re.I,
)


def read(path):
    """按 UTF-8 读取，失败或出现替换字符时回退 GBK（仓库里有历史文件是 GBK）。"""
    raw = open(path, "rb").read()
    for enc in ("utf-8", "gb18030"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", "replace")


def squash(s):
    """小写、只保留字母数字与汉字，用于宽松匹配。"""
    s = unicodedata.normalize("NFKD", s).lower().replace("_", " ")
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", s)


def keys_of(title):
    """英文标题的两种规范化写法：去括号 / 保留括号。"""
    out = {squash(title), squash(re.sub(r"\([^)]*\)", "", title))}
    return {k for k in out if k}


def load_covered(docs):
    """返回 (已用中文名集合, 首段规范化文本列表)。"""
    names, heads = set(), []
    for path in sorted(glob.glob(os.path.join(docs, "*.md"))):
        base = os.path.basename(path)[:-3]
        text = read(path)
        names.add(squash(base))
        m = FRONT.match(text)
        if m:
            for line in m.group(1).splitlines():
                if line.startswith("title:"):
                    names.add(squash(line.split(":", 1)[1].strip().strip('"')))
        head = text.split("\n## ", 1)[0]
        scan = squash(head)
        for m2 in BOLD_EN.finditer(head):
            for alias in re.split(r"[;,，；、/]", m2.group(2)):
                scan += squash(alias)
        heads.append(scan)
    return names, heads


def is_topic(r):
    cats = " | ".join(r.get("cats") or []).lower()
    desc = (r.get("desc") or "").lower()
    if any(k in cats for k in PERSON_CAT) or PERSON_DESC.search(desc):
        return False
    if any(k in cats for k in ORG_CAT):
        return False
    return any(k in cats for k in MATH_CAT)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--refs", default="scratch/wiki_refs.json", help="外链元数据 JSON")
    ap.add_argument("--docs", default="docs/math", help="已建条目目录")
    ap.add_argument("--out", default="scratch/wiki_todo.json", help="输出 JSON")
    ap.add_argument("--top", type=int, default=40, help="终端打印前 N 条")
    args = ap.parse_args(argv)

    refs = json.load(open(args.refs, encoding="utf-8"))
    names, heads = load_covered(args.docs)

    todo, skipped = [], {"missing": 0, "covered": 0, "not_math": 0, "zh_exists": 0}
    for r in refs:
        if r.get("missing"):
            skipped["missing"] += 1
            continue
        zh = squash(r.get("zh") or "")
        if zh and zh in names:
            skipped["zh_exists"] += 1
            continue
        if any(k in h for h in heads for k in keys_of(r["title"])):
            skipped["covered"] += 1
            continue
        if not is_topic(r):
            skipped["not_math"] += 1
            continue
        todo.append(r)

    todo.sort(key=lambda r: (-len(r.get("files") or []), r["title"]))
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(todo, fh, ensure_ascii=False, indent=1)

    txt = os.path.splitext(args.out)[0] + ".txt"
    with open(txt, "w", encoding="utf-8") as fh:
        for i, r in enumerate(todo, 1):
            fh.write(
                "%d\t%d\t%s\t%s\t%s\t%s\t%s\n"
                % (
                    i,
                    len(r.get("files") or []),
                    r["title"],
                    r.get("zh") or "-",
                    r.get("len") or 0,
                    (r.get("desc") or "-").replace("\t", " "),
                    ",".join(r.get("files") or []),
                )
            )

    print("todo:", len(todo), "skipped:", skipped)
    for r in todo[: args.top]:
        print(
            "%2d\t%s\t%s\t%s"
            % (
                len(r.get("files") or []),
                r["title"],
                r.get("zh"),
                (r.get("desc") or "")[:50],
            )
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
