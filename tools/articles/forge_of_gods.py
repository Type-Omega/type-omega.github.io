#!/usr/bin/env python3
"""Writes content/gtna/forge_of_gods.{en,pt,zh}.md: the Forge of the Gods article.

Prose is ours; numbers and formulas come from GTNA's GodforgeMath / GodforgeData (port of GT5-Unofficial), and the
upgrade table is read from the game's own lang files so it matches what players see. Reference consulted for the
layout of the topic: https://wiki.gtnewhorizons.com/wiki/Forge_of_the_Gods (no text copied).
"""
import json
import os
import re
import zipfile

HOME = os.path.expanduser("~")
JAR = os.path.join(HOME, "MineProjects/GregTech-Nexus-Addon/build/libs/gtna-0.6.4.jar")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "content/gtna")
CODES = ["START", "IGCC", "STEM", "CFCE", "GISS", "FDIM", "SA", "GPCI", "REC", "GEM", "CTCDD", "QGPIU", "SEFCP", "TCT",
         "GGEBE", "TPTP", "DOP", "CNTI", "EPEC", "IMKG", "NDPE", "POS", "DOR", "NGMS", "SEDS", "PA", "CD", "TSE", "TBF",
         "EE", "END"]
LANG = {"en": "en_us", "pt": "pt_br", "zh": "zh_cn"}

