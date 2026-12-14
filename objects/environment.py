
from config import AREA_SIZE, COLORS as C

from core.scene import Node
from core.primitives import box, roof, cylinder


_GLYPHS = {
    "A": ("01110","10001","10001","11111","10001","10001","10001"),
    "N": ("10001","11001","11001","10101","10011","10011","10001"),
    "R": ("11110","10001","10001","11110","10100","10010","10001"),
    "S": ("01111","10000","10000","01110","00001","00001","11110"),
    "U": ("10001","10001","10001","10001","10001","10001","01110"),
    "T": ("11111","00100","00100","00100","00100","00100","00100")
}


def _add_gate_lettering(gate):
    lettering = Node("Gate Lettering")
    phrase = "RASA NUSANTARA"
    cell = .068
    width = sum(3 if char == " " else 6 for char in phrase) * cell
    cursor = -width / 2
    for char in phrase:
        if char == " ":
            cursor += 3 * cell
            continue
        for row, bits in enumerate(_GLYPHS[char]):
            for col, bit in enumerate(bits):
                if bit == "1":
                    lettering.add(box(.055,.055,.055,C["dark_wood"],
                                      position=(cursor+col*cell,-.72,5.30+(6-row)*cell),
                                      name="Gate Sign Letter"))
        cursor += 6 * cell
    gate.add(lettering)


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
    tile_colors = ("#D9C8AC", "#C5B49A", "#E8D8BB")
    def pave(cx, cy, width, depth):
        nx, ny = int(width), int(depth)
        for ix in range(nx):
            for iy in range(ny):
                paths.add(box(.95, .95, .08,
                    tile_colors[(ix + 2 * iy) % len(tile_colors)],
                    position=(cx - width / 2 + .5 + ix,
                              cy - depth / 2 + .5 + iy, .02)))
    for y in (-6, 6):
        pave(0, y, 40, 3)
    for x in (-9, 9):
        pave(x, 0, 3, 12)
    pave(0, -14, 3, 15)

    return paths


def create_entrance():
    entrance = Node(
        "Entrance Gate",
        position=(0, -20, 0)
    )

    for x in [-3.5, 3.5]:
        entrance.add(
            box(
                1.2, 1.2, 0.45,
                C["stone"],
                position=(x, 0, 0)
            ),
            box(
                0.95, 0.95, 5.1,
                C["dark_wood"],
                position=(x, 0, 0.45)
            ),
            box(
                1.15, 1.15, 0.3,
                C["wood"],
                position=(x, 0, 5.5)
            )
        )

    entrance.add(
        box(
            7.6, 0.9, 0.7,
            C["wood"],
            position=(0, 0, 5.25)
        ),
        roof(
            8.2, 3.0, 6.2, 0.75, 1.15,
            C["roof"],
            position=(0, 0, 5.85)
        ),
        box(
            6.1, 0.18, 0.62,
            C["cream"],
            position=(0, -0.53, 5.22)
        )
    )

    _add_gate_lettering(entrance)

    # Warm lanterns hang from the gate beam; planted pots frame the approach.
    for x in (-2.15, 2.15):
        entrance.add(box(.5,.5,.12,C["dark_wood"],position=(x,-.12,4.72)),
                     box(.36,.36,.58,C["lamp_off"],position=(x,-.12,4.12)),
                     box(.42,.42,.1,C["dark_wood"],position=(x,-.12,4.02)))
    for x in (-4.4,4.4):
        entrance.add(cylinder(.42,.45,C["roof"],position=(x,-.45,0)),
                     cylinder(.35,.08,C["soil"],position=(x,-.45,.45)),
                     box(.13,.13,1.3,C["dark_wood"],position=(x,-.45,.53)),
                     box(.14,.55,.08,C["leaf"],position=(x-.18,-.45,1.25),rotation=(0,0,35)),
                     box(.14,.55,.08,C["light_leaf"],position=(x+.18,-.45,1.34),rotation=(0,0,-35)))

    return entrance


def create_environment():
    environment = Node("Environment")

    environment.add(
        create_ground(),
        create_paths(),
        create_entrance()
    )

    return environment
