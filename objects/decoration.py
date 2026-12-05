
import numpy as np

from config import COLORS as C
from core.scene import Node
from core.primitives import box, cylinder, sphere


def create_flower(position, color):
    flower = Node(
        "Flower",
        position=position
    )

    flower.add(
        cylinder(
            0.035, 0.45,
            C["leaf"],
            segments=8
        )
    )

    for angle in range(0, 360, 72):
        rad = np.radians(angle)

        flower.add(
            sphere(
                0.11,
                color,
                segments=8,
                rings=6,
                position=(
                    0.12 * np.cos(rad),
                    0.12 * np.sin(rad),
                    0.48
                )
            )
        )

    flower.add(
        sphere(
            0.09,
            "#F4C542",
            segments=8,
            rings=6,
            position=(0, 0, 0.53)
        )
    )

    return flower


def create_flower_bed(position):
    bed = Node(
        "Flower Bed",
        position=position
    )

    bed.add(
        box(
            3.2, 1.2, 0.25,
            C["stone"]
        ),
        box(
            3.0, 1.0, 0.1,
            C["soil"],
            position=(0, 0, 0.25)
        )
    )

    colors = [
        "#E76F51",
        "#F4C542",
        "#F2A6B3",
        "#E9E8DF"
    ]

    for index, x in enumerate(
        [-1.1, -0.4, 0.4, 1.1]
    ):
        for y in [-0.25, 0.25]:
            bed.add(
                create_flower(
                    (x, y, 0.35),
                    colors[index]
                )
            )

    return bed


def create_shrub(position):
    shrub = Node(
        "Garden Shrub",
        position=position
    )

    shrub.add(
        sphere(
            0.55,
            C["leaf"],
            segments=10,
            rings=6,
            position=(0, 0, 0.4)
        ),
        sphere(
            0.4,
            C["light_leaf"],
            segments=10,
            rings=6,
            position=(0.4, 0, 0.3)
        ),
        sphere(
            0.4,
            C["light_leaf"],
            segments=10,
            rings=6,
            position=(-0.4, 0, 0.3)
        )
    )

    return shrub


def create_garden_bench(position, angle=0):
    bench = Node(
        "Garden Bench",
        position=position,
        rotation=(0, 0, angle)
    )

    for x in [-0.9, 0.9]:
        bench.add(
            box(
                0.18, 0.65, 0.5,
                C["dark_wood"],
                position=(x, 0, 0)
            ),
            box(
                0.12, 0.12, 1.0,
                C["dark_wood"],
                position=(x, 0.28, 0.5)
            )
        )

    for y in [-0.25, 0, 0.25]:
        bench.add(
            box(
                2.3, 0.2, 0.12,
                C["wood"],
                position=(0, y, 0.5)
            )
        )

    for z in [0.85, 1.15]:
        bench.add(
            box(
                2.3, 0.12, 0.2,
                C["wood"],
                position=(0, 0.28, z)
            )
        )

    return bench


def create_stepping_stones():
    stones = Node("Stepping Stones")

    for x in [-4, 4]:
        for y in [-17, -15, -13, -11]:
            stones.add(
                box(
                    0.9, 1.1, 0.08,
                    C["stone"],
                    position=(x, y, 0.02)
                )
            )

    return stones


def create_fence():
    fence = Node("Wooden Fence")

    for x in range(-20, 21, 4):
        fence.add(
            box(
                0.22, 0.22, 1.3,
                C["dark_wood"],
                position=(x, 21, 0)
            )
        )

    for x in range(-18, 19, 4):
        for z in [0.45, 0.95]:
            fence.add(
                box(
                    4, 0.12, 0.16,
                    C["wood"],
                    position=(x, 21, z)
                )
            )

    return fence


def create_decoration():
    decoration = Node("Garden Decoration")

    flower_positions = [
        (-4, -19, 0),
        (4, -19, 0),
        (-4, 9, 0),
        (4, 9, 0)
    ]

    for position in flower_positions:
        decoration.add(
            create_flower_bed(position)
        )

    shrub_positions = [
        (-20, 8, 0),
        (-20, -7, 0),
        (20, 8, 0),
        (20, -7, 0),
        (-5, 19, 0),
        (5, 19, 0)
    ]

    for position in shrub_positions:
        decoration.add(
            create_shrub(position)
        )

    decoration.add(
        create_garden_bench(
            (-15, 2, 0),
            angle=90
        ),
        create_garden_bench(
            (15, 2, 0),
            angle=-90
        ),
        create_stepping_stones(),
        create_fence()
    )

    return decoration
