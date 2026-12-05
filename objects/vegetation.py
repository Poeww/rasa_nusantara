
from config import COLORS as C, TREE_POSITIONS

from core.scene import Node
from core.primitives import cylinder, sphere


def create_trunk():
    trunk = Node("Tree Trunk")

    trunk.add(
        cylinder(
            0.25, 3.2,
            C["dark_wood"]
        ),
        cylinder(
            0.13, 1.3,
            C["wood"],
            position=(0, 0, 2.0),
            rotation=(0, 35, 0)
        ),
        cylinder(
            0.13, 1.3,
            C["wood"],
            position=(0, 0, 2.0),
            rotation=(0, -35, 0)
        )
    )

    return trunk


def create_canopy():
    canopy = Node("Tree Canopy")

    canopy.add(
        sphere(
            1.35,
            C["leaf"],
            segments=12,
            rings=8,
            position=(0, 0, 3.8)
        ),
        sphere(
            0.95,
            C["light_leaf"],
            segments=12,
            rings=8,
            position=(0.8, 0, 3.5)
        ),
        sphere(
            0.9,
            C["leaf"],
            segments=12,
            rings=8,
            position=(-0.7, 0.4, 3.6)
        ),
        sphere(
            0.85,
            C["light_leaf"],
            segments=12,
            rings=8,
            position=(0, -0.7, 3.7)
        ),
        sphere(
            0.8,
            C["leaf"],
            segments=12,
            rings=8,
            position=(0.1, 0.2, 4.5)
        )
    )

    return canopy


def create_tree(
    name,
    position,
    size=1.0,
    angle=0
):
    tree = Node(
        name,
        position=position,
        rotation=(0, 0, angle),
        scale=(size, size, size)
    )

    tree.add(
        create_trunk(),
        create_canopy()
    )

    return tree


def create_vegetation():
    vegetation = Node("Vegetation")

    for index, position in enumerate(TREE_POSITIONS):
        size = 1.0 + (index % 3) * 0.1
        angle = index * 45

        vegetation.add(
            create_tree(
                name=f"Tree {index + 1}",
                position=position,
                size=size,
                angle=angle
            )
        )

    return vegetation
