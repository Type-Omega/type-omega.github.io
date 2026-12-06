#!/usr/bin/env python3
"""Builds the wiki of the organisation's mods from the core's GameTest exports.

Inputs (run in core: ./gradlew runGameTestServer ... -Ptests=siteDump,dumpMultiblockShapes,recipeDump
-PshapeDump=@typeomega,@gtna):
  core/build/reports/site/site.json        machines and items with tooltips as text components
  core/build/reports/recipes/recipes.jsonl every recipe of the pack runtime
  core/build/multiblock_shapes.json        block layout of each multiblock
plus the lang files of every mod (core sources, GTNA/GTCEu/Lib/Agronomica jars, GTNA tooltip_lang).

Outputs: data/wiki/mods.json, data/wiki/<mod>.json (entry list), data/wiki/e/<ns>/<path>.json (one entry),
data/structures/<ns>/<path>.{json,bin} (viewer format), textures/... (icons and block textures).
"""
import collections
import gzip
import html
import json
import os
import re
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_megas as bm  # noqa: E402
import machine_art as ma  # noqa: E402
import auto_article as aa  # noqa: E402

HOME = os.path.expanduser("~")
SITE = bm.SITE
CORE = bm.DEFAULT_CORE
GTNA = os.path.join(HOME, "MineProjects/GregTech-Nexus-Addon/build/libs/gtna-0.6.6.jar")
GTCEU = os.path.join(HOME, "MineProjects/GTIA-arquivo/mod-cache/gtceu-1.20.1-7.5.3.jar")
LIB = os.path.join(HOME, "MineProjects/TypeOmega-Lib/build/libs/typeomega-lib-0.9.9.jar")
AGRO = os.path.join(HOME, "MineProjects/Agronomica/build/libs/agronomica-0.1.0.jar")
LANGS = {"en": "en_us", "pt": "pt_br", "zh": "zh_cn"}
MAX_RECIPES = 60
# Pictures drawn by the game itself (Omega-QA client bench, ops icons: and structures:, D-482).
EXPORT = os.environ.get("SITE_EXPORT", os.path.join(HOME, "MineProjects/GTIA-arquivo/site-export/site"))
TIERS = ["ulv", "lv", "mv", "hv", "ev", "iv", "luv", "zpm", "uv", "uhv", "uev", "uiv", "uxv", "opv", "max"]

# Mods of the organisation shown in the wiki. Content mods list their machines and items; the others show their README.
MODS = [
    {"id": "typeomega", "name": "TypeOmega Core", "repo": "Type-Omega/TypeOmegaCore", "content": True,
     "readme": os.path.join(CORE, "README.md")},
    {"id": "gtna", "name": "GregTech: Nexus Addon", "repo": "Type-Omega/GregTech-Nexus-Addon", "content": True,
     "readme": os.path.join(HOME, "MineProjects/GregTech-Nexus-Addon/README.md")},
    {"id": "pack", "name": "Type Omega Modpack", "repo": "Type-Omega/TypeOmega", "content": False,
     "readme": os.path.join(HOME, "MineProjects/GTIA/modpack/README.md")},
    {"id": "planomega", "name": "Plan Omega", "repo": "Type-Omega/PlanOmega", "content": False,
     "readme": os.path.join(HOME, "MineProjects/PlanOmega/README.md")},
    {"id": "typeomegalib", "name": "TypeOmega Lib", "repo": "Type-Omega/TypeOmega-Lib", "content": False,
     "readme": os.path.join(HOME, "MineProjects/TypeOmega-Lib/README.md")},
    {"id": "ascopt", "name": "Ascension Optimizer", "repo": "Type-Omega/AscensionOptimizer", "content": False,
     "readme": os.path.join(HOME, "MineProjects/AscensionOptimizer/README.md")},
    {"id": "craftingchain", "name": "Crafting Chain", "repo": "Type-Omega/CraftingChain", "content": False,
     "readme": os.path.join(HOME, "MineProjects/CraftingChain/README.md")},
    {"id": "omegaqa", "name": "Omega QA", "repo": "Type-Omega/Omega-QA", "content": False,
     "readme": os.path.join(HOME, "MineProjects/Omega-QA/README.md")},
]