T = {
    "en": {
        "intro": "The **{forge}** is the endgame processing hub of GregTech: Nexus Addon, a ring built around a stabilised "
                 "neutron star. The controller does no recipes itself: it feeds heat, parallels and voltage to the modules "
                 "docked on its rings — the **{smelt}** (smelting), the **{molten}** (molten metals), the **{plasma}** "
                 "(plasmas) and the **{exotic}** (quark-gluon plasma and magmatter). Every EU comes straight from the owner's "
                 "wireless network, and the controller recalculates every module every five seconds.",
        "modules_h": "Modules and rings",
        "modules": "A new Forge holds **8 modules** on one ring. Each ring added later brings 4 more slots: the second ring "
                   "comes with the **CD** upgrade and the third with **END**, for up to 16 modules. Which modules can connect "
                   "depends on upgrades: smelting always, molten with **FDIM**, plasma with **GPCI**, quark-gluon exotic with "
                   "**QGPIU** and magmatter with **EE**.",
        "fuel_h": "Stellar fuel",
        "fuel": "The star burns one of three fuels, chosen in the controller. The **fuel factor** *f* set in the fuel menu "
                "drives everything else. Consumption per second (×0.8 with **STEM**):",
        "fuel_rows": ["Dimensionally Transcendent Residue", "Raw Star Matter", "Magnetohydrodynamically Constrained Star Matter"],
        "fuel_cap": "Without **TSE** the factor is capped at 5 (+1 per active upgrade with **GEM**, then ×1.2 with **CFCE**). "
                    "With **TSE** the caps become 70 for residue (72 with STEM), 181 for star matter (184 with STEM) and none "
                    "for magmatter fuel; past 43, bonuses use an effective factor that grows much more slowly:",
        "startup": "Lighting the star once costs Stellar Fuel items:",
        "heat_h": "Heat",
        "heat": "Each module's heat grows with the logarithm of the fuel factor (log base 1.5; with **SEFCP** 1.12 for the "
                "Power Forge and 1.18 for the others):",
        "heat_oc": "Heat above a recipe's requirement gives EBF-style bonuses, but only up to **15,000 K** (30,000 K with "
                   "**CNTI**). With **NDPE** the bonus keeps growing past 30,000 K with diminishing returns (e = 0.85 for the Power Forge, 0.8 for the others):",
        "par_h": "Parallels",
        "par": "Base parallels: Power Forge 1,024, Melting Core and Plasma Fabricator 512, Exoticizer 64. The upgrades multiply them:",
        "par_terms": "**CTCDD** ×2; **SA** fuel term (×3 for molten, ×2 otherwise with **TCT**); **EPEC** heat term (15,000 for "
                     "molten, 25,000 otherwise); **POS** term from the number of upgrades *u* (/5 molten, /8 otherwise). The "
                     "Exoticizer takes the square root of the total, and only with **PA**.",
        "speed_h": "Speed and voltage",
        "speed": "With **IGCC** recipes run faster as heat rises, and **DOR** adds a term from the module's parallels (k = 0.02 for plasma, 0.012 for the others):",
        "volt": "Every module processes at 2·10⁹ EU/t; **GISS** adds 10⁸ per effective fuel factor and **NGMS** multiplies "
                "by 4 per ring. **TBF** lets each module set its own voltage.",
        "energy_h": "Energy discount",
        "energy": "**REC** gives a discount from the size of the internal battery *B*, and **IMKG** another from how full it is "
                  "(φ = charge/B − 0.5), stronger for plasma:",
        "mile_h": "Milestones and Graviton Shards",
        "mile": "Upgrades are bought with **Graviton Shards**, earned from four milestones of seven tiers each. A milestone at "
                "tier *n* has given n(n+1)/2 shards in total.",
        "mile_cols": ["Milestone", "Counts", "Tier 1", "Each next tier"],
        "mile_rows": [["Charge", "EU used by all modules", "10¹⁵ EU", "×9"],
                      ["Conversion", "Recipes processed", "10⁷", "×4"],
                      ["Catalyst", "Stellar fuel units burnt", "10⁴", "×3"],
                      ["Composition", "Kinds of modules and extra rings", "—", "—"]],
        "mile_inv": "When all four reach tier 7 the Forge enters **inversion**, and the milestones keep counting past it.",
        "up_h": "Upgrades",
        "up_cols": ["#", "Code", "Effect"],
        "tips_h": "Tips",
        "tips": ["Raise the fuel factor slowly: consumption grows exponentially while heat grows only logarithmically.",
                 "Plan the upgrade path around the module you need most; red links need every previous upgrade, blue ones any.",
                 "Keep the internal battery large and half full once **IMKG** is active: the discount peaks at 50 % charge."],
        "credit": "Mechanics ported from GT5-Unofficial (GTNH); layout of this page after the GTNH wiki.",
    },
    "pt": {
        "intro": "A **{forge}** é o centro de processamento de fim de jogo do GregTech: Nexus Addon, um anel construído em volta "
                 "de uma estrela de nêutrons estabilizada. O controlador não roda receitas: ele fornece calor, paralelos e "
                 "voltagem aos módulos acoplados nos anéis — a **{smelt}** (fundição), o **{molten}** (metais fundidos), o "
                 "**{plasma}** (plasmas) e o **{exotic}** (plasma de quarks e glúons e magmatéria). Todo o EU vem direto da "
                 "rede sem fio do dono, e o controlador recalcula cada módulo a cada cinco segundos.",
        "modules_h": "Módulos e anéis",
        "modules": "Uma Forja nova comporta **8 módulos** em um anel. Cada anel a mais traz 4 vagas: o segundo vem com a "
                   "melhoria **CD** e o terceiro com **END**, até 16 módulos. Quais módulos podem se conectar depende das "
                   "melhorias: fundição sempre, fundidos com **FDIM**, plasma com **GPCI**, exótico de quarks com **QGPIU** e "
                   "magmatéria com **EE**.",
        "fuel_h": "Combustível estelar",
        "fuel": "A estrela queima um de três combustíveis, escolhido no controlador. O **fator de combustível** *f* definido "
                "no menu move todo o resto. Consumo por segundo (×0,8 com **STEM**):",
        "fuel_rows": ["Resíduo Dimensionalmente Transcendente", "Matéria Estelar Bruta", "Matéria Estelar Confinada Magneto-hidrodinamicamente"],
        "fuel_cap": "Sem **TSE** o fator vai até 5 (+1 por melhoria ativa com **GEM**, depois ×1,2 com **CFCE**). Com **TSE** "
                    "os limites passam a 70 para o resíduo (72 com STEM), 181 para a matéria estelar (184 com STEM) e nenhum "
                    "para a magmatéria; acima de 43, os bônus usam um fator efetivo que cresce bem mais devagar:",
        "startup": "Acender a estrela custa, uma vez, itens de Combustível Estelar:",
        "heat_h": "Calor",
        "heat": "O calor de cada módulo cresce com o logaritmo do fator de combustível (base 1,5; com **SEFCP**, 1,12 na Forja "
                "de Energia e 1,18 nos demais):",
        "heat_oc": "Calor acima do pedido pela receita dá bônus no estilo do EBF, mas só até **15.000 K** (30.000 K com **CNTI**). "
                   "Com **NDPE** o bônus continua acima de 30.000 K, com retorno decrescente (e = 0,85 na Forja de Energia, 0,8 nos demais):",
        "par_h": "Paralelos",
        "par": "Paralelos base: Forja de Energia 1.024, Núcleo de Fusão e Fabricador de Plasma 512, Exotizador 64. As melhorias multiplicam:",
        "par_terms": "**CTCDD** ×2; termo de combustível de **SA** (×3 nos fundidos, ×2 nos demais com **TCT**); termo de calor "
                     "de **EPEC** (15.000 nos fundidos, 25.000 nos demais); termo de **POS** pelo número de melhorias *u* (/5 "
                     "nos fundidos, /8 nos demais). O Exotizador usa a raiz quadrada do total, e só com **PA**.",
        "speed_h": "Velocidade e voltagem",
        "speed": "Com **IGCC** as receitas ficam mais rápidas conforme o calor sobe, e **DOR** acrescenta um termo pelos paralelos do módulo (k = 0,02 no plasma, 0,012 nos demais):",
        "volt": "Todo módulo processa a 2·10⁹ EU/t; **GISS** soma 10⁸ por fator efetivo e **NGMS** multiplica por 4 a cada "
                "anel. **TBF** deixa cada módulo escolher a própria voltagem.",
        "energy_h": "Desconto de energia",
        "energy": "**REC** dá desconto pelo tamanho da bateria interna *B*, e **IMKG** outro pelo quanto ela está cheia "
                  "(φ = carga/B − 0,5), mais forte no plasma:",
        "mile_h": "Marcos e Fragmentos de Gráviton",
        "mile": "As melhorias são compradas com **Fragmentos de Gráviton**, ganhos em quatro marcos de sete níveis cada. Um "
                "marco no nível *n* já deu n(n+1)/2 fragmentos no total.",
        "mile_cols": ["Marco", "Conta", "Nível 1", "Cada nível seguinte"],
        "mile_rows": [["Carga", "EU gasto por todos os módulos", "10¹⁵ EU", "×9"],
                      ["Conversão", "Receitas processadas", "10⁷", "×4"],
                      ["Catalisador", "Unidades de combustível queimadas", "10⁴", "×3"],
                      ["Composição", "Tipos de módulo e anéis extras", "—", "—"]],
        "mile_inv": "Quando os quatro chegam ao nível 7, a Forja entra em **inversão**, e os marcos seguem contando além dele.",
        "up_h": "Melhorias",
        "up_cols": ["#", "Código", "Efeito"],
        "tips_h": "Dicas",
        "tips": ["Suba o fator de combustível aos poucos: o consumo cresce exponencialmente e o calor só logaritmicamente.",
                 "Planeje o caminho de melhorias pelo módulo que você mais usa; ligações vermelhas pedem todas as anteriores, azuis qualquer uma.",
                 "Com **IMKG** ativo, mantenha a bateria interna grande e pela metade: o desconto é máximo com 50 % de carga."],
        "credit": "Mecânicas portadas do GT5-Unofficial (GTNH); organização desta página inspirada na wiki do GTNH.",
    },
    "zh": {
        "intro": "**{forge}** 是 GregTech: Nexus Addon 的终局加工中枢，一座围绕稳定中子星建造的环。控制器本身不运行配方，"
                 "而是为环上对接的模块提供热量、并行与电压——**{smelt}**（熔炼）、**{molten}**（熔融金属）、**{plasma}**"
                 "（等离子体）和 **{exotic}**（夸克胶子等离子体与磁物质）。所有 EU 直接来自所有者的无线网络，控制器每五秒重新计算每个模块。",
        "modules_h": "模块与环",
        "modules": "新建的锻炉在一个环上容纳 **8 个模块**。之后每增加一个环多 4 个槽位：第二环来自 **CD** 升级，第三环来自 **END**，"
                   "最多 16 个模块。可连接的模块取决于升级：熔炼始终可用，熔融需 **FDIM**，等离子需 **GPCI**，夸克胶子异化需 "
                   "**QGPIU**，磁物质需 **EE**。",
        "fuel_h": "恒星燃料",
        "fuel": "恒星燃烧三种燃料之一，在控制器中选择。燃料菜单中的**燃料系数** *f* 决定其余一切。每秒消耗（**STEM** 时 ×0.8）：",
        "fuel_rows": ["超维度残留", "原始恒星物质", "磁流体约束恒星物质"],
        "fuel_cap": "没有 **TSE** 时系数上限为 5（**GEM** 时每个已激活升级 +1，**CFCE** 再 ×1.2）。有 **TSE** 时上限变为：残留 70"
                    "（STEM 72）、恒星物质 181（STEM 184）、磁物质燃料无上限；超过 43 后，加成使用增长缓慢得多的有效系数：",
        "startup": "点燃恒星一次需要恒星燃料物品：",
        "heat_h": "热量",
        "heat": "每个模块的热量随燃料系数的对数增长（底数 1.5；有 **SEFCP** 时能量锻炉为 1.12，其余为 1.18）：",
        "heat_oc": "超过配方需求的热量提供类似 EBF 的加成，但最多到 **15,000 K**（**CNTI** 时 30,000 K）。有 **NDPE** 时超过 30,000 K "
                   "仍有加成，但收益递减（能量锻炉 e = 0.85，其余 0.8）：",
        "par_h": "并行",
        "par": "基础并行：能量锻炉 1,024，融化核心与等离子制造机 512，异化器 64。升级按以下方式相乘：",
        "par_terms": "**CTCDD** ×2；**SA** 燃料项（有 **TCT** 时熔融 ×3、其余 ×2）；**EPEC** 热量项（熔融 15,000，其余 25,000）；"
                     "**POS** 按升级数量 *u* 计（熔融 /5，其余 /8）。异化器取总量的平方根，且仅在有 **PA** 时生效。",
        "speed_h": "速度与电压",
        "speed": "有 **IGCC** 时热量越高配方越快，**DOR** 再加入一个与模块并行相关的项（等离子 k = 0.02，其余 0.012）：",
        "volt": "每个模块以 2·10⁹ EU/t 处理；**GISS** 每个有效燃料系数增加 10⁸，**NGMS** 每个环乘以 4。**TBF** 允许每个模块自行设定电压。",
        "energy_h": "能耗折扣",
        "energy": "**REC** 按内部电池容量 *B* 给出折扣，**IMKG** 再按充满程度给出折扣（φ = 电量/B − 0.5），对等离子更强：",
        "mile_h": "里程碑与引力子碎片",
        "mile": "升级用**引力子碎片**购买，碎片来自四个各有七级的里程碑。某里程碑达到第 *n* 级时累计给出 n(n+1)/2 个碎片。",
        "mile_cols": ["里程碑", "统计", "第 1 级", "每级递增"],
        "mile_rows": [["充能", "所有模块消耗的 EU", "10¹⁵ EU", "×9"],
                      ["转化", "处理的配方数", "10⁷", "×4"],
                      ["催化", "燃烧的燃料单位", "10⁴", "×3"],
                      ["构成", "模块种类与额外的环", "—", "—"]],
        "mile_inv": "四个里程碑都达到第 7 级后，锻炉进入**反转**，里程碑继续累计。",
        "up_h": "升级",
        "up_cols": ["#", "代号", "效果"],
        "tips_h": "提示",
        "tips": ["慢慢提高燃料系数：消耗呈指数增长，而热量只按对数增长。",
                 "围绕最常用的模块规划升级路线；红色连线需要全部前置，蓝色只需任一。",
                 "**IMKG** 激活后，保持内部电池容量大且半满：50% 电量时折扣最大。"],
        "credit": "机制移植自 GT5-Unofficial（GTNH）；本页结构参考 GTNH 维基。",
    },
}

