The **Forge of the Gods** is the endgame processing hub of GregTech: Nexus Addon, a ring built around a stabilised neutron star. The controller does no recipes itself: it feeds heat, parallels and voltage to the modules docked on its rings — the **Helioflare Power Forge** (smelting), the **Helioflux Melting Core** (molten metals), the **Heliothermal Plasma Fabricator** (plasmas) and the **Heliofusion Exoticizer** (quark-gluon plasma and magmatter). Every EU comes straight from the owner's wireless network, and the controller recalculates every module every five seconds.

## Modules and rings

A new Forge holds **8 modules** on one ring. Each ring added later brings 4 more slots: the second ring comes with the **CD** upgrade and the third with **END**, for up to 16 modules. Which modules can connect depends on upgrades: smelting always, molten with **FDIM**, plasma with **GPCI**, quark-gluon exotic with **QGPIU** and magmatter with **EE**.

## Stellar fuel

The star burns one of three fuels, chosen in the controller. The **fuel factor** *f* set in the fuel menu drives everything else. Consumption per second (×0.8 with **STEM**):

- **Dimensionally Transcendent Residue**

$$c = f \cdot 300 \cdot 1.15^{f}$$

- **Raw Star Matter**

$$c = f \cdot 2 \cdot 1.08^{f}$$

- **Magnetohydrodynamically Constrained Star Matter**

$$c = f / 25$$

Without **TSE** the factor is capped at 5 (+1 per active upgrade with **GEM**, then ×1.2 with **CFCE**). With **TSE** the caps become 70 for residue (72 with STEM), 181 for star matter (184 with STEM) and none for magmatter fuel; past 43, bonuses use an effective factor that grows much more slowly:

$$f_{eff} = 43 + \lfloor (f - 43)^{0.4} \rfloor \quad (f > 43)$$

Lighting the star once costs Stellar Fuel items:

$$n = \max(1,\; f \cdot 25 \cdot 1.2^{f})$$

## Heat

Each module's heat grows with the logarithm of the fuel factor (log base 1.5; with **SEFCP** 1.12 for the Power Forge and 1.18 for the others):

$$H = 12601 + 1000 \cdot \log_{1.5} f$$

Heat above a recipe's requirement gives EBF-style bonuses, but only up to **15,000 K** (30,000 K with **CNTI**). With **NDPE** the bonus keeps growing past 30,000 K with diminishing returns (e = 0.85 for the Power Forge, 0.8 for the others):

$$H_{OC} = 30000 + (H - 30000)^{e}$$

## Parallels

Base parallels: Power Forge 1,024, Melting Core and Plasma Fabricator 512, Exoticizer 64. The upgrades multiply them:

$$P = P_0 \cdot 2_{CTCDD} \cdot \left(1 + \tfrac{f_{eff}}{15}\right) \cdot \left(1 + \tfrac{H}{15000}\right) \cdot \left(1 + \tfrac{u}{5}\right)$$

**CTCDD** ×2; **SA** fuel term (×3 for molten, ×2 otherwise with **TCT**); **EPEC** heat term (15,000 for molten, 25,000 otherwise); **POS** term from the number of upgrades *u* (/5 molten, /8 otherwise). The Exoticizer takes the square root of the total, and only with **PA**.

## Speed and voltage

With **IGCC** recipes run faster as heat rises, and **DOR** adds a term from the module's parallels (k = 0.02 for plasma, 0.012 for the others):

$$m = H^{-0.01} \;/\; P^{k}$$

Every module processes at 2·10⁹ EU/t; **GISS** adds 10⁸ per effective fuel factor and **NGMS** multiplies by 4 per ring. **TBF** lets each module set its own voltage.

## Energy discount

**REC** gives a discount from the size of the internal battery *B*, and **IMKG** another from how full it is (φ = charge/B − 0.5), stronger for plasma:

$$d_{REC} = 1 - \frac{1 - 1.05^{-0.05 B}}{20}, \qquad d_{IMKG} = 1 - (0.15 - 0.6\,\varphi^2)$$

## Milestones and Graviton Shards

Upgrades are bought with **Graviton Shards**, earned from four milestones of seven tiers each. A milestone at tier *n* has given n(n+1)/2 shards in total.

| Milestone | Counts | Tier 1 | Each next tier |
|---|---|---|---|
| Charge | EU used by all modules | 10¹⁵ EU | ×9 |
| Conversion | Recipes processed | 10⁷ | ×4 |
| Catalyst | Stellar fuel units burnt | 10⁴ | ×3 |
| Composition | Kinds of modules and extra rings | — | — |

When all four reach tier 7 the Forge enters **inversion**, and the milestones keep counting past it.

## Upgrades

