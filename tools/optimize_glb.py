import bpy
import os
import sys


def triangle_count(mesh):
    return sum(max(0, len(p.vertices) - 2) for p in mesh.polygons)


def main():
    arguments = sys.argv[sys.argv.index("--") + 1 :]
    source, destination, target_text = arguments
    target_triangles = int(target_text)

    bpy.ops.import_scene.gltf(filepath=source)
    meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    original_triangles = sum(triangle_count(obj.data) for obj in meshes)
    ratio = min(1.0, target_triangles / max(1, original_triangles))

    bpy.context.view_layer.objects.active = None
    for obj in meshes:
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        modifier = obj.modifiers.new("Runtime decimation", "DECIMATE")
        modifier.decimate_type = "COLLAPSE"
        modifier.ratio = ratio
        bpy.ops.object.modifier_apply(modifier=modifier.name)
        obj.select_set(False)

    os.makedirs(os.path.dirname(destination), exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=destination,
        export_format="GLB",
        export_materials="EXPORT",
        export_image_format="AUTO",
        export_animations=True,
    )
    optimized_triangles = sum(triangle_count(obj.data) for obj in meshes)
    print(f"SOURCE={source}; OUTPUT={destination}; TRIANGLES={original_triangles}->{optimized_triangles}")


if __name__ == "__main__":
    main()
