#!/usr/bin/env python3
"""Guides index, documentation, changelog and credits of the site (layout after gtodyssey.com, D-482).

Outputs data/hub/{guides,docs,changelog,credits}.json. Sources: the quest-book chapters (data/guides.json, from
build_pack.py), the hand-written wiki articles (content/), the megastructure guides (data/megas/index.json), the
modpack README and docs, the Dev-Doc system pages, GitHub releases and contributors of the org repos (gh)."""
import collections
import glob
import json
import os
import re
import subprocess

HOME = os.path.expanduser("~")
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(HOME, "MineProjects/GTIA/modpack")
DEVDOC = os.path.join(HOME, "MineProjects/TypeOmega-Dev-Doc/docs")
OUT = os.path.join(SITE, "data/hub")
LANGS = ("en", "pt", "zh")
REPOS = ["TypeOmega", "TypeOmegaCore", "GregTech-Nexus-Addon", "TypeOmega-Lib", "PlanOmega", "Omega-QA",
         "AscensionOptimizer", "CraftingChain", "type-omega.github.io", "TypeOmega-Dev-Doc", ".github"]
RELEASE_REPOS = {"TypeOmega": "Modpack", "GregTech-Nexus-Addon": "GTNA", "TypeOmega-Lib": "Lib", "PlanOmega": "PlanOmega",
                 "TypeOmegaCore": "Core"}


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def excerpt(md, n=180):
    text = re.sub(r"\$\$[\s\S]*?\$\$|`[^`]*`|!\[[^\]]*\]\([^)]*\)|<[^>]+>", "", md)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^#.*$|^\|.*$|^[-*] ", "", text, flags=re.M)
    text = re.sub(r"[*_]{1,2}", "", text)
    text = " ".join(text.split())
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + "…"


# Voltage tag of each quest-book chapter: the voltage its quests name most, Stone/Steam before electricity.
CHAPTER_TIER = {"type0_0": "Stone", "type0_1": "Steam"}


def chapter_tier(cid):
    for k, v in CHAPTER_TIER.items():
        if cid.startswith(k + "_"):
            return v
    d = json.load(open(os.path.join(SITE, f"data/guides/{cid}.json"), encoding="utf-8"))
    count = collections.Counter(re.findall(r"\b(ULV|LV|MV|HV|EV|IV|LuV|ZPM|UV|UHV)\b", json.dumps(d)))
    return count.most_common(1)[0][0] if count else ""


def guides():
    cards = []
    for c in json.load(open(os.path.join(SITE, "data/guides.json"), encoding="utf-8")):
        text = (c.get("entry") or {}).get("text") or {}
        cards.append({"kind": "chapter", "href": f"guides.html?c={c['id']}", "cover": c.get("icon") or
                      (c.get("entry") or {}).get("icon"), "tier": chapter_tier(c["id"]), "group": "Type 0",
                      "title": c["title"], "excerpt": {k: excerpt(re.sub(r"<[^>]+>", "", text.get(k) or text.get("en", "")))
                                                       for k in LANGS}, "count": c["count"]})
    # Hand-written wiki articles: the long ones are guides too.
    for path in sorted(glob.glob(os.path.join(SITE, "content/*/*.en.md"))):
        ns = os.path.basename(os.path.dirname(path))
        key = os.path.basename(path)[:-6]
        if key.startswith("large_steam_"):
            continue
        e = os.path.join(SITE, f"data/wiki/e/{ns}/{key}.json")
        if not os.path.exists(e):
            continue
        entry = json.load(open(e, encoding="utf-8"))
        art = entry.get("article", {})
        tier = "Steam" if "steam" in key else ""
        cards.append({"kind": "article", "href": f"entry.html?id={ns}:{key}", "cover": entry.get("render") or entry.get("icon"),
                      "tier": tier, "group": "Wiki", "title": entry["name"],
                      "excerpt": {k: excerpt(art.get(k) or art.get("en", "")) for k in LANGS}})
    steam = [p for p in glob.glob(os.path.join(SITE, "content/gtna/large_steam_*.en.md"))]
    if steam:
        cards.append({"kind": "article", "href": "wiki.html?mod=gtna&q=large_steam", "cover": None, "tier": "Steam",
                      "group": "Wiki", "title": {"en": "Large steam machines", "pt": "Máquinas grandes a vapor",
                                                 "zh": "大型蒸汽机器"},
                      "excerpt": {"en": f"{len(steam)} steam multiblocks: parallel, speed, high pressure and steam use.",
                                  "pt": f"{len(steam)} multiblocos a vapor: paralelo, velocidade, alta pressão e consumo de vapor.",
                                  "zh": f"{len(steam)} 台蒸汽多方块：并行、速度、高压与蒸汽消耗。"}})
    for m in json.load(open(os.path.join(SITE, "data/megas/index.json"), encoding="utf-8")):
        g = m.get("guide") or {}
        cards.append({"kind": "mega", "href": f"mega.html?id={m['id']}", "cover": f"data/megas/thumbs/{m['id']}.webp",
                      "tier": f"Type {m['era']}", "group": "Megastructures", "title": m["name"],
                      "excerpt": {k: excerpt(re.sub(r"^# .*\n", "", g.get(k) or g.get("en", ""))) for k in LANGS}})
    return cards


