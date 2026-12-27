# /// script
# requires-python = "==3.13.*"
# dependencies = ["bpy==5.3.1", "cairosvg==2.9.1"]
# ///
"""Render the display meshes from sundae.build. Blender uses a separate Python runtime."""

import argparse
import json
from math import cos, pi, radians, sin
from pathlib import Path

import bpy
import cairosvg
from mathutils import Vector

from sundae.dims import SIZE

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("out", nargs="?", type=Path, default=Path("out/sundae2"))
parser.add_argument("--width", type=int, default=1024)
parser.add_argument("--samples", type=int, default=12)
args = parser.parse_args()
out = args.out.resolve()
display = out / "display"
colours = json.loads((display / "colours.json").read_text())
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = args.samples
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 4
scene.cycles.diffuse_bounces = 2
scene.cycles.glossy_bounces = 2
scene.cycles.sample_clamp_indirect = 3
scene.cycles.adaptive_threshold = 0.07
scene.render.image_settings.file_format = "PNG"
scene.render.resolution_percentage = 100
scene.view_settings.view_transform = "Khronos PBR Neutral"
scene.view_settings.exposure = -0.49
scene.world = bpy.data.worlds.new("Sky")
scene.world.use_nodes = True
sky = scene.world.node_tree.nodes["Background"]
sky.inputs["Color"].default_value = (0.79, 0.87, 1, 1)
sky.inputs["Strength"].default_value = 0.26


