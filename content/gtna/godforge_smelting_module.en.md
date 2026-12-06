The **Helioflare Power Forge** is the first module of the [Forge of the Gods](entry.html?id=gtna:forge_of_gods). It smelts like an Electric Furnace or an Electric Blast Furnace — the method is chosen in its GUI — at the temperature of the Forge's star, and it is the module built for **speed and heat**.

## Requirements

It connects to a lit Forge from the start (**START**) and draws all its EU from the owner's wireless network. It processes at **2,000,000,000 EU/t** before upgrades; overclocks have no tier limit (2× speed for 4× EU each). A Thread Hatch up to UHV adds threads (UIV with **GPCI**, OpV with **CD**, MAX with **END**).

## Heat

The module's heat follows the Forge's fuel factor *f*:

$$H = 12601 + 1000 \cdot \log_{1.5} f$$

Blast-furnace recipes compare it with their own heat *H*ᵣ, as an EBF does: every 900 K above gives −5 % EU, every 1,800 K a perfect (4×) overclock.

$$EU' = EU \cdot 0.95^{\lfloor (H - H_r) / 900 \rfloor}, \qquad OC_{4\times} = \lfloor (H - H_r) / 1800 \rfloor$$

Only heat up to 15,000 K counts (30,000 K with **CNTI**, beyond with **NDPE**). A recipe hotter than the module does not start, and stops if the Forge cools below it.

## Parallels

Base parallels are **1,024**. With **DOP** the Power Forge gets the stronger Melting Core terms (×3 from **TCT**, heat divisor 15,000, upgrade divisor 5):

$$P = P_0 \cdot 2_{CTCDD} \cdot \left(1 + \tfrac{f_{eff}}{15}\right) \cdot \left(1 + \tfrac{H}{h}\right) \cdot \left(1 + \tfrac{u}{d}\right)$$

## Tips

- Raise the fuel factor before upgrading the furnace: heat is what opens the hottest alloys.
- **SEFCP** changes the heat curve to log base 1.12 for this module, the steepest of all four.
