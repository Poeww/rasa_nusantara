
import numpy as np

from matplotlib.colors import to_rgb
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from core.transformations import (
    model_matrix,
    transform_vertices
)


LIGHT_DIRECTION = np.array(
    [-1, -1, 2],
    dtype=float
)

LIGHT_DIRECTION /= np.linalg.norm(
    LIGHT_DIRECTION
)


class Mesh:
    def __init__(self, vertices, faces, color):
        self.vertices = np.asarray(
            vertices,
            dtype=float
        )

        self.faces = faces
        self.color = color
        self.artist = None
        self.emissive = False


    def calculate_colors(self, polygons, brightness):
        base_color = np.array(
            to_rgb(self.color)
        )

        if self.emissive:
            return np.broadcast_to(base_color, (len(polygons), 3)).copy()

        if not polygons:
            return np.empty((0, 3), dtype=float)

        # Faces in one mesh may mix triangles and quads; the first three
        # points provide the face normal without padding ragged arrays.
        polygon_array = np.asarray(
            [polygon[:3] for polygon in polygons],
            dtype=float
        )
        normals = np.cross(
            polygon_array[:, 1] - polygon_array[:, 0],
            polygon_array[:, 2] - polygon_array[:, 0]
        )
        lengths = np.linalg.norm(normals, axis=1)
        normals /= np.maximum(lengths[:, None], 1e-12)
        diffuse = np.clip(normals @ LIGHT_DIRECTION, 0, 1)
        intensity = 0.55 + 0.45 * diffuse

        return np.clip(
            base_color[None, :] * intensity[:, None] * brightness,
            0,
            1
        )


    def get_geometry(self, matrix, brightness=1.0):
        vertices = transform_vertices(
            self.vertices,
            matrix
        )

        polygons = [
            vertices[face]
            for face in self.faces
        ]

        colors = self.calculate_colors(
            polygons,
            brightness
        )

        return polygons, colors


    def draw(self, ax, matrix, brightness=1.0):
        polygons, colors = self.get_geometry(
            matrix,
            brightness
        )

        if self.artist is None:
            self.artist = Poly3DCollection(
                polygons,
                facecolors=colors,
                edgecolors="none",
                zsort="average"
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

        self.scene = None
        self.artist = None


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

        return (
            self.parent.world_matrix
            @ self.matrix
        )


    def set_scene(self, scene):
        self.scene = scene

        for child in self.children:
            child.set_scene(scene)


    def add(self, *children):
        for child in children:
            if child.parent is not None:
                child.parent.children.remove(child)

            child.parent = self
            child.set_scene(self.scene)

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


    def collect_geometry(self, brightness=1.0):
        polygons = []
        colors = []

        if self.mesh is not None:
            mesh_polygons, mesh_colors = (
                self.mesh.get_geometry(
                    self.world_matrix,
                    brightness
                )
            )

            polygons.extend(mesh_polygons)
            colors.extend(mesh_colors)

        for child in self.children:
            child_polygons, child_colors = (
                child.collect_geometry(brightness)
            )

            polygons.extend(child_polygons)
            colors.extend(child_colors)

        return polygons, colors


    def draw(self, ax, brightness=1.0):
        if self.scene is not None:
            self.scene.draw()
            return

        polygons, colors = self.collect_geometry(
            brightness
        )

        if not polygons:
            return

        if self.artist is None:
            self.artist = Poly3DCollection(
                polygons,
                facecolors=colors,
                edgecolors="none",
                zsort="average"
            )

            ax.add_collection3d(self.artist)

        else:
            self.artist.set_verts(polygons)
            self.artist.set_facecolor(colors)


class Scene:
    def __init__(self, ax):
        self.ax = ax
        self.root = Node("Scene")
        self.root.set_scene(self)

        self.brightness = 1.0
        self.artist = None


    def add(self, *objects):
        self.root.add(*objects)


    def find(self, name):
        return self.root.find(name)


    def draw(self):
        polygons, colors = (
            self.root.collect_geometry(
                self.brightness
            )
        )

        if not polygons:
            return

        if self.artist is None:
            self.artist = Poly3DCollection(
                polygons,
                facecolors=colors,
                edgecolors="none",
                zsort="average"
            )

            self.ax.add_collection3d(
                self.artist
            )

        else:
            self.artist.set_verts(polygons)
            self.artist.set_facecolor(colors)


    def set_brightness(self, brightness):
        self.brightness = float(
            np.clip(brightness, 0, 1)
        )

        self.draw()
