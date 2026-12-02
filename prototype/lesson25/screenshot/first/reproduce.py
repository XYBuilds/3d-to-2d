import bpy
import os


OUT_DIR = os.path.dirname(os.path.abspath(__file__))
scene = bpy.context.scene
sphere = bpy.data.objects.get("Sphere")
if sphere is None or sphere.type != "MESH":
    raise RuntimeError("Expected mesh object named 'Sphere'")

# A cloudy, softly faceted violet stone.  All variation is generated in object
# space, so the material remains editable and independent of any image file.
mat = bpy.data.materials.new("Procedural Violet Crystal")
mat.use_nodes = True
mat.surface_render_method = 'DITHERED'
nt = mat.node_tree
nt.nodes.clear()
n = nt.nodes
l = nt.links

out = n.new("ShaderNodeOutputMaterial")
out.location = (760, 40)
bsdf = n.new("ShaderNodeBsdfPrincipled")
bsdf.location = (470, 100)

def set_input(node, name, value):
    socket = node.inputs.get(name)
    if socket is not None:
        socket.default_value = value

set_input(bsdf, "Base Color", (0.47, 0.20, 0.49, 1.0))
set_input(bsdf, "Roughness", 0.38)
set_input(bsdf, "IOR", 1.46)
set_input(bsdf, "Transmission Weight", 0.24)
set_input(bsdf, "Coat Weight", 0.18)
set_input(bsdf, "Coat Roughness", 0.30)

tex = n.new("ShaderNodeTexCoord")
tex.location = (-900, 40)
mapping = n.new("ShaderNodeMapping")
mapping.location = (-710, 40)
mapping.inputs["Scale"].default_value = (1.0, 0.82, 1.12)

# Low-detail 3D noise produces broad inclusions instead of fine marbling.
noise = n.new("ShaderNodeTexNoise")
noise.location = (-470, 150)
noise.noise_dimensions = '3D'
noise.inputs["Scale"].default_value = 1.75
noise.inputs["Detail"].default_value = 1.35
noise.inputs["Roughness"].default_value = 0.48
noise.inputs["Distortion"].default_value = 0.18

ramp = n.new("ShaderNodeValToRGB")
ramp.location = (-170, 190)
cr = ramp.color_ramp
cr.interpolation = 'EASE'
cr.elements.remove(cr.elements[1])
stops = [
    (0.24, (0.34, 0.16, 0.41, 1.0)),
    (0.39, (0.43, 0.20, 0.49, 1.0)),
    (0.53, (0.52, 0.27, 0.57, 1.0)),
    (0.66, (0.60, 0.34, 0.64, 1.0)),
    (0.79, (0.48, 0.23, 0.53, 1.0)),
]
for pos, color in stops:
    e = cr.elements.new(pos)
    e.color = color
cr.elements[0].position = 0.10
cr.elements[0].color = (0.38, 0.17, 0.44, 1.0)

# Broad Voronoi cells add the angular, mineral-like planes visible through
# the body without modifying the supplied sphere mesh.
vor = n.new("ShaderNodeTexVoronoi")
vor.location = (-450, -200)
vor.voronoi_dimensions = '3D'
vor.feature = 'DISTANCE_TO_EDGE'
vor.distance = 'EUCLIDEAN'
vor.inputs["Scale"].default_value = 2.15

bump = n.new("ShaderNodeBump")
bump.location = (190, -90)
bump.inputs["Strength"].default_value = 0.09
bump.inputs["Distance"].default_value = 0.075

absorb = n.new("ShaderNodeVolumeAbsorption")
absorb.location = (470, -160)
absorb.inputs["Color"].default_value = (0.34, 0.07, 0.42, 1.0)
absorb.inputs["Density"].default_value = 0.24

l.new(tex.outputs["Generated"], mapping.inputs["Vector"])
l.new(mapping.outputs["Vector"], noise.inputs["Vector"])
l.new(mapping.outputs["Vector"], vor.inputs["Vector"])
l.new(noise.outputs["Fac"], ramp.inputs["Fac"])
l.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
l.new(vor.outputs["Distance"], bump.inputs["Height"])
l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
l.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
l.new(absorb.outputs["Volume"], out.inputs["Volume"])

sphere.data.materials.clear()
sphere.data.materials.append(mat)

scene.render.filepath = os.path.join(OUT_DIR, "render.png")
scene.render.image_settings.file_format = 'PNG'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR, "asset.blend"))
bpy.ops.render.render(write_still=True)
print("WROTE", os.path.join(OUT_DIR, "asset.blend"))
print("WROTE", scene.render.filepath)
