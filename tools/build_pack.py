#!/usr/bin/env python3
"""Modpack page, progression and guides of the website (D-482), from the modpack repository.

data/pack.json     README, roadmap and the GitHub releases with their notes
data/guides.json   chapter list (title, icon, entry/exit, quest count) in EN/PT/ZH
data/guides/<id>.json  one chapter as a guide: its quests in dependency order with icon, task items, text
"""
import glob
import json
import os
import re
import subprocess
import sys
import tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_wiki as bw  # noqa: E402

HOME = os.path.expanduser("~")
PACK = os.path.join(HOME, "MineProjects/GTIA/modpack")
SITE = bw.SITE
AMP = {"0": "#000000", "1": "#0000AA", "2": "#00AA00", "3": "#00AAAA", "4": "#AA0000", "5": "#AA00AA", "6": "#FFAA00",
       "7": "#AAAAAA", "8": "#555555", "9": "#5555FF", "a": "#55FF55", "b": "#55FFFF", "c": "#FF5555", "d": "#FF55FF",
       "e": "#FFFF55", "f": "#FFFFFF"}


def amp_html(text):
    """FTB Quests &-coded text to HTML (escaped), paragraphs kept."""
    import html as h
    out, open_ = [], False
    for n, part in enumerate(re.split(r"&([0-9a-fk-or])", text)):
        if n % 2:
            if open_:
                out.append("</span>")
                open_ = False
            if part in AMP:
                out.append(f'<span style="color:{AMP[part]}">')
                open_ = True
        else:
            out.append(h.escape(part))
    if open_:
        out.append("</span>")
    return "".join(out).strip().replace("\n\n", "</p><p>").replace("\n", "<br>")


def tr(langs, text):
    def one(lang):
        m = langs[lang]
        return m.get(text) or m.get(text.strip()) or m.get(text.strip() + "\n") or text
    return {"en": text, "pt": one("pt"), "zh": one("zh")}


def order(quests):
    """Dependency order (Kahn), stable by x position."""
    by = {q.get("key"): q for q in quests if q.get("key")}
    deps = {id(q): [d for d in q.get("deps", []) if d in by] for q in quests}
    done, out, left = set(), [], sorted(quests, key=lambda q: (q.get("x", 0), q.get("y", 0)))
    while left:
        ready = [q for q in left if all(d in done for d in deps[id(q)])] or left[:1]
        q = ready[0]
        left.remove(q)
        out.append(q)
        if q.get("key"):
            done.add(q["key"])
    return out


def items_of(q):
    out = []
    for t in q.get("task", []):
        if isinstance(t, dict) and t.get("item"):
            out.append({"id": t["item"], "count": t.get("count", 1)})
    return out


def quest(q, langs, wiki_ids):
    icon_id = q.get("icon") or (items_of(q)[0]["id"] if items_of(q) else None)
    tasks = []
    for it in items_of(q):
        tasks.append({"id": it["id"], "n": it["count"], "icon": bw.game_icon(it["id"]),
                      "wiki": it["id"] in wiki_ids})
    return {"title": tr(langs, q.get("title", "")), "subtitle": tr(langs, q.get("subtitle", "")) if q.get("subtitle") else None,
            "icon": bw.game_icon(icon_id) if icon_id else None, "icon_id": icon_id, "role": q.get("role", "main"),
            "text": {k: amp_html(v) for k, v in tr(langs, q.get("text", "")).items()}, "tasks": tasks}


def guides():
    langs = {"pt": json.load(open(os.path.join(PACK, "quests-src/lang/pt_br.json"), encoding="utf-8")),
             "zh": json.load(open(os.path.join(PACK, "quests-src/lang/zh_cn.json"), encoding="utf-8"))}
    wiki_ids = set()
    for f in glob.glob(os.path.join(SITE, "data/wiki/e/*/*.json")):
        ns = os.path.basename(os.path.dirname(f))
        wiki_ids.add(f"{ns}:{os.path.basename(f)[:-5]}")
    os.makedirs(os.path.join(SITE, "data/guides"), exist_ok=True)
    index = []
    for path in sorted(glob.glob(os.path.join(PACK, "quests-src/type0_*.toml"))):
        cid = os.path.basename(path)[:-5]
        d = tomllib.load(open(path, "rb"))
        qs = d.get("quest", [])
        entry, exit_ = d.get("entry", {}), d.get("exit", {})
        main = [entry] + order(qs) + [exit_]
        data = {"id": cid, "title": tr(langs, d["chapter"]["title"]),
                "icon": bw.game_icon(d["chapter"].get("icon", "")) if d["chapter"].get("icon") else None,
                "quests": [quest(q, langs, wiki_ids) for q in main if q]}
        with open(os.path.join(SITE, f"data/guides/{cid}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        index.append({"id": cid, "title": data["title"], "icon": data["icon"], "count": len(data["quests"]),
                      "entry": quest(entry, langs, wiki_ids) if entry else None,
                      "exit": quest(exit_, langs, wiki_ids) if exit_ else None})
    with open(os.path.join(SITE, "data/guides.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
    print("guides:", len(index))


def pack():
    readme = open(os.path.join(PACK, "README.md"), encoding="utf-8").read()
    roadmap = open(os.path.join(PACK, "ROADMAP.md"), encoding="utf-8").read()
    raw = "https://raw.githubusercontent.com/Type-Omega/TypeOmega/HEAD/"
    readme = re.sub(r'(!\[[^\]]*\]\()(?!https?:|#)\.?/?([^)\s]+)', lambda x: x.group(1) + raw + x.group(2), readme)
    readme = re.sub(r'(<img[^>]+src=")(?!https?:)\.?/?([^"]+)', lambda x: x.group(1) + raw + x.group(2), readme)
    try:
        rel = json.loads(subprocess.run(
            ["gh", "release", "list", "-R", "Type-Omega/TypeOmega", "--limit", "20", "--json",
             "tagName,name,isPrerelease,publishedAt"], capture_output=True, text=True, check=True).stdout)
        for r in rel:
            r["body"] = json.loads(subprocess.run(["gh", "release", "view", r["tagName"], "-R", "Type-Omega/TypeOmega",
                                                   "--json", "body,assets"], capture_output=True, text=True,
                                                  check=True).stdout)
            r["assets"] = [{"name": a["name"], "url": a["url"], "size": a["size"]} for a in r["body"]["assets"]]
            r["body"] = r["body"]["body"]
    except (subprocess.CalledProcessError, FileNotFoundError, ValueError) as e:
        print("releases unavailable:", e)
        rel = []
    with open(os.path.join(SITE, "data/pack.json"), "w", encoding="utf-8") as f:
        json.dump({"readme": readme, "roadmap": roadmap, "releases": rel}, f, ensure_ascii=False, indent=1)
    print("releases:", len(rel))


if __name__ == "__main__":
    pack()
    guides()
