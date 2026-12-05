
from config import COLORS as C, POSITIONS

from core.scene import Node
from core.primitives import box, cylinder, sphere


def create_cinema_floor():
    floor = Node("Cinema Foundation")

    floor.add(
        box(
            13, 9, 0.15,
            C["stone"]
        ),
        box(
            12.5, 8.5, 0.05,
            C["path"],
            position=(0, 0, 0.15)
        )
    )

    return floor


def create_screen_support():
    support = Node("Screen Support")

    for x in [-4.5, 4.5]:
        support.add(
            box(
                0.9, 0.9, 0.3,
                C["stone"],
                position=(x, 3.2, 0.2)
            ),
            box(
                0.4, 0.4, 5.5,
                C["dark_wood"],
                position=(x, 3.2, 0.5)
            )
        )

    support.add(
        box(
            10.2, 0.4, 0.3,
            C["dark_wood"],
            position=(0, 3.2, 5.7)
        )
    )

    return support


def create_big_screen():
    screen = Node(
        "Outdoor Screen",
        position=(0, 3.2, 1.5)
    )

    screen.add(
        box(
            10, 0.35, 4.5,
            C["black"],
            name="Screen Frame"
        ),
        box(
            9.5, 0.06, 4.0,
            C["screen"],
            position=(0, -0.21, 0.25),
            name="Display Surface"
        ),
        box(
            10.4, 0.5, 0.2,
            C["wood"],
            position=(0, 0, 4.5)
        )
    )

    return screen


def create_cinema_seat(position):
    seat = Node(
        "Cinema Seat",
        position=position
    )

    seat.add(
        box(
            2.1, 0.9, 0.15,
            C["wood"],
            position=(0, 0, 0.45)
        ),
        box(
            1.9, 0.7, 0.1,
            C["cream"],
            position=(0, 0, 0.6)
        ),
        box(
            2.1, 0.15, 0.65,
            C["dark_wood"],
            position=(0, -0.4, 0.6)
        )
    )

    for x in [-0.85, 0.85]:
        for y in [-0.3, 0.3]:
            seat.add(
                box(
                    0.15, 0.15, 0.45,
                    C["dark_wood"],
                    position=(x, y, 0)
                )
            )

    return seat


def create_seating_area():
    seating = Node("Cinema Seating")

    for y in [-2.8, -0.6]:
        for x in [-4.2, -1.4, 1.4, 4.2]:
            seating.add(
                create_cinema_seat(
                    (x, y, 0.2)
                )
            )

    return seating


def create_planter(position):
    planter = Node(
        "Decorative Planter",
        position=position
    )

    planter.add(
        cylinder(
            0.45, 0.5,
            C["roof"]
        ),
        cylinder(
            0.4, 0.05,
            C["soil"],
            position=(0, 0, 0.5)
        ),
        sphere(
            0.5,
            C["leaf"],
            position=(0, 0, 0.9)
        ),
        sphere(
            0.35,
            C["light_leaf"],
            position=(0.25, 0, 1.1)
        ),
        sphere(
            0.3,
            C["leaf"],
            position=(-0.25, 0.1, 1.1)
        )
    )

    return planter


def create_decoration():
    decoration = Node("Cinema Decoration")

    for x in [-5.7, 5.7]:
        decoration.add(
            create_planter((x, 1.8, 0.2)),
            create_planter((x, -3.5, 0.2))
        )

    return decoration


def create_cinema():
    cinema = Node(
        "Outdoor Cinema",
        position=POSITIONS["cinema"]
    )

    cinema.add(
        create_cinema_floor(),
        create_screen_support(),
        create_big_screen(),
        create_seating_area(),
        create_decoration()
    )

    return cinema
