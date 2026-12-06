The **Eye of Harmony** folds a pocket of spacetime that is bigger on the inside and mines a whole planet out of it. Each run is a gamble against the universe: it either returns everything the planet holds, or Spacetime and part of the energy.

## Setting up a run

Put a **Planet Block** in the controller's planet slot: it picks the program, and its tier *T* sets how long the run takes, how likely it is to work, how much gas it needs and how much energy comes back. Fill the buffer with **Hydrogen** and **Helium**: while idle the controller pulls both every second and spends **all** of it when a run starts. It takes no energy hatch: the startup EU comes straight from the owner's wireless network (a Data Stick rebinds the owner).

| Planet tier | Base time | Base chance | H₂ and He each | Output EU |
|---:|---:|---:|---:|---:|
| 0 | 18,000 s (5.0 h) | 100 % | 1,000,000 B | × 0.6 |
| 1 | 25,200 s (7.0 h) | 95 % | 2,000,000 B | × 0.7 |
| 2 | 35,279 s (9.8 h) | 90 % | 3,000,000 B | × 0.8 |
| 3 | 49,391 s (13.7 h) | 85 % | 4,000,000 B | × 0.9 |
| 4 | 69,148 s (19.2 h) | 80 % | 5,000,000 B | × 1.0 |
| 5 | 96,808 s (26.9 h) | 75 % | 6,000,000 B | × 1.1 |
| 6 | 135,531 s (37.6 h) | 70 % | 7,000,000 B | × 1.2 |
| 7 | 189,744 s (52.7 h) | 65 % | 8,000,000 B | × 1.3 |
| 8 | 265,642 s (73.8 h) | 60 % | 9,000,000 B | × 1.4 |
| 9 | 371,898 s (103.3 h) | 55 % | 10,000,000 B | × 1.5 |

## The three field generators

The structure holds three field generators of nine tiers each:

- **Spacetime Compression** (*C*) sets the highest planet tier it can run and cuts 3 % of the time per tier above the recipe's (*C*ᵣ).
- **Time Dilation** (*A*) halves the time per tier but costs 9.25 % success chance per tier.
- **Stabilisation** (*S*) adds 5 % success chance per tier and costs 5 % yield per tier; a low stabilisation also cuts the returned EU (−40 % at the lowest tier, +5 % per tier above it).

A Programmed Circuit *k* (0–24) in an input bus halves the time once per step and multiplies the startup EU by 4 per step:

$$t = t_{base} \cdot 0.5^{A} \cdot 0.97^{\,C - C_r} \cdot 2^{-k}$$

## Success, yield and gas

$$p = p_{base} - 0.0925\,A + 0.05\,S - \pi_{H} - \pi_{He}$$

$$y = 1 - 0.05\,S - \pi_{H} - \pi_{He}$$

Storing more gas than the planet needs is punished hard. For each gas, with *o* the overflow:

$$\pi = 1 - e^{-(30\,o)^2}, \qquad o = \frac{\text{stored}}{\text{required}} - 1$$

So 1 % too much costs about 9 % chance; 5 % too much, about 89 %. Fill to the exact amount.

## Energy

$$E_{in} = (E_{plasma} + t_{base}[\text{ticks}] \cdot 100\,000\,524\,288) \cdot 4^{k}, \qquad E_{out} = E_{in}' \cdot (0.6 + T/10)$$

The circuit does not change the returned EU (*E*′ is the cost before the circuit). On a **failure** the machine still returns the EU and gives Spacetime instead of the planet's output (*r* = recipe tier):

$$\text{Spacetime} = p \cdot 14\,400 \cdot 2^{\,r + 1}$$

Repeated failures under the same settings build **pity**, so a success comes eventually; it resets on a success or on any change.

## Tips

- Measure the gas exactly: overflow is the most common reason for a dead run.
- Time Dilation is cheap time but expensive chance; balance it with Stabilisation, and remember Stabilisation costs yield.
- Only one universe runs at a time: this port has no Astral Array parallels.

*Mechanics ported from GT5-Unofficial (GTNH); layout of this page after the GTNH wiki.*
