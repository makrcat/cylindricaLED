from machine import Pin
from neopixel import NeoPixel

import config
from display.gamma import correct_color

FRAME_SIZE_BYTES = config.LED_COUNT * 3
COLUMNS = 19

pixels = NeoPixel(Pin(config.DATA_PIN, Pin.OUT), config.LED_COUNT)

red_table = bytearray(256)
green_table = bytearray(256)
blue_table = bytearray(256)

for value in range(256):
    red_table[value] = int(correct_color((value, 0, 0))[0] * config.BRIGHTNESS)
    green_table[value] = int(correct_color((0, value, 0))[1] * config.BRIGHTNESS)
    blue_table[value] = int(correct_color((0, 0, value))[2] * config.BRIGHTNESS)


def set_led(led_number: int, color: tuple[int, int, int]):
    first_byte = led_number * 3
    red, green, blue = color
    pixels.buf[first_byte] = green_table[green]
    pixels.buf[first_byte + 1] = red_table[red]
    pixels.buf[first_byte + 2] = blue_table[blue]


def set_pixel(column: int, row: int, color: tuple[int, int, int]):
    turns_along_strip = row + column / COLUMNS
    led_number = round(turns_along_strip * config.LEDS_PER_TURN)

    if 0 <= led_number < config.LED_COUNT:
        red, green, blue = color
        set_led(led_number, color=(red, green, blue))
    else:
        raise ValueError(f"Invalid pixel coordinates! column={column}, row={row}, led_number={led_number}")
        


def set_image(image: list[list[tuple[int, int, int]]]):
    image_height = len(image)
    image_width = len(image[0])

    for led_number in range(config.LED_COUNT):
        turns_along_strip = led_number / config.LEDS_PER_TURN
        turn_number = int(turns_along_strip)
        fraction_around = turns_along_strip - turn_number

        column = int(fraction_around * image_width)
        row = int(turn_number * image_height / config.ROWS)

        red, green, blue = image[row][column]
        set_led(led_number, color=(red, green, blue))


def show():
    pixels.write()


def show_frame(frame_data):
    for led_number in range(config.LED_COUNT):
        first_byte = led_number * 3
        color = (frame_data[first_byte],
                frame_data[first_byte + 1],
                frame_data[first_byte + 2])
        set_led(led_number, color)
    show()