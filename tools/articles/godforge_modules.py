#!/usr/bin/env python3
"""Articles for the four Forge of the Gods modules (EN/PT/ZH); numbers from GTNA's GodforgeMath and the tooltips."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "content/gtna")
FORGE = "[{f}](entry.html?id=gtna:forge_of_gods)"
HEAT = "$$H = 12601 + 1000 \\cdot \\log_{1.5} f$$"
EUHEAT = "$$EU' = EU \\cdot 0.95^{\\lfloor (H - H_r) / 900 \\rfloor}, \\qquad OC_{4\\times} = \\lfloor (H - H_r) / 1800 \\rfloor$$"
PAR = "$$P = P_0 \\cdot 2_{CTCDD} \\cdot \\left(1 + \\tfrac{f_{eff}}{15}\\right) \\cdot \\left(1 + \\tfrac{H}{h}\\right) \\cdot \\left(1 + \\tfrac{u}{d}\\right)$$"

TEXT = {
    "smelting": {
        "en": f"""The **Helioflare Power Forge** is the first module of the {FORGE.format(f='Forge of the Gods')}. It smelts like an Electric Furnace or an Electric Blast Furnace — the method is chosen in its GUI — at the temperature of the Forge's star, and it is the module built for **speed and heat**.

## Requirements

It connects to a lit Forge from the start (**START**) and draws all its EU from the owner's wireless network. It processes at **2,000,000,000 EU/t** before upgrades; overclocks have no tier limit (2× speed for 4× EU each). A Thread Hatch up to UHV adds threads (UIV with **GPCI**, OpV with **CD**, MAX with **END**).

## Heat

The module's heat follows the Forge's fuel factor *f*:

{HEAT}

Blast-furnace recipes compare it with their own heat *H*ᵣ, as an EBF does: every 900 K above gives −5 % EU, every 1,800 K a perfect (4×) overclock.

{EUHEAT}

Only heat up to 15,000 K counts (30,000 K with **CNTI**, beyond with **NDPE**). A recipe hotter than the module does not start, and stops if the Forge cools below it.

## Parallels

Base parallels are **1,024**. With **DOP** the Power Forge gets the stronger Melting Core terms (×3 from **TCT**, heat divisor 15,000, upgrade divisor 5):

{PAR}

## Tips

- Raise the fuel factor before upgrading the furnace: heat is what opens the hottest alloys.
- **SEFCP** changes the heat curve to log base 1.12 for this module, the steepest of all four.
""",
        "pt": f"""A **Forja de Energia Heliofulgor** é o primeiro módulo da {FORGE.format(f='Forja dos Deuses')}. Ela funde como uma Fornalha Elétrica ou um Alto-Forno Elétrico — o método se escolhe na interface — na temperatura da estrela da Forja, e é o módulo feito para **velocidade e calor**.

## Requisitos

Conecta-se a uma Forja acesa desde o início (**START**) e tira todo o EU da rede sem fio do dono. Processa a **2.000.000.000 EU/t** antes das melhorias; os overclocks não têm limite de tier (2× mais rápido por 4× o EU cada). Uma Escotilha de Thread até UHV acrescenta threads (UIV com **GPCI**, OpV com **CD**, MAX com **END**).

## Calor

O calor do módulo segue o fator de combustível *f* da Forja:

{HEAT}

Receitas de alto-forno o comparam com o próprio calor *H*ᵣ, como no EBF: a cada 900 K acima, −5 % de EU; a cada 1.800 K, um overclock perfeito (4×).

{EUHEAT}

Só conta o calor até 15.000 K (30.000 K com **CNTI**, além disso com **NDPE**). Uma receita mais quente que o módulo não começa, e para se a Forja esfriar abaixo dela.

## Paralelos

Paralelos base: **1.024**. Com **DOP** a Forja de Energia recebe os termos mais fortes do Núcleo de Fusão (×3 do **TCT**, divisor de calor 15.000, divisor de melhorias 5):

{PAR}

## Dicas

- Suba o fator de combustível antes de investir na fornalha: é o calor que abre as ligas mais quentes.
- **SEFCP** muda a curva de calor para log base 1,12 neste módulo, a mais íngreme dos quatro.
""",
        "zh": f"""**太阳烈焰能量锻炉**是 {FORGE.format(f='诸神之锻炉')} 的第一个模块。它像电炉或电力高炉一样熔炼——方式在界面中选择——温度来自锻炉的恒星，是专注于**速度与热量**的模块。