def material(name, colour, roughness=0.4):
    code = colour.lstrip("#")
    channels = [int(code[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    rgb = [((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in channels]
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb, 1)
    mat.use_nodes = True
    shader = mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Specular IOR Level"].default_value = 0.32
    return mat


def aim(obj, point):
    obj.rotation_euler = (Vector(point) - obj.location).to_track_quat("-Z", "Y").to_euler()


def lamp(name, position, power, size, tint):
    light = bpy.data.lights.new(name, "AREA")
    light.shape = "DISK"
    light.energy, light.size, light.color = power, size, tint
    obj = bpy.data.objects.new(name, light)
    scene.collection.objects.link(obj)
    obj.location = position
    aim(obj, (0, 0, 0))


lamp("Window", (-2.2, -2.5, 4.4), 320, 3.2, (1, 0.945, 0.87))
lamp("Fill", (3.6, -1.5, 2.4), 115, 3.5, (0.88, 0.94, 1))
lamp("Rim", (0.8, 3.8, 3.0), 235, 2.6, (1, 0.94, 0.83))
cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Product"))
scene.collection.objects.link(cam)
scene.camera = cam
cam.data.lens = 82
cam.data.clip_start = 0.01
# The rubber strips stand 0.8 mm below the tray.
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.0081))
bpy.context.object.data.materials.append(material("Backdrop", "DBE6E9", 0.84))

ink = material("Ink", "153644")
cream = material("Cream", "FFEFCF")
metal = material("Steel", "BCC2C4", 0.27)
metal.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.82
paper = material("Rainbow", "FFF2D7", 0.55)
texture = paper.node_tree.nodes.new("ShaderNodeTexImage")
art = Path(__file__).parent / "sundae" / "label.svg"
png = display / "art.png"
cairosvg.svg2png(url=str(art), write_to=str(png), output_width=1552, output_height=624)
texture.image = bpy.data.images.load(str(png))
paper.node_tree.links.new(
    texture.outputs["Color"], paper.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
)


def finish(name, obj, code):
    mesh = obj.data
    if name == "label_pouch":
        mesh.materials.append(paper)
        uv = mesh.uv_layers.new()
        bounds = [Vector(v) for v in obj.bound_box]
        lo, hi = bounds[0], bounds[6]
        for loop in mesh.loops:
            point = mesh.vertices[loop.vertex_index].co
            uv.data[loop.index].uv = (
                (point.x - lo.x) / (hi.x - lo.x),
                (point.y - lo.y) / (hi.y - lo.y),
            )
    elif name.startswith("bolt_") or name == "jack":
        mesh.materials.append(metal)
    else:
        if name.endswith("_plate"):
            code = "E1B059"
        elif name.endswith("_stop"):
            code = "66B9B0"
        elif name.startswith("connector_"):
            code = "D95439"
        elif name.startswith("mx_"):
            code = "283442"
        elif name == "plug":
            code = "24282A"
        mesh.materials.append(material(name, code))
    if name in {"previous", "next", "play_pause"}:
        mesh.materials.append(cream if name == "play_pause" else ink)
        # The symbols project 0.6 mm above the key face.
        threshold = max(v.co.z for v in mesh.vertices) - 0.599 / (100 * obj.scale.z)
        for face in mesh.polygons:
            if face.center.z > threshold:
                face.material_index = 1
    mesh.set_sharp_from_angle(angle=radians(38))
    for face in mesh.polygons:
        face.use_smooth = True


# One scene unit is 100 mm for the studio lighting and camera.
parts = {}
for name, code in colours.items():
    bpy.ops.wm.stl_import(filepath=str(display / (name + ".stl")), global_scale=0.01)
    obj = bpy.context.object
    obj.name = name
    parts[name] = obj
    finish(name, obj, code)

tape = {"cassette", "shoe", "label_pouch", "sticker"}


def shoot(view, angle, elevation, span, target, ratio):
    scene.render.resolution_x = args.width
    scene.render.resolution_y = int(args.width / ratio)
    scene.render.filepath = str(out / (view + ".png"))
    a, e = radians(angle), radians(elevation)
    focus = Vector(target) * 0.01
    direction = Vector((sin(a) * cos(e), -cos(a) * cos(e), sin(e)))
    cam.location = focus + direction * span * 0.01 * cam.data.lens / 36
    aim(cam, focus)
    bpy.ops.render.render(write_still=True)
    for obj in parts.values():
        obj.location = (0, 0, 0)
        obj.rotation_euler = (0, 0, 0)
        obj.hide_render = False


parts["plug"].hide_render = True
shoot("loaded", 22, 51, 288, (0, -4, 20), 1.23)

# Look straight down with the cassette removed so both slot openings are visible.
for name in tape | {"plug"}:
    parts[name].hide_render = True
parts["seat_shoe_button"].location.z = SIZE.seat_stroke * 0.01
shoot("springs", 0, 89.99, 150, (0, 24, 46), 1.28)

# Lift the floor off the captive flange and separate the switch from its plate.
for name, obj in parts.items():
    obj.hide_render = name != "floor" and not name.startswith(("seat_", "mx_seat_"))
    if name == "floor":
        obj.location.z = 0.48
    elif name.endswith("_button"):
        obj.location.z = 0.24
    elif name.startswith("mx_seat_"):
        obj.location.z = 0.10
shoot("interlock", 20, 15, 162, (0, SIZE.tape_y, 46), 1.38)

hidden = tape | {"cover", "surround", "floor", "previous", "play_pause", "previous_stop"}
for name, obj in parts.items():
    obj.hide_render = name in hidden or name.startswith("bolt_previous") or name.endswith("_button")
shoot("inside", 11, 63, 264, (0, 7, 17), 1.08)

for name, obj in parts.items():
    obj.hide_render = name not in tape
    obj.location.z = -0.36
parts["label_pouch"].location.y = 0.65
shoot("label", -25, 43, 187, (24, 23, 11), 1.52)

for name, obj in parts.items():
    obj.hide_render = name not in tape | {"floor", "surround", "seat_shoe_button"}
    if name in tape:
        obj.rotation_euler.y = pi
        obj.location = (0.02, -0.67, 0.512)
    elif name == "seat_shoe_button":
        obj.location = (0, 0.36, -0.15 + SIZE.seat_stroke * 0.01)
    elif name in {"floor", "surround"}:
        obj.location = (0, 0.36, -0.15)
shoot("fit", 26, 52, 242, (0, 13, 15), 1.10)

# The mounting plate, snap-in switches, travel stop and key are distinct parts.
for name, obj in parts.items():
    obj.hide_render = not name.startswith(("play_pause", "mx_play_pause_", "bolt_play_pause_"))
    if name == "play_pause_plate":
        obj.location.z = -0.26
    elif name.startswith("mx_play_pause_"):
        obj.location.z = -0.10
    elif name == "play_pause_stop":
        obj.location.z = 0.06
    elif name.startswith("bolt_play_pause_"):
        obj.location.z = 0.24
    elif name == "play_pause":
        obj.location.z = 0.48
shoot("switches", 22, 23, 128, (0, -51.6, 48), 0.83)

# The underside: two strips in their recesses, two moved aside from the screws they cover.
aside = {"grip_mat_1": (-0.3, 0), "grip_mat_3": (0, 0.3)}
for name, obj in parts.items():
    obj.hide_render = name != "tray" and not name.startswith(("bolt_shell", "grip_mat_"))
    obj.rotation_euler.y = pi
    dx, dy = aside.get(name, (0, 0))
    obj.location = (dx, dy, 0.35 + (0.04 if name in aside else 0))
shoot("service", 0, 66, 340, (-10, 10, 36), 1.3)

# Only the assembly belongs in the viewer. glTF uses metres.
bpy.ops.object.select_all(action="DESELECT")
for obj in parts.values():
    obj.select_set(True)
    obj.scale *= 0.1
bpy.ops.export_scene.gltf(
    filepath=str(out / "Sundae.glb"),
    export_format="GLB",
    use_selection=True,
    export_yup=True,
    export_apply=True,
)
