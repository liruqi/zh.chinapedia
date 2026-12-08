#!/usr/bin/env python
"""按标题批量抓取英文维基百科的 wikitext 原文。

用法::

    python scripts/fetch_wikitext.py "Group (mathematics)" "Field (mathematics)"
    python scripts/fetch_wikitext.py --out /tmp/en "Riemann–Roch theorem"

文件名由标题把空格、斜杠替换成下划线得到，例如 ``Group_(mathematics).wikitext``。
抓取走 ``action=query&prop=revisions`` 接口（直接请求 /wiki/ 会被 403），
并带自定义 User-Agent。
"""

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

UA = "zh-chinapedia/1.0 (https://github.com/liruqi/zh.chinapedia)"
API = "https://en.wikipedia.org/w/api.php"


def fetch(title, timeout=90):
    """返回 (文件名, wikitext)；条目不存在时返回 (名称, None)。"""
    params = {
        "action": "query",
        "prop": "revisions",
        "rvprop": "content",
        "rvslots": "main",
        "format": "json",
        "formatversion": "2",
        "redirects": "1",
        "titles": title,
    }
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    data = json.load(urllib.request.urlopen(req, timeout=timeout))
    page = data["query"]["pages"][0]
    name = title.replace(" ", "_").replace("/", "_")
    if "missing" in page:
        return name, None
    return name, page["revisions"][0]["slots"]["main"]["content"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("titles", nargs="+", help="英文维基条目标题（用空格，不是下划线）")
    ap.add_argument("--out", default="scratch/en", help="输出目录，默认 scratch/en")
    args = ap.parse_args(argv)

    os.makedirs(args.out, exist_ok=True)
    for title in args.titles:
        name, text = fetch(title)
        if text is None:
            print("MISSING", title)
            continue
        path = os.path.join(args.out, name + ".wikitext")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("%7d  %s" % (len(text), title))
    return 0


if __name__ == "__main__":
    sys.exit(main())
