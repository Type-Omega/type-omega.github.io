"""Articles made from game data for every machine without a hand-written one (D-482), in EN, PT and ZH.

A lead with the machine's purpose (its tooltip), a summary of its recipes (how many, of which types, the tier, EU/t
and duration ranges), the family of tiers of a tiered machine with links, and the size of a multiblock.
"""
import html
import re

TIERS = ["ULV", "LV", "MV", "HV", "EV", "IV", "LuV", "ZPM", "UV", "UHV", "UEV", "UIV", "UXV", "OpV", "MAX"]
VOLT = [8 * 4 ** i for i in range(15)]
PREFIX = re.compile(r"^(ulv|lv|mv|hv|ev|iv|luv|zpm|uv|uhv|uev|uiv|uxv|opv|max)_")

W = {
    "en": {"multiblock": "multiblock", "machine": "machine", "from": "from", "tiered": "{tier} ",
           "recipes_h": "Recipes", "family_h": "Tiers", "structure_h": "Structure",
           "rec": "It runs **{n}** recipes of {types}.", "rec_one": "It runs **{n}** recipe of {types}.",
           "rec_tier": " They need **{t0}** to **{t1}** ({e0}–{e1} EU/t) and take {d0} to {d1}.",
           "rec_tier_one": " It needs **{t0}** ({e0} EU/t) and takes {d0}.",
           "rec_gen": " It produces power rather than consuming it.",
           "rec_none": "It has no recipes of its own: it works through its mechanics below or through the machines it serves.",
           "fam": "This machine comes in {n} tiers:", "fam_cols": ["Tier", "Machine", "Voltage"],
           "struct": "The structure measures **{x} × {y} × {z}** blocks and uses **{b}** blocks in its smallest form.",
           "see_types": "Recipe types", "and": "and", "s": " s", "min": " min"},
    "pt": {"multiblock": "multibloco", "machine": "máquina", "from": "do", "tiered": "{tier} ",
           "recipes_h": "Receitas", "family_h": "Tiers", "structure_h": "Estrutura",
           "rec": "Roda **{n}** receitas de {types}.", "rec_one": "Roda **{n}** receita de {types}.",
           "rec_tier": " Elas pedem de **{t0}** a **{t1}** ({e0}–{e1} EU/t) e levam de {d0} a {d1}.",
           "rec_tier_one": " Pede **{t0}** ({e0} EU/t) e leva {d0}.",
           "rec_gen": " Ela gera energia em vez de consumir.",
           "rec_none": "Não tem receitas próprias: funciona pelas mecânicas abaixo ou pelas máquinas que atende.",
           "fam": "Esta máquina existe em {n} tiers:", "fam_cols": ["Tier", "Máquina", "Voltagem"],
           "struct": "A estrutura mede **{x} × {y} × {z}** blocos e usa **{b}** blocos na menor forma.",
           "see_types": "Tipos de receita", "and": "e", "s": " s", "min": " min"},
    "zh": {"multiblock": "多方块机器", "machine": "机器", "from": "来自", "tiered": "{tier} ",
           "recipes_h": "配方", "family_h": "等级", "structure_h": "结构",
           "rec": "运行 **{n}** 个{types}配方。", "rec_one": "运行 **{n}** 个{types}配方。",
           "rec_tier": "需要 **{t0}** 至 **{t1}**（{e0}–{e1} EU/t），耗时 {d0} 至 {d1}。",
           "rec_tier_one": "需要 **{t0}**（{e0} EU/t），耗时 {d0}。",
           "rec_gen": "它产出能量而非消耗。",
           "rec_none": "没有自己的配方：通过下方机制或其服务的机器发挥作用。",
           "fam": "该机器共有 {n} 个等级：", "fam_cols": ["等级", "机器", "电压"],
           "struct": "结构尺寸为 **{x} × {y} × {z}**，最小形态使用 **{b}** 个方块。",
           "see_types": "配方类型", "and": "和", "s": " 秒", "min": " 分"},
}
MODNAME = {"typeomega": "TypeOmega Core", "gtna": "GregTech: Nexus Addon"}


def tier_of(eut):
    t = 0
    while t < 14 and VOLT[t] < eut:
        t += 1
    return TIERS[t]


def num(v, lang):
    """Thousands and decimals as each language writes them."""
    text = f"{v:,.1f}".rstrip("0").rstrip(".") if isinstance(v, float) else f"{v:,}"
    if lang == "pt":
        text = text.replace(",", "\x00").replace(".", ",").replace("\x00", ".")
    return text


def dur(ticks, w, lang="en"):
    s = ticks / 20
    if s >= 120:
        return f"{num(s / 60, lang)}{w['min']}"
    return f"{num(float(s), lang)}{w['s']}"


