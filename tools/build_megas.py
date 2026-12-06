#!/usr/bin/env python3
"""Builds the megastructure data of the site from the core's shapes and the real block textures.

For each megastructure in core/src/main/resources/typeomega_mega/<id>/ it writes
  data/megas/<id>.json   palette (block id, texture, kind, phase, track), grid size, pivot, effects, tracks
  data/megas/<id>.bin    one byte per cell (palette index + 1, 0 = air), x fastest, then y, then z
and every texture it needs to textures/<namespace>/<path>.png (first frame of animated textures).

Usage: build_megas.py [--core PATH] [--jar JAR ...] [--only id,id]
"""
import argparse
import gzip
import io
import json
import os
import struct
import sys
import zipfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
HOME = os.path.expanduser("~")
DEFAULT_CORE = os.path.join(HOME, "MineProjects/GTIA/core")
DEFAULT_JARS = [
    os.path.join(HOME, "MineProjects/GregTech-Nexus-Addon/build/libs/gtna-0.6.4.jar"),
    os.path.join(HOME, "MineProjects/GTIA-arquivo/mod-cache/gtceu-1.20.1-7.5.3.jar"),
    os.path.join(HOME, "MineProjects/GTIA-arquivo/mod-cache/ldlib-forge-1.20.1-1.0.52.a.jar"),
    os.path.join(HOME, ".local/share/PrismLauncher/libraries/com/mojang/minecraft/1.20.1/minecraft-1.20.1-client.jar"),
]


class Assets:
    """Looks a resource up in the core's source trees first, then in the jars, in order."""

    def __init__(self, core, jars):
        self.roots = [os.path.join(core, "src/generated/resources"), os.path.join(core, "src/main/resources")]
        self.jars = [zipfile.ZipFile(j) for j in jars if os.path.exists(j)]

    def read(self, path):
        for r in self.roots:
            p = os.path.join(r, path)
            if os.path.exists(p):
                with open(p, "rb") as f:
                    return f.read()
        for z in self.jars:
            try:
                return z.read(path)
            except KeyError:
                pass
        return None

    def json(self, path):
        raw = self.read(path)
        return json.loads(raw) if raw else None


def split(rid, default_ns="minecraft"):
    ns, _, path = rid.partition(":") if ":" in rid else (default_ns, "", rid)
    return ns, path


def model_textures(assets, model_id, depth=0):
    """The texture map of a block model with its parents resolved (#refs resolved too)."""
    if depth > 12:
        return {}
    ns, path = split(model_id)
    m = assets.json(f"assets/{ns}/models/{path}.json")
    if m is None:
        return {}
    tex = {}
    if "parent" in m:
        tex.update(model_textures(assets, m["parent"], depth + 1))
    tex.update(m.get("textures", {}))
    for _ in range(6):
        for k, v in list(tex.items()):
            if isinstance(v, str) and v.startswith("#"):
                tex[k] = tex.get(v[1:], v)
    return tex


def block_texture(assets, block_id):
    """The texture that best shows a block from the side: from its blockstate's first model."""
    ns, path = split(block_id)
    bs = assets.json(f"assets/{ns}/blockstates/{path}.json")
    model = None
    if bs:
        if "variants" in bs:
            v = next(iter(bs["variants"].values()))
            model = (v[0] if isinstance(v, list) else v).get("model")
        elif "multipart" in bs:
            a = bs["multipart"][0]["apply"]
            model = (a[0] if isinstance(a, list) else a).get("model")
    if model is None:
        model = f"{ns}:block/{path}"
    tex = model_textures(assets, model)
    for key in ("all", "side", "texture", "front", "end", "particle", "top", "layer0", "bottom"):
        t = tex.get(key)
        if isinstance(t, str) and not t.startswith("#"):
            return t
    for t in tex.values():
        if isinstance(t, str) and not t.startswith("#"):
            return t
    return None


