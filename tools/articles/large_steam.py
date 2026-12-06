#!/usr/bin/env python3
"""Articles for GTNA's large steam multiblocks (EN/PT/ZH). Parallel, time, EU and recipe tier are read from GTNA's
LargeSteamSpecs.java (GTNL parity, D-483), so the text follows the code; steam use is GTCEu's rate of 2 mB per EU.
Per-machine data (name, recipe type, size, recipe count) comes from the wiki export."""
import json
import os
import re

HOME = os.path.expanduser("~")
SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(SITE, "content/gtna")
SPECS = os.path.join(HOME, "MineProjects/GregTech-Nexus-Addon/src/main/java/com/raishxn/gtna/common/machine/multiblock/"
                     "steam/LargeSteamSpecs.java")
TIERS = ["ULV", "LV", "MV", "HV", "EV", "IV", "LuV", "ZPM", "UV", "UHV", "UEV", "UIV", "UXV", "OpV", "MAX"]
MAX_OC = 4



def tier(t):
    return TIERS.index(t) if t in TIERS else 14


def specs():
    """name -> dict(b, s, div, eu, tier_scaled, eu_scaled, t1, t2), the same math as LargeSteamSpecs.Spec."""
    src = open(SPECS).read()
    out = {}
    for name, b, s_, div, eu, t1, t2 in re.findall(
            r"Spec (\w+) = gtnl\((\d+), (\d+), ([\d.]+), ([\d.]+), GTValues\.(\w+), GTValues\.(\w+)\)", src):
        out[name.lower()] = dict(b=int(b), s=int(s_), div=float(div), eu=float(eu), ts=True, es=True,
                                 t1=tier(t1), t2=tier(t2))
    for name, b, s_, div, eu, ts, es, t1, t2 in re.findall(
            r"Spec (\w+) = new Spec\((\d+), (\d+), ([\d./ ]+), ([\d.]+), (true|false), (true|false), "
            r"GTValues\.(\w+), GTValues\.(\w+),", src):
        out[name.lower()] = dict(b=int(b), s=int(s_), div=float(eval(div)), eu=float(eu), ts=ts == "true",
                                 es=es == "true", t1=tier(t1), t2=tier(t2))
    return out


def time_mult(sp, casing):
    return 1.0 / sp["div"] / (casing if sp["ts"] else 1)


def eu_mult(sp, casing):
    return sp["eu"] * (casing if sp["es"] else 1)


def num(v, lang, dec=False):
    s = f"{v:,.2f}".rstrip("0").rstrip(".") if dec else f"{v:,}"
    return s.translate(str.maketrans(",.", ".,")) if lang == "pt" else s