FORMULAS = {
    "fuel": ["c = f \\cdot 300 \\cdot 1.15^{f}", "c = f \\cdot 2 \\cdot 1.08^{f}", "c = f / 25"],
    "eff": "f_{eff} = 43 + \\lfloor (f - 43)^{0.4} \\rfloor \\quad (f > 43)",
    "startup": "n = \\max(1,\\; f \\cdot 25 \\cdot 1.2^{f})",
    "heat": "H = 12601 + 1000 \\cdot \\log_{1.5} f",
    "ndpe": "H_{OC} = 30000 + (H - 30000)^{e}",
    "par": "P = P_0 \\cdot 2_{CTCDD} \\cdot \\left(1 + \\tfrac{f_{eff}}{15}\\right) \\cdot \\left(1 + \\tfrac{H}{15000}\\right) \\cdot \\left(1 + \\tfrac{u}{5}\\right)",
    "speed": r"m = H^{-0.01} \;/\; P^{k}",
    "energy": "d_{REC} = 1 - \\frac{1 - 1.05^{-0.05 B}}{20}, \\qquad d_{IMKG} = 1 - (0.15 - 0.6\\,\\varphi^2)",
}


def lang_file(code):
    z = zipfile.ZipFile(JAR)
    return json.loads(z.read(f"assets/gtna/lang/{code}.json"))


