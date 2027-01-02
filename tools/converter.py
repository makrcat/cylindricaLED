import sys
from pathlib import Path

from PIL import Image, ImageSequence

num = 203
leds_per_turn = 19.2  # manual calibration
physical_rows = 11


def get_rect(led_number, image_w, image_h):
    each_rect_w = image_w / leds_per_turn
    each_rect_h = image_h / physical_rows

    # the strip is a spiral, so turns can be fractional (like 2.3)
    turns = led_number / leds_per_turn

    left = (led_number % leds_per_turn) * each_rect_w
    top = turns * each_rect_h

    return left, top, each_rect_w, each_rect_h


def average_rectangle(image, led_number):
    image_w, image_h = image.size
    left, top, rect_w, rect_h = get_rect(led_number, image_w, image_h)

    # this always samples at least a pixel
    start_x = round(left)
    end_x = max(round(left + rect_w), start_x + 1)
    start_y = min(round(top), image_h - 1)
    end_y = max(round(top + rect_h), start_y + 1)

    end_y = min(end_y, image_h)

    red_total = 0
    green_total = 0
    blue_total = 0
    pixel_count = 0

    for y in range(start_y, end_y):
        for x in range(start_x, end_x):
            wrapped_x = x % image_w
            red, green, blue = image.getpixel((wrapped_x, y))

            red_total = red_total + red
            green_total = green_total + green
            blue_total = blue_total + blue
            pixel_count = pixel_count + 1

    average_red = red_total / pixel_count
    average_green = green_total / pixel_count
    average_blue = blue_total / pixel_count

    return (average_red, average_green, average_blue)


if len(sys.argv) < 2:
    raise ValueError("No input file given!")

input_path = Path(sys.argv[1])

media_folder = Path(__file__).parent.parent / "src" / "user_media"
output_name = input_path.stem.replace(" ", "_") + ".bin"
output_path = media_folder / output_name
gif = Image.open(input_path)
print("image size:", gif.size)




frame_duration_ms = gif.info.get("duration", 0)
if frame_duration_ms > 0:
    frames_per_second = round(1000 / frame_duration_ms)
else:
    frames_per_second = 15




frames_per_second = max(1, min(frames_per_second, 255))
print("fps:", frames_per_second)

frame_count = 0

with open(output_path, "wb") as output_file:
    output_file.write(bytes([frames_per_second]))

    for image in ImageSequence.Iterator(gif):
        rgb_image = image.convert("RGB")
        colors = bytearray(num * 3)

        for led_number in range(num):
            red, green, blue = average_rectangle(rgb_image, led_number)

            first_byte = led_number * 3
            colors[first_byte] = round(red)
            colors[first_byte + 1] = round(green)
            colors[first_byte + 2] = round(blue)

        output_file.write(colors)

        frame_count = frame_count + 1
        print("frame:", frame_count)

print("saved", frame_count, "frames to", output_path)