# type-omega.github.io

The Type Omega website: the modpack, its mods, a 3D gallery of the megastructures and the wiki. Every page is built
from game data, so it follows each release.

## Build

```bash
python3 tools/build_megas.py      # megastructure grids, palettes, effects and textures from TypeOmegaCore
bash tools/thumbs.sh              # gallery thumbnails (headless Chromium)
python3 -m http.server 8765       # preview at http://localhost:8765/
```

`build_megas.py` reads `core/src/main/resources/typeomega_mega/<id>/` (pattern, parts, effects, tracks), resolves each
block's texture through its blockstate and model in the core and in the GTNA, GTCEu and LDLib jars, and writes
`data/megas/` and `textures/`. The viewer (`js/viewer.js`, three.js) draws the blocks as textured instances, builds the
structure layer by layer, turns the moving parts on their tracks and draws the star, fields and beams as light.

## Credits

- Megastructure shapes after **Gigastructural Engineering & More** (Pouchkinn's Gigastructures) and **Sparble's Stellar
  Hyperconstructs**, Stellaris mods.
- Block textures: Type Omega (author's art), GregTech: Nexus Addon, and **GregTech CEu Modern** (LGPL-3.0,
  https://github.com/GregTechCEu/GregTech-Modern).
- three.js (MIT), marked (MIT), KaTeX (MIT), loaded from jsDelivr.
