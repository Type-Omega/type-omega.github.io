#!/usr/bin/env python3
"""Articles for GTNA's large steam multiblocks (EN/PT/ZH). Parallel and speed are read from GTNA's
LargeSteamSpecs.java, so the text follows the code; steam use (2 mB per EU, recipes up to LV) is GTCEu's
SteamParallelMultiblockMachine. Per-machine data (name, recipe type, size, recipe count) comes from the wiki export."""
import json
import os
import re

HOME = os.path.expanduser("~")
SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(SITE, "content/gtna")
SPECS = os.path.join(HOME, "MineProjects/GregTech-Nexus-Addon/src/main/java/com/raishxn/gtna/common/machine/multiblock/"
                     "steam/LargeSteamSpecs.java")


def specs():
    out = {}
    for name, d, m, k in re.findall(r"Spec (\w+) = new Spec\((\d+), (\d+), ([\d.]+)\)", open(SPECS).read()):
        out[name.lower()] = (int(d), int(m), float(k))
    return out


def num(v, lang, dec=False):
    s = f"{v:,.2f}".rstrip("0").rstrip(".") if dec else f"{v:,}"
    return s.translate(str.maketrans(",.", ".,")) if lang == "pt" else s


T = {
    "en": {
        "lead": "The **{name}** is a large steam multiblock of GregTech: Nexus Addon: it runs **{type}** recipes in batches, "
                "on steam instead of EU, so a Steam-age base can grow without waiting for electricity.",
        "how_h": "How it works", "how": "It runs every {type} recipe up to **LV (32 EU/t)**, paying in steam at **2 mB per EU** "
        "(GTCEu's rate). Recipes take **{pct} %** of their listed time, and it works on up to **{par}** at once.",
        "par_h": "Parallel", "par": "The controller starts at **{d}** parallels. Its **[+]** button doubles the setting and **[−]** "
        "halves it, up to **{m}**. Each parallel spends its own steam, so a 32× run of a 2 EU/t recipe draws "
        "2 × 32 × 2 = 128 mB of steam per tick.",
        "hp_h": "High pressure", "hp": "Built entirely in steel casings it runs at **high pressure**: twice as fast, for twice the steam.",
        "io_h": "Hatches", "io": "It needs **exactly one Steam Input Hatch**, wired or wireless (wireless steam hatches work too), "
        "plus item and fluid buses/hatches for the recipe.",
        "data_h": "At a glance", "data_cols": ["", ""],
        "rows": ["Recipe type", "Recipes", "Recipe time", "Parallel (start / max)", "Structure", "Steam"],
        "steam": "2 mB per EU (×2 at high pressure)",
        "tips_h": "Tips", "tips": ["Feed it from a steam network sized for the parallel you set: steam starvation pauses the whole batch.",
                                   "Raise the parallel only as far as your steam supply keeps up; halving it is free."],
    },
    "pt": {
        "lead": "A **{name}** é um multibloco grande a vapor do GregTech: Nexus Addon: roda receitas de **{type}** em lotes, "
                "com vapor em vez de EU, para a base da Era do Vapor crescer sem esperar a eletricidade.",
        "how_h": "Como funciona", "how": "Roda toda receita de {type} até **LV (32 EU/t)**, pagando em vapor a **2 mB por EU** "
        "(a taxa do GTCEu). As receitas levam **{pct} %** do tempo listado, e ela faz até **{par}** de uma vez.",
        "par_h": "Paralelo", "par": "O controlador começa com **{d}** paralelos. O botão **[+]** dobra o ajuste e o **[−]** corta "
        "pela metade, até **{m}**. Cada paralelo gasta o próprio vapor, então 32× uma receita de 2 EU/t puxa "
        "2 × 32 × 2 = 128 mB de vapor por tick.",
        "hp_h": "Alta pressão", "hp": "Construída toda em carcaças de aço, ela roda em **alta pressão**: duas vezes mais rápida, pelo dobro do vapor.",
        "io_h": "Escotilhas", "io": "Pede **exatamente uma Escotilha de Entrada de Vapor**, com fio ou sem fio, além dos barramentos e "
        "escotilhas de item e fluido da receita.",
        "data_h": "Resumo", "data_cols": ["", ""],
        "rows": ["Tipo de receita", "Receitas", "Tempo da receita", "Paralelo (início / máx.)", "Estrutura", "Vapor"],
        "steam": "2 mB por EU (×2 em alta pressão)",
        "tips_h": "Dicas", "tips": ["Alimente com uma rede de vapor do tamanho do paralelo escolhido: faltando vapor, o lote inteiro para.",
                                    "Suba o paralelo só até onde o vapor acompanha; reduzir pela metade não custa nada."],
    },
    "zh": {
        "lead": "**{name}** 是 GregTech: Nexus Addon 的大型蒸汽多方块：以蒸汽代替 EU 批量运行 **{type}** 配方，"
                "让蒸汽时代的基地无需等待电力即可扩张。",
        "how_h": "工作方式", "how": "运行最高 **LV（32 EU/t）** 的所有{type}配方，以 **每 EU 2 mB** 的蒸汽支付（GTCEu 的比率）。"
        "配方耗时为标注时间的 **{pct}%**，最多同时处理 **{par}** 个。",
        "par_h": "并行", "par": "控制器初始为 **{d}** 并行。**[+]** 按钮使设定翻倍，**[−]** 减半，最高 **{m}**。"
        "每个并行各自消耗蒸汽，因此 2 EU/t 的配方以 32× 运行时每 tick 需要 2 × 32 × 2 = 128 mB 蒸汽。",
        "hp_h": "高压", "hp": "完全用钢机械外壳建造时以**高压**运行：速度翻倍，蒸汽消耗也翻倍。",
        "io_h": "仓室", "io": "需要**恰好一个蒸汽输入仓**（有线或无线均可），以及配方所需的物品与流体总线/仓室。",
        "data_h": "概览", "data_cols": ["", ""],
        "rows": ["配方类型", "配方数", "配方时间", "并行（初始 / 最大）", "结构", "蒸汽"],
        "steam": "每 EU 2 mB（高压 ×2）",
        "tips_h": "提示", "tips": ["按设定的并行规模配置蒸汽网络：蒸汽不足会使整批暂停。",
                                 "只在蒸汽供应跟得上时提高并行；减半没有任何代价。"],
    },
}


