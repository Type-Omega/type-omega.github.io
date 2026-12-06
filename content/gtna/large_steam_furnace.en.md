The **Large Steam Furnace** is a large steam multiblock of GregTech: Nexus Addon: it runs **Electric Furnace** recipes in batches, on steam instead of EU, so a Steam-age base can grow without waiting for electricity.

## How it works

It runs every Electric Furnace recipe up to **LV (32 EU/t)**, paying in steam at **2 mB per EU** (GTCEu's rate). Recipes take **10 %** of their listed time, and it works on up to **128** at once.

## Parallel

The controller starts at **8** parallels. Its **[+]** button doubles the setting and **[−]** halves it, up to **128**. Each parallel spends its own steam, so a 32× run of a 2 EU/t recipe draws 2 × 32 × 2 = 128 mB of steam per tick.

## High pressure

Built entirely in steel casings it runs at **high pressure**: twice as fast, for twice the steam.

## Hatches

It needs **exactly one Steam Input Hatch**, wired or wireless (wireless steam hatches work too), plus item and fluid buses/hatches for the recipe.

## At a glance

| | |
|---|---|
| **Recipe type** | Electric Furnace |
| **Recipes** | 0 |
| **Recipe time** | 10 % |
| **Parallel (start / max)** | 8 / 128 |
| **Structure** | 7 × 8 × 8, 260 |
| **Steam** | 2 mB per EU (×2 at high pressure) |

## Tips

- Feed it from a steam network sized for the parallel you set: steam starvation pauses the whole batch.
- Raise the parallel only as far as your steam supply keeps up; halving it is free.
