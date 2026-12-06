"""Textures and icons for GregTech machines, whose block models are made at runtime.

machine_texture() composes a machine's face: its tier's hull (or the multiblock's casing) with the overlay of its kind
(item/fluid hatch, energy hatch, maintenance, muffler...) or its own front overlay. iso_icon() draws a block as an
isometric cube (top, front, side), like the item icon in game.
"""
import io
import os
import re

from PIL import Image

TIERS = ["ulv", "lv", "mv", "hv", "ev", "iv", "luv", "zpm", "uv", "uhv", "uev", "uiv", "uxv", "opv", "max"]
OVERLAYS = [  # (substring of the block id, overlay texture)
    ("energy_input_hatch", "gtceu:block/overlay/machine/overlay_energy_2a_in"),
    ("energy_output_hatch", "gtceu:block/overlay/machine/overlay_energy_2a_out"),
    ("laser_target", "gtceu:block/overlay/machine/overlay_laser_target"),
    ("laser_source", "gtceu:block/overlay/machine/overlay_laser_source"),
    ("input_bus", "gtceu:block/overlay/machine/overlay_item_hatch_input"),
    ("output_bus", "gtceu:block/overlay/machine/overlay_item_hatch_output"),
    ("input_hatch", "gtceu:block/overlay/machine/overlay_fluid_hatch_input"),
    ("output_hatch", "gtceu:block/overlay/machine/overlay_fluid_hatch_output"),
    ("dual_hatch", "gtceu:block/overlay/machine/overlay_dual_hatch"),
    ("maintenance", "gtceu:block/overlay/machine/overlay_maintenance"),
    ("muffler", "gtceu:block/overlay/machine/overlay_muffler"),
    ("rotor_holder", "gtceu:block/overlay/machine/overlay_rotor_holder"),
    ("data_", "gtceu:block/overlay/machine/overlay_data_hatch"),
    ("computation", "gtceu:block/overlay/machine/overlay_data_hatch_optical"),
    ("hatch", "gtceu:block/overlay/machine/overlay_hatch"),
    ("bus", "gtceu:block/overlay/machine/overlay_item_hatch"),
]


def _img(assets, tex_id):
    if not tex_id:
        return None
    ns, _, path = tex_id.partition(":")
    raw = assets.read(f"assets/{ns}/textures/{path}.png")
    if raw is None:
        return None
    im = Image.open(io.BytesIO(raw)).convert("RGBA")
    if im.height > im.width:
        im = im.crop((0, 0, im.width, im.width))
    return im.resize((16, 16), Image.NEAREST) if im.width != 16 else im


def tier_of(path):
    head = path.split("_")[0]
    return head if head in TIERS else None


def front_overlay(assets, block_id, index):
    """The front overlay of a machine or multiblock controller, searched by name in the mod textures."""
    ns, _, path = block_id.partition(":")
    name = re.sub(r"^(%s)_" % "|".join(TIERS), "", path)
    for p in index:
        if p.endswith(f"/{name}/overlay_front.png") or p.endswith(f"/{path}/overlay_front.png"):
            return p[len("assets/"):].replace("/textures/", ":", 1)[:-4]
    return None


def texture_index(assets):
    out = []
    for z in assets.jars:
        out += [n for n in z.namelist() if n.endswith("overlay_front.png")]
    return out


def machine_texture(assets, block_id, out_root, casing=None, index=None):
    """Composite face texture for a GT machine block; returns the site path or None."""
    ns, _, path = block_id.partition(":")
    base_id = casing or f"gtceu:block/casings/voltage/{tier_of(path) or 'hv'}/side"
    base = _img(assets, base_id)
    if base is None:
        return None
    overlay = None
    for key, tex in OVERLAYS:
        if key in path:
            overlay = tex
            break
    if overlay is None and index is not None:
        overlay = front_overlay(assets, block_id, index)
    face = base.copy()
    ov = _img(assets, overlay)
    if ov is not None:
        face.alpha_composite(ov)
    rel = f"textures/composed/{ns}/{path}.png"
    dst = os.path.join(out_root, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    face.save(dst)
    return rel


def iso_icon(top, front, side, size=64):
    """Isometric cube from three 16x16 faces (front on the left, side on the right), as the game draws block items."""
    s = size
    canvas = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    h = s / 2  # top diamond height

    canvas.alpha_composite(_face(top, [(s / 2, 0), (s, h / 2), (0, h / 2)], s, 1.0))
    canvas.alpha_composite(_face(front, [(0, h / 2), (s / 2, h), (0, s - h / 2)], s, 0.8))
    canvas.alpha_composite(_face(side, [(s / 2, h), (s, h / 2), (s / 2, s)], s, 0.62))
    return canvas


def _face(img, pts, s, shade):
    """Draws img (square) onto the parallelogram with corners p0 (u0,v0), p1 (u1,v0), p2 (u0,v1)."""
    im = img.resize((64, 64), Image.NEAREST)
    if shade != 1:
        r, g, b, a = im.split()
        r = r.point(lambda v: int(v * shade))
        g = g.point(lambda v: int(v * shade))
        b = b.point(lambda v: int(v * shade))
        im = Image.merge("RGBA", (r, g, b, a))
    (x0, y0), (x1, y1), (x2, y2) = pts
    # Forward: (x, y) = p0 + u/64*(p1-p0) + v/64*(p2-p0). Inverse for PIL.
    ax, ay = (x1 - x0) / 64, (y1 - y0) / 64
    bx, by = (x2 - x0) / 64, (y2 - y0) / 64
    det = ax * by - ay * bx
    ia, ib, ic, idd = by / det, -bx / det, -ay / det, ax / det
    coeffs = (ia, ib, -(ia * x0 + ib * y0), ic, idd, -(ic * x0 + idd * y0))
    return im.transform((s, s), Image.AFFINE, coeffs, Image.NEAREST)


def save_icon(img, out_root, rel):
    dst = os.path.join(out_root, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    img.save(dst)
    return rel