## 需求

从一开始（**START**）即可连接已点燃的锻炉，所有 EU 来自所有者的无线网络。升级前以 **2,000,000,000 EU/t** 处理；超频没有等级上限（每次 2 倍速度、4 倍 EU）。线程仓最高 UHV 可增加线程（**GPCI** 为 UIV，**CD** 为 OpV，**END** 为 MAX）。

## 热量

模块热量取决于锻炉的燃料系数 *f*：

{HEAT}

高炉配方会像 EBF 一样与自身热量 *H*ᵣ 比较：每高出 900 K 减少 5% EU，每高出 1,800 K 获得一次无损（4 倍）超频。

{EUHEAT}

热量只计算到 15,000 K（**CNTI** 为 30,000 K，**NDPE** 可更高）。比模块更热的配方不会开始，锻炉降温到其以下时会停止。

## 并行

基础并行 **1,024**。有 **DOP** 时能量锻炉获得融化核心更强的项（**TCT** ×3，热量除数 15,000，升级除数 5）：

{PAR}

## 提示

- 先提高燃料系数再升级熔炉：热量决定能否熔炼最热的合金。
- **SEFCP** 将此模块的热量曲线改为以 1.12 为底的对数，是四个模块中最陡的。
""",
    },
    "molten": {
        "en": f"""The **Helioflux Melting Core** is the second module of the {FORGE.format(f='Forge of the Gods')}. It melts materials straight into their liquid form and is the module built for **parallel processing**; a material without a liquid form comes out solid.

## Requirements

It connects after the **FDIM** upgrade (Fluid Dynamics Integration Module). Like every module it processes at **2,000,000,000 EU/t** before upgrades, with uncapped overclocks and threads from a Thread Hatch.

## Heat

{HEAT}

Recipes use the same EBF-style heat bonuses as the Power Forge (−5 % EU per 900 K, one 4× overclock per 1,800 K, counted up to 15,000 K or 30,000 K with **CNTI**):

{EUHEAT}

## Parallels

Base parallels are **512**, but every parallel upgrade is strongest here: **TCT** triples the fuel term, **EPEC** uses a heat divisor of 15,000 and **POS** an upgrade divisor of 5 (*h* = 15000, *d* = 5):

{PAR}

## Tips

- This is the module that grows most with **SA → TCT → EPEC → POS**; plan the tree around it if molten metals are your bottleneck.
- Pair it with Vacuum Freezers or fluid solidifiers downstream: everything leaves as liquid.
""",
        "pt": f"""O **Núcleo de Fusão Helioflux** é o segundo módulo da {FORGE.format(f='Forja dos Deuses')}. Ele derrete os materiais direto na forma líquida e é o módulo feito para **processamento em paralelo**; um material sem forma líquida sai sólido.

## Requisitos

Conecta-se depois da melhoria **FDIM** (Módulo de Integração de Fluidodinâmica). Como todo módulo, processa a **2.000.000.000 EU/t** antes das melhorias, com overclocks sem limite e threads de uma Escotilha de Thread.

## Calor

{HEAT}

As receitas usam os mesmos bônus de calor do EBF que a Forja de Energia (−5 % de EU a cada 900 K, um overclock 4× a cada 1.800 K, contados até 15.000 K ou 30.000 K com **CNTI**):

{EUHEAT}

## Paralelos

Paralelos base: **512**, mas aqui todas as melhorias de paralelo são mais fortes: **TCT** triplica o termo de combustível, **EPEC** usa divisor de calor 15.000 e **POS** divisor de melhorias 5 (*h* = 15000, *d* = 5):

{PAR}

## Dicas

- É o módulo que mais cresce com **SA → TCT → EPEC → POS**; planeje a árvore em volta dele se metais fundidos forem o seu gargalo.
- Coloque Congeladores a Vácuo ou solidificadores depois dele: tudo sai líquido.
""",
        "zh": f"""**太阳射流融化核心**是 {FORGE.format(f='诸神之锻炉')} 的第二个模块。它把材料直接熔化为液态，是专注于**并行处理**的模块；没有液态形式的材料会以固态输出。

## 需求

获得 **FDIM**（流体动力学集成模块）升级后才能连接。与所有模块一样，升级前以 **2,000,000,000 EU/t** 处理，超频无上限，线程仓可增加线程。

## 热量

{HEAT}

配方使用与能量锻炉相同的 EBF 式热量加成（每 900 K 减少 5% EU，每 1,800 K 一次 4 倍超频，最多计算到 15,000 K，**CNTI** 为 30,000 K）：

