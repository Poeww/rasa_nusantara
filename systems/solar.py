
import numpy as np

from config import COLORS as C, POSITIONS

from core.scene import Node
from core.primitives import box
from core.transformations import transform_vertices


def create_controller():
    controller = Node(
        "Solar Controller",
        position=POSITIONS["controller"]
    )

    controller.add(
        box(
            1.8, 1.4, 0.2,
            C["stone"]
        ),
        box(
            1.4, 1.0, 1.8,
            C["metal"],
            position=(0, 0, 0.2)
        ),
        box(
            1.0, 0.08, 0.55,
            C["solar"],
            position=(0, -0.54, 1.25)
        )
    )

    for x, color in [
        (-0.3, "#68D391"),
        (0, "#FFDA82"),
        (0.3, "#E76F51")
    ]:
        controller.add(
            box(
                0.15, 0.08, 0.15,
                color,
                position=(x, -0.54, 0.9)
            )
        )

    return controller


def create_battery():
    battery = Node(
        "Solar Battery",
        position=POSITIONS["battery"]
    )

    battery.add(
        box(
            2.0, 1.6, 0.2,
            C["stone"]
        ),
        box(
            1.6, 1.2, 1.3,
            C["black"],
            position=(0, 0, 0.2)
        ),
        box(
            1.7, 1.3, 0.15,
            C["metal"],
            position=(0, 0, 1.5)
        ),
        box(
            0.25, 0.25, 0.15,
            "#D9534F",
            position=(-0.5, 0, 1.65)
        ),
        box(
            0.25, 0.25, 0.15,
            "#333333",
            position=(0.5, 0, 1.65)
        )
    )

    return battery


def create_energy_station():
    station = Node("Energy Station")

    station.add(
        create_controller(),
        create_battery()
    )

    return station


class SolarSystem:
    def __init__(self, scene, cafe, lamps, water):
        self.scene = scene
        self.ax = scene.ax
        self.fig = self.ax.figure

        self.cafe = cafe
        self.lamps = lamps
        self.water = water

        self.night = False
        self.show_energy = True

        self.lines = []
        self.glows = []

        self.ax.computed_zorder = False

        if self.scene.artist is not None:
            self.scene.artist.set_zorder(2)

        self.update_energy_paths()
        self.create_glows()


    def get_panel_position(self):
        mount = self.cafe.find("Panel Mount")

        point = transform_vertices(
            [[0, 0, 0.25]],
            mount.world_matrix
        )[0]

        return tuple(point)


    def get_controller_position(self):
        x, y, z = POSITIONS["controller"]

        return (x, y, z + 2.15)


    def get_battery_position(self):
        x, y, z = POSITIONS["battery"]

        return (x, y, z + 1.9)


    def add_energy_line(self, points):
        points = np.asarray(points)

        color = (
            C["lamp_on"]
            if self.night
            else "#D69E32"
        )

        line, = self.ax.plot(
            points[:, 0],
            points[:, 1],
            points[:, 2],
            color=color,
            linewidth=1.8,
            linestyle="--",
            alpha=0.95,
            zorder=8
        )

        line.set_visible(self.show_energy)

        self.lines.append(line)


    def update_energy_paths(self):
        for line in self.lines:
            line.remove()

        self.lines.clear()

        panel = self.get_panel_position()
        controller = self.get_controller_position()
        battery = self.get_battery_position()

        px, py, pz = panel
        cx, cy, cz = controller
        bx, by, bz = battery

        self.add_energy_line([
            panel,
            (cx, py, pz),
            (cx, cy, pz),
            controller
        ])

        self.add_energy_line([
            controller,
            (cx, cy, 2.5),
            (bx, by, 2.5),
            battery
        ])

        for lamp in self.lamps:
            lx, ly, lz = lamp.position

            self.add_energy_line([
                battery,
                (bx, by, 0.12),
                (lx, by, 0.12),
                (lx, ly, 0.12),
                (lx, ly, lz + 3.6)
            ])


    def create_glows(self):
        for lamp in self.lamps:
            x, y, z = lamp.position

            glow = self.ax.scatter(
                [x],
                [y],
                [z + 3.6],
                s=650,
                color=C["lamp_on"],
                alpha=0.12,
                edgecolors="none",
                depthshade=False,
                zorder=6
            )

            inner_glow = self.ax.scatter(
                [x],
                [y],
                [z + 3.6],
                s=180,
                color="#FFE8A3",
                alpha=0.22,
                edgecolors="none",
                depthshade=False,
                zorder=7
            )

            glow.set_visible(False)
            inner_glow.set_visible(False)

            self.glows.extend([
                glow,
                inner_glow
            ])


    def apply_ground_light(self):
        polygons, colors = (
            self.scene.root.collect_geometry(
                self.scene.brightness
            )
        )

        colors = np.asarray(
            colors,
            dtype=float
        )

        if self.night:
            centers = np.array([
                np.mean(polygon, axis=0)
                for polygon in polygons
            ])

            light_color = np.array([
                1.0, 0.78, 0.35
            ])

            illumination = np.zeros(
                len(centers)
            )

            for lamp in self.lamps:
                x, y, z = lamp.position

                distance = np.sqrt(
                    (centers[:, 0] - x) ** 2
                    + (centers[:, 1] - y) ** 2
                    + (centers[:, 2] - 1.5) ** 2
                )

                strength = (
                    0.45
                    * np.exp(
                        -(distance / 2.8) ** 2
                    )
                )

                illumination += strength

            colors = np.clip(
                colors
                + illumination[:, None]
                * light_color,
                0,
                1
            )

        self.scene.artist.set_verts(polygons)
        self.scene.artist.set_facecolor(colors)


    def set_night(self, enabled):
        self.night = bool(enabled)

        background = (
            C["night"]
            if self.night
            else C["background"]
        )

        self.fig.set_facecolor(background)
        self.ax.set_facecolor(background)

        for lamp in self.lamps:
            lamp.set_power(self.night)

        self.scene.brightness = (
            0.42 if self.night else 1.0
        )

        self.apply_ground_light()

        self.water.set_night(self.night)

        for glow in self.glows:
            glow.set_visible(self.night)

        self.update_energy_paths()

        self.fig.canvas.draw_idle()


    def toggle_day_night(self):
        self.set_night(not self.night)


    def toggle_energy_paths(self):
        self.show_energy = not self.show_energy

        for line in self.lines:
            line.set_visible(self.show_energy)

        self.fig.canvas.draw_idle()


    def count_active_lamps(self):
        return sum(
            lamp.is_on
            for lamp in self.lamps
        )