def readme_sections():
    """The player-facing README sections, one doc each."""
    text = open(os.path.join(PACK, "README.md"), encoding="utf-8").read()
    start = text.index("## How to play")
    end = text.index("## Development")
    part = text[start:end]
    docs = []
    for block in re.split(r"(?m)^(?=#{2,3} )", part):
        m = re.match(r"(#+) (.+)\n", block)
        if not m or not block[m.end():].strip():
            continue
        docs.append((m.group(2).strip(), block[m.end():].strip()))
    return docs


def docs():
    out = []

    def add(slug, title, body, source, pinned=False):
        out.append({"id": slug, "title": {"en": title}, "body": {"en": body}, "excerpt": {"en": excerpt(body)},
                    "source": source, "pinned": pinned})

    for title, body in readme_sections():
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        add(slug, title, body, "https://github.com/Type-Omega/TypeOmega#readme", pinned=slug in ("how-to-play",))
    for path, title in [(os.path.join(PACK, "docs/MOBILE.md"), None),
                        (os.path.join(DEVDOC, "systems/ae2.md"), None),
                        (os.path.join(DEVDOC, "systems/kardashev-meter.md"), None),
                        (os.path.join(DEVDOC, "development/performance.md"), None),
                        (os.path.join(PACK, "CONTRIBUTING.md"), None)]:
        if not os.path.exists(path):
            continue
        body = open(path, encoding="utf-8").read()
        m = re.match(r"# (.+)\n", body)
        title = title or (m.group(1) if m else os.path.basename(path)[:-3])
        body = body[m.end():] if m else body
        src = ("https://github.com/Type-Omega/TypeOmega/blob/main/" + os.path.relpath(path, PACK)) if path.startswith(PACK) \
            else "https://type-omega.github.io/TypeOmega-Dev-Doc/" + os.path.relpath(path, DEVDOC)[:-3] + "/"
        add(os.path.basename(path)[:-3].lower(), title, body.strip(), src)
    return out


def changelog():
    out = []
    for repo, label in RELEASE_REPOS.items():
        rel = gh("release", "list", "-R", f"Type-Omega/{repo}", "--limit", "60", "--json",
                 "tagName,name,isPrerelease,publishedAt") or []
        for r in rel:
            if r["tagName"] == "nightly":
                continue
            v = gh("release", "view", r["tagName"], "-R", f"Type-Omega/{repo}", "--json", "body,url") or {}
            out.append({"repo": repo, "project": label, "tag": r["tagName"], "name": r["name"] or r["tagName"],
                        "date": r["publishedAt"], "pre": r["isPrerelease"], "url": v.get("url"),
                        "body": v.get("body", ""), "excerpt": excerpt(v.get("body", ""), 220)})
    out.sort(key=lambda r: r["date"], reverse=True)
    return out


def credits():
    people = {}
    for repo in REPOS:
        for c in gh("api", f"repos/Type-Omega/{repo}/contributors", "--paginate") or []:
            if c.get("type") == "Bot" or c["login"].endswith("[bot]"):
                continue
            p = people.setdefault(c["login"], {"login": c["login"], "avatar": c["avatar_url"], "url": c["html_url"],
                                               "commits": 0, "repos": []})
            p["commits"] += c["contributions"]
            p["repos"].append(repo)
    mods = []
    table = open(os.path.join(PACK, "THIRD_PARTY_LICENSES.md"), encoding="utf-8").read()
    for mid, jar, src in re.findall(r"^\| `([^`]+)` \| ([^|]+) \| (.+) \|$", table, flags=re.M):
        if mid == "agronomica":
            continue
        link = re.search(r"\]\(([^)]+)\)", src)
        mods.append({"id": mid, "file": jar.strip(), "url": link.group(1) if link else None,
                     "host": re.sub(r"^\[([^\]]+)\].*", r"\1", src.strip())})
    refs = [
        {"name": "GregTech CEu Modern", "url": "https://github.com/GregTechCEu/GregTech-Modern", "what": "base mod"},
        {"name": "GregTech Odyssey", "url": "https://gtodyssey.com", "what": "machines ported to GTNA, organs, site layout"},
        {"name": "GT New Horizons / GT5-Unofficial", "url": "https://github.com/GTNewHorizons/GT5-Unofficial",
         "what": "multiblocks ported to GTNA, wiki article style"},
        {"name": "GTNH Wiki", "url": "https://wiki.gtnewhorizons.com", "what": "article layout reference"},
        {"name": "GT Not Leisure (GTNL)", "url": "https://github.com/ABKQPO/GT-Not-Leisure", "what": "steam multiblocks ported to GTNA"},
        {"name": "miaokatze.com", "url": "https://miaokatze.com", "what": "wiki layout reference"},
        {"name": "Gigastructural Engineering & More", "url": None, "what": "megastructure shapes (Stellaris mod), with credit"},
        {"name": "Sparble's Stellar Hyperconstructs", "url": None, "what": "megastructure shapes (Stellaris mod), with credit"},
    ]
    return {"people": sorted(people.values(), key=lambda p: -p["commits"]), "mods": mods, "references": refs}


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("guides", guides), ("docs", docs), ("changelog", changelog), ("credits", credits)]:
        data = fn()
        with open(os.path.join(OUT, f"{name}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        print(name, len(data) if isinstance(data, list) else {k: len(v) for k, v in data.items()})


if __name__ == "__main__":
    main()