{EUHEAT}

## 并行

基础并行 **512**，但所有并行升级在这里最强：**TCT** 使燃料项 ×3，**EPEC** 热量除数为 15,000，**POS** 升级除数为 5（*h* = 15000，*d* = 5）：

{PAR}

## 提示

- 这是从 **SA → TCT → EPEC → POS** 中获益最多的模块；如果熔融金属是瓶颈，就围绕它规划升级树。
- 在其下游搭配真空冷冻机或流体固化机：所有产物都是液体。
""",
    },
    "plasma": {
        "en": f"""The **Heliothermal Plasma Fabricator** is the third module of the {FORGE.format(f='Forge of the Gods')}. It ionises materials into plasma and is the module built for **energy and overclock efficiency**.

## Requirements

It connects after **GPCI** (Gravitational Plasma Containment Inductor). It starts at plasma **tier 1**; **SEDS** opens the next tier and **EE** the highest (with exotic plasmas). Plasmas made in several steps need **TPTP**.

## Energy and overclocks

The Plasma Fabricator benefits most from the energy upgrades. With **GGEBE** its overclock time factor follows the heat instead of the fixed 2:

$$t_{{OC}} = 4 - \\frac{{25000}}{{H}}$$

and **IMKG**'s battery-fill discount is at full strength here (the other modules get ⅔ of it):

$$d_{{IMKG}} = 1 - (0.15 - 0.6\\,\\varphi^2), \\qquad \\varphi = \\frac{{charge}}{{B}} - 0.5$$

**DOR** slows it a little more than the others (parallels to the power 0.02 instead of 0.012).

## Parallels

Base parallels are **512**, with the standard terms (*h* = 25000, *d* = 8):

{PAR}

## Tips

- Keep the internal battery around half full once **IMKG** is active: the discount peaks at 50 %.
- Check the plasma tier of a recipe before buying upgrades for it: a tier-3 plasma needs **EE**.
""",
        "pt": f"""O **Fabricador de Plasma Heliotérmico** é o terceiro módulo da {FORGE.format(f='Forja dos Deuses')}. Ele ioniza materiais em plasma e é o módulo feito para **eficiência de energia e de overclock**.

## Requisitos

Conecta-se depois de **GPCI** (Indutor Gravitacional de Contenção de Plasma). Começa no **tier 1** de plasma; **SEDS** abre o tier seguinte e **EE** o mais alto (com os plasmas exóticos). Plasmas feitos em várias etapas pedem **TPTP**.

## Energia e overclocks

O Fabricador de Plasma é quem mais aproveita as melhorias de energia. Com **GGEBE** o fator de tempo do overclock segue o calor em vez do 2 fixo:

$$t_{{OC}} = 4 - \\frac{{25000}}{{H}}$$

e o desconto pela carga da bateria do **IMKG** vale inteiro aqui (os outros módulos recebem ⅔ dele):

$$d_{{IMKG}} = 1 - (0.15 - 0.6\\,\\varphi^2), \\qquad \\varphi = \\frac{{carga}}{{B}} - 0.5$$

**DOR** o desacelera um pouco mais que os outros (paralelos elevados a 0,02 em vez de 0,012).

## Paralelos

Paralelos base: **512**, com os termos padrão (*h* = 25000, *d* = 8):

{PAR}

## Dicas

- Com **IMKG** ativo, mantenha a bateria interna perto da metade: o desconto é máximo em 50 %.
- Confira o tier de plasma da receita antes de comprar melhorias para ela: um plasma de tier 3 pede **EE**.
""",
        "zh": f"""**太阳热能等离子制造机**是 {FORGE.format(f='诸神之锻炉')} 的第三个模块。它用极高温将材料电离为等离子体，是专注于**能量与超频效率**的模块。

## 需求

获得 **GPCI**（引力等离子约束感应器）后才能连接。起始为等离子 **1 级**；**SEDS** 开启下一级，**EE** 开启最高级（含异星等离子体）。多步骤等离子体需要 **TPTP**。

## 能量与超频

等离子制造机从能量升级中获益最多。有 **GGEBE** 时，其超频时间系数随热量变化，而不是固定的 2：

$$t_{{OC}} = 4 - \\frac{{25000}}{{H}}$$

**IMKG** 的电池充满度折扣在这里全额生效（其他模块只得到 ⅔）：

