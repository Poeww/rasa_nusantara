
from config import COLORS as C, POSITIONS

from core.scene import Node
from core.primitives import box, cylinder, sphere
from objects.cafe import create_roof_mesh


def create_stage():
    stage = Node("Stage Structure")

    stage.add(
        box(
            12, 8, 0.2,
            C["stone"],
            name="Pavilion Foundation"
        )
    )

    for x in range(5):
        for y in range(3):
            stage.add(
                box(
                    2, 1.5, 0.55,
                    C["wood"],
                    position=(
                        -4 + x * 2,
                        -0.2 + y * 1.5,
                        0.2
                    )
                )
            )

    for x in range(10):
        for z in range(5):
            stage.add(
                box(
                    0.95, 0.2, 0.7,
                    C["cream"],
                    position=(
                        -4.275 + x * 0.95,
                        3.3,
                        0.75 + z * 0.7
                    )
                )
            )

    for x in [-4.7, 4.7]:
        for y in [-0.7, 3.3]:
            stage.add(
                box(
                    0.65, 0.65, 0.3,
                    C["stone"],
                    position=(x, y, 0.75)
                ),
                box(
                    0.35, 0.35, 3.5,
                    C["dark_wood"],
                    position=(x, y, 1.05)
                )
            )

    for y in [-0.7, 3.3]:
        stage.add(
            box(
                10, 0.3, 0.3,
                C["dark_wood"],
                position=(0, y, 4.25)
            )
        )

    for x in [-4.7, 4.7]:
        stage.add(
            box(
                0.3, 4.4, 0.3,
                C["dark_wood"],
                position=(x, 1.3, 4.25)
            )
        )

    stage.add(
        box(
            3.5, 0.6, 0.25,
            C["stone"],
            position=(0, -1.7, 0.2)
        ),
        box(
            3.5, 0.5, 0.5,
            C["wood"],
            position=(0, -1.2, 0.2)
        )
    )

    return stage


def create_pavilion_roof():
    roof = Node(
        "Pavilion Roof",
        position=(0, 1.3, 4.55)
    )

    roof.add(
        create_roof_mesh(
            11.5, 5.8,
            6.5, 2.2,
            1.3,
            C["roof"]
        ),
        create_roof_mesh(
            6.7, 2.4,
            2.5, 0.3,
            1.4,
            "#B87350",
            position=(0, 0, 1.3)
        ),
        box(
            2.7, 0.3, 0.15,
            C["dark_wood"],
            position=(0, 0, 2.7)
        )
    )

    return roof


def create_tv():
    tv = Node(
        "Karaoke TV",
        position=(0, -0.35, 0.85)
    )

    tv.add(
        box(
            4.8, 0.25, 2.5,
            C["black"],
            name="TV Frame"
        )
    )

    for row in range(5):
        for col in range(10):
            tv.add(
                box(
                    0.44, 0.04, 0.42,
                    "#7041A2",
                    position=(
                        -1.98 + col * 0.44,
                        -0.16,
                        0.2 + row * 0.42
                    ),
                    name="TV Screen"
                )
            )

    lyric_lines = [
        (2.8, 1.65, "#FFFFFF"),
        (3.4, 1.25, "#FFDA82"),
        (2.5, 0.85, "#FFFFFF")
    ]

    for width, z, color in lyric_lines:
        tv.add(
            box(
                width, 0.035, 0.09,
                color,
                position=(0, -0.205, z),
                name="Karaoke Lyric"
            )
        )

    tv.add(
        box(
            0.1, 0.035, 0.08,
            "#68D391",
            position=(2.1, -0.15, 0.07),
            name="Power Indicator"
        )
    )

    return tv


def create_speaker(position):
    speaker = Node(
        "Karaoke Speaker",
        position=position
    )

    speaker.add(
        box(
            0.85, 0.7, 1.8,
            C["black"],
            name="Speaker Cabinet"
        ),
        cylinder(
            0.3, 0.06,
            "#565B60",
            position=(0, -0.35, 0.55),
            rotation=(90, 0, 0)
        ),
        cylinder(
            0.23, 0.06,
            "#565B60",
            position=(0, -0.35, 1.3),
            rotation=(90, 0, 0)
        ),
        cylinder(
            0.12, 0.025,
            "#252525",
            position=(0, -0.42, 0.55),
            rotation=(90, 0, 0)
        ),
        cylinder(
            0.09, 0.025,
            "#252525",
            position=(0, -0.42, 1.3),
            rotation=(90, 0, 0)
        )
    )

    return speaker


def create_microphone(position):
    microphone = Node(
        "Microphone",
        position=position
    )

    microphone.add(
        cylinder(
            0.25, 0.08,
            C["black"],
            name="Microphone Base"
        ),
        cylinder(
            0.045, 1.35,
            C["metal"],
            position=(0, 0, 0.08),
            name="Microphone Stand"
        ),
        cylinder(
            0.08, 0.35,
            C["black"],
            position=(0, 0, 1.43),
            rotation=(65, 0, 0)
        ),
        sphere(
            0.115,
            "#777D82",
            segments=12,
            rings=8,
            position=(0, -0.32, 1.58),
            name="Microphone Head"
        )
    )

    return microphone


def create_equipment():
    equipment = Node("Karaoke Equipment")

    equipment.add(
        create_tv(),
        create_speaker((-3.65, 2.0, 0.75)),
        create_speaker((3.65, 2.0, 0.75)),
        create_microphone((-1.1, 0, 0.75)),
        create_microphone((1.1, 0, 0.75))
    )

    return equipment


def create_bench(position):
    bench = Node(
        "Audience Bench",
        position=position
    )

    for x in [-0.85, 0.85]:
        for y in [-0.25, 0.25]:
            bench.add(
                box(
                    0.15, 0.15, 0.45,
                    C["dark_wood"],
                    position=(x, y, 0)
                )
            )

    bench.add(
        box(
            2.3, 0.75, 0.15,
            C["wood"],
            position=(0, 0, 0.45)
        ),
        box(
            2.3, 0.12, 0.55,
            C["dark_wood"],
            position=(0, -0.32, 0.6)
        )
    )

    return bench


def create_audience():
    audience = Node("Audience Area")

    for x in [-3.5, 0, 3.5]:
        audience.add(
            create_bench(
                (x, -2.9, 0.2)
            )
        )

    return audience


def create_karaoke():
    karaoke = Node(
        "Karaoke Pavilion",
        position=POSITIONS["karaoke"]
    )

    karaoke.add(
        create_stage(),
        create_pavilion_roof(),
        create_equipment(),
        create_audience()
    )

    return karaoke