def clean(text):
    return re.sub(r"§.", "", text).replace("%%", "%").replace("|", "\\|").replace("\n", " ")


def article(lang):
    t = T[lang]
    l = lang_file(LANG[lang])
    names = {k: l.get(f"block.gtna.{v}", v) for k, v in {
        "forge": "forge_of_gods", "smelt": "godforge_smelting_module", "molten": "godforge_molten_module",
        "plasma": "godforge_plasma_module", "exotic": "godforge_exotic_module"}.items()}
    out = [t["intro"].format(**names), "", f"## {t['modules_h']}", "", t["modules"], "",
           f"## {t['fuel_h']}", "", t["fuel"], ""]
    for name, f in zip(t["fuel_rows"], FORMULAS["fuel"]):
        out += [f"- **{name}**", "", f"$${f}$$", ""]
    out += [t["fuel_cap"], "", f"$${FORMULAS['eff']}$$", "", t["startup"], "", f"$${FORMULAS['startup']}$$", "",
            f"## {t['heat_h']}", "", t["heat"], "", f"$${FORMULAS['heat']}$$", "", t["heat_oc"], "",
            f"$${FORMULAS['ndpe']}$$", "", f"## {t['par_h']}", "", t["par"], "", f"$${FORMULAS['par']}$$", "",
            t["par_terms"], "", f"## {t['speed_h']}", "", t["speed"], "", f"$${FORMULAS['speed']}$$", "", t["volt"], "",
            f"## {t['energy_h']}", "", t["energy"], "", f"$${FORMULAS['energy']}$$", "",
            f"## {t['mile_h']}", "", t["mile"], "", "| " + " | ".join(t["mile_cols"]) + " |",
            "|" + "---|" * len(t["mile_cols"])]
    out += ["| " + " | ".join(r) + " |" for r in t["mile_rows"]]
    out += ["", t["mile_inv"], "", f"## {t['up_h']}", "", "| " + " | ".join(t["up_cols"]) + " |", "|---|---|---|"]
    for i, code in enumerate(CODES):
        out.append(f"| {i} | **{code}** | {clean(l.get(f'gtna.godforge.upgrade.text.{i}', ''))} |")
    out += ["", f"## {t['tips_h']}", ""] + [f"- {x}" for x in t["tips"]] + ["", f"*{t['credit']}*", ""]
    return "\n".join(out)


def main():
    os.makedirs(OUT, exist_ok=True)
    for lang in T:
        with open(os.path.join(OUT, f"forge_of_gods.{lang}.md"), "w", encoding="utf-8") as f:
            f.write(article(lang))
        print("wrote", lang)


if __name__ == "__main__":
    main()
