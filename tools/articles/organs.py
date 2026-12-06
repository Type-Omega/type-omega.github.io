#!/usr/bin/env python3
"""Organs page (EN/PT/ZH). Numbers from the core's OrganEffects (ARMOR_PER_TIER 5, legs 0.1·t(t+1)/2, arm reach 4)
and OrganRecipes (Assembler, VA[2·tier], 1200 ticks, ORGAN_COST 2, tiers 2+ cost twice). Same effects as GTO 0.6."""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "content/typeomega")
VA = {1: ("MV", 120), 2: ("EV", 1920), 3: ("LuV", 30720), 4: ("UV", 491520)}
NAMES = {"en": ["Baby", "Standard", "Reinforced", "Tactical", "Prototype"],
         "pt": ["Bebê", "Padrão", "Reforçado", "Tático", "Protótipo"],
         "zh": ["幼体", "标准", "强化", "战术", "原型"]}


def num(v, lang):
    s = f"{v:,}"
    return s.replace(",", ".") if lang == "pt" else s


def table(lang):
    cols = {"en": ["Tier", "Quality", "Made in", "Parts", "Full set gives"],
            "pt": ["Tier", "Qualidade", "Feito em", "Peças", "O conjunto completo dá"],
            "zh": ["等级", "品质", "制作", "部件", "全套效果"]}[lang]
    gives = {"en": ["—", "+5 armor and toughness", "+10 armor and toughness", "+15 armor and toughness, never hungry",
                    "+20 armor and toughness, never hungry, flight"],
             "pt": ["—", "+5 de armadura e resistência", "+10 de armadura e resistência",
                    "+15 de armadura e resistência, nunca com fome", "+20 de armadura e resistência, nunca com fome, voo"],
             "zh": ["—", "+5 护甲与韧性", "+10 护甲与韧性", "+15 护甲与韧性，永不饥饿", "+20 护甲与韧性，永不饥饿，飞行"]}[lang]
    start = {"en": "starting level", "pt": "nível inicial", "zh": "初始等级"}[lang]
    rows = ["| " + " | ".join(cols) + " |", "|---:|---|---|---|---|"]
    for t in range(5):
        if t == 0:
            made, parts = start, "—"
        else:
            v, eu = VA[t]
            made = f"Assembler · {num(eu, lang)} EU/t · 60 s"
            parts = f"{v}"
        rows.append(f"| {t} | {NAMES[lang][t]} | {made} | {parts} | {gives[t]} |")
    return "\n".join(rows)


