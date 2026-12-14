# type-omega.github.io

**English** · [Português](README.pt-BR.md) · [中文](README.zh-CN.md)

The Type Omega website: the modpack, its mods, a 3D gallery of the megastructures and the wiki. Every page is built
from game data, so it follows each release.

## Build

```bash
python3 tools/build_megas.py      # megastructure grids, palettes, effects and textures from TypeOmegaCore
bash tools/thumbs.sh              # gallery thumbnails (headless Chromium)
python3 tools/build_wiki.py       # wiki: machines, multiblocks, items, tooltips, articles
python3 tools/build_pack.py       # modpack page (README, roadmap, releases) and the quest-book guides
python3 tools/articles/*.py       # hand-written articles (content/<mod>/<machine>.<lang>.md)
python3 -m http.server 8765       # preview at http://localhost:8765/
```

`build_megas.py` reads `core/src/main/resources/typeomega_mega/<id>/` (pattern, parts, effects, tracks), resolves each
block's texture through its blockstate and model in the core and in the GTNA, GTCEu and LDLib jars, and writes
`data/megas/` and `textures/`. The viewer (`js/viewer.js`, three.js) draws the blocks as textured instances, builds the
structure layer by layer, turns the moving parts on their tracks and draws the star, fields and beams as light.

Icons and static multiblock views are drawn by the game: Omega-QA client bench ops `icons:typeomega,gtna,gtceu` and
`structures:typeomega,gtna` (TypeOmega Lib `StructureViewRenderer.capture`), saved under `GTIA-arquivo/site-export/site`
(override with `SITE_EXPORT`).

The wiki reads three exports of TypeOmegaCore's GameTest server:

```bash
./gradlew runGameTestServer -PtypeOmegaDevOptionalDependencies=true -PgtnaDevJar=<gtna dev jar> \
  -Ptests=siteDump,recipeDump,recipeUiDump
tools/dump_shapes.sh 6 <same flags>   # multiblock shapes in six slices (all at once runs out of memory)
```

(`build/reports/site/site.json`, `build/multiblock_shapes.json`, `build/reports/recipes/`), plus the lang files of every
mod; tooltips keep their colours and the TypeOmega Lib icon font. Item icons and fluid textures come from the client
bench of Omega-QA (`icons:` and `fluids:` ops, copied to `GTIA-arquivo/site-export/site/`): the wiki tints each fluid's
still texture with the colour the game gives it.

## Credits

- Megastructure shapes after **Gigastructural Engineering & More** (Pouchkinn's Gigastructures) and **Sparble's Stellar
  Hyperconstructs**, Stellaris mods.
- Block textures: Type Omega (author's art), GregTech: Nexus Addon, and **GregTech CEu Modern** (LGPL-3.0,
  https://github.com/GregTechCEu/GregTech-Modern).
- three.js (MIT), marked (MIT), KaTeX (MIT), loaded from jsDelivr.
