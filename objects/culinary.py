
from config import COLORS as C

from core.scene import Node
from core.primitives import box, roof, cylinder, sphere
from objects.food import create_gudeg_plate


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
        display.add(create_gudeg_plate((x, -1.3, 1.45)))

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

        for y in [-1.56, -1.36, -1.16, -0.96]:
            display.add(
                box(
                    0.22, 0.18, 0.16,
                    "#925332",
                    position=(x, y, 1.7)
                )
            )

    for x in [-0.8, -0.4, 0, 0.4, 0.8]:
        display.add(sphere(.08, "#55483F", segments=8, rings=5,
                           position=(x, -1.3, 1.74)))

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

    structure = create_stall_structure(roof_color)
    stall.add(structure, display)
    # Eight alternating cloth panels make a light striped market awning.
    stripe_colors = {
        "Gudeg Stall": ("#B83B3B", C["cream"]),
        "Sate Stall": ("#E4B834", C["cream"]),
        "Jamu Stall": ("#557B4E", C["cream"])
    }[name]
    for i in range(8):
        structure.add(box(.52, 3.5, .09, stripe_colors[i % 2],
                          position=(-1.82 + i * .52, -.18, 3.45)))
    structure.add(box(2.7, .12, .45, C["cream"], position=(0, -1.82, 2.48)))
    lantern_colors = ("#B83B3B", "#E4B834")
    for index, x in enumerate((-1.65,1.65)):
        structure.add(box(.12,.12,.35,C["dark_wood"],position=(x,-1.55,2.0)),
                      box(.27,.28,.34,lantern_colors[index],position=(x,-1.72,1.62)),
                      box(.31,.32,.07,C["cream"],position=(x,-1.72,1.59)),
                      box(.31,.32,.07,C["dark_wood"],position=(x,-1.72,1.96)))
    # Sign lettering is added in the 2D/3D annotation layer by Application.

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
