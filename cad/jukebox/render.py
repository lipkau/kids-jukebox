"""Shaded PNG views of the assembly.

A small z-buffer rasterizer in numpy, so rendering needs no display, no GPU and no OpenGL, and the
same code runs here and in CI. Outlines come from jumps in depth and changes of part.
"""

from functools import lru_cache
from pathlib import Path

import numpy as np
from build123d import Part
from PIL import Image, ImageDraw

from .assembly import Item
from .dims import DIMS
from .parts import block

SIZE = (900, 760)
MARGIN = 40
BACKGROUND = (255, 255, 255)
OUTLINE = np.array([40, 40, 40])


def _hex(color: str) -> np.ndarray:
    color = color.lstrip("#")
    return np.array([int(color[i : i + 2], 16) for i in (0, 2, 4)], dtype=float)


def _camera(elev: float, azim: float) -> np.ndarray:
    """Rows: screen right, screen up, towards the viewer."""
    e, a = np.radians(elev), np.radians(azim)
    towards = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    right = np.cross([0.0, 0.0, 1.0], towards)
    right /= np.linalg.norm(right)
    up = np.cross(towards, right)
    return np.array([right, up, towards])


@lru_cache(maxsize=64)
def _triangles(shape: Part) -> np.ndarray:
    if not shape.solids():
        return np.empty((0, 3, 3))
    vertices, faces = shape.tessellate(0.2, 0.3)
    if not faces:
        return np.empty((0, 3, 3))
    v = np.array([(p.X, p.Y, p.Z) for p in vertices])
    return v[np.array(faces)]


def _finish(name: str, xyz: np.ndarray, rgb: np.ndarray) -> np.ndarray:
    """Preview paint and a sample paper print, without adding solids to the assembly."""
    d = DIMS
    x, y, z = xyz.T
    cream = "#fff4dd"
    ink = "#102452"
    if name == "front":
        r = np.hypot(x - d.deck_x, z - d.grille_z)
        rgb[(r < d.grille_radius) & (y > 0.01) & (y <= d.grille_depth + 0.01)] = _hex(ink)
        rgb[(r >= d.grille_radius) & (r <= d.grille_radius + d.grille_slot) & (y < d.wall)] = _hex(
            cream
        )
        frame = (
            (abs(x - d.cassette_x) < d.cassette_width / 2 + 3)
            & (z > d.cassette_bottom_z - 5)
            & (y < d.pocket_front_y)
        )
        rgb[frame] = _hex(cream) * (rgb[frame, 2:3] / 228)
    elif name == "body":
        rgb[z > d.height + 0.01] = _hex(cream) * (rgb[z > d.height + 0.01, 2:3] / 228)
        rgb[
            (z > d.height)
            & (z < d.height + d.handle_recess_height)
            & (y > d.depth - d.handle_depth + d.handle_recess_depth - 0.01)
            & (y < d.depth - d.wall)
            & (abs(x) < d.handle_recess_width / 2)
        ] = _hex("#2045a8")
    elif name == "key_plate":
        rgb[z > d.height + d.key_proud + 0.01] = _hex("#d93231")
        rgb[np.hypot(x - d.deck_x, y - d.key_y) < d.light_diameter / 2] = _hex("#ffbf34")
    elif name == "cassette":
        rgb[
            (y > d.cassette_front_y + 0.01)
            & (y <= d.cassette_front_y + d.relief + 0.01)
            & (abs(x - d.cassette_x) < d.shoe_width / 2)
            & (z < d.cassette_bottom_z + d.label_bottom)
        ] = _hex(ink)
        dx = abs(x - d.cassette_x)
        dz = z - d.cassette_bottom_z
        rgb[
            (abs(dx - d.reel_offset) < d.reel_diameter / 2)
            & (np.hypot(dx - d.reel_offset, dz - d.reel_z) < d.reel_diameter * 0.33)
            & (y < d.cassette_front_y + 0.01)
        ] = _hex(cream)
        rgb[
            (abs(y - d.cassette_front_y - d.relief) < 0.01)
            & (dx < d.tape_window / 2 - 1)
            & (abs(dz - d.reel_z) < 2)
            & (np.mod(dx + 0.35, 3) < 0.7)
        ] = _hex(cream)
        rgb[
            (dz > d.cassette_height - 4 * d.grip_pitch)
            & (dz < d.cassette_height - d.rim_radius)
            & (dx < d.finger_notch_width / 2)
            & (y > d.cassette_front_y + 0.01)
            & (y < d.cassette_front_y + d.relief + 0.01)
        ] = _hex("#b93729")
    elif name == "picture":
        u = (x - d.cassette_x) / d.label_width
        v = (z - d.cassette_bottom_z - d.label_bottom) / d.label_height
        rgb[:] = _hex("#8edbff")

        def disk(a, b, r, color):
            rgb[((u - a) * d.label_width / d.label_height) ** 2 + (v - b) ** 2 < r * r] = _hex(
                color
            )

        disk(0.32, 0.73, 0.16, "#ffcf42")
        for a, b in [(-0.36, 0.71), (-0.30, 0.76), (-0.24, 0.71), (0.02, 0.84), (0.07, 0.84)]:
            disk(a, b, 0.11, cream)
        rgb[v < 0.31 + 0.09 * np.cos(13 * u)] = _hex("#80ba52")
        rgb[v < 0.17] = _hex("#407b4d")

        def rect(a, b, c, e, color):
            rgb[(u > a) & (u < b) & (v > c) & (v < e)] = _hex(color)

        rect(-0.5, 0.5, 0.13, 0.18, ink)
        rect(-0.14, 0.2, 0.26, 0.48, "#ef4631")
        rect(-0.14, -0.01, 0.42, 0.71, "#ef4631")
        rect(-0.11, -0.04, 0.49, 0.64, cream)
        rect(-0.16, 0.01, 0.69, 0.76, ink)
        rect(0.12, 0.17, 0.48, 0.65, ink)
        rect(0.1, 0.19, 0.61, 0.68, "#ef4631")
        rect(-0.34, -0.17, 0.29, 0.49, "#ffba29")
        for a in [-0.3, -0.21, -0.085, 0.06, 0.153]:
            disk(a, 0.26, 0.105, ink)
            disk(a, 0.26, 0.045, cream)
    return rgb