def main():
    import sys
    sys.path.insert(0, os.path.join(SITE, "tools"))
    import build_wiki
    langs = build_wiki.load_langs()
    sp = specs()
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for f in sorted(os.listdir(os.path.join(SITE, "data/wiki/e/gtna"))):
        if not f.startswith("large_steam_"):
            continue
        key = f[len("large_steam_"):-5]
        if key not in sp:
            continue
        e = json.load(open(os.path.join(SITE, "data/wiki/e/gtna", f), encoding="utf-8"))
        d, m, k = sp[key]
        for lang, t in T.items():
            name = e["name"].get(lang) or e["name"]["en"]
            rt = (e.get("types") or [":"])[0]
            ns_, path_ = rt.split(":", 1)
            tt = re.sub(r"§.", "", langs[lang].get(f"{ns_}.{path_}", path_.replace("_", " ").title()))
            pct = num(k * 100, lang, dec=True)
            x, y, z = e.get("size") or (0, 0, 0)
            rows = [tt, num(e.get("recipe_count", 0), lang), f"{pct} %", f"{d} / {m}",
                    f"{x} × {y} × {z}, {num(e.get('blocks', 0), lang)}", t["steam"]]
            body = [t["lead"].format(name=name, type=tt), "", f"## {t['how_h']}", "",
                    t["how"].format(type=tt, pct=pct, par=m), "", f"## {t['par_h']}", "", t["par"].format(d=d, m=m), "",
                    f"## {t['hp_h']}", "", t["hp"], "", f"## {t['io_h']}", "", t["io"], "", f"## {t['data_h']}", "",
                    "| | |", "|---|---|"] + [f"| **{a}** | {b} |" for a, b in zip(t["rows"], rows)] + [
                    "", f"## {t['tips_h']}", ""] + [f"- {x}" for x in t["tips"]] + [""]
            with open(os.path.join(OUT, f"{f[:-5]}.{lang}.md"), "w", encoding="utf-8") as out:
                out.write("\n".join(body))
        n += 1
    print("large steam articles:", n)


if __name__ == "__main__":
    main()