| # | Code | Effect |
|---|---|---|
| 0 | **START** | Unlocks the base functionality of the Forge of the Gods, meaning 8 module slots, 1 ring, the Helioflare Power Forge module, 2 billion EU/t processing voltage and 15,000K heat bonus cap. |
| 1 | **IGCC** | Unlocks a recipe time reduction multiplier based on the current heat the multi is running at. This bonus is calculated via following formula: Multiplier = 1 / (Heat^0.01) |
| 2 | **STEM** | Increases fuel efficiency by multiplying the actual fuel consumption by 0.8 |
| 3 | **CFCE** | Multiplies the maximum fuel consumption by 1.2 |
| 4 | **GISS** | Increases the base processing voltage of all modules by: Stellar Fuel Units/sec * 10^8 EU/t |
| 5 | **FDIM** | Unlocks the Helioflux Melting Core module. |
| 6 | **SA** | Unlocks a multiplier to maximum parallel based on fuel consumption rate. This bonus is calculated via this formula: Multiplier = 1 + (Stellar Fuel Units/sec) / 15 |
| 7 | **GPCI** | Unlocks the Heliothermal Plasma Fabricator module and basic element -> plasma processing (1 step plasmas, T3 fusion maximum). |
| 8 | **REC** | Unlocks a configuration window for maximum battery size and increases the limit to max int. Furthermore, an energy discount multiplier is unlocked that scales with battery size (capped to 0.05, or 5%). The discount is calculated as follows: Discount = (1 - 1.05^(-0.05 * Max Battery Capacity)) / 20 |
| 9 | **GEM** | Increases maximum fuel consumption by 1 Stellar Fuel Unit/sec for every purchased upgrade. |
| 10 | **CTCDD** | Adds a x2 multiplier to maximum parallel. |
| 11 | **QGPIU** | Unlocks the Heliofusion Exoticizer module and quark gluon plasma creation. At this point this module is not affected by any other multipliers or bonuses from other upgrades. |
| 12 | **SEFCP** | Improves the fuel consumption -> heat conversion formula. Improved formula: Power Forge Heat = log_1.12(Stellar Fuel Units/sec) * 1000 + 12601, Melting Core Heat = log1.18(Stellar Fuel Units/sec) * 1000 + 12601 |
| 13 | **TCT** | Multiplies the SA bonus by 3 in the Helioflux Melting Core (and in the Helioflare Power Forge with DoP), and by 2 in the other modules. |
| 14 | **GGEBE** | Allows the OC factor to scale with current heat. Power Forges and Melting Cores gain a static OC factor of 2.15. Plasma fabricator OC factor = 4 - 25000 / Heat  |
| 15 | **TPTP** | Allows the Heliothermal Plasma Fabricator to process multi step plasmas. Tier restriction still applies. |
| 16 | **DOP** | Allows the Helioflare Power Forge to receive the full benefits of the Helioflux Melting Core upgrade path. |
| 17 | **CNTI** | Increases the cap of EBF heat bonuses to 30,000K. |
| 18 | **EPEC** | Unlocks a multiplier to maximum parallel based on current heat. This bonus is calculated via this formula: Multiplier = 1 + Heat / 15000 |
| 19 | **IMKG** | Improves the EBF energy reduction heat bonus from 5% to 8% and adds an energy discount based on the fill level of the internal battery. This bonus is calculated via the formula: Discount = (Current fill level / Max Capacity - 0.5)^2 * (-0.6) + 0.15, multiplied by 2/3 for modules other than the Plasma Fabricator |
| 20 | **NDPE** | EBF heat bonuses are granted above 30,000K, but the heat value used in heat bonus calculations is determined by this formula: Power Forge Heat = 30000 + (Current Heat - 30000)^0.85, Melting Core Heat = 30000 + (Current Heat - 30000)^0.8 |
| 21 | **POS** | Unlocks a multiplier to maximum parallel based on total amount of purchased upgrades. This bonus is calculated via this formula: Multiplier = 1 + Upgrade Amount / 5 |
| 22 | **DOR** | Improves IGCC based on current maximum parallel. Improved Formula: Multiplier = (1 / Heat^0.01) / (Parallel^0.02) |
| 23 | **NGMS** | Multiplies maximum processing voltage by 4 per active ring, applies after other bonuses. |
| 24 | **SEDS** | Allows the Heliothermal Plasma Fabricator to process up to T5 plasmas. |
| 25 | **PA** | Allows the Heliofusion Exoticizer to be affected by other upgrade benefits, but those benefits are square rooted first. The overclock bonus is adjusted via the following formula: OC Factor = 2 + (Base OC Factor - 2)^2 |
| 26 | **CD** | Allows construction of the second ring and adds 4 module slots. |
| 27 | **TSE** | Uncaps maximum fuel consumption, but fuel consumption used in bonus calculations scales according to this formula: Actual FC = Current Max FC + (Current FC - Current Max FC)^0.4, where FC refers to fuel consumption and max FC refers to the max fuel consumption without this upgrade. Note that fuel consumption cannot exceed 2^31 for technical reasons. |
| 28 | **TBF** | Uncaps maximum processing voltage. Voltage can be set in each module's GUI. |
| 29 | **EE** | Unlocks Magmatter production in the Heliofusion Exoticizer and creation of exotic plasmas in the Heliothermal Plasma Fabricator. |
| 30 | **END** | Allows construction of the third ring, adds 4 module slots and unlocks Graviton Shard ejection & injection. |

## Tips

- Raise the fuel factor slowly: consumption grows exponentially while heat grows only logarithmically.
- Plan the upgrade path around the module you need most; red links need every previous upgrade, blue ones any.
- Keep the internal battery large and half full once **IMKG** is active: the discount peaks at 50 % charge.

*Mechanics ported from GT5-Unofficial (GTNH); layout of this page after the GTNH wiki.*
