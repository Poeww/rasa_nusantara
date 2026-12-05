
import numpy as np

from matplotlib.colors import to_rgb
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from core.transformations import (
    model_matrix,
    transform_vertices
)


LIGHT_DIRECTION = np.array([-1, -1, 2], dtype=float)
LIGHT_DIRECTION /= np.linalg.norm(LIGHT_DIRECTION)


class Mesh:
    def __init__(self, vertices, faces, color):
        self.vertices = np.asarray(vertices, dtype=float)
        self.faces = faces
        self.color = color
        self.artist = None
        self.emissive = False

    def calculate_colors(self, polygons, brightness):
        base_color = np.array(to_rgb(self.color))

        if self.emissive:
            return [base_color] * len(polygons)

        colors = []

        for polygon in polygons:
            normal = np.cross(
                polygon[1] - polygon[0],
                polygon[2] - polygon[0]
            )

            length = np.linalg.norm(normal)

            if length > 0:
                normal /= length

            diffuse = max(
                np.dot(normal, LIGHT_DIRECTION), 0
            )

            intensity = 0.55 + 0.45 * diffuse

            color = np.clip(
                base_color * intensity * brightness,
                0, 1
            )

            colors.append(color)

        return colors

    def draw(self, ax, matrix, brightness=1.0):
        vertices = transform_vertices(
            self.vertices, matrix
        )

        polygons = [
            vertices[face] for face in self.faces
        ]

        colors = self.calculate_colors(
            polygons, brightness
        )

        if self.artist is None:
            self.artist = Poly3DCollection(
                polygons,
                facecolors=colors,
                edgecolors="none"
            )

            ax.add_collection3d(self.artist)

        else:
            self.artist.set_verts(polygons)
            self.artist.set_facecolor(colors)


class Node:
    def __init__(
        self,
        name,
        position=(0, 0, 0),
        rotation=(0, 0, 0),
        scale=(1, 1, 1),
        mesh=None
    ):
        self.name = name
        self.position = position
        self.rotation = rotation
        self.scale = scale
        self.mesh = mesh
        self.parent = None
        self.children = []

    @property
    def matrix(self):
        return model_matrix(
            self.position,
            self.rotation,
            self.scale
        )

    @property
    def world_matrix(self):
        if self.parent is None:
            return self.matrix

        return self.parent.world_matrix @ self.matrix

    def add(self, *children):
        for child in children:
            if child.parent is not None:
                child.parent.children.remove(child)

            child.parent = self
            self.children.append(child)

        return self

    def find(self, name):
        if self.name == name:
            return self

        for child in self.children:
            result = child.find(name)

            if result is not None:
                return result

        return None

    def draw(self, ax, brightness=1.0):
        if self.mesh is not None:
            self.mesh.draw(
                ax,
                self.world_matrix,
                brightness
            )

        for child in self.children:
            child.draw(ax, brightness)


class Scene:
    def __init__(self, ax):
        self.ax = ax
        self.root = Node("Scene")
        self.brightness = 1.0

    def add(self, *objects):
        self.root.add(*objects)

    def find(self, name):
        return self.root.find(name)

    def draw(self):
        self.root.draw(
            self.ax,
            self.brightness
        )

    def set_brightness(self, brightness):
        self.brightness = float(
            np.clip(brightness, 0, 1)
        )

        self.draw()
