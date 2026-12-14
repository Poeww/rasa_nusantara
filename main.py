
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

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
from objects.decoration import create_decoration
from objects.ornaments import create_site_ornaments, DecorativeLights

from systems.camera import CameraController
from systems.animation import WaterAnimation
from systems.solar import SolarSystem, create_energy_station


class Application:
    def __init__(self):
        self.configure_keymaps()

        self.fig = plt.figure(
            figsize=(15, 9),
            facecolor=C["background"]
        )

        self.ax = self.fig.add_axes(
            [0.035, 0.16, 0.93, 0.72],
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
        self.show_labels = True
        self.is_fullscreen = False

        self.build_scene()

        self.camera = CameraController(self.ax)
        self.enlarge_view()

        self.scene.draw()
        self.decorative_lights.attach_glow(self.ax)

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
        self.solar.decorative_lights = self.decorative_lights

        if self.solar.show_energy:
            self.solar.toggle_energy_paths()

        self.create_screen_overlays()

        self.create_labels()
        self.create_interface()
        self.update_interface()

        self.fig.canvas.mpl_connect(
            "key_press_event",
            self.on_key_press
        )


    def configure_keymaps(self):
        # Matplotlib's navigation toolbar otherwise occupies the same narrow
        # bottom strip as the in-scene controls, especially in fullscreen.
        plt.rcParams["toolbar"] = "None"

        custom_keys = {
            "n", "o", "p", "e",
            "t", "r", "l", " "
        }

        for key in plt.rcParams:
            if key.startswith("keymap."):
                plt.rcParams[key] = [
                    value
                    for value in plt.rcParams[key]
                    if value not in custom_keys
                ]


    def enlarge_view(self):
        self.ax.set_box_aspect(
            (50, 50, 13),
            zoom=0.95
        )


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
        self.decoration = create_decoration()
        self.ornaments = create_site_ornaments()
        self.decorative_lights = DecorativeLights()

        self.scene.add(
            self.environment,
            self.cafe,
            self.pool,
            self.karaoke,
            self.cinema,
            self.vegetation,
            self.culinary,
            self.energy_station,
            self.decoration,
            self.ornaments,
            self.decorative_lights,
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



    def add_label(
        self, x, y, z, text,
        size=8, energy_label=False, background=True, zdir="z"
    ):
        label_args = {}
        if zdir != "z":
            label_args["zdir"] = zdir
        label = self.ax.text(
            x, y, z,
            text,
            fontsize=size,
            fontweight="semibold",
            color=C["dark_wood"],
            ha="center",
            va="center",
            zorder=10,
            bbox=(dict(
                boxstyle="round,pad=0.3",
                facecolor=C["background"],
                edgecolor="none",
                alpha=0.85
            ) if background else None),
            **label_args
        )

        self.labels.append(
            (label, energy_label)
        )

        return label


    def create_labels(self):
        self.cafe_label = self.add_label(
            0, 0, 9.0,
            "Solar Cafe",
            size=9
        )

        self.add_label(
            -12, 13, 3.2,
            "Tirta Pool"
        )

        self.add_label(
            12, 13, 8.2,
            "Karaoke Pavilion"
        )

        self.add_label(
            12, -9.8, 7.2,
            "Outdoor Cinema"
        )

        self.add_label(
            -12, -13, 5.2,
            "Pasar Rasa Nusantara"
        )

        # Text sits directly on physical signs and name boards.
        self.add_label(-17, -14.83, 2.68, "GUDEG", size=6,
                       background=False)
        self.add_label(-12, -14.83, 2.68, "SATE", size=6,
                       background=False)
        self.add_label(-7, -14.83, 2.68, "JAMU", size=6,
                       background=False)


    def create_screen_overlays(self):
        # Keep the sunset's layers separate so the combined park collection's
        # average-depth sorting cannot paint the screen surface over the art.
        screen_art = self.ornaments.find("Sunset Screen Art")
        if screen_art is None:
            return
        self.screen_artists = []
        for index, layer in enumerate(screen_art.children):
            polygons, colors = layer.collect_geometry(self.scene.brightness)
            artist = Poly3DCollection(polygons, facecolors=colors,
                                      edgecolors="none", zsort="average")
            artist.set_zorder(10 + index)
            self.ax.add_collection3d(artist)
            self.screen_artists.append(artist)

        lettering = self.environment.find("Gate Lettering")
        polygons, colors = lettering.collect_geometry(self.scene.brightness)
        self.gate_sign_artist = Poly3DCollection(polygons, facecolors=colors,
                                                 edgecolors="none", zsort="average")
        self.gate_sign_artist.set_zorder(18)
        self.ax.add_collection3d(self.gate_sign_artist)

        tv = self.karaoke.find("Karaoke TV")
        self.tv_artists = []
        zorder = 20
        for panel in tv.children:
            if panel.name not in ("TV Screen", "Karaoke Lyric"):
                continue
            polygons, colors = panel.collect_geometry(self.scene.brightness)
            artist = Poly3DCollection(polygons, facecolors=colors,
                                      edgecolors="none", zsort="average")
            artist.set_zorder(zorder)
            self.ax.add_collection3d(artist)
            self.tv_artists.append(artist)
            zorder += 1

    def create_interface(self):
        self.title_text = self.fig.text(
            0.5, 0.955,
            TITLE,
            ha="center",
            fontsize=26,
            fontweight="bold"
        )

        self.subtitle_text = self.fig.text(
            0.5, 0.925,
            SUBTITLE,
            ha="center",
            fontsize=11
        )

        self.status_text = self.fig.text(
            0.5, 0.885,
            "",
            ha="center",
            fontsize=10,
            fontweight="medium"
        )

        self.help_text = self.fig.text(
            0.5, 0.035,
            "Drag: Orbit   |   Scroll: Zoom   |   "
            "N: Day/Night   |   Space: Water   |   "
            "O/P: Projection   |   E: Energy   |   "
            "L: Labels   |   T: Transform   |   R: Reset   |   "
            "F11: Fullscreen   |   Esc: Exit",
            ha="center",
            fontsize=8
        )

        button_specs = [
            (
                "night",
                "Night Mode",
                self.toggle_night
            ),
            (
                "animation",
                "Pause Water",
                self.toggle_animation
            ),
            (
                "projection",
                "Perspective",
                self.toggle_projection
            ),
            (
                "energy",
                "Show Energy",
                self.toggle_energy
            ),
            (
                "labels",
                "Hide Labels",
                self.toggle_labels
            ),
            (
                "transform",
                "Transform",
                self.toggle_transform
            ),
            (
                "reset",
                "Reset Camera",
                self.reset_camera
            )
        ]

        for index, spec in enumerate(button_specs):
            key, text, callback = spec

            button_ax = self.fig.add_axes([
                0.10 + index * 0.125,
                0.085,
                0.115,
                0.045
            ])

            button = Button(
                button_ax,
                text,
                color="#D9C8AC",
                hovercolor="#E8D8BB"
            )

            button.label.set_fontsize(9)
            button.label.set_fontweight("medium")

            for spine in button_ax.spines.values():
                spine.set_visible(False)

            button.on_clicked(callback)

            self.buttons[key] = button


    def update_interface(self):
        night = self.solar.night

        mode = "Night" if night else "Day"

        projection = (
            "Orthographic"
            if self.camera.projection == "ortho"
            else "Perspective"
        )

        water_state = (
            "Running"
            if self.water.running
            else "Paused"
        )

        lamp_count = self.solar.count_active_lamps()

        self.status_text.set_text(
            f"Mode: {mode}    |    "
            f"Lamps: {lamp_count}/4    |    "
            f"Camera: {projection}    |    "
            f"Water: {water_state}"
        )

        text_color = (
            C["cream"]
            if night
            else C["dark_wood"]
        )

        background = (
            C["night"]
            if night
            else C["background"]
        )

        button_color = (
            "#34465D"
            if night
            else "#D9C8AC"
        )

        hover_color = (
            "#465D78"
            if night
            else "#C8B391"
        )

        for text in [
            self.title_text,
            self.subtitle_text,
            self.status_text,
            self.help_text
        ]:
            text.set_color(text_color)

        for label, energy_label in self.labels:
            label.set_color(text_color)

            if label.get_bbox_patch() is not None:
                label.get_bbox_patch().set_facecolor(background)

            visible = self.show_labels

            if energy_label:
                visible = (
                    visible
                    and self.solar.show_energy
                )

            label.set_visible(visible)

        for button in self.buttons.values():
            button.color = button_color
            button.hovercolor = hover_color

            button.ax.set_facecolor(
                button_color
            )

            button.label.set_color(
                text_color
            )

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

        self.buttons["labels"].label.set_text(
            "Hide Labels"
            if self.show_labels
            else "Show Labels"
        )

        self.buttons["transform"].label.set_text(
            "Undo Transform"
            if self.transformed
            else "Transform"
        )

        self.fig.canvas.draw_idle()


    def toggle_night(self, event=None):
        enabled = not self.solar.night
        self.decorative_lights.set_night(enabled, redraw=False)
        self.solar.set_night(enabled)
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


    def toggle_labels(self, event=None):
        self.show_labels = not self.show_labels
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

        self.solar.apply_ground_light()

        x, y, z = self.cafe.position
        self.cafe_label.set_position((x, y))

        self.cafe_label.set_3d_properties(
            z + 9.0,
            zdir="z"
        )

        self.solar.update_energy_paths()

        self.update_interface()


    def reset_camera(self, event=None):
        self.camera.reset()
        self.enlarge_view()
        self.update_interface()


    def on_key_press(self, event):
        key = event.key

        if key == "f11":
            self.set_fullscreen(not self.is_fullscreen)

        elif key == "escape":
            self.set_fullscreen(False)

        elif key == "n":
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

        elif key == "l":
            self.toggle_labels()

        elif key == "t":
            self.toggle_transform()

        elif key == "r":
            self.reset_camera()


    def run(self):
        self.fit_window_to_screen()
        self.water.start()
        self._layout_timer = self.fig.canvas.new_timer(interval=250)
        self._layout_timer.single_shot = True
        self._layout_timer.add_callback(self.apply_normal_window_geometry)
        self._layout_timer.start()
        plt.show()

    def fit_window_to_screen(self):
        manager = self.fig.canvas.manager
        window = getattr(manager, "window", None)
        if window is None or not all(hasattr(window, name) for name in (
            "winfo_screenwidth", "winfo_screenheight", "geometry"
        )):
            return

        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        aspect = 15 / 9

        width = min(
            int(screen_width * 0.88),
            int(screen_height * 0.82 * aspect)
        )
        height = int(width / aspect)
        dpi = self.fig.dpi

        self.fig.set_size_inches(
            width / dpi,
            height / dpi,
            forward=True
        )

        x = max(0, (screen_width - width) // 2)
        y = max(0, (screen_height - height) // 2 - 16)
        self._normal_window_geometry = f"{width}x{height}+{x}+{y}"

    def apply_normal_window_geometry(self):
        window = getattr(self.fig.canvas.manager, "window", None)
        if window is not None and hasattr(window, "geometry"):
            window.geometry(self._normal_window_geometry)
            if hasattr(window, "update_idletasks"):
                window.update_idletasks()
        self.fig.canvas.draw()
        return False

    def set_fullscreen(self, enabled):
        enabled = bool(enabled)
        if enabled == getattr(self, "is_fullscreen", False):
            return

        manager = self.fig.canvas.manager
        toggle = getattr(manager, "full_screen_toggle", None)
        if callable(toggle):
            toggle()
            self.is_fullscreen = enabled
        else:
            window = getattr(manager, "window", None)
            if window is None:
                return
            if enabled and hasattr(window, "showMaximized"):
                window.showMaximized()
            elif not enabled and hasattr(window, "showNormal"):
                window.showNormal()
            self.is_fullscreen = enabled
        self.fig.canvas.draw_idle()


if __name__ == "__main__":
    app = Application()
    app.run()
