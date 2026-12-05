
import numpy as np

from config import COLORS as C, POSITIONS

from core.scene import Node
from core.primitives import box, cylinder


POOL_WIDTH = 12
POOL_DEPTH = 8
WATER_HEIGHT = 1.0


def create_pool_structure():
    structure = Node("Pool Structure")

    structure.add(
        box(
            14, 11, 0.2,
            C["stone"],
            name="Pool Deck"
        ),
        box(
            POOL_WIDTH, POOL_DEPTH, 0.25,
            "#307E98",
            position=(0, 0, 0.2),
            name="Pool Bottom"
        )
    )

    for x in [-5.75, 5.75]:
        structure.add(
            box(
                0.5, 8, 1.0,
                C["cream"],
                position=(x, 0, 0.25)
            ),
            box(
                0.75, 8.2, 0.15,
                C["stone"],
                position=(x, 0, 1.25)
            )
        )

    for y in [-3.75, 3.75]:
        structure.add(
            box(
                11, 0.5, 1.0,
                C["cream"],
                position=(0, y, 0.25)
            ),
            box(
                11, 0.75, 0.15,
                C["stone"],
                position=(0, y, 1.25)
            )
        )

    return structure


def create_ladder():
    ladder = Node(
        "Pool Ladder",
        position=(4.8, -2.2, 0)
    )

    for y in [-0.4, 0.4]:
        ladder.add(
            cylinder(
                0.07, 1.8,
                C["metal"],
                position=(0, y, 0.4)
            ),
            cylinder(
                0.07, 1.1,
                C["metal"],
                position=(0, y, 2.2),
                rotation=(0, 90, 0)
            ),
            cylinder(
                0.07, 0.8,
                C["metal"],
                position=(1.1, y, 1.4)
            )
        )

    for z in [0.6, 0.95, 1.3, 1.65]:
        ladder.add(
            cylinder(
                0.065, 0.8,
                C["metal"],
                position=(0, -0.4, z),
                rotation=(-90, 0, 0)
            )
        )

    return ladder


def create_lounger(position):
    lounger = Node(
        "Sun Lounger",
        position=position
    )

    lounger.add(
        box(
            1.1, 2.5, 0.15,
            C["wood"],
            position=(0, 0, 0.35)
        ),
        box(
            0.95, 1.5, 0.12,
            C["cream"],
            position=(0, -0.4, 0.5)
        ),
        box(
            0.95, 1.0, 0.12,
            C["cream"],
            position=(0, 0.35, 0.5),
            rotation=(30, 0, 0)
        )
    )

    for x in [-0.4, 0.4]:
        for y in [-0.9, 0.9]:
            lounger.add(
                box(
                    0.15, 0.15, 0.35,
                    C["dark_wood"],
                    position=(x, y, 0)
                )
            )

    return lounger


def create_pool_furniture():
    furniture = Node("Pool Furniture")

    for x in [-3.5, 0, 3.5]:
        furniture.add(
            create_lounger((x, -4.9, 0.2))
        )

    return furniture


def create_pool():
    pool = Node(
        "Swimming Pool",
        position=POSITIONS["pool"]
    )

    pool.add(
        create_pool_structure(),
        create_ladder(),
        create_pool_furniture()
    )

    return pool


def create_water_grid():
    x, y, z = POSITIONS["pool"]

    half_width = POOL_WIDTH / 2 - 0.5
    half_depth = POOL_DEPTH / 2 - 0.5

    u = np.linspace(
        x - half_width,
        x + half_width,
        35
    )

    v = np.linspace(
        y - half_depth,
        y + half_depth,
        25
    )

    X, Y = np.meshgrid(u, v)

    return X, Y, z + WATER_HEIGHT
