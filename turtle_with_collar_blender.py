"""
Parametric turtle with collar generator for Blender.

Usage:
  blender --background --python turtle_with_collar_blender.py

After running, export as STL from Blender:
  File -> Export -> STL
"""

import bpy
import math

# -----------------
# Tunable dimensions (millimeters)
# -----------------
SHELL_RADIUS_X = 32
SHELL_RADIUS_Y = 24
SHELL_RADIUS_Z = 16
SHELL_SCALE_Z = 0.85

BODY_RADIUS_X = 22
BODY_RADIUS_Y = 16
BODY_RADIUS_Z = 10

HEAD_RADIUS = 9

LEG_RADIUS = 6
LEG_LENGTH = 12

TAIL_RADIUS_BASE = 4
TAIL_RADIUS_TIP = 1.2
TAIL_LENGTH = 10

COLLAR_INNER_RADIUS = 7.2
COLLAR_OUTER_RADIUS = 10.5
COLLAR_THICKNESS = 3.2
COLLAR_Z = 6.3

SEGMENTS = 48


def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)


def add_uv_sphere(name, location, rx, ry, rz):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=SEGMENTS,
        ring_count=SEGMENTS // 2,
        radius=1,
        location=location,
    )
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (rx, ry, rz)
    return obj


def add_cylinder(name, location, radius, depth, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=SEGMENTS,
        radius=radius,
        depth=depth,
        location=location,
        rotation=rotation,
    )
    obj = bpy.context.active_object
    obj.name = name
    return obj


def add_cone(name, location, r1, r2, depth, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(
        vertices=SEGMENTS,
        radius1=r1,
        radius2=r2,
        depth=depth,
        location=location,
        rotation=rotation,
    )
    obj = bpy.context.active_object
    obj.name = name
    return obj


def apply_boolean(target, cutter, operation='UNION'):
    mod = target.modifiers.new(name=f"bool_{operation.lower()}", type='BOOLEAN')
    mod.operation = operation
    mod.object = cutter
    bpy.context.view_layer.objects.active = target
    bpy.ops.object.modifier_apply(modifier=mod.name)


def join_objects(name, objects):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objects:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.object.join()
    obj = bpy.context.active_object
    obj.name = name
    return obj


def shade_smooth(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.shade_smooth()


def build_turtle():
    # Shell + underbody
    shell = add_uv_sphere("Shell", (0, 0, 14), SHELL_RADIUS_X, SHELL_RADIUS_Y, SHELL_RADIUS_Z)
    shell.scale[2] *= SHELL_SCALE_Z
    body = add_uv_sphere("Body", (0, 0, 6.8), BODY_RADIUS_X, BODY_RADIUS_Y, BODY_RADIUS_Z)

    # Head
    head = add_uv_sphere("Head", (0, SHELL_RADIUS_Y + 8, 7.8), HEAD_RADIUS, HEAD_RADIUS * 0.95, HEAD_RADIUS * 0.9)

    # Legs
    leg_positions = [
        (SHELL_RADIUS_X * 0.62, SHELL_RADIUS_Y * 0.55, 4.8),
        (-SHELL_RADIUS_X * 0.62, SHELL_RADIUS_Y * 0.55, 4.8),
        (SHELL_RADIUS_X * 0.62, -SHELL_RADIUS_Y * 0.55, 4.8),
        (-SHELL_RADIUS_X * 0.62, -SHELL_RADIUS_Y * 0.55, 4.8),
    ]
    legs = []
    for i, (x, y, z) in enumerate(leg_positions):
        leg = add_cylinder(
            f"Leg_{i}",
            (x, y, z),
            LEG_RADIUS,
            LEG_LENGTH,
            rotation=(math.radians(90), 0, 0),
        )
        leg.scale = (1, 0.9, 0.85)
        legs.append(leg)

    # Tail
    tail = add_cone(
        "Tail",
        (0, -SHELL_RADIUS_Y - 5, 7),
        TAIL_RADIUS_BASE,
        TAIL_RADIUS_TIP,
        TAIL_LENGTH,
        rotation=(math.radians(90), 0, 0),
    )

    # Collar (ring)
    collar_outer = add_cylinder(
        "CollarOuter",
        (0, SHELL_RADIUS_Y + 3.2, COLLAR_Z),
        COLLAR_OUTER_RADIUS,
        COLLAR_THICKNESS,
        rotation=(math.radians(90), 0, 0),
    )
    collar_inner = add_cylinder(
        "CollarInner",
        (0, SHELL_RADIUS_Y + 3.2, COLLAR_Z),
        COLLAR_INNER_RADIUS,
        COLLAR_THICKNESS + 0.8,
        rotation=(math.radians(90), 0, 0),
    )
    apply_boolean(collar_outer, collar_inner, operation='DIFFERENCE')

    # Merge all turtle parts
    turtle = join_objects("TurtleWithCollar", [shell, body, head, *legs, tail, collar_outer])

    # Slight base flattening for easier printing
    base_cutter = add_cylinder("BaseCutter", (0, 0, -2), 120, 8)
    apply_boolean(turtle, base_cutter, operation='DIFFERENCE')

    # Cleanup cutter mesh
    bpy.data.objects.remove(base_cutter, do_unlink=True)

    shade_smooth(turtle)

    # Apply transforms and ensure metric scene units
    bpy.context.scene.unit_settings.system = 'METRIC'
    bpy.context.scene.unit_settings.scale_length = 0.001  # millimeters
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

    return turtle


def main():
    clear_scene()
    turtle = build_turtle()
    print(f"Created object: {turtle.name}")


if __name__ == "__main__":
    main()
