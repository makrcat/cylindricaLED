GAMMA = 2.2
BRIGHTNESS = 0.04
# IMPORTANT NOTE!!! If you're using breadboard wires, do not make this
# too bright. your dupont wires are rated for 1A, and with 203 Neopixels
# it will hit like, 12.2Amps. Low brightness is frequently enough :)

def correct_channel(value: int) -> int:
    fraction = value / 255
    c_fraction = fraction ** GAMMA # so like 0.1 -> 0.01
    # this is because middle is already very bright so
    # we're making 0.5 -> about 0.25, which looks more like 0.5 to the human eye
    return round(c_fraction * 255 * BRIGHTNESS)


def correct_color(color: tuple[int, int, int]) -> tuple[int, int, int]:
    red, green, blue = color
    c_red = correct_channel(red)
    c_green = correct_channel(green)
    c_blue = correct_channel(blue)
    return (c_red, c_green, c_blue)