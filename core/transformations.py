
import numpy as np


def translation(x=0, y=0, z=0):
    matrix = np.eye(4)
    matrix[:3, 3] = [x, y, z]
    return matrix


def scaling(x=1, y=1, z=1):
    return np.diag([x, y, z, 1.0])


def rotation_x(angle):
    angle = np.radians(angle)
    c, s = np.cos(angle), np.sin(angle)

    return np.array([
        [1, 0, 0, 0],
        [0, c, -s, 0],
        [0, s, c, 0],
        [0, 0, 0, 1]
    ])


def rotation_y(angle):
    angle = np.radians(angle)
    c, s = np.cos(angle), np.sin(angle)

    return np.array([
        [c, 0, s, 0],
        [0, 1, 0, 0],
        [-s, 0, c, 0],
        [0, 0, 0, 1]
    ])


def rotation_z(angle):
    angle = np.radians(angle)
    c, s = np.cos(angle), np.sin(angle)

    return np.array([
        [c, -s, 0, 0],
        [s, c, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])


def model_matrix(
    position=(0, 0, 0),
    rotation=(0, 0, 0),
    scale=(1, 1, 1)
):
    rx, ry, rz = rotation

    return (
        translation(*position)
        @ rotation_z(rz)
        @ rotation_y(ry)
        @ rotation_x(rx)
        @ scaling(*scale)
    )


def transform_vertices(vertices, matrix):
    vertices = np.asarray(vertices, dtype=float)

    homogeneous = np.column_stack([
        vertices,
        np.ones(len(vertices))
    ])

    return (matrix @ homogeneous.T).T[:, :3]


def rotate_around_pivot(pivot, angle, axis="z"):
    rotations = {
        "x": rotation_x,
        "y": rotation_y,
        "z": rotation_z
    }

    pivot = np.asarray(pivot, dtype=float)

    return (
        translation(*pivot)
        @ rotations[axis](angle)
        @ translation(*(-pivot))
    )
