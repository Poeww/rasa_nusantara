
import numpy as np

from config import COLORS as C, POSITIONS

from core.scene import Node
from core.primitives import box, roof, cylinder


def create_structure():
    structure = Node("Cafe Structure")

    structure.add(
        box(
            12, 9, 0.35,
            C["cream"],
            name="Cafe Floor"
        )
    )

    for x in [-4.8, 4.8]:
        for y in [-3.4, 3.4]:
            structure.add(
                box(
                    0.5, 0.5, 3.8,
                    C["dark_wood"],
                    position=(x, y, 0.35)
                ),
                box(
                    0.8, 0.8, 0.3,
                    C["stone"],
                    position=(x, y, 0.35)
                ),
                box(
                    0.75, 0.75, 0.25,
                    C["wood"],
                    position=(x, y, 3.9)
                )
            )

    for y in [-3.4, 3.4]:
        structure.add(
            box(
                10.2, 0.35, 0.35,
                C["dark_wood"],
                position=(0, y, 3.8)
            )
        )

    for x in [-4.8, 4.8]:
        structure.add(
            box(
                0.35, 7.2, 0.35,
                C["dark_wood"],
                position=(x, 0, 3.8)
            )
        )

    return structure


def create_solar_panel(name, position):
    panel = Node(name, position=position)

    panel.add(
        box(
            2.1, 1.5, 0.1,
            C["solar_frame"]
        )
    )

    for column in range(4):
        for row in range(3):
            panel.add(
                box(
                    0.48, 0.44, 0.025,
                    C["solar"],
                    position=(
                        -0.75 + column * 0.5,
                        -0.48 + row * 0.48,
                        0.1
                    )
                )
            )

    return panel


def create_roof():
    roof_node = Node(
        "Joglo Roof",
        position=(0, 0, 4.15)
    )

    lower_width = 13
    lower_depth = 10
    upper_width = 8
    upper_depth = 5
    lower_height = 1.6

    roof_node.add(
        roof(
            lower_width,
            lower_depth,
            upper_width,
            upper_depth,
            lower_height,
            C["roof"],
            name="Lower Roof"
        ),
        roof(
            8.4, 5.4,
            3, 0.6,
            2.1,
            C["roof"],
            name="Upper Roof",
            position=(0, 0, lower_height)
        )
    )

    horizontal_run = (
        lower_depth - upper_depth
    ) / 2

    slope = np.degrees(
        np.arctan2(lower_height, horizontal_run)
    )

    mount_y = -(lower_depth + upper_depth) / 4
    mount_z = lower_height / 2

    panel_mount = Node(
        "Panel Mount",
        position=(0, mount_y, mount_z),
        rotation=(slope, 0, 0)
    )

    panel_positions = [-3.4, -1.15, 1.15, 3.4]

    for index, x in enumerate(panel_positions, start=1):
        panel_mount.add(
            create_solar_panel(
                f"Solar Panel {index}",
                (x, 0, 0.06)
            )
        )

    roof_node.add(panel_mount)

    return roof_node


def create_chair(position, angle=0):
    chair = Node(
        "Dining Chair",
        position=position,
        rotation=(0, 0, angle)
    )

    chair.add(
        box(
            0.7, 0.7, 0.12,
            C["wood"],
            position=(0, 0, 0.5)
        ),
        box(
            0.7, 0.12, 0.65,
            C["dark_wood"],
            position=(0, -0.3, 0.62)
        )
    )

    for x in [-0.25, 0.25]:
        for y in [-0.25, 0.25]:
            chair.add(
                box(
                    0.1, 0.1, 0.5,
                    C["dark_wood"],
                    position=(x, y, 0)
                )
            )

    return chair


def create_dining_table(position):
    table = Node(
        "Dining Table",
        position=position
    )

    table.add(
        cylinder(
            0.35, 0.12,
            C["dark_wood"]
        ),
        cylinder(
            0.15, 0.98,
            C["dark_wood"],
            position=(0, 0, 0.12)
        ),
        cylinder(
            0.9, 0.15,
            C["wood"],
            position=(0, 0, 1.1)
        ),
        create_chair((-1.35, 0, 0), -90),
        create_chair((1.35, 0, 0), 90)
    )

    return table


def create_counter():
    counter = Node(
        "Service Counter",
        position=(0, 3.4, 0.35)
    )

    counter.add(
        box(
            4, 0.9, 1.2,
            C["wood"]
        ),
        box(
            4.2, 1.1, 0.15,
            C["dark_wood"],
            position=(0, 0, 1.2)
        ),
        box(
            0.6, 0.5, 0.4,
            C["black"],
            position=(1.3, 0, 1.35)
        ),
        box(
            2.5, 0.08, 0.55,
            C["cream"],
            position=(0, -0.5, 0.4)
        )
    )

    return counter


def create_furniture():
    furniture = Node("Cafe Furniture")

    for x in [-2.5, 2.5]:
        for y in [-1.8, 1.2]:
            furniture.add(
                create_dining_table(
                    (x, y, 0.35)
                )
            )

    furniture.add(create_counter())

    return furniture


def create_cafe():
    cafe = Node(
        "Solar Cafe",
        position=POSITIONS["cafe"]
    )

    cafe.add(
        create_structure(),
        create_roof(),
        create_furniture()
    )

    return cafe
