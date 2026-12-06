The **Large Steam Furnace** is a large steam multiblock of GregTech: Nexus Addon, ported from GT: Not Leisure with its numbers: it runs **Electric Furnace** recipes in batches, on steam instead of EU, so a Steam-age base can grow without waiting for electricity.

## How it works

It runs Electric Furnace recipes up to **HV** in bronze and **HV** in steel; anything above is refused. It pays in steam at **2 mB per EU** (GTCEu's rate, doubled at high pressure). Recipes take **10 %** of their listed time in bronze and **5 %** in steel, and each parallel bills **0.5×** the recipe EU/t in bronze and **1×** in steel.

## Parallel

A bronze controller starts at **128** parallels. **[+]** doubles the setting and **[−]** halves it; the cap is **128** in bronze and **256** once the whole structure is steel. Each parallel spends its own steam.

## High pressure (steel)

Built entirely in steel casings, the machine is tier 2: time and (for most machines) EU scale with the tier, the parallel cap rises and the steam per EU doubles.

## Steam overclock

The controller screen sets a **steam overclock** from 0 to 4 with [−]/[+]. Each step halves the time and multiplies the EU/t by 4, so every step doubles the steam per item. It is saved with the machine.

| Steps | Time (bronze) | EU/t factor | Steam per item |
|---|---|---|---|
| 0 | 10 % | ×1 | ×1 |
| 1 | 5 % | ×4 | ×2 |
| 2 | 2.5 % | ×16 | ×4 |
| 3 | 1.25 % | ×64 | ×8 |
| 4 | 0.62 % | ×256 | ×16 |

## Hatches

It needs **exactly one Steam Input Hatch**, wired or wireless, plus the item and fluid buses/hatches of the recipe. Without it the structure does not form.

## At a glance

| | |
|---|---|
| **Recipe type** | Electric Furnace |
| **Recipes** | 0 |
| **Recipe time (bronze / steel)** | 10 % / 5 % |
| **Parallel (bronze / steel)** | 128 / 256 |
| **EU factor (bronze / steel)** | 0.5× / 1× |
| **Highest recipe tier (bronze / steel)** | HV / HV |
| **Structure** | 7 × 8 × 8, 260 |
| **Steam** | 2 mB per EU (×2 at high pressure) |

## Tips

- Size the steam network for parallel × EU factor × 2 mB per EU: steam starvation pauses the batch.
- Overclock only with spare steam: four steps run 16× faster for 256× the EU/t.
