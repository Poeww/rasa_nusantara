
import matplotlib.pyplot as plt

from matplotlib.widgets import Button

from config import TITLE, SUBTITLE, COLORS as C

from core.scene import Scene
from core.transformations import (
    rotate_around_pivot,
    transform_vertices
)

from objects.environment import create_environment
from objects.cafe import create_cafe
from objects.pool import create_pool
from objects.karaoke import create_karaoke
from objects.cinema import create_cinema
from objects.vegetation import create_vegetation
from objects.lamp import create_lamps
from objects.culinary import create_culinary

from systems.camera import CameraController
from systems.animation import WaterAnimation
from systems.solar import SolarSystem, create_energy_station


class Application:
    def __init__(self):
        self.configure_keymaps()

        self.fig = plt.figure(
            figsize=(14, 9),
            facecolor=C["background"]
        )

        self.ax = self.fig.add_axes(
            [0.02, 0.16, 0.96, 0.74],
            projection="3d"
        )

        self.ax.set_facecolor(C["background"])

        self.fig.canvas.manager.set_window_title(
            TITLE
        )

        self.scene = Scene(self.ax)

        self.buttons = {}
        self.labels = []

        self.transformed = False

        self.build_scene()

        self.camera = CameraController(self.ax)

        self.scene.draw()

        self.water = WaterAnimation(
            self.fig,
            self.ax
        )

        self.solar = SolarSystem(
            self.scene,
            self.cafe,
            self.lamps,
            self.water
        )

        self.create_labels()
        self.create_interface()
        self.update_interface()

        self.fig.canvas.mpl_connect(
            "key_press_event",
            self.on_key_press
        )


    def configure_keymaps(self):
        custom_keys = {
            "n", "o", "p", "e",
            "t", "r", " "
        }

        for key in plt.rcParams:
            if key.startswith("keymap."):
                plt.rcParams[key] = [
                    value
                    for value in plt.rcParams[key]
                    if value not in custom_keys
                ]


    def build_scene(self):
        self.environment = create_environment()
        self.cafe = create_cafe()
        self.pool = create_pool()
        self.karaoke = create_karaoke()
        self.cinema = create_cinema()
        self.vegetation = create_vegetation()
        self.lamps = create_lamps()
        self.culinary = create_culinary()
        self.energy_station = create_energy_station()

        self.scene.add(
            self.environment,
            self.cafe,
            self.pool,
            self.karaoke,
            self.cinema,
            self.vegetation,
            self.culinary,
            self.energy_station,
            *self.lamps
        )

        self.original_cafe_position = tuple(
            self.cafe.position
        )

        self.original_cafe_rotation = tuple(
            self.cafe.rotation
        )

        self.original_tree_scales = [
            tuple(tree.scale)
            for tree in self.vegetation.children
        ]


    def add_label(self, x, y, z, text, size=8):
        label = self.ax.text(
            x, y, z,
            text,
            fontsize=size,
            fontweight="bold",
            color=C["dark_wood"],
            ha="center",
            va="center"
        )

        self.labels.append(label)

        return label


    def create_labels(self):
        self.cafe_label = self.add_label(
            0, 0, 8.5,
            "SOLAR CAFE",
            size=10
        )

        self.add_label(
            -12, 13, 2.8,
            "TIRTA POOL"
        )

        self.add_label(
            12, 13, 7.5,
            "KARAOKE PAVILION"
        )

        self.add_label(
            12, -9.8, 6.7,
            "OUTDOOR CINEMA"
        )

        self.add_label(
            8, 2, 2.7,
            "Controller",
            size=7
        )

        self.add_label(
            8, -1, 2.3,
            "Battery",
            size=7
        )

        self.add_label(
            -17, -14.7, 2.72,
            "GUDEG",
            size=7
        )

        self.add_label(
            -12, -14.7, 2.72,
            "SATE",
            size=7
        )

        self.add_label(
            -7, -14.7, 2.72,
            "JAMU",
            size=7
        )

        self.add_label(
            -12, -13, 4.8,
            "PASAR RASA NUSANTARA"
        )


    def create_interface(self):
        self.title_text = self.fig.text(
            0.5, 0.955,
            TITLE,
            ha="center",
            fontsize=24,
            fontweight="bold",
            color=C["dark_wood"]
        )

        self.subtitle_text = self.fig.text(
            0.5, 0.925,
            SUBTITLE,
            ha="center",
            fontsize=11,
            color=C["dark_wood"]
        )

        self.status_text = self.fig.text(
            0.5, 0.885,
            "",
            ha="center",
            fontsize=10,
            fontweight="bold"
        )

        self.help_text = self.fig.text(
            0.5, 0.025,
            "Drag: Orbit | Scroll: Zoom | "
            "N: Day/Night | Space: Pause/Resume | "
            "O/P: Projection | E: Energy | "
            "T: Transform | R: Reset Camera",
            ha="center",
            fontsize=8
        )

        button_specs = [
            ("night", "Night Mode", self.toggle_night),
            ("animation", "Pause Water", self.toggle_animation),
            ("projection", "Perspective", self.toggle_projection),
            ("energy", "Hide Energy", self.toggle_energy),
            ("transform", "Transform", self.toggle_transform),
            ("reset", "Reset Camera", self.reset_camera)
        ]

        for index, spec in enumerate(button_specs):
            key, text, callback = spec

            button_ax = self.fig.add_axes([
                0.065 + index * 0.147,
                0.075,
                0.135,
                0.045
            ])

            button = Button(
                button_ax,
                text,
                color="#D9C8AC",
                hovercolor="#E8D8BB"
            )

            button.label.set_fontsize(9)
            button.label.set_fontweight("bold")

            button.on_clicked(callback)

            self.buttons[key] = button


    def update_interface(self):
        night = self.solar.night

        mode = "NIGHT" if night else "DAY"

        projection = (
            "ORTHOGRAPHIC"
            if self.camera.projection == "ortho"
            else "PERSPECTIVE"
        )

        water_state = (
            "RUNNING"
            if self.water.running
            else "PAUSED"
        )

        lamp_count = self.solar.count_active_lamps()

        transform_state = (
            "ON" if self.transformed else "OFF"
        )

        self.status_text.set_text(
            f"MODE: {mode}  |  "
            f"LAMPS: {lamp_count}/4  |  "
            f"CAMERA: {projection}  |  "
            f"WATER: {water_state}  |  "
            f"TRANSFORM: {transform_state}"
        )

        text_color = (
            C["cream"]
            if night
            else C["dark_wood"]
        )

        for text in [
            self.title_text,
            self.subtitle_text,
            self.status_text,
            self.help_text,
            *self.labels
        ]:
            text.set_color(text_color)

        self.buttons["night"].label.set_text(
            "Day Mode" if night else "Night Mode"
        )

        self.buttons["animation"].label.set_text(
            "Pause Water"
            if self.water.running
            else "Resume Water"
        )

        self.buttons["projection"].label.set_text(
            "Perspective"
            if self.camera.projection == "ortho"
            else "Orthographic"
        )

        self.buttons["energy"].label.set_text(
            "Hide Energy"
            if self.solar.show_energy
            else "Show Energy"
        )

        self.buttons["transform"].label.set_text(
            "Undo Transform"
            if self.transformed
            else "Transform"
        )

        self.fig.canvas.draw_idle()


    def toggle_night(self, event=None):
        self.solar.toggle_day_night()

        self.update_interface()


    def toggle_animation(self, event=None):
        self.water.toggle()

        self.update_interface()


    def toggle_projection(self, event=None):
        self.camera.toggle_projection()

        self.update_interface()


    def toggle_energy(self, event=None):
        self.solar.toggle_energy_paths()

        self.update_interface()


    def toggle_transform(self, event=None):
        self.transformed = not self.transformed

        if self.transformed:
            pivot = (-3, 0, 0)
            angle = 15

            pivot_matrix = rotate_around_pivot(
                pivot,
                angle,
                axis="z"
            )

            rotated_position = transform_vertices(
                [self.original_cafe_position],
                pivot_matrix
            )[0]

            self.cafe.position = (
                float(rotated_position[0] + 1),
                float(rotated_position[1]),
                float(rotated_position[2])
            )

            self.cafe.rotation = (0, 0, angle)

            for tree, original_scale in zip(
                self.vegetation.children,
                self.original_tree_scales
            ):
                tree.scale = tuple(
                    value * 1.2
                    for value in original_scale
                )

        else:
            self.cafe.position = (
                self.original_cafe_position
            )

            self.cafe.rotation = (
                self.original_cafe_rotation
            )

            for tree, original_scale in zip(
                self.vegetation.children,
                self.original_tree_scales
            ):
                tree.scale = original_scale

        self.cafe.draw(
            self.ax,
            brightness=self.scene.brightness
        )

        self.vegetation.draw(
            self.ax,
            brightness=self.scene.brightness
        )

        x, y, z = self.cafe.position

        self.cafe_label.set_position((x, y))
        self.cafe_label.set_3d_properties(
            z + 8.5,
            zdir="z"
        )

        self.solar.update_energy_paths()

        for line in self.solar.lines:
            line.set_color(
                C["lamp_on"]
                if self.solar.night
                else "#E8B45B"
            )

        self.update_interface()


    def reset_camera(self, event=None):
        self.camera.reset()

        self.update_interface()


    def on_key_press(self, event):
        key = event.key

        if key == "n":
            self.toggle_night()

        elif key in [" ", "space"]:
            self.toggle_animation()

        elif key == "o":
            self.camera.set_projection("ortho")
            self.update_interface()

        elif key == "p":
            self.camera.set_projection("persp")
            self.update_interface()

        elif key == "e":
            self.toggle_energy()

        elif key == "t":
            self.toggle_transform()

        elif key == "r":
            self.reset_camera()


    def run(self):
        self.water.start()

        plt.show()


if __name__ == "__main__":
    app = Application()
    app.run()
