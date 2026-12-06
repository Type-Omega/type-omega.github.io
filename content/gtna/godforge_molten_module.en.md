The **Helioflux Melting Core** is the second module of the [Forge of the Gods](entry.html?id=gtna:forge_of_gods). It melts materials straight into their liquid form and is the module built for **parallel processing**; a material without a liquid form comes out solid.

## Requirements

It connects after the **FDIM** upgrade (Fluid Dynamics Integration Module). Like every module it processes at **2,000,000,000 EU/t** before upgrades, with uncapped overclocks and threads from a Thread Hatch.

## Heat

$$H = 12601 + 1000 \cdot \log_{1.5} f$$

Recipes use the same EBF-style heat bonuses as the Power Forge (−5 % EU per 900 K, one 4× overclock per 1,800 K, counted up to 15,000 K or 30,000 K with **CNTI**):

$$EU' = EU \cdot 0.95^{\lfloor (H - H_r) / 900 \rfloor}, \qquad OC_{4\times} = \lfloor (H - H_r) / 1800 \rfloor$$

## Parallels

Base parallels are **512**, but every parallel upgrade is strongest here: **TCT** triples the fuel term, **EPEC** uses a heat divisor of 15,000 and **POS** an upgrade divisor of 5 (*h* = 15000, *d* = 5):

$$P = P_0 \cdot 2_{CTCDD} \cdot \left(1 + \tfrac{f_{eff}}{15}\right) \cdot \left(1 + \tfrac{H}{h}\right) \cdot \left(1 + \tfrac{u}{d}\right)$$

## Tips

- This is the module that grows most with **SA → TCT → EPEC → POS**; plan the tree around it if molten metals are your bottleneck.
- Pair it with Vacuum Freezers or fluid solidifiers downstream: everything leaves as liquid.