T = {
    "en": {
        "lead": "The **{name}** is a large steam multiblock of GregTech: Nexus Addon, ported from GT: Not Leisure with its "
                "numbers: it runs **{type}** recipes in batches, on steam instead of EU, so a Steam-age base can grow "
                "without waiting for electricity.",
        "how_h": "How it works",
        "how": "It runs {type} recipes up to **{t1}** in bronze and **{t2}** in steel; anything above is refused. It pays "
               "in steam at **2 mB per EU** (GTCEu's rate, doubled at high pressure). Recipes take **{pb} %** of their "
               "listed time in bronze and **{ps} %** in steel, and each parallel bills **{eb}×** the recipe EU/t in "
               "bronze and **{es}×** in steel.",
        "par_h": "Parallel",
        "par": "A bronze controller starts at **{b}** parallels. **[+]** doubles the setting and **[−]** halves it; the "
               "cap is **{b}** in bronze and **{s}** once the whole structure is steel. Each parallel spends its own steam.",
        "hp_h": "High pressure (steel)",
        "hp": "Built entirely in steel casings, the machine is tier 2: time and (for most machines) EU scale with the "
              "tier, the parallel cap rises and the steam per EU doubles.",
        "oc_h": "Steam overclock",
        "oc": "The controller screen sets a **steam overclock** from 0 to {max} with [−]/[+]. Each step halves the time "
              "and multiplies the EU/t by 4, so every step doubles the steam per item. It is saved with the machine.",
        "oc_cols": ["Steps", "Time (bronze)", "EU/t factor", "Steam per item"],
        "io_h": "Hatches", "io": "It needs **exactly one Steam Input Hatch**, wired or wireless, plus the item and fluid "
                                 "buses/hatches of the recipe. Without it the structure does not form.",
        "data_h": "At a glance",
        "rows": ["Recipe type", "Recipes", "Recipe time (bronze / steel)", "Parallel (bronze / steel)",
                 "EU factor (bronze / steel)", "Highest recipe tier (bronze / steel)", "Structure", "Steam"],
        "steam": "2 mB per EU (×2 at high pressure)",
        "mixer": "**HV mode.** A toggle in the controller adds 1 to the recipe tier and to the EU factor, takes 0.25 "
                 "off the time multiplier and allows 32 parallels in steel.",
        "tips_h": "Tips", "tips": ["Size the steam network for parallel × EU factor × 2 mB per EU: steam starvation pauses the batch.",
                                   "Overclock only with spare steam: four steps run 16× faster for 256× the EU/t."],
    },
    "pt": {
        "lead": "**{name}** — multibloco grande a vapor do GregTech: Nexus Addon, portado do GT: Not Leisure com os números "
                "dele. Roda receitas de **{type}** em lotes, com vapor em vez de EU, para a base da Era do Vapor crescer "
                "sem esperar a eletricidade.",
        "how_h": "Como funciona",
        "how": "Roda receitas de {type} até **{t1}** no bronze e **{t2}** no aço; acima disso recusa. Paga em vapor a "
               "**2 mB por EU** (a taxa do GTCEu, dobrada em alta pressão). As receitas levam **{pb} %** do tempo "
               "listado no bronze e **{ps} %** no aço, e cada paralelo cobra **{eb}×** o EU/t da receita no bronze e "
               "**{es}×** no aço.",
        "par_h": "Paralelo",
        "par": "O controlador de bronze começa com **{b}** paralelos. O **[+]** dobra e o **[−]** corta pela metade; o "
               "teto é **{b}** no bronze e **{s}** com a estrutura toda de aço. Cada paralelo gasta o próprio vapor.",
        "hp_h": "Alta pressão (aço)",
        "hp": "Toda em carcaças de aço, a máquina fica no tier 2: o tempo e (na maioria) o EU escalam com o tier, o "
              "teto de paralelo sobe e o vapor por EU dobra.",
        "oc_h": "Overclock a vapor",
        "oc": "A tela do controlador ajusta o **overclock a vapor** de 0 a {max} com [−]/[+]. Cada passo corta o tempo "
              "pela metade e multiplica o EU/t por 4, então cada passo dobra o vapor por item. Fica salvo na máquina.",
        "oc_cols": ["Passos", "Tempo (bronze)", "Fator de EU/t", "Vapor por item"],
        "io_h": "Escotilhas", "io": "Pede **exatamente uma Escotilha de Entrada de Vapor**, com ou sem fio, além dos "
                                    "barramentos e escotilhas de item e fluido da receita. Sem ela a estrutura não forma.",
        "data_h": "Resumo",
        "rows": ["Tipo de receita", "Receitas", "Tempo da receita (bronze / aço)", "Paralelo (bronze / aço)",
                 "Fator de EU (bronze / aço)", "Tier máximo de receita (bronze / aço)", "Estrutura", "Vapor"],
        "steam": "2 mB por EU (×2 em alta pressão)",
        "mixer": "**Modo HV.** Um botão no controlador soma 1 ao tier de receita e ao fator de EU, tira 0,25 do "
                 "multiplicador de tempo e libera 32 paralelos no aço.",
        "tips_h": "Dicas", "tips": ["Dimensione o vapor para paralelo × fator de EU × 2 mB por EU: faltando vapor, o lote para.",
                                    "Use overclock só com vapor sobrando: quatro passos rodam 16× mais rápido por 256× o EU/t."],
    },
    "zh": {
        "lead": "**{name}** 是 GregTech: Nexus Addon 的大型蒸汽多方块，按 GT: Not Leisure 的数值移植：以蒸汽代替 EU 批量运行 "
                "**{type}** 配方，让蒸汽时代的基地无需等待电力即可扩张。",
        "how_h": "工作方式",
        "how": "青铜结构可运行最高 **{t1}**、钢结构最高 **{t2}** 的{type}配方，更高等级会被拒绝。以 **每 EU 2 mB** "
               "的蒸汽支付（GTCEu 的比率，高压翻倍）。配方耗时为标注时间的 **{pb}%**（青铜）与 **{ps}%**（钢），"
               "每个并行收取配方 EU/t 的 **{eb}×**（青铜）与 **{es}×**（钢）。",
        "par_h": "并行",
        "par": "青铜控制器初始为 **{b}** 并行。**[+]** 翻倍，**[−]** 减半；上限青铜 **{b}**，全钢结构 **{s}**。每个并行各自消耗蒸汽。",
        "hp_h": "高压（钢）",
        "hp": "完全用钢外壳建造时机器为 2 级：时间与（多数机器的）EU 随等级缩放，并行上限提高，每 EU 蒸汽翻倍。",
        "oc_h": "蒸汽超频",
        "oc": "控制器界面用 [−]/[+] 设定 0 至 {max} 级**蒸汽超频**。每级时间减半、EU/t 乘 4，因此每级使每件产物的蒸汽翻倍。设定随机器保存。",
        "oc_cols": ["级数", "时间（青铜）", "EU/t 倍率", "每件蒸汽"],
        "io_h": "仓室", "io": "需要**恰好一个蒸汽输入仓**（有线或无线），以及配方所需的物品与流体总线/仓室。没有它结构无法成形。",
        "data_h": "概览",
        "rows": ["配方类型", "配方数", "配方时间（青铜 / 钢）", "并行（青铜 / 钢）", "EU 倍率（青铜 / 钢）",
                 "最高配方等级（青铜 / 钢）", "结构", "蒸汽"],
        "steam": "每 EU 2 mB（高压 ×2）",
        "mixer": "**HV 模式。** 控制器中的开关使配方等级与 EU 倍率 +1，时间倍率减 0.25，钢结构可达 32 并行。",
        "tips_h": "提示", "tips": ["按 并行 × EU 倍率 × 每 EU 2 mB 配置蒸汽网络：蒸汽不足会使整批暂停。",
                                 "只在蒸汽富余时超频：四级快 16 倍，EU/t 为 256 倍。"],
    },
}