COLORS = {"black": "#000000", "dark_blue": "#0000AA", "dark_green": "#00AA00", "dark_aqua": "#00AAAA",
          "dark_red": "#AA0000", "dark_purple": "#AA00AA", "gold": "#FFAA00", "gray": "#AAAAAA",
          "dark_gray": "#555555", "blue": "#5555FF", "green": "#55FF55", "aqua": "#55FFFF", "red": "#FF5555",
          "light_purple": "#FF55FF", "yellow": "#FFFF55", "white": "#FFFFFF"}
LEGACY = dict(zip("0123456789abcdef", COLORS.values()))


def load_langs():
    """lang[code] = merged map of every mod; English fills what a language lacks."""
    out = {k: {} for k in LANGS}
    jars = [zipfile.ZipFile(j) for j in (GTCEU, LIB, AGRO, GTNA) if os.path.exists(j)]
    for code, file in LANGS.items():
        for z in jars:
            for name in z.namelist():
                if name.endswith(f"/lang/{file}.json"):
                    try:
                        out[code].update(json.loads(z.read(name)))
                    except ValueError:
                        pass
        for root in ("src/main/resources", "src/generated/resources"):
            p = os.path.join(CORE, root, f"assets/typeomega/lang/{file}.json")
            if os.path.exists(p):
                out[code].update(json.load(open(p, encoding="utf-8")))
    # GTNA tooltip_lang: key -> [en, pt, zh]
    for z in jars:
        for name in z.namelist():
            if "/tooltip_lang/" in name and name.endswith(".json"):
                for k, v in json.loads(z.read(name)).items():
                    if isinstance(v, list):
                        for i, code in enumerate(LANGS):
                            if i < len(v) and v[i]:
                                out[code][k] = v[i]
    for code in ("pt", "zh"):
        for k, v in out["en"].items():
            out[code].setdefault(k, v)
    return out


def fmt(template, args):
    """Java String.format with %s, %d and %1$s, as Minecraft's translatable components use."""
    i = [0]

    def sub(m):
        if m.group(0) == "%%":
            return "%"
        if m.group(1):
            k = int(m.group(1)) - 1
        else:
            k = i[0]
            i[0] += 1
        return args[k] if k < len(args) else ""

    return re.sub(r"%(?:(\d+)\$)?[sd]|%%", sub, template)


GLYPHS = {}


def load_glyphs():
    """Cuts the tooltip icon font of TypeOmega Lib (D-474) into one PNG per private-use character."""
    import io
    from PIL import Image
    z = zipfile.ZipFile(LIB)
    font = json.loads(z.read("assets/typeomegalib/font/tooltip_icons.json"))
    sheet = Image.open(io.BytesIO(z.read("assets/typeomegalib/textures/font/tooltip_icons.png"))).convert("RGBA")
    os.makedirs(os.path.join(SITE, "textures/glyphs"), exist_ok=True)
    for prov in font["providers"]:
        rows = prov["chars"]
        h = sheet.height // len(rows)
        for r, row in enumerate(rows):
            w = sheet.width // len(row)
            for c, ch in enumerate(row):
                rel = f"textures/glyphs/{ord(ch):x}.png"
                sheet.crop((c * w, r * h, (c + 1) * w, (r + 1) * h)).save(os.path.join(SITE, rel))
                GLYPHS[ch] = rel


def legacy(text):
    """§-coded text to HTML spans."""
    out, colour, open_span = [], None, False
    parts = re.split(r"§([0-9a-fk-or])", text)
    for n, p in enumerate(parts):
        if n % 2:
            if open_span:
                out.append("</span>")
                open_span = False
            if p in LEGACY:
                out.append(f'<span style="color:{LEGACY[p]}">')
                open_span = True
        else:
            esc = html.escape(p)
            for ch, rel in GLYPHS.items():
                if ch in esc:
                    esc = esc.replace(ch, f'<img class="glyph" src="{rel}" alt="">')
            out.append(esc)
    if open_span:
        out.append("</span>")
    return "".join(out)


