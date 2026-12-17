#!/usr/bin/env python3
"""Blender headless scene starter (Tier 1 placeholder).

Run:  blender --background --python blender_scene_template.py
Prints/render a deterministic placeholder scene without any AI model.

Replace the placeholder geometry with real content as the project grows.
"""
import sys

try:
    import bpy  # noqa: F401
except Exception:  # Blender not available in this interpreter
    bpy = None

PLACEHOLDER_NAME = "scene_placeholder"
OUT_PATH = "/tmp/scene_placeholder.blend"


def build_placeholder():
    # Start from a clean scene.
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = PLACEHOLDER_NAME

    # A ground plane + a cube stand-in for the subject.
    bpy.ops.mesh.primitive_plane_add(size=10, location=(0, 0, 0))
    bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))

    # A camera looking at the subject.
    bpy.ops.object.camera_add(location=(7, -7, 5), rotation=(1.1, 0, 0.8))
    scene.camera = bpy.context.object

    # A key light.
    bpy.ops.object.light_add(type="SUN", location=(5, 5, 10))

    bpy.ops.wm.save_as_mainfile(filepath=OUT_PATH)
    print(f"[placeholder] saved scene -> {OUT_PATH}")


def main():
    if bpy is None:
        print("ERROR: bpy not available. Run inside Blender: "
              "`blender --background --python blender_scene_template.py`")
        return 1
    build_placeholder()
    return 0


if __name__ == "__main__":
    sys.exit(main())
