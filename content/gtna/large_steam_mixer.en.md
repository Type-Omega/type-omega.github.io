The **Large Steam Mixer** is a large steam multiblock of GregTech: Nexus Addon, ported from GT: Not Leisure with its numbers: it runs **Mixer** recipes in batches, on steam instead of EU, so a Steam-age base can grow without waiting for electricity.

## How it works

It runs Mixer recipes up to **LV** in bronze and **MV** in steel; anything above is refused. It pays in steam at **2 mB per EU** (GTCEu's rate, doubled at high pressure). Recipes take **149.25 %** of their listed time in bronze and **74.63 %** in steel, and each parallel bills **1×** the recipe EU/t in bronze and **2×** in steel.

## Parallel

A bronze controller starts at **8** parallels. **[+]** doubles the setting and **[−]** halves it; the cap is **8** in bronze and **16** once the whole structure is steel. Each parallel spends its own steam.

**HV mode.** A toggle in the controller adds 1 to the recipe tier and to the EU factor, takes 0.25 off the time multiplier and allows 32 parallels in steel.

## High pressure (steel)

Built entirely in steel casings, the machine is tier 2: time and (for most machines) EU scale with the tier, the parallel cap rises and the steam per EU doubles.

## Steam overclock

The controller screen sets a **steam overclock** from 0 to 4 with [−]/[+]. Each step halves the time and multiplies the EU/t by 4, so every step doubles the steam per item. It is saved with the machine.

| Steps | Time (bronze) | EU/t factor | Steam per item |
|---|---|---|---|
| 0 | 149.25 % | ×1 | ×1 |
| 1 | 74.63 % | ×4 | ×2 |
| 2 | 37.31 % | ×16 | ×4 |
| 3 | 18.66 % | ×64 | ×8 |
| 4 | 9.33 % | ×256 | ×16 |

## Hatches

It needs **exactly one Steam Input Hatch**, wired or wireless, plus the item and fluid buses/hatches of the recipe. Without it the structure does not form.

## At a glance

| | |
|---|---|
| **Recipe type** | Mixer |
| **Recipes** | 184 |
| **Recipe time (bronze / steel)** | 149.25 % / 74.63 % |
| **Parallel (bronze / steel)** | 8 / 16 |
| **EU factor (bronze / steel)** | 1× / 2× |
| **Highest recipe tier (bronze / steel)** | LV / MV |
| **Structure** | 7 × 7 × 7, 243 |
| **Steam** | 2 mB per EU (×2 at high pressure) |

## Tips

- Size the steam network for parallel × EU factor × 2 mB per EU: steam starvation pauses the batch.
- Overclock only with spare steam: four steps run 16× faster for 256× the EU/t.