def render(
    items: list[Item],
    path: Path,
    elev: float,
    azim: float,
    title: str,
    offsets: dict[str, tuple[float, float, float]] | None = None,
    cut_x: float | None = None,
) -> None:
    """Draw `items` seen from `elev` degrees up and `azim` degrees round from +X.

    `cut_x` keeps only what lies at X >= cut_x, for a section through the box.
    """
    camera = _camera(elev, azim)
    light = camera.T @ (np.array([0.35, 0.55, 0.75]) / np.linalg.norm([0.35, 0.55, 0.75]))

    names = []
    meshes = []
    for item in items:
        shape = item.shape
        if cut_x is not None:
            shape = shape & block(cut_x, 1000, -1000, 1000, -1000, 1000)
        tris = _triangles(shape)
        if offsets and item.name in offsets:
            tris = tris + offsets[item.name]
        if len(tris):
            names.append(item.name)
            meshes.append((tris, _hex(item.color)))

    projected = [(tris @ camera.T, tris, color) for tris, color in meshes]
    everything = np.concatenate([p[0].reshape(-1, 3) for p in projected])
    low, high = everything[:, :2].min(axis=0), everything[:, :2].max(axis=0)
    width, height = SIZE
    scale = min(
        (width - 2 * MARGIN) / (high[0] - low[0]), (height - 2 * MARGIN - 30) / (high[1] - low[1])
    )
    offset = np.array(
        [(width - scale * (high[0] - low[0])) / 2, (height + 30 - scale * (high[1] - low[1])) / 2]
    )

    depth = np.full((height, width), -np.inf)
    image = np.zeros((height, width, 3))
    part_id = np.full((height, width), -1)
    for index, (screen, world, color) in enumerate(projected):
        normals = np.cross(world[:, 1] - world[:, 0], world[:, 2] - world[:, 0])
        lengths = np.linalg.norm(normals, axis=1, keepdims=True)
        normals = normals / np.where(lengths == 0, 1, lengths)
        shade = 0.5 + 0.5 * np.abs(normals @ light)
        xy = (screen[:, :, :2] - low) * scale + offset
        xy[:, :, 1] = height - xy[:, :, 1]
        # Skip subpixel facets whose bounds contain no sample centre.
        visible = np.all(np.ceil(xy.min(axis=1) - 0.5) <= np.floor(xy.max(axis=1) - 0.5), axis=1)
        for tri, z, s in zip(xy[visible], screen[visible, :, 2], shade[visible], strict=True):
            _fill(tri, z, color * s, index, depth, image, part_id)

    for index, name in enumerate(names):
        rows, cols = np.where(part_id == index)
        screen_xy = (np.column_stack((cols + 0.5, height - rows - 0.5)) - offset) / scale + low
        xyz = np.column_stack((screen_xy, depth[rows, cols])) @ camera
        if offsets and name in offsets:
            xyz -= offsets[name]
        image[rows, cols] = _finish(name, xyz, image[rows, cols])
    image[np.isinf(depth)] = BACKGROUND
    edges = _outlines(depth, part_id)
    image[edges] = OUTLINE
    picture = Image.fromarray(image.astype(np.uint8))
    ImageDraw.Draw(picture).text((MARGIN, 12), title, fill=(20, 20, 20), font_size=22)
    picture.save(path)


def _fill(
    tri: np.ndarray,
    z: np.ndarray,
    color: np.ndarray,
    index: int,
    depth: np.ndarray,
    image: np.ndarray,
    part_id: np.ndarray,
) -> None:
    height, width = depth.shape
    x0, y0 = np.floor(tri.min(axis=0)).astype(int)
    x1, y1 = np.ceil(tri.max(axis=0)).astype(int)
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, width - 1), min(y1, height - 1)
    if x0 > x1 or y0 > y1:
        return
    (ax, ay), (bx, by), (cx, cy) = tri
    area = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
    if abs(area) < 1e-9:
        return
    px, py = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
    w0 = ((bx - px) * (cy - py) - (by - py) * (cx - px)) / area
    w1 = ((cx - px) * (ay - py) - (cy - py) * (ax - px)) / area
    w2 = 1 - w0 - w1
    inside = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
    if not inside.any():
        return
    zz = w0 * z[0] + w1 * z[1] + w2 * z[2]
    window = depth[y0 : y1 + 1, x0 : x1 + 1]
    nearer = inside & (zz > window)
    window[nearer] = zz[nearer]
    image[y0 : y1 + 1, x0 : x1 + 1][nearer] = color
    part_id[y0 : y1 + 1, x0 : x1 + 1][nearer] = index


def _outlines(depth: np.ndarray, part_id: np.ndarray) -> np.ndarray:
    finite = np.where(np.isinf(depth), depth[~np.isinf(depth)].min() - 50, depth)
    jump = np.zeros_like(depth, dtype=bool)
    for axis in (0, 1):
        step = np.abs(np.diff(finite, axis=axis)) > 2.0
        change = np.diff(part_id, axis=axis) != 0
        hit = step | change
        if axis == 0:
            jump[1:] |= hit
        else:
            jump[:, 1:] |= hit
    return jump
