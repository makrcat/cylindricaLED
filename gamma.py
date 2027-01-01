GAMMA = 2.2
BRIGHTNESS = 0.04

# had claude do this. idk what it does but it works
# OK YOU DO NEED THIS FOR BRIGHTNESS
def correct_channel(value):
    fraction = value / 255
    c_fraction = fraction ** GAMMA
    return round(c_fraction * 255 * BRIGHTNESS)


def correct_color(color):
    red, green, blue = color
    c_red = correct_channel(red)
    c_green = correct_channel(green)
    c_blue = correct_channel(blue)
    return (c_red, c_green, c_blue)