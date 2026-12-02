import bpy
import os


OUT_DIR = os.path.dirname(os.path.abspath(__file__))
scene = bpy.context.scene
sphere = bpy.data.objects.get("Sphere")
if sphere is None or sphere.type != "MESH":
    raise RuntimeError("The original target mesh 'Sphere' is missing or ambiguous")
if len(sphere.data.materials) != 1 or sphere.data.materials[0] is None:
    raise RuntimeError("Sphere no longer has exactly one identifiable material")

mat = sphere.data.materials[0]
nodes = mat.node_tree.nodes
noise_nodes = [n for n in nodes if n.bl_idname == "ShaderNodeTexNoise"]
ramp_nodes = [n for n in nodes if n.bl_idname == "ShaderNodeValToRGB"]
if len(noise_nodes) != 1 or len(ramp_nodes) != 1:
    raise RuntimeError("Expected one procedural Noise Texture and one Color Ramp")

noise = noise_nodes[0]
ramp = ramp_nodes[0].color_ramp

# Keep every existing color value intact. Lowering scale broadens the spatial
# fields; moving only the three dark-side boundaries right increases their
# share of the unchanged palette.
noise.inputs["Scale"].default_value = 1.30
elements = sorted(ramp.elements, key=lambda e: e.position)
if len(elements) != 6:
    raise RuntimeError("Unexpected color-ramp layout in the sealed first asset")
elements[1].position = 0.36
elements[2].position = 0.52
elements[3].position = 0.64

scene.render.filepath = os.path.join(OUT_DIR, "render.png")
scene.render.image_settings.file_format = "PNG"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR, "asset.blend"))
bpy.ops.render.render(write_still=True)
print("Changed Noise Scale: 1.75 -> 1.30")
print("Changed ramp positions: 0.24/0.39/0.53 -> 0.36/0.52/0.64")
print("All ramp colors unchanged")