def main():
    import sys
    sys.path.insert(0, os.path.join(SITE, "tools"))
    import build_wiki
    langs = build_wiki.load_langs()
    sp_all = specs()
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for f in sorted(os.listdir(os.path.join(SITE, "data/wiki/e/gtna"))):
        if not f.startswith("large_steam_"):
            continue
        key = f[len("large_steam_"):-5]
        if key not in sp_all:
            continue
        e = json.load(open(os.path.join(SITE, "data/wiki/e/gtna", f), encoding="utf-8"))
        sp = sp_all[key]
        for lang, t in T.items():
            name = e["name"].get(lang) or e["name"]["en"]
            rt = (e.get("types") or [":"])[0]
            ns_, path_ = rt.split(":", 1)
            tt = re.sub(r"§.", "", langs[lang].get(f"{ns_}.{path_}", path_.replace("_", " ").title()))
            pb, ps = (num(time_mult(sp, c) * 100, lang, dec=True) for c in (1, 2))
            eb, es = (num(eu_mult(sp, c), lang, dec=True) for c in (1, 2))
            t1, t2 = TIERS[sp["t1"]], TIERS[sp["t2"]]
            x, y, z = e.get("size") or (0, 0, 0)
            rows = [tt, num(e.get("recipe_count", 0), lang), f"{pb} % / {ps} %", f"{sp['b']} / {sp['s']}",
                    f"{eb}× / {es}×", f"{t1} / {t2}",
                    f"{x} × {y} × {z}, {num(e.get('blocks', 0), lang)}", t["steam"]]
            oc_rows = [f"| {k} | {num(time_mult(sp, 1) * 100 / 2 ** k, lang, dec=True)} % | ×{4 ** k} | ×{2 ** k} |"
                       for k in range(MAX_OC + 1)]
            body = [t["lead"].format(name=name, type=tt), "", f"## {t['how_h']}", "",
                    t["how"].format(type=tt, t1=t1, t2=t2, pb=pb, ps=ps, eb=eb, es=es), "",
                    f"## {t['par_h']}", "", t["par"].format(b=sp["b"], s=sp["s"]), ""]
            if key == "mixer":
                body += [t["mixer"], ""]
            body += [f"## {t['hp_h']}", "", t["hp"], "", f"## {t['oc_h']}", "", t["oc"].format(max=MAX_OC), "",
                     "| " + " | ".join(t["oc_cols"]) + " |", "|---|---|---|---|"] + oc_rows + [
                    "", f"## {t['io_h']}", "", t["io"], "", f"## {t['data_h']}", "",
                    "| | |", "|---|---|"] + [f"| **{a}** | {b} |" for a, b in zip(t["rows"], rows)] + [
                    "", f"## {t['tips_h']}", ""] + [f"- {x}" for x in t["tips"]] + [""]
            with open(os.path.join(OUT, f"{f[:-5]}.{lang}.md"), "w", encoding="utf-8") as out:
                out.write("\n".join(body))
        n += 1
    print("large steam articles:", n)


if __name__ == "__main__":
    main()
