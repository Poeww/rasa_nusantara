
from config import AREA_SIZE, COLORS as C

from core.scene import Node
from core.primitives import box, roof


def create_ground():
    ground = Node("Ground")

    tile_size = 4
    half_area = AREA_SIZE / 2

    for x in range(11):
        for y in range(11):
            px = -half_area + tile_size / 2 + x * tile_size
            py = -half_area + tile_size / 2 + y * tile_size

            ground.add(
                box(
                    tile_size, tile_size, 0.8,
                    C["soil"],
                    position=(px, py, -0.9)
                ),
                box(
                    tile_size, tile_size, 0.1,
                    C["grass"],
                    position=(px, py, -0.1)
                )
            )

    return ground


def create_paths():
    paths = Node("Walkways")

    for y in [-6, 6]:
        paths.add(
            box(
                40, 2.5, 0.08,
                C["path"],
                position=(0, y, 0.01)
            )
        )

    for x in [-9, 9]:
        paths.add(
            box(
                2.5, 12, 0.08,
                C["path"],
                position=(x, 0, 0.02)
            )
        )

    paths.add(
        box(
            3, 15, 0.08,
            C["path"],
            position=(0, -14, 0.01)
        )
    )

    return paths


def create_entrance():
    entrance = Node(
        "Entrance Gate",
        position=(0, -20, 0)
    )

    for x in [-2.2, 2.2]:
        entrance.add(
            box(
                1, 1, 0.4,
                C["stone"],
                position=(x, 0, 0)
            ),
            box(
                0.65, 0.65, 3.2,
                C["dark_wood"],
                position=(x, 0, 0.4)
            ),
            box(
                0.85, 0.85, 0.25,
                C["wood"],
                position=(x, 0, 3.35)
            )
        )

    entrance.add(
        box(
            5.2, 0.7, 0.6,
            C["wood"],
            position=(0, 0, 3.6)
        ),
        roof(
            6, 2.2, 4, 0.5, 1,
            C["roof"],
            position=(0, 0, 4.2)
        ),
        box(
            3.6, 0.15, 0.4,
            C["cream"],
            position=(0, -0.4, 3.7)
        )
    )

    return entrance


def create_environment():
    environment = Node("Environment")

    environment.add(
        create_ground(),
        create_paths(),
        create_entrance()
    )

    return environment
