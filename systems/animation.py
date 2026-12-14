import numpy as np

from matplotlib.animation import FuncAnimation
from matplotlib.colors import to_rgb
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from objects.pool import create_water_grid


class WaterAnimation:
    """Animate a separate water collection so static scene geometry is reused."""

    def __init__(self, fig, ax):
        self.fig = fig
        self.ax = ax

        self.X, self.Y, self.height = create_water_grid()
        self.time = 0.0
        self.dt = 0.05
        self.running = True
        self.night = False

        self.faces = self.create_faces()
        self.animation = None
        self.artist = None

        self.create_artist()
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


    def create_artist(self):
        self.artist = Poly3DCollection(
            [],
            facecolors=[],
            edgecolors="#A8F1F5",
            linewidths=0.18,
            alpha=0.96,
            zsort="average",
            antialiased=True
        )

        self.artist.set_zorder(4)
        self.ax.add_collection3d(self.artist)


    def calculate_wave(self):
        return (
            self.height
            + 0.07 * np.sin(2.0 * self.X - 2.0 * self.time)
            + 0.04 * np.cos(2.5 * self.Y - 3.0 * self.time)
        )


    def calculate_colors(self, polygons):
        normals = np.cross(
            polygons[:, 1] - polygons[:, 0],
            polygons[:, 3] - polygons[:, 0]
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

        slope = np.hypot(
            normals[:, 0],
            normals[:, 1]
        )

        height_delta = (
            polygons[:, :, 2].mean(axis=1)
            - self.height
        )

        height_mix = np.clip(
            0.5 + height_delta / 0.22,
            0,
            1
        )

        slope_mix = np.clip(
            slope * 1.5,
            0,
            1
        )

        mix = np.clip(
            0.68 * height_mix + 0.32 * slope_mix,
            0,
            1
        )[:, None]

        dark = np.asarray(to_rgb("#16769D"))
        light = np.asarray(to_rgb("#91E6EF"))

        colors = (
            dark[None, :] * (1 - mix)
            + light[None, :] * mix
        )

        if self.night:
            colors = colors * 0.48 + np.array([0.0, 0.004, 0.012])

        return np.clip(colors, 0, 1)


    def draw(self):
        z = self.calculate_wave()

        vertices = np.column_stack((
            self.X.ravel(),
            self.Y.ravel(),
            z.ravel()
        ))

        polygons = vertices[self.faces]
        self.artist.set_verts(polygons)
        self.artist.set_facecolor(self.calculate_colors(polygons))


    def update(self, frame):
        if self.running:
            self.time += self.dt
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
