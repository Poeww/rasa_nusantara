
from config import COLORS as C, LAMP_POSITIONS

from core.scene import Node
from core.primitives import box, cylinder, roof


class SolarLamp(Node):
    def __init__(self, name, position):
        super().__init__(
            name=name,
            position=position
        )

        self.is_on = False

        self.bulb = box(
            0.65, 0.65, 0.8,
            C["lamp_off"],
            position=(0, 0, 3.2),
            name="Lamp Bulb"
        )

        self.build()


    def build(self):
        self.add(
            box(
                0.8, 0.8, 0.25,
                C["stone"],
                name="Lamp Foundation"
            ),
            cylinder(
                0.23, 0.3,
                C["wood"],
                position=(0, 0, 0.25)
            ),
            cylinder(
                0.12, 2.65,
                C["dark_wood"],
                position=(0, 0, 0.55),
                name="Lamp Pole"
            ),
            box(
                0.9, 0.9, 0.15,
                C["dark_wood"],
                position=(0, 0, 3.05)
            ),
            self.bulb
        )

        for x in [-0.36, 0.36]:
            for y in [-0.36, 0.36]:
                self.add(
                    box(
                        0.08, 0.08, 0.8,
                        C["dark_wood"],
                        position=(x, y, 3.2)
                    )
                )

        self.add(
            box(
                0.9, 0.9, 0.12,
                C["dark_wood"],
                position=(0, 0, 4.0)
            ),
            roof(
                1.05, 1.05,
                0.25, 0.25,
                0.45,
                C["roof"],
                position=(0, 0, 4.12),
                name="Lamp Roof"
            ),
            cylinder(
                0.07, 0.15,
                C["dark_wood"],
                position=(0, 0, 4.57)
            )
        )


    def set_power(self, enabled):
        self.is_on = bool(enabled)

        if self.is_on:
            self.bulb.mesh.color = C["lamp_on"]
        else:
            self.bulb.mesh.color = C["lamp_off"]

        self.bulb.mesh.emissive = self.is_on


def create_lamps():
    lamps = []

    for index, position in enumerate(LAMP_POSITIONS):
        lamp = SolarLamp(
            name=f"Solar Lamp {index + 1}",
            position=position
        )

        lamps.append(lamp)

    return lamps
