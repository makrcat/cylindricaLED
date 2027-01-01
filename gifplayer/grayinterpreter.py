import time

from machine import Pin
from neopixel import NeoPixel

from gifplayer.gamma import correct_color

data_pin = 21
num_leds = 203
bytes_per_frame = num_leds  # one byte per LED

frames_per_second = 30
frame_time_us = 1000000 // frames_per_second  # microseconds

np = NeoPixel(Pin(data_pin, Pin.OUT), num_leds)

red_table = bytearray(256)
green_table = bytearray(256)
blue_table = bytearray(256)

for value in range(256):
    red_table[value] = correct_color((value, 0, 0))[0]
    green_table[value] = correct_color((0, value, 0))[1]
    blue_table[value] = correct_color((0, 0, value))[2]

levels = bytearray(bytes_per_frame)

while True:
    with open("bapple_bw.bin", "rb") as input_file:
        while True:
            start_time = time.ticks_us()

            bytes_read = input_file.readinto(levels)
            if bytes_read != bytes_per_frame:
                break

            for led_number in range(num_leds):
                level = levels[led_number]

                red = red_table[level]
                green = green_table[level]
                blue = blue_table[level]

                np[led_number] = (red, green, blue)

            np.write()

            time_used = time.ticks_diff(time.ticks_us(), start_time)
            time_left = frame_time_us - time_used

            if time_left > 0:
                time.sleep_us(time_left)
            else:
                print("Too slow, frame took", time_used, "us")