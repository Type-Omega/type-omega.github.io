The **Large Steam Extractor** is a large steam multiblock of GregTech: Nexus Addon, ported from GT: Not Leisure with its numbers: it runs **Extractor** recipes in batches, on steam instead of EU, so a Steam-age base can grow without waiting for electricity.

## How it works

It runs Extractor recipes up to **MV** in bronze and **MV** in steel; anything above is refused. It pays in steam at **2 mB per EU** (GTCEu's rate, doubled at high pressure). Recipes take **75.19 %** of their listed time in bronze and **37.59 %** in steel, and each parallel bills **0.9×** the recipe EU/t in bronze and **1.8×** in steel.

## Parallel

A bronze controller starts at **16** parallels. **[+]** doubles the setting and **[−]** halves it; the cap is **16** in bronze and **32** once the whole structure is steel. Each parallel spends its own steam.

## High pressure (steel)

Built entirely in steel casings, the machine is tier 2: time and (for most machines) EU scale with the tier, the parallel cap rises and the steam per EU doubles.

## Steam overclock

The controller screen sets a **steam overclock** from 0 to 4 with [−]/[+]. Each step halves the time and multiplies the EU/t by 4, so every step doubles the steam per item. It is saved with the machine.

| Steps | Time (bronze) | EU/t factor | Steam per item |
|---|---|---|---|
| 0 | 75.19 % | ×1 | ×1 |
| 1 | 37.59 % | ×4 | ×2 |
| 2 | 18.8 % | ×16 | ×4 |
| 3 | 9.4 % | ×64 | ×8 |
| 4 | 4.7 % | ×256 | ×16 |

## Hatches

It needs **exactly one Steam Input Hatch**, wired or wireless, plus the item and fluid buses/hatches of the recipe. Without it the structure does not form.

## At a glance

| | |
|---|---|
| **Recipe type** | Extractor |
| **Recipes** | 3,240 |
| **Recipe time (bronze / steel)** | 75.19 % / 37.59 % |
| **Parallel (bronze / steel)** | 16 / 32 |
| **EU factor (bronze / steel)** | 0.9× / 1.8× |
| **Highest recipe tier (bronze / steel)** | MV / MV |
| **Structure** | 5 × 5 × 5, 100 |
| **Steam** | 2 mB per EU (×2 at high pressure) |

## Tips

- Size the steam network for parallel × EU factor × 2 mB per EU: steam starvation pauses the batch.
- Overclock only with spare steam: four steps run 16× faster for 256× the EU/t.