def plain(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


def family_key(mid):
    ns, path = mid.split(":", 1)
    return f"{ns}:{PREFIX.sub('', path)}" if PREFIX.match(path) else None


def write(entry, lang, langs, recipes, family, type_name):
    w = W[lang]
    name = entry["name"].get(lang) or entry["name"]["en"]
    tt = entry.get("tooltip", {}).get(lang) or []
    lines = [plain(x) for x in tt[:4] if plain(x)]
    # The purpose: a tooltip line that is a sentence, not "Machine type: X" or a voltage/energy readout.
    short = 8 if lang == "zh" else 24
    purpose = next((x for x in lines if len(x) > short and "EU" not in x and not re.search(r"^[^:：]{1,24}[:：]", x)), "")
    if purpose and purpose[-1] not in ".!?。！？":
        purpose += "。" if lang == "zh" else "."
    tier = TIERS[min(entry["tier"], 14)] if entry["kind"] == "machine" and entry.get("tier") else ""
    head = {"en": "**{n}** — {t}{k} from {m}.", "pt": "**{n}** — {k}{t} do {m}.", "zh": "**{n}** —— {m}的{t}{k}。"}[lang]
    t = {"en": f"{tier} " if tier else "", "pt": f" {tier}" if tier else "", "zh": f"{tier} " if tier else ""}[lang]
    out = [(head.format(n=name, t=t, k=w[entry["kind"]], m=MODNAME.get(entry["mod"], entry["mod"])) +
            (" " + purpose if purpose else "")).strip(), ""]
    out += [f"## {w['recipes_h']}", ""]
    types = [type_name(t, lang) for t in entry.get("types", []) if not t.endswith(":dummy")]
    if recipes and types:
        n = len(recipes)
        tlist = ", ".join(f"**{t}**" for t in types[:-1]) + (f" {w['and']} " if len(types) > 1 else "") + f"**{types[-1]}**"
        out.append((w["rec_one"] if n == 1 else w["rec"]).format(n=num(n, lang), types=tlist))
        euts = [r.get("eut_input", 0) for r in recipes if r.get("eut_input", 0) > 0]
        durs = [r.get("duration_ticks", 0) for r in recipes if r.get("duration_ticks", 0) > 0]
        if euts and durs:
            e0, e1 = min(euts), max(euts)
            d0, d1 = min(durs), max(durs)
            if e0 == e1 and d0 == d1:
                out[-1] += w["rec_tier_one"].format(t0=tier_of(e0), e0=num(e0, lang), d0=dur(d0, w, lang))
            else:
                out[-1] += w["rec_tier"].format(t0=tier_of(e0), t1=tier_of(e1), e0=num(e0, lang), e1=num(e1, lang),
                                                d0=dur(d0, w, lang), d1=dur(d1, w, lang))
        elif any(r.get("eut_output", 0) > 0 for r in recipes):
            out[-1] += w["rec_gen"]
    else:
        out.append(w["rec_none"])
    if family and len(family) > 1:
        out += ["", f"## {w['family_h']}", "", w["fam"].format(n=len(family)), "",
                "| " + " | ".join(w["fam_cols"]) + " |", "|---|---|---:|"]
        for f in family:
            t = TIERS[min(f["tier"], 14)]
            fname = f["name"].get(lang) or f["name"]["en"]
            link = fname if f["id"] == entry["id"] else f"[{fname}](entry.html?id={f['id']})"
            out.append(f"| **{t}** | {link} | {num(VOLT[min(f['tier'], 14)], lang)} V |")
    if entry.get("size"):
        x, y, z = entry["size"]
        out += ["", w["struct"].format(x=x, y=y, z=z, b=num(entry.get("blocks", 0), lang))]
    return "\n".join(out) + "\n"


FAM_LEAD = {"en": "It comes in **{n}** versions, from **{t0}** to **{t1}**; each tier is described below.",
            "pt": "Existe em **{n}** versões, de **{t0}** a **{t1}**; cada tier está descrito abaixo.",
            "zh": "共有 **{n}** 个版本，从 **{t0}** 到 **{t1}**；各等级见下文。"}


def write_family(entry, lang, langs, recipes, type_name):
    """Article of a page that groups the tiers of one machine or hatch."""
    v = entry["variants"]
    lead = dict(entry, tier=0, tooltip=v[0].get("tooltip", {}))
    text = write(lead, lang, langs, recipes, None, type_name)
    t0, t1 = TIERS[min(v[0]["tier"], 14)], TIERS[min(v[-1]["tier"], 14)]
    first, _, rest = text.partition("\n")
    return first + " " + FAM_LEAD[lang].format(n=len(v), t0=t0, t1=t1) + "\n" + rest
