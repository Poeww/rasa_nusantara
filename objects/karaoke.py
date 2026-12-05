
from config import COLORS as C, POSITIONS

from core.scene import Node
from core.primitives import box, cylinder, sphere, roof


def create_stage():
    stage = Node("Stage Structure")

    stage.add(
        box(
            12, 8, 0.2,
            C["stone"],
            name="Stage Foundation"
        ),
        box(
            10, 4.5, 0.55,
            C["wood"],
            position=(0, 1.3, 0.2)
        ),
        box(
            9.5, 0.3, 3.5,
            C["dark_wood"],
            position=(0, 3.3, 0.75)
        )
    )

    for x in [-4.7, 4.7]:
        for y in [-0.7, 3.3]:
            stage.add(
                box(
                    0.4, 0.4, 3.8,
                    C["dark_wood"],
                    position=(x, y, 0.75)
                )
            )

    for y in [-0.7, 3.3]:
        stage.add(
            box(
                10, 0.3, 0.3,
                C["wood"],
                position=(0, y, 4.25)
            )
        )

    for x in [-4.7, 4.7]:
        stage.add(
            box(
                0.3, 4.4, 0.3,
                C["wood"],
                position=(x, 1.3, 4.25)
            )
        )

    stage.add(
        box(
            2.6, 0.5, 0.18,
            C["stone"],
            position=(0, -1.7, 0.2)
        ),
        box(
            2.6, 0.5, 0.36,
            C["stone"],
            position=(0, -1.2, 0.2)
        )
    )

    return stage


def create_pavilion_roof():
    pavilion_roof = Node(
        "Pavilion Roof",
        position=(0, 1.3, 4.55)
    )

    pavilion_roof.add(
        roof(
            11, 5.5,
            6, 1.5, 1.5,
            C["roof"]
        ),
        roof(
            6.4, 1.9,
            3, 0.3, 0.9,
            C["roof"],
            position=(0, 0, 1.5)
        )
    )

    return pavilion_roof


def create_television():
    television = Node(
        "Karaoke TV",
        position=(0, 3.0, 1.5)
    )

    television.add(
        box(
            4.6, 0.3, 2.4,
            C["black"],
            name="TV Frame"
        ),
        box(
            4.2, 0.05, 2.0,
            "#416C85",
            position=(0, -0.18, 0.2),
            name="TV Screen"
        )
    )

    for index, width in enumerate([2.8, 3.2, 2.4]):
        television.add(
            box(
                width, 0.025, 0.08,
                C["cream"],
                position=(
                    0,
                    -0.22,
                    0.65 + index * 0.35
                )
            )
        )

    return television


def create_speaker(position):
    speaker = Node(
        "Speaker",
        position=position
    )

    speaker.add(
        box(
            0.9, 0.8, 2.0,
            C["black"]
        )
    )

    for z, radius in [(0.5, 0.28), (1.4, 0.2)]:
        speaker.add(
            cylinder(
                radius, 0.06,
                C["metal"],
                position=(0, -0.41, z),
                rotation=(90, 0, 0)
            ),
            cylinder(
                radius * 0.65, 0.04,
                "#45494C",
                position=(0, -0.47, z),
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
            0.3, 0.08,
            C["black"]
        ),
        cylinder(
            0.055, 1.45,
            C["metal"]
        ),
        cylinder(
            0.08, 0.3,
            C["black"],
            position=(0, 0, 1.4),
            rotation=(20, 0, 0)
        ),
        sphere(
            0.12,
            C["metal"],
            position=(0, -0.1, 1.68)
        )
    )

    return microphone


def create_equipment():
    equipment = Node("Karaoke Equipment")

    equipment.add(
        create_television(),
        create_speaker((-3.6, 2.3, 0.75)),
        create_speaker((3.6, 2.3, 0.75)),
        create_microphone((0, 0, 0.75))
    )

    return equipment


def create_bench(position):
    bench = Node(
        "Audience Bench",
        position=position
    )

    bench.add(
        box(
            2.1, 0.65, 0.15,
            C["wood"],
            position=(0, 0, 0.45)
        ),
        box(
            2.1, 0.12, 0.5,
            C["dark_wood"],
            position=(0, -0.27, 0.6)
        )
    )

    for x in [-0.8, 0.8]:
        bench.add(
            box(
                0.18, 0.5, 0.45,
                C["dark_wood"],
                position=(x, 0, 0)
            )
        )

    return bench


def create_audience():
    audience = Node("Audience Area")

    for x in [-3.5, 0, 3.5]:
        audience.add(
            create_bench((x, -2.8, 0.2))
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
