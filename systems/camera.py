import numpy as np

from config import CAMERA, AREA_SIZE


class CameraController:
    def __init__(self, ax):
        self.ax = ax
        self.fig = ax.figure

        self.projection = CAMERA["projection"]

        self.reset()

        self.fig.canvas.mpl_connect(
            "scroll_event",
            self.on_scroll
        )


    def reset(self):
        # Keep a little breathing room around the perimeter so fence posts,
        # trees, and corner ornaments stay inside the frame after orbiting.
        half_area = AREA_SIZE / 2 + 3

        self.ax.set_xlim(-half_area, half_area)
        self.ax.set_ylim(-half_area, half_area)
        self.ax.set_zlim(-1, 12)

        self.ax.set_box_aspect((
            half_area * 2,
            half_area * 2,
            13
        ))

        self.ax.view_init(
            elev=CAMERA["elevation"],
            azim=CAMERA["azimuth"],
            roll=0
        )

        self.set_projection(
            CAMERA["projection"]
        )

        self.ax.set_axis_off()

        self.fig.canvas.draw_idle()


    def set_projection(self, projection):
        if projection not in ["ortho", "persp"]:
            raise ValueError(
                "Invalid camera projection"
            )

        self.projection = projection

        self.ax.set_proj_type(projection)

        self.fig.canvas.draw_idle()


    def toggle_projection(self):
        if self.projection == "ortho":
            self.set_projection("persp")
        else:
            self.set_projection("ortho")

        return self.projection


    def orbit(self, elevation=0, azimuth=0):
        new_elevation = np.clip(
            self.ax.elev + elevation,
            -89,
            89
        )

        new_azimuth = (
            self.ax.azim + azimuth
        )

        self.ax.view_init(
            elev=new_elevation,
            azim=new_azimuth,
            roll=self.ax.roll
        )

        self.fig.canvas.draw_idle()


    def zoom(self, factor):
        limits = [
            self.ax.get_xlim3d(),
            self.ax.get_ylim3d(),
            self.ax.get_zlim3d()
        ]

        x_span = abs(
            limits[0][1] - limits[0][0]
        )

        new_span = x_span * factor

        if not 10 <= new_span <= 100:
            return

        new_limits = []

        for lower, upper in limits:
            center = (lower + upper) / 2
            radius = (upper - lower) / 2

            radius *= factor

            new_limits.append((
                center - radius,
                center + radius
            ))

        self.ax.set_xlim3d(*new_limits[0])
        self.ax.set_ylim3d(*new_limits[1])
        self.ax.set_zlim3d(*new_limits[2])

        self.fig.canvas.draw_idle()


    def on_scroll(self, event):
        if event.inaxes != self.ax:
            return

        if event.button == "up":
            self.zoom(0.9)

        elif event.button == "down":
            self.zoom(1.1)
