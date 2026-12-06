#!/usr/bin/env python3
"""Eye of Harmony article (EN/PT/ZH). Numbers from GTNA's EyeOfHarmonyMath (port of GT5-Unofficial MTEEyeOfHarmony);
the per-planet table is computed from the same constants. Layout of the topic after the GTNH wiki (no text copied)."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "content/gtna")


def seconds(tier):
    return int(18000 * 1.4 ** tier)


def num(v, lang):
    s = f"{v:,}"
    return s.replace(",", ".") if lang == "pt" else s


def table(lang):
    cols = {"en": ["Planet tier", "Base time", "Base chance", "H₂ and He each", "Output EU"],
            "pt": ["Tier do planeta", "Tempo base", "Chance base", "H₂ e He cada", "EU devolvido"],
            "zh": ["行星等级", "基础时间", "基础成功率", "氢与氦各需", "返还 EU"]}[lang]
    rows = ["| " + " | ".join(cols) + " |", "|---:|---:|---:|---:|---:|"]
    for t in range(10):
        s = seconds(t)
        h = f"{s / 3600:.1f} h".replace(".", "," if lang == "pt" else ".")
        rows.append(f"| {t} | {num(s, lang)} s ({h}) | {100 - 5 * t} % | {num(1_000_000 * (t + 1), lang)} B | "
                    f"× {0.6 + t / 10:.1f} |".replace("× 0.", "× 0." if lang != "pt" else "× 0,").replace(
                        "× 1.", "× 1." if lang != "pt" else "× 1,"))
    return "\n".join(rows)


F = {
    "time": "$$t = t_{base} \\cdot 0.5^{A} \\cdot 0.97^{\\,C - C_r} \\cdot 2^{-k}$$",
    "chance": "$$p = p_{base} - 0.0925\\,A + 0.05\\,S - \\pi_{H} - \\pi_{He}$$",
    "yield": "$$y = 1 - 0.05\\,S - \\pi_{H} - \\pi_{He}$$",
    "penalty": "$$\\pi = 1 - e^{-(30\\,o)^2}, \\qquad o = \\frac{\\text{stored}}{\\text{required}} - 1$$",
    "eu": "$$E_{in} = (E_{plasma} + t_{base}[\\text{ticks}] \\cdot 100\\,000\\,524\\,288) \\cdot 4^{k}, \\qquad E_{out} = E_{in}' \\cdot (0.6 + T/10)$$",
    "fail": "$$\\text{Spacetime} = p \\cdot 14\\,400 \\cdot 2^{\\,r + 1}$$",
}

T = {
    "en": """The **Eye of Harmony** folds a pocket of spacetime that is bigger on the inside and mines a whole planet out of it. Each run is a gamble against the universe: it either returns everything the planet holds, or Spacetime and part of the energy.

## Setting up a run

Put a **Planet Block** in the controller's planet slot: it picks the program, and its tier *T* sets how long the run takes, how likely it is to work, how much gas it needs and how much energy comes back. Fill the buffer with **Hydrogen** and **Helium**: while idle the controller pulls both every second and spends **all** of it when a run starts. It takes no energy hatch: the startup EU comes straight from the owner's wireless network (a Data Stick rebinds the owner).

{table}

## The three field generators

The structure holds three field generators of nine tiers each:

- **Spacetime Compression** (*C*) sets the highest planet tier it can run and cuts 3 % of the time per tier above the recipe's (*C*ᵣ).
- **Time Dilation** (*A*) halves the time per tier but costs 9.25 % success chance per tier.
- **Stabilisation** (*S*) adds 5 % success chance per tier and costs 5 % yield per tier; a low stabilisation also cuts the returned EU (−40 % at the lowest tier, +5 % per tier above it).

A Programmed Circuit *k* (0–24) in an input bus halves the time once per step and multiplies the startup EU by 4 per step:

{time}

## Success, yield and gas

{chance}

{yield}

Storing more gas than the planet needs is punished hard. For each gas, with *o* the overflow:

{penalty}

So 1 % too much costs about 9 % chance; 5 % too much, about 89 %. Fill to the exact amount.

## Energy

{eu}

The circuit does not change the returned EU (*E*′ is the cost before the circuit). On a **failure** the machine still returns the EU and gives Spacetime instead of the planet's output (*r* = recipe tier):

{fail}

Repeated failures under the same settings build **pity**, so a success comes eventually; it resets on a success or on any change.

## Tips

- Measure the gas exactly: overflow is the most common reason for a dead run.
- Time Dilation is cheap time but expensive chance; balance it with Stabilisation, and remember Stabilisation costs yield.
- Only one universe runs at a time: this port has no Astral Array parallels.

*Mechanics ported from GT5-Unofficial (GTNH); layout of this page after the GTNH wiki.*
""",
    "pt": """O **Olho da Harmonia** dobra um bolsão de espaço-tempo maior por dentro e minera um planeta inteiro dentro dele. Cada execução é uma aposta contra o universo: ou devolve tudo o que o planeta tem, ou Espaço-Tempo e parte da energia.

