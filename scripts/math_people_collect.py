#!/usr/bin/env python
"""从 docs/math 抽取「数学家」外链候选，供 docs/person 建条目使用。

流程：

1. 扫描 ``docs/math/*.md``，抽取所有 ``https://en.wikipedia.org/wiki/...`` 外链，
   同时记录引用它的本站条目与被链接的显示文本。
2. 用 enwiki API 补齐 ``pageid`` / 中文维基标题 / 分类 / 简述；
   已有 ``scratch/wiki_refs.json`` 中的元数据直接复用，只查询缺失的标题。
3. 用分类关键词判定是否为数学家（mathematician / number theorist /
   mathematical logician / statistician / geometer 等）。
4. 输出按「被引用次数」降序的 JSON，并跳过 docs/person 里已有条目的名字。

用法::

    python scripts/math_people_collect.py
    python scripts/math_people_collect.py --out scratch/people_candidates.json --min-refs 1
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
# 分类中出现这些词，基本可判定为数学家（含各细分领域称谓）
PERSON_CAT = re.compile(
    r"mathematician|number theorist|mathematical logician|statistician|"
    r"geometer|probabilist|mathematical analyst|algebraists?|topologists?",
    re.I,
)


def read(path):
    try:
        return open(path, encoding="utf-8").read()
    except UnicodeDecodeError:
        return open(path, encoding="gb18030").read()


def collect_titles(docs_dir):
    """返回 {英文标题: {"files": set, "labels": set}}。"""
    found = OrderedDict()
    for path in sorted(glob.glob(os.path.join(docs_dir, "*.md"))):
        text = read(path)
        for m in re.finditer(r"\[([^\]]*)\]\((https?://en\.wikipedia\.org/wiki/[^)]+)\)", text):
            label, url = m.group(1), m.group(2)
            raw = urllib.parse.unquote(url.split("/wiki/", 1)[1])
            title = raw.partition("#")[0].replace("_", " ").strip()
            if not title or ":" in title:
                continue
            if not title[0].isupper():
                title = title[0].upper() + title[1:]
            rec = found.setdefault(title, {"files": set(), "labels": set()})
            rec["files"].add(os.path.basename(path)[:-3])
            if label and not label.startswith("http"):
                rec["labels"].add(label.strip())
    # 裸链接（无显示文本）也算引用
    for path in sorted(glob.glob(os.path.join(docs_dir, "*.md"))):
        text = read(path)
        for m in LINK.finditer(text):
            title = urllib.parse.unquote(m.group(1).split("#")[0]).replace("_", " ").strip()
            if not title or ":" in title:
                continue
            if not title[0].isupper():
                title = title[0].upper() + title[1:]
            rec = found.setdefault(title, {"files": set(), "labels": set()})
            rec["files"].add(os.path.basename(path)[:-3])
    return found


def load_cache(path):
    if not os.path.exists(path):
        return {}
    data = json.load(open(path, encoding="utf-8"))
    return {d["title"]: d for d in data if d.get("title")}


def query(titles, props):
    """批量查询 enwiki，返回 {标题: 合并后的元数据}。"""
    out = {}
    for i in range(0, len(titles), 50):
        chunk = titles[i : i + 50]
        params = {
            "action": "query",
            "format": "json",
            "formatversion": "2",
            "prop": props,
            "redirects": "1",
            "titles": "|".join(chunk),
        }
        url = API + "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        for attempt in range(3):
            try:
                data = json.load(urllib.request.urlopen(req, timeout=60))
                break
            except Exception as exc:  # noqa: BLE001
                if attempt == 2:
                    print(f"[warn] 查询失败 {chunk[0]}...: {exc}", file=sys.stderr)
                    data = {}
                else:
                    time.sleep(2 * (attempt + 1))
        q = data.get("query", {})
        redirects = {r["from"]: r["to"] for r in q.get("redirects", [])}
        for p in q.get("pages", []):
            if "missing" in p:
                continue
            title = p["title"]
            rec = out.setdefault(title, {})
            rec["pageid"] = p.get("pageid")
            rec["cats"] = p.get("categories", []) and [
                c["title"].replace("Category:", "") for c in p["categories"]
            ] or rec.get("cats", [])
            rec.setdefault("desc", p.get("description"))
            for lang in p.get("langlinks", []) or []:
                if lang.get("lang") == "zh":
                    rec["zh"] = lang["title"]
            rec.setdefault("zh", None)
        for src, dst in redirects.items():
            if dst in out:
                out.setdefault(src, {}).update(out[dst])
        time.sleep(0.3)
    return out


def is_mathematician(cats):
    """只要有分类命中数学家称谓就算。注意别加「皇家学会院士」这类否定词——
    几乎所有英国数学家都带 ``Fellows of the Royal Society``，会把整批人筛掉。"""
    if not cats:
        return False
    return any(PERSON_CAT.search(c) for c in cats)


def fetch_zh(titles):
    """批量取中文维基标题。

    必须带 ``lllang=zh`` 让服务端过滤：默认 ``langlinks`` 一页只回 10 条语言版本，
    欧拉这种有 300+ 语言版本的条目，zh 很容易被截断掉（表现为 zh=None）。
    """
    out = {}
    api = API
    for i in range(0, len(titles), 50):
        chunk = titles[i : i + 50]
        cont = {}
        while True:
            params = {
                "action": "query",
                "format": "json",
                "formatversion": "2",
                "prop": "langlinks",
                "lllang": "zh",
                "lllimit": "500",
                "redirects": "1",
                "titles": "|".join(chunk),
            }
            params.update(cont)
            req = urllib.request.Request(
                api + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA}
            )
            try:
                data = json.load(urllib.request.urlopen(req, timeout=60))
            except Exception as exc:  # noqa: BLE001
                print(f"[warn] zh 查询失败 {chunk[0]}...: {exc}", file=sys.stderr)
                break
            for p in data.get("query", {}).get("pages", []):
                if "missing" in p:
                    continue
                for lang in p.get("langlinks", []) or []:
                    out[p["title"]] = lang["title"]
            if "continue" in data:
                cont = data["continue"]
            else:
                break
        time.sleep(0.3)
    return out


def zh_simplify(titles):
    """把（可能是繁体的）中文维基标题转成简体。

    用 ``prop=info&inprop=varianttitles``：zhwiki 会直接返回 zh-cn / zh-hans 等
    全部变体标题，比 converttitles 稳定（后者对已规范化的标题常常不回 converted）。
    """
    out = {}
    api = "https://zh.wikipedia.org/w/api.php"
    for i in range(0, len(titles), 50):
        chunk = titles[i : i + 50]
        params = {
            "action": "query",
            "format": "json",
            "formatversion": "2",
            "prop": "info",
            "inprop": "varianttitles",
            "redirects": "1",
            "titles": "|".join(chunk),
        }
        req = urllib.request.Request(
            api + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA}
        )
        try:
            data = json.load(urllib.request.urlopen(req, timeout=60))
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] 简体转换失败 {chunk[0]}...: {exc}", file=sys.stderr)
            continue
        q = data.get("query", {})
        norm = {n["from"]: n["to"] for n in q.get("normalized", [])}
        red = {r["from"]: r["to"] for r in q.get("redirects", [])}
        simp = {}
        for p in q.get("pages", []):
            vt = p.get("varianttitles") or {}
            val = vt.get("zh-cn") or vt.get("zh-hans")
            if val:
                simp[p["title"]] = val
        for src in chunk:
            t = norm.get(src, src)
            t = red.get(t, t)
            out[src] = simp.get(t, t)
        time.sleep(0.3)
    return out




def existing_person_names(person_dir):
    """docs/person 里已有的条目名（文件名去扩展名）。"""
    names = set()
    for path in glob.glob(os.path.join(person_dir, "*.md")):
        names.add(os.path.basename(path)[:-3])
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default="docs/math")
    ap.add_argument("--person-dir", default="docs/person")
    ap.add_argument("--cache", default="scratch/wiki_refs.json")
    ap.add_argument("--out", default="scratch/people_candidates.json")
    ap.add_argument("--min-refs", type=int, default=1)
    args = ap.parse_args()

    found = collect_titles(args.docs)
    cache = load_cache(args.cache)
    print(f"[info] docs/math 外链标题 {len(found)}，缓存命中 {sum(1 for t in found if t in cache)}")

    need = [t for t in found if t not in cache]
    fresh = query(need, "categories|pageprops|langlinks|description") if need else {}
    print(f"[info] 新查询 {len(need)} 个标题")

    rows = []
    has_person = existing_person_names(args.person_dir)
    for title, info in found.items():
        meta = dict(cache.get(title) or {})
        meta.update({k: v for k, v in (fresh.get(title) or {}).items() if v})
        cats = meta.get("cats") or []
        if not is_mathematician(cats):
            continue
        if len(info["files"]) < args.min_refs:
            continue
        rows.append(
            {
                "title": title,
                "zh": meta.get("zh"),
                "pageid": meta.get("pageid"),
                "refs": len(info["files"]),
                "files": sorted(info["files"]),
                "labels": sorted(info["labels"]),
                "desc": meta.get("desc"),
                "cats": [c for c in cats if PERSON_CAT.search(c)][:6],
                "done": False,
            }
        )

    rows.sort(key=lambda r: (-r["refs"], r["title"]))

    # 补查中文维基标题（缓存里很多是旧的、没有 langlinks），再统一转简体
    missing_zh = [r["title"] for r in rows if not r.get("zh")]
    if missing_zh:
        extra = fetch_zh(missing_zh)
        for r in rows:
            if not r.get("zh"):
                r["zh"] = extra.get(r["title"])
    have_zh = sorted({r["zh"] for r in rows if r.get("zh")})
    simp = zh_simplify(have_zh) if have_zh else {}
    for r in rows:
        r["zh_simp"] = simp.get(r["zh"]) if r.get("zh") else None

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    json.dump(rows, open(args.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"[done] 数学家候选 {len(rows)} 条 -> {args.out}")
    print(f"[info] docs/person 已有条目 {len(has_person)} 个（不自动去重，按需人工跳过）")
    for r in rows[:25]:
        print(f"  {r['refs']:3d}  {r['title']:42s} zh={r.get('zh_simp') or r.get('zh')}")



if __name__ == "__main__":
    main()
