# type-omega.github.io

[English](README.md) · [Português](README.pt-BR.md) · **中文**

Type Omega 官方网站：包含整合包、旗下模组、巨型结构 3D 画廊以及 Wiki。每个页面都由游戏数据构建，随每次发布同步更新。

## 构建

```bash
python3 tools/build_megas.py      # megastructure grids, palettes, effects and textures from TypeOmegaCore
bash tools/thumbs.sh              # gallery thumbnails (headless Chromium)
python3 tools/build_wiki.py       # wiki: machines, multiblocks, items, tooltips, articles
python3 tools/build_pack.py       # modpack page (README, roadmap, releases) and the quest-book guides
python3 tools/articles/*.py       # hand-written articles (content/<mod>/<machine>.<lang>.md)
python3 -m http.server 8765       # preview at http://localhost:8765/
```

`build_megas.py` 读取 `core/src/main/resources/typeomega_mega/<id>/`（pattern、parts、effects、tracks），通过核心模组以及 GTNA、GTCEu 和 LDLib jar 中的 blockstate 与模型解析每个方块的纹理，并写入 `data/megas/` 和 `textures/`。查看器（`js/viewer.js`，three.js）以带纹理的实例绘制方块，逐层构建结构，沿轨道旋转活动部件，并以光效绘制恒星、力场与光束。

图标与静态多方块结构视图由游戏直接渲染：Omega-QA 客户端基准操作 `icons:typeomega,gtna,gtceu` 与 `structures:typeomega,gtna`（TypeOmega Lib 的 `StructureViewRenderer.capture`），保存至 `GTIA-arquivo/site-export/site`（可通过 `SITE_EXPORT` 覆盖）。

Wiki 读取 TypeOmegaCore GameTest 服务端的三项导出：

```bash
./gradlew runGameTestServer -PtypeOmegaDevOptionalDependencies=true -PgtnaDevJar=<gtna dev jar> \
  -Ptests=siteDump,recipeDump,recipeUiDump
tools/dump_shapes.sh 6 <same flags>   # multiblock shapes in six slices (all at once runs out of memory)
```

（`build/reports/site/site.json`、`build/multiblock_shapes.json`、`build/reports/recipes/`），外加各模组的语言文件；tooltip 保留其颜色及 TypeOmega Lib 图标字体。物品图标和流体纹理来自 Omega-QA 的客户端基准（`icons:` 与 `fluids:` 操作，复制至 `GTIA-arquivo/site-export/site/`）：Wiki 会用游戏给出的颜色为每种流体的静态纹理着色。

## 致谢

- 巨型结构造型参考自群星模组 **Gigastructural Engineering & More**（Pouchkinn 的 Gigastructures）与 **Sparble's Stellar Hyperconstructs**。
- 方块纹理：Type Omega（作者原创美术）、GregTech: Nexus Addon，以及 **GregTech CEu Modern**（LGPL-3.0，https://github.com/GregTechCEu/GregTech-Modern）。
- three.js（MIT）、marked（MIT）、KaTeX（MIT），通过 jsDelivr 加载。
