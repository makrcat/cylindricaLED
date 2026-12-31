from PIL import Image, ImageOps, ImageSequence

input_img = "rick.gif"
output_path = "rick.bin"

image_w = 220
image_h = 165

num = 203
leds_per_turn = 19.2  # manual calibration
physical_rows = 11

brightness = 0.8

each_rect_w = image_w / leds_per_turn
each_rect_h = image_h / physical_rows


def get_rect_topleft(led_number):
    # the strip is a spiral, so turns can be fractional (like 2.3)
    turns = led_number / leds_per_turn

    top = turns * each_rect_h
    left = (led_number % leds_per_turn) * each_rect_w

    return left, top


def average_rectangle(image, left, top):
    start_x = round(left)
    end_x = round(left + each_rect_w)
    start_y = round(top)
    end_y = round(top + each_rect_h)

    red_total = 0
    green_total = 0
    blue_total = 0
    pixel_count = 0

    for y in range(start_y, end_y):
        # skip rows that slant below the image
        if y >= image_h:
            continue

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


gif = Image.open(input_img)
frame_count = 0

with open(output_path, "wb") as output_file:
    for image in ImageSequence.Iterator(gif):
        rgb_image = image.convert("RGB")
        resized_image = ImageOps.fit(rgb_image, (image_w, image_h))

        colors = bytearray(num * 3)

        for led_number in range(num):
            left, top = get_rect_topleft(led_number)
            red, green, blue = average_rectangle(resized_image, left, top)

            first_byte = led_number * 3
            colors[first_byte] = round(red * brightness)
            colors[first_byte + 1] = round(green * brightness)
            colors[first_byte + 2] = round(blue * brightness)

        output_file.write(colors)

        frame_count = frame_count + 1
        print("frame:", frame_count)

print("saved", frame_count, "frames to", output_path)