T = {
    "en": """**Organs** are cybernetic implants placed in the player's own body. Right-click the **Organ Modifier** to open your nine organ slots and the eight wing slots; each organ type takes one organ, from tier 0 (Baby) to tier 4 (Prototype). Every tier is listed below, from the lowest.

## The organ set

The **set tier** is the lowest tier among the nine organs (an empty slot counts as tier 0), so a set only rises when every organ does. The set gives **+5 armor and +5 armor toughness per tier**; at tier 3 you are never hungry; at tier 4 you can fly.

{table}

## Single organs

Some organs act on their own, whatever the set:

- **Legs** — the lower of the two legs sets your speed: +10 %, +30 %, +60 % and +100 % from tier 1 to tier 4.
- **Right arm** — tier 2 or higher adds **4 blocks** of reach.
- **Liver** — tier 2 or higher removes Poison and Wither.
- **Lung** — tier 2 or higher keeps your air full under water.

## Making organs

Tiers 1 to 4 come from the **Assembler**, one recipe per organ type told apart by a programmed circuit (1 to 9). Tier 1 uses MV components (motors, robot arms, sensors, emitters, pumps, pistons, conveyors), tier 2 EV, tier 3 LuV and tier 4 UV, each with a field generator one voltage lower and circuits of the same voltage. Every part costs twice the GTO amount, and tiers 2 to 4 cost twice that again.

## Wings

The eight wing slots take **wings**: until the set reaches tier 4, the first usable wing lets you fly. Plain wings wear down one durability point per second of flight; electric wings spend EU instead and stop when their charge runs out.

*Same effects as GregTech Odyssey 0.6.*
""",
    "pt": """**Órgãos** são implantes cibernéticos colocados no próprio corpo do jogador. Clique com o botão direito no **Modificador de Órgãos** para abrir os nove espaços de órgão e os oito de asa; cada tipo de órgão aceita um, do tier 0 (Bebê) ao tier 4 (Protótipo). Todos os tiers estão abaixo, do menor para o maior.

## O conjunto de órgãos

O **tier do conjunto** é o menor tier entre os nove órgãos (espaço vazio conta como tier 0), então o conjunto só sobe quando todos sobem. Ele dá **+5 de armadura e +5 de resistência de armadura por tier**; no tier 3 você nunca fica com fome; no tier 4 você voa.

{table}

## Órgãos sozinhos

Alguns órgãos agem por conta própria, seja qual for o conjunto:

- **Pernas** — a menor das duas define a velocidade: +10 %, +30 %, +60 % e +100 % do tier 1 ao 4.
- **Braço direito** — tier 2 ou mais dá **4 blocos** de alcance.
- **Fígado** — tier 2 ou mais remove Veneno e Wither.
- **Pulmão** — tier 2 ou mais mantém o ar cheio debaixo d'água.

## Fabricação

Os tiers 1 a 4 saem do **Montador**, uma receita por tipo de órgão, separadas por circuito programado (1 a 9). O tier 1 usa componentes MV (motores, braços robóticos, sensores, emissores, bombas, pistões, esteiras), o tier 2 EV, o tier 3 LuV e o tier 4 UV, cada um com um gerador de campo uma voltagem abaixo e circuitos da mesma voltagem. Cada peça custa o dobro do GTO, e os tiers 2 a 4 custam o dobro disso.

## Asas

Os oito espaços de asa aceitam **asas**: enquanto o conjunto não chega ao tier 4, a primeira asa utilizável deixa você voar. Asas comuns perdem um ponto de durabilidade por segundo de voo; asas elétricas gastam EU e param quando a carga acaba.

*Mesmos efeitos do GregTech Odyssey 0.6.*
""",
    "zh": """**器官**是植入玩家身体的义体。右键**器官改造器**打开九个器官槽和八个翅膀槽；每种器官放一个，从 0 级（幼体）到 4 级（原型）。下文按等级从低到高列出全部器官。

## 器官套装

**套装等级**取九个器官中的最低等级（空槽算 0 级），因此只有全部器官升级时套装才会升级。每级套装提供 **+5 护甲与 +5 护甲韧性**；3 级起永不饥饿；4 级可以飞行。

{table}

## 单个器官

部分器官单独生效，与套装无关：

- **腿** —— 两条腿中较低的一条决定移速：1 至 4 级依次 +10%、+30%、+60%、+100%。
- **右臂** —— 2 级及以上增加 **4 格**触及距离。
- **肝** —— 2 级及以上清除中毒与凋零。
- **肺** —— 2 级及以上在水下保持满氧。

## 制作

1 至 4 级器官在**组装机**中制作，每种器官一个配方，以编程电路（1–9）区分。1 级使用 MV 组件（电动机、机械臂、传感器、发射器、泵、活塞、传送带），2 级 EV，3 级 LuV，4 级 UV，并各搭配低一级电压的力场发生器与同级电路。每个部件的用量是 GTO 的两倍，2 至 4 级再翻倍。

## 翅膀

八个翅膀槽可放入**翅膀**：套装未达 4 级时，第一个可用的翅膀让你飞行。普通翅膀每飞行一秒损失一点耐久；电动翅膀改为消耗 EU，电量耗尽即停止。

*效果与 GregTech Odyssey 0.6 相同。*
""",
}


def main():
    os.makedirs(OUT, exist_ok=True)
    for lang, text in T.items():
        with open(os.path.join(OUT, f"organs.{lang}.md"), "w", encoding="utf-8") as f:
            f.write(text.replace("{table}", table(lang)))
    print("wrote 3")


if __name__ == "__main__":
    main()
