#!/usr/bin/env python
"""从 docs/math 抽取指向英文维基百科的外链，并补齐元数据。

输出 JSON 数组，每项字段：

- ``title`` 英文条目标题（已把下划线换成空格、首字母大写）
- ``files`` 引用它的本站条目
- ``missing`` 条目在英文维基不存在
- ``pageid`` / ``zh`` / ``cats`` / ``desc`` / ``len`` 页面元数据，
  其中 ``zh`` 是中文维基的对应标题（可能为繁体或 None）

每个属性单独请求，避免 ``langlinks`` 被 ``continue`` 截断。

用法::

    python scripts/wiki_refs_collect.py
    python scripts/wiki_refs_collect.py --docs docs/math --out scratch/wiki_refs.json
"""

import argparse
import glob
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import OrderedDict

UA = "zh-chinapedia/1.0 (https://github.com/liruqi/zh.chinapedia)"
API = "https://en.wikipedia.org/w/api.php"
LINK = re.compile(r"https?://en\.wikipedia\.org/wiki/([^\s)\]\"<>]+)")


def collect_titles(docs):
    """扫描目录下所有 .md，返回 {英文标题: 引用文件集合}。"""
    src = OrderedDict()
    for path in sorted(glob.glob(os.path.join(docs, "*.md"))):
        text = open(path, encoding="utf-8").read()
        for m in LINK.finditer(text):
            raw = urllib.parse.unquote(m.group(1)).rstrip(".,;")
            title, _, _anchor = raw.partition("#")
            title = title.replace("_", " ").strip()
            if not title or title.startswith("Special:"):
                continue
            if not title[0].isupper():
                title = title[0].upper() + title[1:]
            src.setdefault(title, set()).add(os.path.basename(path)[:-3])
    return src


def query(titles, prop, extra=None):
    """对一批标题查询单个 prop，自动翻页。"""
    pages = {}
    cont = {}
    while True:
        params = {
            "action": "query",
            "format": "json",
            "formatversion": "2",
            "prop": prop,
            "redirects": "1",
            "titles": "|".join(titles),
        }
        params.update(extra or {})
        params.update(cont)
        url = API + "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        data = json.load(urllib.request.urlopen(req, timeout=60))
        q = data.get("query", {})
        for p in q.get("pages", []):
            if "missing" in p:
                continue
            cur = pages.setdefault(p["title"], {"pageid": p["pageid"]})
            if prop == "langlinks":
                cur.setdefault("langlinks", []).extend(
                    l["title"] for l in p.get("langlinks", []) if l.get("lang") == "zh"
                )
            elif prop == "categories":
                cur.setdefault("categories", []).extend(
                    c["title"].replace("Category:", "") for c in p.get("categories", [])
                )
            elif prop == "pageprops":
                cur.setdefault("desc", p.get("pageprops", {}).get("wikibase-shortdesc"))
            elif prop == "info":
                cur.setdefault("len", p.get("length"))
        if "continue" in data:
            cont = {k: v for k, v in data["continue"].items() if k != "continue"}
        else:
            break
    return pages, data.get("query", {})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--docs", default="docs/math", help="要扫描的目录，默认 docs/math")
    ap.add_argument("--out", default="scratch/wiki_refs.json", help="输出 JSON 路径")
    args = ap.parse_args(argv)

    src = collect_titles(args.docs)
    titles = list(src)
    print("unique titles:", len(titles))

    meta = {}
    for i in range(0, len(titles), 50):
        batch = titles[i:i + 50]
        redirect_map = {}
        for prop, extra in (
            ("info", None),
            ("pageprops", None),
            ("categories", {"cllimit": "max"}),
            ("langlinks", {"lllimit": "max"}),
        ):
            pages, q = query(batch, prop, extra)
            for k, v in pages.items():
                cur = meta.setdefault(k, {})
                for f, val in v.items():
                    if f not in cur and val is not None:
                        cur[f] = val
            for n in q.get("normalized", []) + q.get("redirects", []):
                redirect_map[n["from"]] = n["to"]
        for k, v in redirect_map.items():
            if v in meta and k not in meta:
                meta[k] = meta[v]
        print("  %d/%d" % (i + len(batch), len(titles)))
        time.sleep(0.2)

    out = []
    for title, files in src.items():
        m = meta.get(title, {})
        row = {"title": title, "files": sorted(files)}
        if not m:
            row["missing"] = True
        else:
            row.update(
                pageid=m.get("pageid"),
                zh=(m.get("langlinks") or [None])[0],
                cats=m.get("categories") or [],
                desc=m.get("desc"),
                len=m.get("len"),
            )
        out.append(row)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("saved", len(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
