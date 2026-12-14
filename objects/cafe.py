
import numpy as np

from config import COLORS as C, POSITIONS

from core.scene import Node
from core.primitives import box, cylinder, custom_mesh
from objects.food import add_cafe_food


def create_roof_mesh(
    width,
    depth,
    top_width,
    top_depth,
    height,
    color,
    position=(0, 0, 0)
):
    bottom = np.array([
        [-width / 2, -depth / 2, 0],
        [width / 2, -depth / 2, 0],
        [width / 2, depth / 2, 0],
        [-width / 2, depth / 2, 0]
    ])

    top = np.array([
        [-top_width / 2, -top_depth / 2, height],
        [top_width / 2, -top_depth / 2, height],
        [top_width / 2, top_depth / 2, height],
        [-top_width / 2, top_depth / 2, height]
    ])

    vertices = []
    faces = []

    subdivisions = 12
    levels = 6

    for side in range(4):
        next_side = (side + 1) % 4

        a = bottom[side]
        b = bottom[next_side]

        c = top[next_side]
        d = top[side]

        for i in range(subdivisions):
            for j in range(levels):
                u0 = i / subdivisions
                u1 = (i + 1) / subdivisions

                v0 = j / levels
                v1 = (j + 1) / levels

                def interpolate(u, v):
                    lower = a * (1 - u) + b * u
                    upper = d * (1 - u) + c * u

                    return (
                        lower * (1 - v)
                        + upper * v
                    )

                start = len(vertices)

                vertices.extend([
                    interpolate(u0, v0),
                    interpolate(u1, v0),
                    interpolate(u1, v1),
                    interpolate(u0, v1)
                ])

                faces.append([
                    start,
                    start + 1,
                    start + 2,
                    start + 3
                ])

    start = len(vertices)

    vertices.extend(top)

    faces.append([
        start,
        start + 1,
        start + 2,
        start + 3
    ])

    return custom_mesh(
        vertices,
        faces,
        color,
        name="Roof Surface",
        position=position
    )


def create_structure():
    structure = Node("Cafe Structure")

    structure.add(
        box(
            12.5, 9.5, 0.2,
            C["stone"]
        ),
        box(
            12, 9, 0.15,
            C["cream"],
            position=(0, 0, 0.2)
        )
    )

    for x in [-4.8, 4.8]:
        for y in [-3.4, 3.4]:
            structure.add(
                box(
                    0.8, 0.8, 0.3,
                    C["stone"],
                    position=(x, y, 0.35)
                ),
                box(
                    0.38, 0.38, 3.5,
                    C["dark_wood"],
                    position=(x, y, 0.65)
                )
            )

    for x in [-4.8, 4.8]:
        structure.add(
            box(
                0.35, 7.2, 0.3,
                C["dark_wood"],
                position=(x, 0, 3.85)
            )
        )

    for y in [-3.4, 3.4]:
        structure.add(
            box(
                10, 0.35, 0.3,
                C["dark_wood"],
                position=(0, y, 3.85)
            )
        )

    structure.add(
        box(
            4, 0.7, 0.15,
            C["stone"],
            position=(0, -4.9, 0)
        )
    )

    return structure


def create_solar_panel(name, position):
    panel = Node(
        name,
        position=position
    )

    panel.add(
        box(
            2.1, 1.8, 0.1,
            C["solar_frame"],
            name="Panel Frame"
        ),
        box(
            2.0, 1.7, 0.04,
            C["solar"],
            position=(0, 0, 0.1),
            name="Panel Surface"
        )
    )

    for row in range(3):
        for col in range(4):
            x = -0.75 + col * 0.5
            y = -0.55 + row * 0.55

            panel.add(
                box(
                    0.46, 0.51, 0.025,
                    C["solar"],
                    position=(x, y, 0.14),
                    name="Solar Cell"
                )
            )

    for x in [-0.5, 0, 0.5]:
        panel.add(
            box(
                0.025, 1.7, 0.01,
                C["solar_frame"],
                position=(x, 0, 0.17)
            )
        )

    for y in [-0.275, 0.275]:
        panel.add(
            box(
                2.0, 0.025, 0.01,
                C["solar_frame"],
                position=(0, y, 0.17)
            )
        )

    return panel


def create_roof():
    roof_group = Node(
        "Joglo Roof",
        position=(0, 0, 4.15)
    )

    roof_group.add(
        create_roof_mesh(
            13.5, 10.5,
            8.5, 5.5,
            1.5,
            C["roof"]
        ),
        create_roof_mesh(
            8.8, 5.8,
            2.8, 0.6,
            2.4,
            "#B87350",
            position=(0, 0, 1.5)
        )
    )

    roof_group.add(
        box(
            3.0, 0.25, 0.2,
            C["dark_wood"],
            position=(0, 0, 3.9)
        )
    )

    slope = np.degrees(
        np.arctan2(1.5, 2.5)
    )

    panel_mount = Node(
        "Panel Mount",
        position=(0, -4.0, 0.95),
        rotation=(float(slope), 0, 0)
    )

    for index, x in enumerate(
        [-3.45, -1.15, 1.15, 3.45]
    ):
        panel_mount.add(
            create_solar_panel(
                f"Solar Panel {index + 1}",
                (x, 0, 0)
            )
        )

    roof_group.add(panel_mount)

    return roof_group


def create_chair(position, angle=0):
    chair = Node(
        "Cafe Chair",
        position=position,
        rotation=(0, 0, angle)
    )

    for x in [-0.25, 0.25]:
        for y in [-0.25, 0.25]:
            chair.add(
                box(
                    0.1, 0.1, 0.45,
                    C["dark_wood"],
                    position=(x, y, 0)
                )
            )

    chair.add(
        box(
            0.65, 0.65, 0.12,
            C["wood"],
            position=(0, 0, 0.45)
        ),
        box(
            0.65, 0.12, 0.65,
            C["dark_wood"],
            position=(0, 0.28, 0.57)
        )
    )

    return chair


def create_table(position):
    table = Node(
        "Cafe Table",
        position=position
    )

    table.add(
        cylinder(
            0.35, 0.12,
            C["dark_wood"]
        ),
        cylinder(
            0.12, 0.85,
            C["dark_wood"],
            position=(0, 0, 0.12)
        ),
        cylinder(
            0.9, 0.15,
            C["wood"],
            position=(0, 0, 0.97)
        )
    )

    table.add(
        create_chair(
            (0, -1.25, 0),
            angle=180
        ),
        create_chair(
            (0, 1.25, 0),
            angle=0
        )
    )

    add_cafe_food(table)

    return table


def create_furniture():
    furniture = Node("Cafe Furniture")

    for x in [-2.5, 2.5]:
        for y in [-1.8, 1.2]:
            furniture.add(
                create_table(
                    (x, y, 0.35)
                )
            )

    furniture.add(
        box(
            3.5, 0.9, 1.1,
            C["dark_wood"],
            position=(0, 3.4, 0.35)
        ),
        box(
            3.7, 1.1, 0.15,
            C["wood"],
            position=(0, 3.4, 1.45)
        )
    )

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
