from machine import Pin
from neopixel import NeoPixel

data_pin = 21
num_leds = 200
brightness = 0.1
led_per_turn = 19.4

np = NeoPixel(Pin(data_pin, Pin.OUT), num_leds)

color = (int(255 * brightness), 0, int(120 * brightness))

np.fill((0, 0, 0))

turn_number = 0
led_number = 0

while led_number < num_leds:
    np[led_number] = color
    turn_number = turn_number + 1
    led_number = round(turn_number * led_per_turn)

np.write()