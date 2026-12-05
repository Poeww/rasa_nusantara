
import numpy as np

from matplotlib.animation import FuncAnimation
from matplotlib.colors import to_rgb

from config import COLORS as C
from objects.pool import create_water_grid


class WaterAnimation:
    def __init__(self, fig, ax):
        self.fig = fig
        self.ax = ax

        self.X, self.Y, self.height = create_water_grid()

        self.time = 0.0
        self.dt = 0.1
        self.period = 10.0

        self.running = True
        self.night = False

        self.faces = self.create_faces()

        self.animation = None
        self.artist = None

        self.original_set_verts = None
        self.original_set_facecolor = None

        self.static_polygons = []
        self.static_colors = []

        self.connect_scene()
        self.draw()


    def connect_scene(self):
        if not self.ax.collections:
            raise RuntimeError(
                "Draw the scene before creating water animation."
            )

        self.artist = self.ax.collections[0]

        self.original_set_verts = self.artist.set_verts

        self.original_set_facecolor = (
            self.artist.set_facecolor
        )

        self.static_polygons = [
            np.asarray(polygon, dtype=float).copy()
            for polygon in self.artist._vec[:3].T[
                self.artist._segslices[0]
            ][None, :]
        ]

        self.static_polygons = [
            self.artist._vec[:3, segment].T.copy()
            for segment in self.artist._segslices
        ]

        self.static_colors = np.asarray(
            self.artist._facecolor3d
        ).copy()

        self.artist.set_verts = (
            self.update_static_vertices
        )

        self.artist.set_facecolor = (
            self.update_static_colors
        )


    def update_static_vertices(
        self, polygons, closed=True
    ):
        self.static_polygons = [
            np.asarray(polygon, dtype=float)
            for polygon in polygons
        ]


    def update_static_colors(self, colors):
        self.static_colors = np.asarray(
            colors,
            dtype=float
        )

        self.draw()


    def create_faces(self):
        rows, cols = self.X.shape

        faces = []

        for row in range(rows - 1):
            for col in range(cols - 1):
                a = row * cols + col
                b = a + 1
                c = a + cols + 1
                d = a + cols

                faces.append([a, b, c, d])

        return np.array(faces)


    def calculate_wave(self):
        phase = (
            2 * np.pi * self.time / self.period
        )

        wave_x = 0.035 * np.sin(
            2.0 * self.X - 4 * phase
        )

        wave_y = 0.025 * np.cos(
            2.2 * self.Y - 3 * phase
        )

        return self.height + wave_x + wave_y


    def calculate_colors(self, polygons):
        base_color = np.array(
            to_rgb(C["water"])
        )

        normals = np.cross(
            polygons[:, 1] - polygons[:, 0],
            polygons[:, 2] - polygons[:, 0]
        )

        lengths = np.linalg.norm(
            normals,
            axis=1,
            keepdims=True
        )

        normals = normals / np.maximum(
            lengths,
            1e-8
        )

        light = np.array(
            [-1.0, -1.0, 2.0]
        )

        light /= np.linalg.norm(light)

        diffuse = np.clip(
            normals @ light,
            0,
            1
        )

        intensity = 0.55 + 0.45 * diffuse

        brightness = 0.45 if self.night else 1.0

        colors = (
            base_color[None, :]
            * intensity[:, None]
            * brightness
        )

        return np.clip(colors, 0, 1)


    def to_rgba(self, colors):
        colors = np.asarray(
            colors,
            dtype=float
        )

        if colors.shape[1] == 3:
            alpha = np.ones(
                (len(colors), 1)
            )

            colors = np.hstack(
                (colors, alpha)
            )

        return colors


    def draw(self):
        Z = self.calculate_wave()

        vertices = np.column_stack((
            self.X.ravel(),
            self.Y.ravel(),
            Z.ravel()
        ))

        water_polygons = vertices[self.faces]

        water_colors = self.calculate_colors(
            water_polygons
        )

        all_polygons = (
            self.static_polygons
            + list(water_polygons)
        )

        all_colors = np.vstack((
            self.to_rgba(self.static_colors),
            self.to_rgba(water_colors)
        ))

        self.original_set_verts(
            all_polygons
        )

        self.original_set_facecolor(
            all_colors
        )


    def update(self, frame):
        if self.running:
            self.time = (
                self.time + self.dt
            ) % self.period

            self.draw()

        return (self.artist,)


    def start(self):
        if self.animation is None:
            self.animation = FuncAnimation(
                self.fig,
                self.update,
                interval=int(self.dt * 1000),
                blit=False,
                cache_frame_data=False
            )

        return self.animation


    def pause(self):
        self.running = False


    def resume(self):
        self.running = True


    def toggle(self):
        self.running = not self.running

        return self.running


    def set_night(self, enabled):
        self.night = bool(enabled)

        self.draw()

        self.fig.canvas.draw_idle()