def block_faces(assets, block_id):
    """Side, top and bottom textures of a block (cube_column, cube_bottom_top and the like); None where it has none."""
    ns, path = split(block_id)
    bs = assets.json(f"assets/{ns}/blockstates/{path}.json")
    model = None
    if bs and "variants" in bs:
        v = next(iter(bs["variants"].values()))
        model = (v[0] if isinstance(v, list) else v).get("model")
    tex = model_textures(assets, model or f"{ns}:block/{path}")
    ok = lambda t: t if isinstance(t, str) and not t.startswith("#") else None
    side = ok(tex.get("side")) or ok(tex.get("all")) or ok(tex.get("texture"))
    top = ok(tex.get("top")) or ok(tex.get("end")) or ok(tex.get("up"))
    bottom = ok(tex.get("bottom")) or ok(tex.get("end")) or ok(tex.get("down"))
    return side, top, bottom


def save_texture(assets, tex_id, out_root):
    """Copies a texture (first frame if animated) to textures/<ns>/<path>.png; returns its site path."""
    ns, path = split(tex_id)
    raw = assets.read(f"assets/{ns}/textures/{path}.png")
    if raw is None:
        return None
    img = Image.open(io.BytesIO(raw)).convert("RGBA")
    if img.height > img.width:
        img = img.crop((0, 0, img.width, img.width))
    rel = f"textures/{ns}/{path}.png"
    dst = os.path.join(out_root, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    img.save(dst)
    return rel


# GTCEu frames are made at runtime (no blockstate in the jar) and tinted by their material.
FRAME_TINT = {"tritanium": "#600000", "neutronium": "#fafafa", "naquadah": "#323232", "osmium": "#3232ff",
              "steel": "#808080", "titanium": "#dca0f0", "tungsten_steel": "#6464a0", "darmstadtium": "#aaaaaa"}


def frame(block_id):
    ns, path = split(block_id)
    if ns == "gtceu" and path.endswith("_frame"):
        return "gtceu:block/material_sets/dull/frame_gt", FRAME_TINT.get(path[:-6], "#9a9a9a")
    return None, None


def read_shape(folder):
    with gzip.open(os.path.join(folder, "pattern.bin.gz"), "rb") as f:
        raw = f.read()
    assert raw[:4] == b"GTMB", folder
    nx, ny, nz, ck, cj, ci = struct.unpack(">6i", raw[4:28])
    px, py, pz = struct.unpack(">3f", raw[28:40])
    cells = raw[40 + 5 * 4:]
    assert len(cells) == nx * ny * nz, (folder, len(cells))
    return dict(nx=nx, ny=ny, nz=nz, controller=[ck, cj, ci], pivot=[px, py, pz]), cells


def build(mega, core, assets, out_root):
    folder = os.path.join(core, "src/main/resources/typeomega_mega", mega)
    shape, cells = read_shape(folder)
    parts = json.load(open(os.path.join(folder, "parts.json")))
    fx = json.load(open(os.path.join(folder, "fx.json"))) if os.path.exists(os.path.join(folder, "fx.json")) else {}
    tracks = json.load(open(os.path.join(folder, "tracks.json"))) if os.path.exists(os.path.join(folder, "tracks.json")) else {}
    letters = {p["letter"]: p for p in parts}
    palette, index = [], {}
    grid = bytearray(len(cells))
    nx, ny, nz = shape["nx"], shape["ny"], shape["nz"]
    for i in range(nz):
        for j in range(ny):
            for k in range(nx):
                c = chr(cells[(i * ny + j) * nx + k])
                p = letters.get(c)
                if p is None:
                    continue
                if c not in index:
                    tex, tint = frame(p["block"])
                    tex = tex or block_texture(assets, p["block"])
                    site_tex = save_texture(assets, tex, out_root) if tex else None
                    side, top, bottom = block_faces(assets, p["block"]) if not tint else (None, None, None)
                    faces = {k: save_texture(assets, t, out_root) for k, t in (("top", top), ("bottom", bottom)) if t}
                    index[c] = len(palette)
                    palette.append(dict(letter=c, block=p["block"], texture=site_tex, part=p["part"],
                                        kind=p.get("kind", "body"), phase=p["phase"], track=p.get("track"), tint=tint, **faces))
                # x fastest, then y, then z (k = x, j = y, i = z)
                grid[(i * ny + j) * nx + k] = index[c] + 1
    os.makedirs(os.path.join(out_root, "data/megas"), exist_ok=True)
    with open(os.path.join(out_root, f"data/megas/{mega}.bin"), "wb") as f:
        f.write(gzip.compress(bytes(grid), 9))
    keep = {}
    for name, t in (tracks.get("tracks") or {}).items():
        keep[name] = {"period": t.get("period"), "samples": t.get("samples", [])[::4]}
    meta = dict(id=mega, size=[nx, ny, nz], pivot=shape["pivot"], controller=shape["controller"], palette=palette,
                effects=fx.get("effects", []), tracks=keep,
                blocks=sum(1 for b in grid if b))
    with open(os.path.join(out_root, f"data/megas/{mega}.json"), "w") as f:
        json.dump(meta, f, separators=(",", ":"))
    missing = [p["block"] for p in palette if not p["texture"]]
    return meta["blocks"], len(palette), missing


CODES = {"disintegrator": "OC-III-DSN", "hraemc": "OC-III-HRA", "kugelblitz": "OC-III-KGB", "penrose_sphere": "OC-III-PEN",
         "qso": "OC-III-QSO", "suprashell": "OC-III-SPS", "system_creator": "OC-III-SYS",
         "equatorial_shipyard": "OC-I-EQS", "planetary_seeder_nexus": "OC-I-PSN", "yggdrasil": "OC-I-YGG",
         "assembly_yard": "OC-II-ASY", "stellar_chamber": "OC-II-CHM", "fusion_suppressor": "OC-II-FSP",
         "stellar_hoop": "OC-II-HOP", "matrioshka_brain": "OC-II-MBR", "nidavellir": "OC-II-NDV",
         "neutronium_gigaforge": "OC-II-NGF", "stellar_engine": "OC-II-SEN", "stellar_harvester": "OC-II-SHV",
         "star_lifter": "OC-II-SLF", "basement_gateway": "OC-Ω-BUG", "birch_world": "OC-Ω-BRW"}
LANGS = {"en": "en_us", "pt": "pt_br", "zh": "zh_cn"}


def guide(assets, mega, lang):
    sub = "" if lang == "en" else f"_{LANGS[lang]}/"
    raw = assets.read(f"assets/typeomega/guides/typeomega/{sub}{mega}.md")
    if raw is None:
        return None
    import re
    text = raw.decode("utf-8")
    text = re.sub(r"^---.*?---\s*", "", text, flags=re.S)
    text = re.sub(r"<MultiblockScene[^>]*/>", "", text)
    text = re.sub(r'<Latex expr="([^"]*)"\s*/>', lambda m: "$$" + m.group(1) + "$$", text)
    return text.strip()


def catalog(assets, megas):
    names = {k: (assets.json(f"assets/typeomega/lang/{v}.json") or {}) for k, v in LANGS.items()}
    out = []
    for m in megas:
        code = CODES.get(m, "")
        era = code.split("-")[1] if code else ""
        entry = {"id": m, "code": code, "era": era,
                 "name": {k: names[k].get(f"block.typeomega.{m}") or names["en"].get(f"block.typeomega.{m}", m)
                          for k in LANGS},
                 "guide": {k: guide(assets, m, k) for k in LANGS}}
        out.append(entry)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--core", default=DEFAULT_CORE)
    ap.add_argument("--jar", action="append", default=[])
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    assets = Assets(a.core, a.jar + DEFAULT_JARS)
    root = os.path.join(a.core, "src/main/resources/typeomega_mega")
    megas = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)))
    if a.only:
        megas = [m for m in megas if m in a.only.split(",")]
    index = []
    for m in megas:
        n, pal, missing = build(m, a.core, assets, SITE)
        index.append({"id": m, "blocks": n})
        print(f"{m}: {n} blocks, {pal} block types" + (f", no texture: {missing}" if missing else ""))
    if not a.only:
        counts = {e["id"]: e["blocks"] for e in index}
        cat = catalog(assets, megas)
        for e in cat:
            e["blocks"] = counts[e["id"]]
        with open(os.path.join(SITE, "data/megas/index.json"), "w") as f:
            json.dump(cat, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    sys.exit(main())
