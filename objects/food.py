"""Small low-poly food props for the market and cafe tables."""
from config import COLORS as C
from core.scene import Node
from core.primitives import box, cylinder, sphere


def create_gudeg_plate(position=(0, 0, 0)):
    plate = Node("Gudeg Plate", position=position)
    plate.add(cylinder(.34, .05, C["cream"], segments=12),
              cylinder(.27, .03, "#D9D0BD", segments=12, position=(0, 0, .05)),
              sphere(.18, "#F5F0DE", position=(-.07, 0, .16), scale=(1.25, 1, .5)),
              sphere(.13, "#9A5B32", position=(.10, .02, .13), scale=(1.2, .8, .65)),
              sphere(.09, "#B9783E", position=(.13, -.09, .14)),
              sphere(.095, "#E5B747", position=(-.10, .10, .14), scale=(1, 1, .65)),
              sphere(.057, "#FFF1C7", position=(-.10, .10, .18)))
    return plate


def create_sate_plate(position=(0, 0, 0)):
    serving = Node("Sate Serving", position=position)
    serving.add(box(.62, .32, .045, C["wood"]))
    for row in range(2):
        y = -.08 + row * .16
        serving.add(box(.36, .025, .025, "#D8B77A", position=(0, y, .06)))
        for i in range(4):
            x = -.13 + i * .09
            serving.add(box(.075, .09, .065, "#925332", position=(x, y, .095)))
    serving.add(sphere(.09, "#6F3D24", position=(.22, .1, .08), scale=(1, .7, .4)))
    return serving


def create_cafe_food(position=(0, 0, 0)):
    meal = Node("Cafe Table Food", position=position)
    for x in (-.32, .32):
        meal.add(cylinder(.22, .035, C["cream"], segments=12, position=(x, 0, 0)),
                 cylinder(.16, .025, "#D9D0BD", segments=12, position=(x, 0, .035)),
                 sphere(.12, "#E7B64C", position=(x, 0, .13), scale=(1.2, .8, .45)))
    for x in (-.56, .56):
        meal.add(cylinder(.095, .24, "#B9DDE0", segments=10, position=(x, .12, .02)),
                 cylinder(.105, .03, C["cream"], segments=10, position=(x, .12, .26)))
    return meal


def add_cafe_food(table):
    # The tabletop is at z=0.97 + its parent table position.
    table.add(create_cafe_food((0, 0, 1.12)))
