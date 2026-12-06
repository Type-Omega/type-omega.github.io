The **Heliothermal Plasma Fabricator** is the third module of the [Forge of the Gods](entry.html?id=gtna:forge_of_gods). It ionises materials into plasma and is the module built for **energy and overclock efficiency**.

## Requirements

It connects after **GPCI** (Gravitational Plasma Containment Inductor). It starts at plasma **tier 1**; **SEDS** opens the next tier and **EE** the highest (with exotic plasmas). Plasmas made in several steps need **TPTP**.

## Energy and overclocks

The Plasma Fabricator benefits most from the energy upgrades. With **GGEBE** its overclock time factor follows the heat instead of the fixed 2:

$$t_{OC} = 4 - \frac{25000}{H}$$

and **IMKG**'s battery-fill discount is at full strength here (the other modules get ⅔ of it):

$$d_{IMKG} = 1 - (0.15 - 0.6\,\varphi^2), \qquad \varphi = \frac{charge}{B} - 0.5$$

**DOR** slows it a little more than the others (parallels to the power 0.02 instead of 0.012).

## Parallels

Base parallels are **512**, with the standard terms (*h* = 25000, *d* = 8):

$$P = P_0 \cdot 2_{CTCDD} \cdot \left(1 + \tfrac{f_{eff}}{15}\right) \cdot \left(1 + \tfrac{H}{h}\right) \cdot \left(1 + \tfrac{u}{d}\right)$$

## Tips

- Keep the internal battery around half full once **IMKG** is active: the discount peaks at 50 %.
- Check the plasma tier of a recipe before buying upgrades for it: a tier-3 plasma needs **EE**.
