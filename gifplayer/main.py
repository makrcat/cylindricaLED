import time

from machine import Pin
from neopixel import NeoPixel

from gifplayer.gamma import correct_color

data_pin = 21
num_leds = 203
bytes_per_led = 3
bytes_per_frame = num_leds * bytes_per_led

frames_per_second = 15
frame_time_us = 1000000 // frames_per_second  # microseconds

np = NeoPixel(Pin(data_pin, Pin.OUT), num_leds)

red_table = bytearray(256)
green_table = bytearray(256)
blue_table = bytearray(256)

for value in range(256):
    red_table[value] = correct_color((value, 0, 0))[0]
    green_table[value] = correct_color((0, value, 0))[1]
    blue_table[value] = correct_color((0, 0, value))[2]

# reuse the same buffer for every frame to save memory
colors = bytearray(bytes_per_frame)

while True:
    with open("bapple.bin", "rb") as input_file:
        while True:
            start_time = time.ticks_us()

            bytes_read = input_file.readinto(colors)
            if bytes_read != bytes_per_frame:
                break

            for led_number in range(num_leds):
                first_byte = led_number * bytes_per_led

                file_red = colors[first_byte]
                file_green = colors[first_byte + 1]
                file_blue = colors[first_byte + 2]

                np.buf[first_byte] = green_table[file_green]
                np.buf[first_byte + 1] = red_table[file_red]
                np.buf[first_byte + 2] = blue_table[file_blue]

            np.write()

            time_used = time.ticks_diff(time.ticks_us(), start_time)
            time_left = frame_time_us - time_used

            if time_left > 0:
                time.sleep_us(time_left)
            else:
                print("Too slow, frame took", time_used, "us")