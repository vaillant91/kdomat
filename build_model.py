import trimesh
import numpy as np
from pathlib import Path

OUT = Path(__file__).parent / 'assets' / 'licorne-magique.glb'
scene = trimesh.Scene()

# Pastel palette for a small, friendly 3D unicorn.
COLORS = {
    'body': (245, 224, 255, 255),
    'white': (255, 250, 255, 255),
    'pink': (255, 166, 211, 255),
    'pink_dark': (232, 104, 173, 255),
    'lavender': (177, 139, 255, 255),
    'lavender_dark': (133, 102, 220, 255),
    'mint': (145, 231, 211, 255),
    'gold': (255, 207, 89, 255),
    'black': (54, 43, 74, 255),
    'cloud': (255, 255, 255, 255),
    'cheek': (255, 139, 183, 255),
}

def mat(color):
    return trimesh.visual.material.PBRMaterial(
        name='pastel', baseColorFactor=list(color), metallicFactor=0.0,
        roughnessFactor=0.72
    )

def add_mesh(mesh, name, color):
    mesh.visual = trimesh.visual.TextureVisuals(
        material=mat(COLORS[color] if isinstance(color, str) else color)
    )
    scene.add_geometry(mesh, node_name=name, geom_name=name)
    return mesh

def ellipsoid(name, center, radii, color, subdivisions=1):
    mesh = trimesh.creation.icosphere(subdivisions=subdivisions, radius=1.0)
    mesh.apply_scale(radii)
    mesh.apply_translation(center)
    return add_mesh(mesh, name, color)

def cylinder_between(name, a, b, radius, color, sections=24):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    vector = b - a
    length = np.linalg.norm(vector)
    mesh = trimesh.creation.cylinder(radius=radius, height=length, sections=sections)
    direction = vector / length
    quaternion = trimesh.geometry.align_vectors([0, 0, 1], direction)
    mesh.apply_transform(trimesh.transformations.quaternion_matrix(quaternion))
    mesh.apply_translation((a + b) / 2)
    return add_mesh(mesh, name, color)

def cone_y(name, center, radius, height, color, tilt_x=0.0, tilt_z=0.0):
    mesh = trimesh.creation.cone(radius=radius, height=height, sections=16)
    mesh.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))
    if tilt_x:
        mesh.apply_transform(trimesh.transformations.rotation_matrix(tilt_x, [1, 0, 0], point=center))
    if tilt_z:
        mesh.apply_transform(trimesh.transformations.rotation_matrix(tilt_z, [0, 0, 1], point=center))
    mesh.apply_translation(center)
    return add_mesh(mesh, name, color)

# Cloud pedestal
ellipsoid('cloud_center', (0, 0.12, 0), (0.62, 0.17, 0.42), 'cloud')
ellipsoid('cloud_left', (-0.38, 0.13, 0.02), (0.30, 0.17, 0.30), 'cloud')
ellipsoid('cloud_right', (0.38, 0.13, 0.00), (0.30, 0.17, 0.30), 'cloud')
ellipsoid('cloud_front', (0.02, 0.12, 0.29), (0.34, 0.15, 0.25), 'white')

# Four short legs and little hooves
for x, side in [(-0.29, 'left'), (0.29, 'right')]:
    for z, part in [(-0.30, 'back'), (0.34, 'front')]:
        ellipsoid(f'{side}_{part}_leg', (x, 0.48, z), (0.115, 0.36, 0.12), 'white')
        ellipsoid(f'{side}_{part}_hoof', (x, 0.25, z + 0.015), (0.125, 0.105, 0.13), 'lavender')

# Body, neck and head
ellipsoid('body', (0, 0.93, -0.02), (0.48, 0.42, 0.63), 'body')
ellipsoid('chest', (0, 1.13, 0.39), (0.31, 0.40, 0.32), 'white')
ellipsoid('neck', (0, 1.43, 0.39), (0.27, 0.40, 0.27), 'body')
ellipsoid('head', (0, 1.77, 0.48), (0.39, 0.39, 0.38), 'white')
ellipsoid('muzzle', (0, 1.60, 0.79), (0.27, 0.19, 0.21), 'pink')
ellipsoid('nose', (0, 1.63, 0.965), (0.10, 0.055, 0.025), 'pink_dark')

# Eyes with tiny highlights and rosy cheeks
for x, side in [(-0.19, 'left'), (0.19, 'right')]:
    ellipsoid(f'{side}_eye', (x, 1.82, 0.805), (0.055, 0.075, 0.035), 'black', 1)
    ellipsoid(f'{side}_eye_glint', (x - 0.014, 1.85, 0.837), (0.017, 0.022, 0.012), 'white', 1)
    ellipsoid(f'{side}_cheek', (x * 1.35, 1.65, 0.82), (0.075, 0.045, 0.025), 'cheek', 1)

# Ears
for x, side, tilt in [(-0.23, 'left', -0.22), (0.23, 'right', 0.22)]:
    ellipsoid(f'{side}_ear_base', (x, 2.08, 0.42), (0.12, 0.22, 0.105), 'white')
    cone_y(f'{side}_ear_tip', (x, 2.19, 0.42), 0.105, 0.30, 'pink', tilt_z=tilt)
    ellipsoid(f'{side}_ear_inner', (x, 2.10, 0.515), (0.055, 0.13, 0.025), 'pink', 1)

# Golden horn
cone_y('golden_horn', (0, 2.20, 0.52), 0.105, 0.43, 'gold', tilt_x=0.10)
ellipsoid('horn_base', (0, 2.02, 0.53), (0.13, 0.055, 0.12), 'gold', 1)

# Flowing pastel mane
for i, (x, y, z, size, color) in enumerate([
    (-0.20, 2.02, 0.70, 0.15, 'pink'),
    (-0.09, 2.06, 0.73, 0.14, 'lavender'),
    (0.05, 2.05, 0.72, 0.15, 'mint'),
    (0.19, 2.01, 0.66, 0.14, 'pink'),
    (-0.22, 1.78, 0.78, 0.13, 'lavender'),
    (-0.27, 1.55, 0.54, 0.16, 'pink'),
    (-0.29, 1.34, 0.35, 0.16, 'mint'),
    (-0.31, 1.14, 0.20, 0.15, 'lavender'),
]):
    ellipsoid(f'mane_tuft_{i}', (x, y, z), (size, size * 1.12, size * 0.9), color)

# Curly tail
for i, (x, y, z, color) in enumerate([
    (0.12, 1.23, -0.59, 'pink'),
    (0.25, 1.14, -0.73, 'lavender'),
    (0.31, 1.02, -0.85, 'mint'),
    (0.22, 0.93, -0.91, 'pink'),
]):
    ellipsoid(f'tail_curl_{i}', (x, y, z), (0.16, 0.16, 0.19), color)

# Tiny golden decorations on the flank
for i, (x, y, z) in enumerate([
    (-0.37, 1.08, -0.15), (-0.39, 0.87, 0.05), (0.37, 1.02, -0.18)
]):
    ellipsoid(f'star_sparkle_{i}', (x, y, z), (0.045, 0.045, 0.045), 'gold', 1)

# Toy-sized scale and ground the cloud
scene.apply_scale(0.52)
scene.apply_translation((0, -0.055, 0))
OUT.parent.mkdir(parents=True, exist_ok=True)
scene.export(OUT, file_type='glb')
print(f'Wrote {OUT} ({OUT.stat().st_size} bytes)')