## Preparando uma execução

Coloque um **Bloco de Planeta** no slot de planeta do controlador: ele escolhe o programa, e o seu tier *T* define quanto a execução demora, a chance de dar certo, quanto gás ela pede e quanta energia volta. Encha o reservatório com **Hidrogênio** e **Hélio**: parado, o controlador puxa os dois a cada segundo e gasta **tudo** quando uma execução começa. Não aceita escotilha de energia: o EU de partida vem direto da rede sem fio do dono (um Data Stick troca o dono).

{table}

## Os três geradores de campo

A estrutura tem três geradores de campo de nove tiers cada:

- **Compressão de Espaço-Tempo** (*C*) define o maior tier de planeta que ela roda e corta 3 % do tempo por tier acima do da receita (*C*ᵣ).
- **Dilatação do Tempo** (*A*) corta o tempo pela metade a cada tier, mas custa 9,25 % de chance por tier.
- **Estabilização** (*S*) soma 5 % de chance por tier e custa 5 % de rendimento por tier; estabilização baixa também corta o EU devolvido (−40 % no tier mais baixo, +5 % por tier acima).

Um Circuito Programado *k* (0–24) num barramento de entrada corta o tempo pela metade a cada passo e multiplica o EU de partida por 4 a cada passo:

{time}

## Sucesso, rendimento e gás

{chance}

{yield}

Guardar mais gás que o planeta pede é punido com força. Para cada gás, com *o* o excesso:

{penalty}

Assim, 1 % a mais custa uns 9 % de chance; 5 % a mais, uns 89 %. Encha na quantidade exata.

## Energia

{eu}

O circuito não muda o EU devolvido (*E*′ é o custo antes do circuito). Numa **falha** a máquina ainda devolve o EU e dá Espaço-Tempo no lugar da produção do planeta (*r* = tier da receita):

{fail}

Falhas repetidas nas mesmas condições acumulam **piedade**, então um sucesso acaba vindo; ela zera num sucesso ou em qualquer mudança.

## Dicas

- Meça o gás com exatidão: o excesso é o motivo mais comum de uma execução perdida.
- A Dilatação do Tempo é tempo barato e chance cara; equilibre com a Estabilização, lembrando que ela custa rendimento.
- Só um universo roda por vez: este porte não tem os paralelos do Astral Array.

*Mecânicas portadas do GT5-Unofficial (GTNH); organização desta página inspirada na wiki do GTNH.*
""",
    "zh": """**鸿蒙之眼**折叠出一个内部比外部更大的时空口袋，并从中开采整颗行星。每次运行都是与宇宙的一场赌博：要么返还行星所含的一切，要么返还时空与部分能量。

## 准备运行

在控制器的行星槽放入**行星方块**：它决定程序，其等级 *T* 决定运行时长、成功几率、所需气体与返还能量。往缓存中注入**氢**和**氦**：空闲时控制器每秒抽取两者，运行开始时消耗**全部**。它不接受能源仓：启动 EU 直接来自所有者的无线网络（数据棒可重新绑定所有者）。

{table}

## 三个场发生器

结构包含三个各有九级的场发生器：

- **时空压缩**（*C*）决定可运行的最高行星等级，每高出配方要求（*C*ᵣ）一级时间减少 3%。
- **时间膨胀**（*A*）每级使时间减半，但每级损失 9.25% 成功率。
- **稳定化**（*S*）每级增加 5% 成功率，每级损失 5% 产量；稳定化过低还会削减返还 EU（最低级 −40%，之后每级 +5%）。

输入总线中的编程电路 *k*（0–24）每级使时间减半，并使启动 EU ×4：

{time}

## 成功率、产量与气体

{chance}

{yield}

储存超过行星所需的气体会受到严重惩罚。对每种气体，*o* 为溢出量：

{penalty}

因此多 1% 约损失 9% 成功率；多 5% 约损失 89%。请精确注入。

## 能量

{eu}

电路不改变返还 EU（*E*′ 为电路前的成本）。**失败**时机器仍返还 EU，并以时空代替行星产出（*r* 为配方等级）：

{fail}

相同设置下的连续失败会累积**保底**，最终必定成功；成功或任何改动都会重置。

## 提示

- 精确计量气体：溢出是运行失败最常见的原因。
- 时间膨胀以成功率换时间；用稳定化来平衡，但稳定化会降低产量。
- 一次只运行一个宇宙：此移植没有星阵并行。

*机制移植自 GT5-Unofficial（GTNH）；本页结构参考 GTNH 维基。*
""",
}


def main():
    os.makedirs(OUT, exist_ok=True)
    for lang, text in T.items():
        body = text.replace("{table}", table(lang))
        for k, v in F.items():
            body = body.replace("{" + k + "}", v)
        with open(os.path.join(OUT, f"eye_of_harmony.{lang}.md"), "w", encoding="utf-8") as f:
            f.write(body)
    print("wrote 3")


if __name__ == "__main__":
    main()
