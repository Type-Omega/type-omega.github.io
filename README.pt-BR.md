# type-omega.github.io

[English](README.md) · **Português** · [中文](README.zh-CN.md)

O site do Type Omega: o modpack, seus mods, uma galeria 3D das megaestruturas e a wiki. Cada página é gerada
a partir dos dados do jogo, acompanhando cada release.

## Compilação

```bash
python3 tools/build_megas.py      # megastructure grids, palettes, effects and textures from TypeOmegaCore
bash tools/thumbs.sh              # gallery thumbnails (headless Chromium)
python3 tools/build_wiki.py       # wiki: machines, multiblocks, items, tooltips, articles
python3 tools/build_pack.py       # modpack page (README, roadmap, releases) and the quest-book guides
python3 tools/articles/*.py       # hand-written articles (content/<mod>/<machine>.<lang>.md)
python3 -m http.server 8765       # preview at http://localhost:8765/
```

`build_megas.py` lê `core/src/main/resources/typeomega_mega/<id>/` (pattern, parts, effects, tracks), resolve a
textura de cada bloco pelo seu blockstate e model no core e nos jars de GTNA, GTCEu e LDLib, e grava
`data/megas/` e `textures/`. O visualizador (`js/viewer.js`, three.js) desenha os blocos como instâncias texturizadas, constrói a
estrutura camada por camada, gira as partes móveis em suas trilhas e desenha a estrela, os campos e os feixes como luz.

Ícones e vistas estáticas de multiblocks são desenhados pelo jogo: operações do client bench do Omega-QA `icons:typeomega,gtna,gtceu` e
`structures:typeomega,gtna` (`StructureViewRenderer.capture` do TypeOmega Lib), salvos em `GTIA-arquivo/site-export/site`
(sobrescreva com `SITE_EXPORT`).

A wiki lê três exportações do servidor de GameTest do TypeOmegaCore:

```bash
./gradlew runGameTestServer -PtypeOmegaDevOptionalDependencies=true -PgtnaDevJar=<gtna dev jar> \
  -Ptests=siteDump,recipeDump,recipeUiDump
tools/dump_shapes.sh 6 <same flags>   # multiblock shapes in six slices (all at once runs out of memory)
```

(`build/reports/site/site.json`, `build/multiblock_shapes.json`, `build/reports/recipes/`), além dos arquivos de idioma de cada
mod; tooltips mantêm suas cores e a fonte de ícones do TypeOmega Lib. Ícones de itens e texturas de fluidos vêm do client
bench do Omega-QA (operações `icons:` e `fluids:`, copiados para `GTIA-arquivo/site-export/site/`): a wiki tinge a textura
estática de cada fluido com a cor que o jogo fornece.

## Créditos

- Formas de megaestruturas inspiradas em **Gigastructural Engineering & More** (Gigastructures do Pouchkinn) e **Sparble's Stellar
  Hyperconstructs**, mods de Stellaris.
- Texturas de blocos: Type Omega (arte do autor), GregTech: Nexus Addon e **GregTech CEu Modern** (LGPL-3.0,
  https://github.com/GregTechCEu/GregTech-Modern).
- three.js (MIT), marked (MIT), KaTeX (MIT), carregados via jsDelivr.