def component(c, lang, style=None):
    """A text component (JSON) to HTML in one language."""
    if isinstance(c, str):
        return legacy(c)
    if isinstance(c, list):
        return "".join(component(x, lang, style) for x in c)
    st = dict(style or {})
    for k in ("color", "bold", "italic", "underlined", "strikethrough"):
        if k in c:
            st[k] = c[k]
    if "translate" in c:
        args = [component(a, lang, st) for a in c.get("with", [])]
        text = lang.get(c["translate"], c.get("fallback", c["translate"]))
        body = fmt(legacy(text), args)
    else:
        body = legacy(c.get("text", ""))
    body += "".join(component(x, lang, st) for x in c.get("extra", []))
    css = []
    col = st.get("color")
    if col:
        css.append(f"color:{COLORS.get(col, col)}")
    if st.get("bold"):
        css.append("font-weight:700")
    if st.get("italic"):
        css.append("font-style:italic")
    if st.get("underlined"):
        css.append("text-decoration:underline")
    return f'<span style="{";".join(css)}">{body}</span>' if css else body


def undouble(lines):
    """The machine tooltip builder may run twice (inside appendHoverText and again): keep one copy."""
    n = len(lines)
    if n and n % 2 == 0 and lines[: n // 2] == lines[n // 2:]:
        return lines[: n // 2]
    return lines


def name_of(langs, item_id):
    ns, path = item_id.split(":", 1)
    for key in (f"item.{ns}.{path}", f"block.{ns}.{path}", f"fluid.{ns}.{path}", f"fluid_type.{ns}.{path}",
                f"material.{ns}.{path}"):
        if key in langs["en"]:
            return {k: re.sub(r"§.", "", langs[k][key]) for k in LANGS}
    pretty = path.replace("_", " ").title()
    return {k: pretty for k in LANGS}


MATERIAL_FORMS = ("dust", "plate", "ingot", "gear", "rod", "bolt", "ring", "spring", "foil", "screw", "nugget",
                  "small_dust", "tiny_dust", "double_plate", "dense_plate", "long_rod", "small_gear", "round", "lens",
                  "gem", "fine_wire", "small_spring", "rotor", "buzz_saw_blade", "turbine_blade")


FLUIDS = {}


def fluid_icon(assets, fluid_id, cache={}):
    """A fluid's still texture (first frame) tinted as the game tints it, from the bench export site/fluids.json."""
    if fluid_id in cache:
        return cache[fluid_id]
    if not FLUIDS:
        p = os.path.join(EXPORT, "fluids.json")
        FLUIDS.update(json.load(open(p)) if os.path.exists(p) else {"": None})
    f = FLUIDS.get(fluid_id)
    site = None
    if f:
        ns, path = bm.split(f["texture"])
        raw = assets.read(f"assets/{ns}/textures/{path}.png")
        if raw is not None:
            from PIL import Image
            import io
            img = Image.open(io.BytesIO(raw)).convert("RGBA")
            img = img.crop((0, 0, img.width, img.width))
            argb = int(f["tint"], 16)
            tint = ((argb >> 16) & 255, (argb >> 8) & 255, argb & 255)
            px = [(r * tint[0] // 255, g * tint[1] // 255, b * tint[2] // 255, a) for r, g, b, a in img.getdata()]
            img.putdata(px)
            fns, fpath = fluid_id.split(":", 1)
            rel = f"img/fluids/{fns}/{fpath}.png"
            os.makedirs(os.path.join(SITE, os.path.dirname(rel)), exist_ok=True)
            img.save(os.path.join(SITE, rel))
            site = rel
    cache[fluid_id] = site
    return site


def game_icon(item_id):
    """The icon the game drew for this item, copied into the site; None when the export has none."""
    ns, path = item_id.split(":", 1)
    src = os.path.join(EXPORT, "icons", ns, path + ".png")
    if not os.path.exists(src):
        return None
    rel = f"img/icons/{ns}/{path}.png"
    dst = os.path.join(SITE, rel)
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        import shutil
        shutil.copyfile(src, dst)
    return rel


def game_render(mid):
    """The game's static view of a multiblock: cropped to its pixels, lifted a little, as WebP."""
    ns, path = mid.split(":", 1)
    src = os.path.join(EXPORT, "structures", ns, path + ".png")
    if not os.path.exists(src):
        return None
    from PIL import Image, ImageEnhance
    im = Image.open(src).convert("RGBA")
    box = im.getbbox()
    if box is None:
        return None
    im = im.crop(box)
    rgb = ImageEnhance.Brightness(im.convert("RGB")).enhance(1.25)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.08)
    rgb.putalpha(im.getchannel("A"))
    rel = f"img/structures/{ns}/{path}.webp"
    dst = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    rgb.save(dst, quality=88, method=6)
    return rel


def icon(assets, item_id, cache={}):
    """An icon for an item: the one the game drew, else its item model's layer0, its block's texture or its GT form."""
    if item_id in cache:
        return cache[item_id]
    g = game_icon(item_id)
    if g:
        cache[item_id] = g
        return g
    ns, path = item_id.split(":", 1)
    tex = bm.model_textures(assets, f"{ns}:item/{path}")
    t = tex.get("layer0") if isinstance(tex.get("layer0"), str) else None
    if not t:
        t = bm.block_texture(assets, item_id)
    if not t:
        # GT material items are made at runtime and tinted: show the form's base texture.
        for form in sorted(MATERIAL_FORMS, key=len, reverse=True):
            if path.endswith("_" + form) or path.startswith(form + "_"):
                t = f"gtceu:item/material_sets/dull/{form}"
                break
        else:
            if path.endswith("_block"):
                t = "gtceu:block/material_sets/dull/block"
    site = bm.save_texture(assets, t, SITE) if t else None
    cache[item_id] = site
    return site


OVERLAY_INDEX = []
casing_of = {}


def plain(html_text):
    return html.unescape(re.sub(r"<[^>]+>", "", html_text)).strip()


def machine_icon(assets, m, shapes):
    """Isometric icon of a machine: its casing (multiblock) or tier hull, with its front overlay on the front face."""
    ns, path = m["id"].split(":", 1)
    if m["id"] in shapes:
        side_id = casing_of.get(m["id"])
    else:
        side_id = f"gtceu:block/casings/voltage/{TIERS[min(max(m['tier'], 0), len(TIERS) - 1)]}/side"
    side = ma._img(assets, side_id)
    if side is None:
        return None
    front = side.copy()
    ov = ma._img(assets, ma.front_overlay(assets, m["id"], OVERLAY_INDEX))
    if ov is not None:
        front.alpha_composite(ov)
    top = ma._img(assets, side_id.replace("/side", "/top")) or side
    return ma.save_icon(ma.iso_icon(top, front, side, 64), SITE, f"textures/icons/{ns}/{path}.png")


def part_icon(assets, block, mid):
    """A hatch/bus/controller of a structure: its composed face as an isometric cube."""
    rel = ma.machine_texture(assets, block, SITE, casing=casing_of.get(mid) if block == mid else None, index=OVERLAY_INDEX)
    if not rel:
        return None
    from PIL import Image
    face = Image.open(os.path.join(SITE, rel)).convert("RGBA")
    ns, path = block.split(":", 1)
    return ma.save_icon(ma.iso_icon(face, face, face, 64), SITE, f"textures/icons/{ns}/{path}.png")


def block_icon(assets, item_id):
    ns, path = item_id.split(":", 1)
    side, top, bottom = bm.block_faces(assets, item_id)
    side = side or bm.block_texture(assets, item_id)
    s = ma._img(assets, side)
    if s is None:
        return None
    t = ma._img(assets, top) or s
    return ma.save_icon(ma.iso_icon(t, s, s, 64), SITE, f"textures/icons/{ns}/{path}.png")


def structure(assets, mid, blocks):
    """A multiblock layout to the viewer's format (data/structures/<ns>/<path>.{json,bin})."""
    xs = [b[0] for b in blocks]
    ys = [b[1] for b in blocks]
    zs = [b[2] for b in blocks]
    mx, my, mz = min(xs), min(ys), min(zs)
    nx, ny, nz = max(xs) - mx + 1, max(ys) - my + 1, max(zs) - mz + 1
    palette, index = [], {}
    grid = bytearray(nx * ny * nz)
    for x, y, z, block, _facing in blocks:
        if block not in index:
            tex, tint = bm.frame(block)
            tex = tex or bm.block_texture(assets, block)
            site_tex = bm.save_texture(assets, tex, SITE) if tex else None
            if not site_tex:
                # GT machines (hatches, buses, the controller) have runtime models: hull + overlay.
                site_tex = ma.machine_texture(assets, block, SITE, casing=casing_of.get(mid), index=OVERLAY_INDEX)
            index[block] = len(palette)
            palette.append({"block": block, "texture": site_tex,
                            "kind": "body", "phase": 1, "track": None, "tint": tint})
        if len(palette) > 250:
            break
        grid[((z - mz) * ny + (y - my)) * nx + (x - mx)] = index[block] + 1
    ns, path = mid.split(":", 1)
    d = os.path.join(SITE, "data/structures", ns)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, path + ".bin"), "wb") as f:
        f.write(gzip.compress(bytes(grid), 9))
    meta = {"id": mid, "size": [nx, ny, nz], "pivot": [nx / 2, ny / 2, nz / 2], "palette": palette,
            "effects": [], "tracks": {}, "blocks": len(blocks)}
    with open(os.path.join(d, path + ".json"), "w") as f:
        json.dump(meta, f, separators=(",", ":"))
    return f"data/structures/{ns}/{path}"


FAMILY_TIER = re.compile(r"^(" + "|".join(TIERS) + r")_|_(" + "|".join(TIERS) + r")$")
AE2 = re.compile(r"(^|_)me(_|$)|^t\d_(me|crafting)_storage_core|cell_component|pattern_buffer|crafting_cpu|"
                 r"quantum_network_terminal")
ORGAN = re.compile(r"^organ_(\w+)_tier_(\d+)$")


def family_of(mid):
    """Tiered single blocks and hatches share one page: lv_x..uv_x, x_lv..x_uv, x_<n>a_<tier>."""
    ns, path = mid.split(":", 1)
    key = re.sub(r"_\d+a(?=_|$)", "", FAMILY_TIER.sub("", path))
    return f"{ns}:{key}" if key != path else None


def category(mid, kind):
    path = mid.split(":", 1)[1]
    if AE2.search(path):
        return "ae2"
    if kind in ("machine", "multiblock") and re.search(r"hatch|_bus(_|$)", path):
        return "part"
    return kind


def is_material(it):
    """GT material items (ingots, dusts, ores, fluids of a material...) name a material in their hover name."""
    return "material." in json.dumps(it.get("display") or {})


def compact_recipe(r, langs, assets):
    def side(lst):
        out = []
        for e in lst:
            ids = e.get("choices") or []
            if not ids:
                continue
            first = ids[0]
            out.append({"id": first, "n": e.get("amount", 1), "cap": e.get("cap"), "chance": e.get("chance", 10000),
                        "nc": e.get("not_consumable", False), "icon": icon(assets, first) if e.get("cap") == "item" else fluid_icon(assets, first),
                        "name": name_of(langs, first)})
        return out
    return {"id": r["id"], "type": r["recipe_type"], "t": r.get("duration_ticks", 0), "eut": r.get("eut_input", 0),
            "in": side(r.get("inputs", [])), "out": side(r.get("outputs", [])),
            "lay": TYPE_SLOTS.get(r["recipe_type"])}


# Slots each recipe type shows (most item and fluid inputs and outputs of its recipes), so the site draws the
# recipe in the machine's own GT screen layout instead of one row per recipe.
TYPE_SLOTS = {}


def count_slots(by_type):
    for t, rs in by_type.items():
        m = [0, 0, 0, 0]
        for r in rs:
            for k, side in ((0, "inputs"), (2, "outputs")):
                caps = [e.get("cap") for e in r.get(side, []) if e.get("choices")]
                m[k] = max(m[k], sum(c == "item" for c in caps))
                m[k + 1] = max(m[k + 1], sum(c == "fluid" for c in caps))
        TYPE_SLOTS[t] = m


def write_recipe_ui(assets):
    """The GTCEu recipe screen of each recipe type (core GameTest recipeUiDump): widget places and textures, with the
    textures copied from the jars, to data/wiki/recipe_ui.json. The wiki draws every recipe on its type's screen."""
    src = os.path.join(CORE, "build/reports/site/recipe_ui.json")
    if not os.path.exists(src):
        return
    ui = json.load(open(src))

    def fix(t):
        if isinstance(t, dict):
            if "img" in t:
                ns, path = t["img"].split(":", 1)
                rel = f"textures/rui/{ns}/{path.removeprefix('textures/')}"
                dst = os.path.join(SITE, rel)
                if not os.path.exists(dst):
                    raw = assets.read(f"assets/{ns}/{path}")
                    if raw is not None:
                        os.makedirs(os.path.dirname(dst), exist_ok=True)
                        open(dst, "wb").write(raw)
                t["img"] = rel
            for v in t.values():
                fix(v)
        elif isinstance(t, list):
            for v in t:
                fix(v)
    fix(ui)
    with open(os.path.join(SITE, "data/wiki/recipe_ui.json"), "w") as fh:
        json.dump(ui, fh, separators=(",", ":"))


def main():
    site = json.load(open(os.path.join(CORE, "build/reports/site/site.json")))
    shapes = json.load(open(os.path.join(CORE, "build/multiblock_shapes.json")))
    langs = load_langs()
    load_glyphs()
    assets = bm.Assets(CORE, [GTNA, GTCEU, AGRO, LIB] + bm.DEFAULT_JARS)
    OVERLAY_INDEX.extend(ma.texture_index(assets))
    ours = {m["id"] for m in MODS if m["content"]}
    by_type = collections.defaultdict(list)
    produces = collections.defaultdict(list)
    uses = collections.defaultdict(list)
    with open(os.path.join(CORE, "build/reports/recipes/recipes.jsonl")) as f:
        for line in f:
            r = json.loads(line)
            by_type[r["recipe_type"]].append(r)
            for e in r.get("outputs", []):
                for i in (e.get("choices") or [])[:1]:
                    if i.split(":")[0] in ours:
                        produces[i].append(r)
            for e in r.get("inputs", []):
                for i in (e.get("choices") or [])[:1]:
                    if i.split(":")[0] in ours:
                        uses[i].append(r)
    count_slots(by_type)
    write_recipe_ui(assets)
    lists = collections.defaultdict(list)

    def write_entry(e):
        ns, path = e["id"].split(":", 1)
        d = os.path.join(SITE, "data/wiki/e", ns)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, path + ".json"), "w") as f:
            json.dump(e, f, ensure_ascii=False, separators=(",", ":"))

    families = collections.defaultdict(list)
    for m in site["machines"]:
        key = aa.family_key(m["id"])
        if key:
            families[key].append({"id": m["id"], "tier": m["tier"], "name": {
                k: plain(component(m["display"], langs[k])) if m.get("display") else m["id"] for k in LANGS}})
    for v in families.values():
        v.sort(key=lambda f: f["tier"])

    def type_name(t, lang):
        ns_, path_ = t.split(":", 1)
        return re.sub(r"§.", "", langs[lang].get(f"{ns_}.{path_}", path_.replace("_", " ").title()))

    members = collections.Counter(family_of(m["id"]) for m in site["machines"] if family_of(m["id"]))
    grouped = collections.defaultdict(list)

    def listing(e):
        out = {k: e[k] for k in ("id", "kind", "name", "icon") if k in e}
        out["cat"] = e.get("category", e["kind"])
        if e.get("tiers"):
            out["tiers"] = e["tiers"]
        elif e["kind"] in ("machine", "multiblock") and e.get("tier") is not None:
            out["tiers"] = [e["tier"]]
        return out

    def recipes_of(types):
        out = []
        for t in types:
            out += by_type.get(t, [])
        return out

    def stub(mid, target):
        ns_, path_ = mid.split(":", 1)
        d = os.path.join(SITE, "data/wiki/e", ns_)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, path_ + ".json"), "w") as f:
            json.dump({"redirect": target, "anchor": mid}, f)

    def write_family(fam, entries, families, type_name, recipes_of):
        ns_, key = fam.split(":", 1)
        first = entries[-1]
        tiers = sorted({x["tier"] for x in entries})
        # The family's name: a member's name without its tier and amperage words.
        tierw = "|".join(t.upper() for t in TIERS) + "|LuV|OpV|ZPM"
        names = {}
        for k in LANGS:
            n = entries[0]["name"].get(k) or key
            n = re.sub(rf"(?<![A-Za-z])({tierw})(?![A-Za-z])|(?<![\w.])[\d,.]+\s?A(?![A-Za-z])", "", n)
            # GTCEu's tier adjectives (Basic, Advanced II, Elite...) in each language.
            n = re.sub(r"\b(Basic|Advanced|Elite|Ultimate|Epic|Legendary|Lunatic|Básic[oa]|Avançad[oa]|Primitiv[oa])\b"
                       r"(\s+(II|III|IV|V))?\b|^(基础|进阶|精英|终极|史诗|传奇|原始)|\s(II|III|IV|V)$", "", n)
            names[k] = re.sub(r"\(\s*\)|\[\s*\]|\s{2,}", " ", n).strip(" -·") or key
        entry = {"id": fam, "kind": first["kind"], "category": first["category"], "mod": ns_, "name": names,
                 "tier": tiers[0], "tiers": tiers, "types": first.get("types", []), "icon": first["icon"],
                 "recipe_count": first.get("recipe_count", 0), "made_by": entries[0].get("made_by", []),
                 "variants": [{k: x[k] for k in ("id", "name", "tier", "icon", "tooltip", "made_by") if k in x}
                              for x in entries]}
        art = {}
        for k in LANGS:
            pth = os.path.join(SITE, "content", ns_, key + f".{k}.md")
            if os.path.exists(pth):
                art[k] = open(pth, encoding="utf-8").read()
        if not art:
            art = {k: aa.write_family(entry, k, langs, recipes_of(entry["types"]), type_name) for k in LANGS}
            entry["auto"] = True
        entry["article"] = art
        write_entry(entry)
        for x in entries:
            stub(x["id"], fam)
        lists[ns_].append(listing(entry))

    for m in site["machines"]:
        ns = m["id"].split(":")[0]
        names = {k: plain(component(m["display"], langs[k])) if m.get("display") else langs[k].get(m["name"], m["id"])
                 for k in LANGS}
        if m["id"] in shapes:
            common = collections.Counter(b[3] for b in shapes[m["id"]] if b[3] != m["id"]).most_common(1)
            casing_of[m["id"]] = bm.block_texture(assets, common[0][0]) if common else None
        entry = {"id": m["id"], "kind": "multiblock" if m["multiblock"] else "machine", "mod": ns, "name": names,
                 "tier": m["tier"], "types": m["recipe_types"],
                 "icon": game_icon(m["item"]) or machine_icon(assets, m, shapes),
                 "tooltip": {k: [component(c, langs[k]) for c in undouble(m["tooltip"])] for k in LANGS}}
        recipes = []
        for t in m["recipe_types"]:
            recipes += by_type.get(t, [])
        entry["recipe_count"] = len(recipes)
        render = game_render(m["id"])
        if render:
            entry["render"] = render
        if m["id"] in shapes:
            xs = [b[0] for b in shapes[m["id"]]]; ys = [b[1] for b in shapes[m["id"]]]; zs = [b[2] for b in shapes[m["id"]]]
            entry["size"] = [max(xs) - min(xs) + 1, max(ys) - min(ys) + 1, max(zs) - min(zs) + 1]
            entry["blocks"] = len(shapes[m["id"]])
        else:
            # A shape dump that misses the machine keeps the size of the last build instead of dropping it.
            prev = os.path.join(SITE, "data/wiki/e", ns, m["id"].split(":", 1)[1] + ".json")
            if os.path.exists(prev):
                old = json.load(open(prev, encoding="utf-8"))
                entry.update({k: old[k] for k in ("size", "blocks") if k in old})
        # Hand-written article (content/<ns>/<path>.<lang>.md): intro, usage, formulas, tables, tips.
        art = {}
        for k in LANGS:
            p = os.path.join(SITE, "content", ns, m["id"].split(":", 1)[1] + f".{k}.md")
            if os.path.exists(p):
                art[k] = open(p, encoding="utf-8").read()
        if not art and ns == "typeomega":
            # Megastructures have hand-written guides in the core (EN/PT/ZH).
            for k in LANGS:
                g = bm.guide(assets, m["id"].split(":", 1)[1], k)
                if g:
                    art[k] = re.sub(r"^# .*\n", "", g).strip() + "\n"
        if not art:
            fam = families.get(aa.family_key(m["id"]) or "", [])
            art = {k: aa.write(entry, k, langs, recipes, fam, type_name) for k in LANGS}
            entry["auto"] = True
        entry["article"] = art
        if not entry["icon"]:
            entry["icon"] = icon(assets, m["item"])
        entry["category"] = category(m["id"], entry["kind"])
        entry["made_by"] = [compact_recipe(r, langs, assets) for r in produces.get(m["item"], [])[:4]]
        fam = family_of(m["id"])
        if fam and members[fam] > 1:
            grouped[fam].append(entry)
            continue
        write_entry(entry)
        lists[ns].append(listing(entry))
    for fam, entries in grouped.items():
        entries.sort(key=lambda x: (x["tier"], int((re.findall(r"_(\d+)a(?:_|$)", x["id"]) or ["0"])[0]), x["id"]))
        write_family(fam, entries, families, type_name, recipes_of)
    machine_ids = {m["id"] for m in site["machines"]}  # noqa
    organs = []
    for it in site["items"]:
        if it["id"] in machine_ids or is_material(it):
            continue
        ns = it["id"].split(":")[0]
        names = {k: plain(component(it["display"], langs[k])) if it.get("display") else langs[k].get(it["name"], it["id"])
                 for k in LANGS}
        entry = {"id": it["id"], "kind": "block" if it["block"] else "item", "mod": ns, "name": names,
                 "icon": game_icon(it["id"]) or (block_icon(assets, it["id"]) if it["block"] else None) or icon(assets, it["id"]),
                 "tooltip": {k: [component(c, langs[k]) for c in it["tooltip"]] for k in LANGS},
                 "made_by": [compact_recipe(r, langs, assets) for r in produces.get(it["id"], [])[:24]],
                 "used_in": [compact_recipe(r, langs, assets) for r in uses.get(it["id"], [])[:24]]}
        entry["category"] = category(it["id"], entry["kind"])
        if ORGAN.match(it["id"].split(":", 1)[1]):
            organs.append(entry)
            continue
        write_entry(entry)
        lists[ns].append(listing(entry))
    if organs:
        # One page for every organ, by tier from the lowest (D-482 feedback 2026-12-06).
        organs.sort(key=lambda x: (int(ORGAN.match(x["id"].split(":", 1)[1]).group(2)), x["id"]))
        page = {"id": "typeomega:organs", "kind": "item", "category": "item", "mod": "typeomega",
                "name": {"en": "Organs", "pt": "Órgãos", "zh": "器官"}, "icon": organs[-1]["icon"],
                "sections": "tier", "variants": [{**{k: x[k] for k in ("id", "name", "icon", "tooltip", "made_by")},
                                                  "tier": int(ORGAN.match(x["id"].split(":", 1)[1]).group(2))}
                                                 for x in organs]}
        art = {}
        for k in LANGS:
            pth = os.path.join(SITE, "content/typeomega", f"organs.{k}.md")
            if os.path.exists(pth):
                art[k] = open(pth, encoding="utf-8").read()
        page["article"] = art
        write_entry(page)
        for x in organs:
            stub(x["id"], page["id"])
        lists["typeomega"].append(listing(page))
    mods = []
    for m in MODS:
        readme = open(m["readme"], encoding="utf-8").read() if os.path.exists(m["readme"]) else ""
        # Relative images in a README point into its repository.
        raw = f"https://raw.githubusercontent.com/{m['repo']}/HEAD/"
        readme = re.sub(r'(!\[[^\]]*\]\()(?!https?:|#)\.?/?([^)\s]+)', lambda x: x.group(1) + raw + x.group(2), readme)
        readme = re.sub(r'(<img[^>]+src=")(?!https?:)\.?/?([^"]+)', lambda x: x.group(1) + raw + x.group(2), readme)
        counts = collections.Counter(e["cat"] for e in lists.get(m["id"], []))
        mods.append({"id": m["id"], "name": m["name"], "repo": m["repo"], "content": m["content"],
                     "counts": counts, "readme": readme})
        if m["content"]:
            with open(os.path.join(SITE, f"data/wiki/{m['id']}.json"), "w") as f:
                json.dump(lists.get(m["id"], []), f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(SITE, "data/wiki/mods.json"), "w") as f:
        json.dump(mods, f, ensure_ascii=False, indent=1)
    for m in mods:
        print(m["id"], dict(m["counts"]))


if __name__ == "__main__":
    main()
