
from config import COLORS as C

from core.scene import Node
from core.primitives import box, roof, cylinder, sphere


def create_stall_structure(roof_color):
    structure = Node("Stall Structure")

    structure.add(
        box(
            3.8, 3.5, 0.2,
            C["stone"]
        ),
        box(
            3.5, 0.25, 2.7,
            C["wood"],
            position=(0, 1.4, 0.2)
        ),
        box(
            3.5, 0.7, 1.1,
            C["dark_wood"],
            position=(0, -1.3, 0.2)
        ),
        box(
            3.7, 0.9, 0.15,
            C["wood"],
            position=(0, -1.3, 1.3)
        )
    )

    for x in [-1.6, 1.6]:
        for y in [-1.4, 1.4]:
            structure.add(
                box(
                    0.2, 0.2, 2.8,
                    C["dark_wood"],
                    position=(x, y, 0.2)
                )
            )

    structure.add(
        roof(
            4.3, 4.0,
            2.8, 0.3, 1.1,
            roof_color,
            position=(0, 0, 3.0)
        ),
        box(
            2.5, 0.15, 0.45,
            C["cream"],
            position=(0, -1.6, 2.5),
            name="Stall Sign"
        )
    )

    return structure


def create_gudeg_display():
    display = Node("Gudeg Display")

    for x in [-1.0, 0, 1.0]:
        display.add(
            cylinder(
                0.3, 0.25,
                "#785238",
                position=(x, -1.3, 1.45)
            ),
            cylinder(
                0.33, 0.07,
                "#B98C61",
                position=(x, -1.3, 1.7)
            ),
            sphere(
                0.08,
                C["dark_wood"],
                position=(x, -1.3, 1.82)
            )
        )

    return display


def create_sate_display():
    display = Node("Sate Display")

    display.add(
        box(
            2.5, 0.65, 0.2,
            C["black"],
            position=(0, -1.3, 1.45)
        ),
        box(
            2.3, 0.5, 0.05,
            C["metal"],
            position=(0, -1.3, 1.65)
        )
    )

    for x in [-0.9, -0.6, -0.3, 0, 0.3, 0.6, 0.9]:
        display.add(
            cylinder(
                0.025, 0.8,
                C["wood"],
                position=(x, -1.7, 1.75),
                rotation=(-90, 0, 0)
            )
        )

        for y in [-1.5, -1.3, -1.1]:
            display.add(
                box(
                    0.17, 0.16, 0.13,
                    "#925332",
                    position=(x, y, 1.7)
                )
            )

    return display


def create_jamu_display():
    display = Node("Jamu Display")

    bottle_colors = [
        "#D4A72C",
        "#8C583A",
        "#B97B35",
        "#71864C",
        "#C7A35D"
    ]

    for index, color in enumerate(bottle_colors):
        x = -1.0 + index * 0.5

        display.add(
            cylinder(
                0.15, 0.5,
                color,
                position=(x, -1.3, 1.45)
            ),
            cylinder(
                0.075, 0.12,
                color,
                position=(x, -1.3, 1.95)
            ),
            cylinder(
                0.09, 0.07,
                C["cream"],
                position=(x, -1.3, 2.07)
            )
        )

    return display


def create_stall(name, position, roof_color, display):
    stall = Node(
        name,
        position=position
    )

    stall.add(
        create_stall_structure(roof_color),
        display
    )

    return stall


def create_culinary():
    culinary = Node("Culinary Market")

    culinary.add(
        create_stall(
            "Gudeg Stall",
            (-17, -13, 0),
            "#A65D40",
            create_gudeg_display()
        ),
        create_stall(
            "Sate Stall",
            (-12, -13, 0),
            "#B88D45",
            create_sate_display()
        ),
        create_stall(
            "Jamu Stall",
            (-7, -13, 0),
            "#688350",
            create_jamu_display()
        )
    )

    return culinary
