from machine import Pin
from neopixel import NeoPixel
import time

DATA_PIN = 21
NUM_LEDS = 200
BRIGHTNESS = 0.1

np = NeoPixel(Pin(DATA_PIN, Pin.OUT), NUM_LEDS)

color = (int(255 * BRIGHTNESS), 0, int(120 * BRIGHTNESS))

while True:
    for i in range(NUM_LEDS):
        np[i] = color
        np.write()
        time.sleep_ms(40)
        np[i] = (0, 0, 0)