$$d_{{IMKG}} = 1 - (0.15 - 0.6\\,\\varphi^2), \\qquad \\varphi = \\frac{{电量}}{{B}} - 0.5$$

**DOR** 对它的减速比其他模块稍多（并行的 0.02 次方而非 0.012）。

## 并行

基础并行 **512**，使用标准项（*h* = 25000，*d* = 8）：

{PAR}

## 提示

- **IMKG** 激活后，让内部电池保持半满左右：50% 时折扣最大。
- 购买升级前先确认配方的等离子等级：3 级等离子需要 **EE**。
""",
    },
    "exotic": {
        "en": f"""The **Heliofusion Exoticizer** is the fourth and final module of the {FORGE.format(f='Forge of the Gods')}. It breaks matter apart into exotic mixtures: **Quark-Gluon Plasma** and, later, **Magmatter**.

## Requirements

It connects after **QGPIU** (Quark-Gluon Plasma Isolation Unit). Magmatter mode needs **EE**. Until **PA** (Paradoxical Attainment) no other upgrade affects it; after PA every bonus applies **square-rooted**.

## How a run works

Each run asks for **7 random plasmas and fluids** and takes **10 s** before bonuses. It makes **1,000 mB of Quark-Gluon Plasma** per parallel, or **576 mB of Magmatter** in Magmatter mode. Base parallels are **64**:

$$P = 64 \\cdot \\sqrt{{\\text{{bonuses}}}} \\quad (\\text{{with PA}})$$

## Tips

- Keep a buffer of every plasma tier you can make: the inputs are random each run.
- PA is worth it only once the other modules have their parallel upgrades — the square root halves their effect in log scale.
""",
        "pt": f"""O **Exotizador de Heliofusão** é o quarto e último módulo da {FORGE.format(f='Forja dos Deuses')}. Ele separa a matéria em misturas exóticas: **Plasma de Quarks e Glúons** e, depois, **Magmatéria**.

## Requisitos

Conecta-se depois de **QGPIU** (Unidade de Isolamento de Plasma de Quarks e Glúons). O modo Magmatéria pede **EE**. Até **PA** (Conquista Paradoxal) nenhuma outra melhoria o afeta; depois de PA todo bônus vale **em raiz quadrada**.

## Como funciona uma execução

Cada execução pede **7 plasmas e fluidos aleatórios** e leva **10 s** antes dos bônus. Faz **1.000 mB de Plasma de Quarks e Glúons** por paralelo, ou **576 mB de Magmatéria** no modo Magmatéria. Paralelos base: **64**:

$$P = 64 \\cdot \\sqrt{{\\text{{bônus}}}} \\quad (\\text{{com PA}})$$

## Dicas

- Mantenha estoque de todo tier de plasma que você sabe fazer: as entradas são aleatórias a cada execução.
- PA só compensa depois que os outros módulos têm as melhorias de paralelo — a raiz quadrada corta o efeito delas pela metade em escala logarítmica.
""",
        "zh": f"""**太阳聚变异化器**是 {FORGE.format(f='诸神之锻炉')} 的第四个也是最后一个模块。它把物质分解为奇异混合物：**夸克胶子等离子体**，以及之后的**磁物质**。

## 需求

获得 **QGPIU**（夸克胶子等离子隔离单元）后才能连接。磁物质模式需要 **EE**。在 **PA**（悖论达成）之前，其他升级都不影响它；PA 之后所有加成以**平方根**生效。

## 运行方式

每次运行需要 **7 种随机等离子体和流体**，加成前耗时 **10 秒**。每个并行产出 **1,000 mB 夸克胶子等离子体**，磁物质模式下为 **576 mB 磁物质**。基础并行 **64**：

$$P = 64 \\cdot \\sqrt{{\\text{{加成}}}} \\quad (\\text{{有 PA}})$$

## 提示

- 为你能制造的每一级等离子体保留库存：每次运行的输入都是随机的。
- 只有在其他模块已有并行升级后，PA 才值得：平方根在对数尺度上让效果减半。
""",
    },
}
IDS = {"smelting": "godforge_smelting_module", "molten": "godforge_molten_module", "plasma": "godforge_plasma_module",
       "exotic": "godforge_exotic_module"}


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, langs in TEXT.items():
        for lang, text in langs.items():
            with open(os.path.join(OUT, f"{IDS[key]}.{lang}.md"), "w", encoding="utf-8") as f:
                f.write(text)
    print("wrote", len(TEXT) * 3)


if __name__ == "__main__":
    main()
