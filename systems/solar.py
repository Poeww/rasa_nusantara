
import numpy as np

from config import COLORS as C, POSITIONS

from core.scene import Node
from core.primitives import box, cylinder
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
            0.95, 0.06, 0.45,
            C["solar"],
            position=(0, -0.53, 1.3)
        )
    )

    for x, color in [
        (-0.3, "#4EAD69"),
        (0, "#E8B45B"),
        (0.3, "#D65C4F")
    ]:
        controller.add(
            cylinder(
                0.075, 0.05,
                color,
                position=(x, -0.55, 1.05),
                rotation=(90, 0, 0)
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
            2.0, 1.5, 0.2,
            C["stone"]
        ),
        box(
            1.7, 1.2, 1.2,
            C["black"],
            position=(0, 0, 0.2)
        ),
        box(
            1.8, 1.3, 0.12,
            C["metal"],
            position=(0, 0, 1.4)
        ),
        cylinder(
            0.12, 0.15,
            "#C94F43",
            position=(-0.5, 0, 1.52)
        ),
        cylinder(
            0.12, 0.15,
            C["black"],
            position=(0.5, 0, 1.52)
        ),
        box(
            1.1, 0.05, 0.4,
            C["cream"],
            position=(0, -0.63, 0.6)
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

        self.update_energy_paths()
        self.create_glows()


    def get_panel_position(self):
        panel = self.cafe.find("Panel Mount")

        point = transform_vertices(
            [[0, 0, 0.2]],
            panel.world_matrix
        )

        return point[0]


    def add_energy_line(self, points):
        points = np.asarray(
            points,
            dtype=float
        )

        line, = self.ax.plot(
            points[:, 0],
            points[:, 1],
            points[:, 2],
            color="#E8B45B",
            linestyle="--",
            linewidth=1.6,
            alpha=0.9
        )

        line.set_visible(self.show_energy)

        self.lines.append(line)


    def update_energy_paths(self):
        for line in self.lines:
            line.remove()

        self.lines.clear()

        panel = self.get_panel_position()

        cx, cy, cz = POSITIONS["controller"]
        bx, by, bz = POSITIONS["battery"]

        controller = (cx, cy, cz + 2.1)
        battery = (bx, by, bz + 1.7)

        self.add_energy_line([
            panel,
            (panel[0], panel[1], panel[2] + 0.5),
            (cx, cy, panel[2] + 0.5),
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
                (bx, by, 0.15),
                (bx, ly, 0.15),
                (lx, ly, 0.15),
                (lx, ly, lz + 3.6)
            ])


    def create_glows(self):
        theta = np.linspace(
            0,
            2 * np.pi,
            48
        )

        for lamp in self.lamps:
            x, y, z = lamp.position

            for radius, alpha in [
                (2.2, 0.10),
                (1.5, 0.15),
                (0.8, 0.25)
            ]:
                X = x + radius * np.cos(theta)
                Y = y + radius * np.sin(theta)
                Z = np.full_like(theta, z + 0.12)

                glow, = self.ax.plot(
                    X,
                    Y,
                    Z,
                    color=C["lamp_on"],
                    linewidth=6,
                    alpha=alpha
                )

                glow.set_visible(False)

                self.glows.append(glow)


    def set_night(self, enabled):
        self.night = bool(enabled)

        for lamp in self.lamps:
            lamp.set_power(self.night)

        if self.night:
            background = C["night"]
            brightness = 0.45
        else:
            background = C["background"]
            brightness = 1.0

        self.fig.set_facecolor(background)
        self.ax.set_facecolor(background)

        self.scene.set_brightness(brightness)

        self.water.set_night(self.night)

        for glow in self.glows:
            glow.set_visible(self.night)

        for line in self.lines:
            line.set_color(
                C["lamp_on"]
                if self.night
                else "#E8B45B"
            )

        self.fig.canvas.draw_idle()


    def toggle_day_night(self):
        self.set_night(not self.night)

        return self.night


    def toggle_energy_paths(self):
        self.show_energy = not self.show_energy

        for line in self.lines:
            line.set_visible(self.show_energy)

        self.fig.canvas.draw_idle()

        return self.show_energy


    def count_active_lamps(self):
        return sum(
            lamp.is_on
            for lamp in self.lamps
        )
