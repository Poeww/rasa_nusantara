
import numpy as np

from core.scene import Mesh, Node


def custom_mesh(vertices, faces, color, name="Mesh", **kwargs):
    return Node(
        name=name,
        mesh=Mesh(vertices, faces, color),
        **kwargs
    )


def box(width, depth, height, color, **kwargs):
    x = width / 2
    y = depth / 2

    vertices = [
        [-x, -y, 0],
        [x, -y, 0],
        [x, y, 0],
        [-x, y, 0],
        [-x, -y, height],
        [x, -y, height],
        [x, y, height],
        [-x, y, height]
    ]

    faces = [
        [0, 3, 2, 1],
        [4, 5, 6, 7],
        [0, 1, 5, 4],
        [1, 2, 6, 5],
        [2, 3, 7, 6],
        [3, 0, 4, 7]
    ]

    kwargs.setdefault("name", "Box")

    return custom_mesh(
        vertices, faces, color, **kwargs
    )


def cylinder(radius, height, color, segments=16, **kwargs):
    angles = np.linspace(
        0, 2 * np.pi,
        segments, endpoint=False
    )

    vertices = [
        [
            radius * np.cos(angle),
            radius * np.sin(angle),
            z
        ]
        for z in [0, height]
        for angle in angles
    ]

    faces = [
        list(range(segments - 1, -1, -1)),
        list(range(segments, 2 * segments))
    ]

    for i in range(segments):
        j = (i + 1) % segments

        faces.append([
            i,
            j,
            j + segments,
            i + segments
        ])

    kwargs.setdefault("name", "Cylinder")

    return custom_mesh(
        vertices, faces, color, **kwargs
    )


def sphere(radius, color, segments=16, rings=10, **kwargs):
    vertices = [[0, 0, radius]]
    faces = []

    for i in range(1, rings):
        phi = np.pi * i / rings

        for j in range(segments):
            theta = 2 * np.pi * j / segments

            vertices.append([
                radius * np.sin(phi) * np.cos(theta),
                radius * np.sin(phi) * np.sin(theta),
                radius * np.cos(phi)
            ])

    bottom = len(vertices)
    vertices.append([0, 0, -radius])

    for j in range(segments):
        current = 1 + j
        next_vertex = 1 + (j + 1) % segments

        faces.append([
            0, current, next_vertex
        ])

    for i in range(rings - 2):
        for j in range(segments):
            a = 1 + i * segments + j
            b = 1 + i * segments + (j + 1) % segments
            c = b + segments
            d = a + segments

            faces.append([a, d, c, b])

    last_ring = 1 + (rings - 2) * segments

    for j in range(segments):
        current = last_ring + j
        next_vertex = last_ring + (j + 1) % segments

        faces.append([
            current, bottom, next_vertex
        ])

    kwargs.setdefault("name", "Sphere")

    return custom_mesh(
        vertices, faces, color, **kwargs
    )


def roof(
    width,
    depth,
    top_width,
    top_depth,
    height,
    color,
    **kwargs
):
    x = width / 2
    y = depth / 2

    tx = top_width / 2
    ty = top_depth / 2

    vertices = [
        [-x, -y, 0],
        [x, -y, 0],
        [x, y, 0],
        [-x, y, 0],
        [-tx, -ty, height],
        [tx, -ty, height],
        [tx, ty, height],
        [-tx, ty, height]
    ]

    faces = [
        [0, 3, 2, 1],
        [4, 5, 6, 7],
        [0, 1, 5, 4],
        [1, 2, 6, 5],
        [2, 3, 7, 6],
        [3, 0, 4, 7]
    ]

    kwargs.setdefault("name", "Roof")

    return custom_mesh(
        vertices, faces, color, **kwargs
    )
