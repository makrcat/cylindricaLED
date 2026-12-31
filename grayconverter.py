from PIL import Image, ImageOps, ImageSequence

input_img = "bad apple.gif"
output_path = "bapple_bw.bin"

image_w = 360
image_h = 270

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

    gray_total = 0
    pixel_count = 0

    for y in range(start_y, end_y):
        # skip rows that slant below the image
        if y >= image_h:
            continue

        for x in range(start_x, end_x):
            wrapped_x = x % image_w
            gray = image.getpixel((wrapped_x, y))

            gray_total = gray_total + gray
            pixel_count = pixel_count + 1

    average_gray = gray_total / pixel_count

    return average_gray


gif = Image.open(input_img)
frame_count = 0

with open(output_path, "wb") as output_file:
    for image in ImageSequence.Iterator(gif):
        gray_image = image.convert("L") #L is grayscale
        resized_image = ImageOps.fit(gray_image, (image_w, image_h))

        levels = bytearray(num)

        for led_number in range(num):
            left, top = get_rect_topleft(led_number)
            gray = average_rectangle(resized_image, left, top)

            levels[led_number] = round(gray * brightness)

        output_file.write(levels)

        frame_count = frame_count + 1
        print("frame:", frame_count)

print("saved", frame_count, "frames to", output_path)