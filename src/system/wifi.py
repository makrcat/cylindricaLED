import asyncio
import network

import wifi_secrets

LOADING_FRAMES = [".__", ".._", "..."]


async def connect() -> str:
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)
    wifi.connect(wifi_secrets.WIFI_NAME, wifi_secrets.WIFI_PASSWORD)

    # Three placeholder characters for the first refresh to replace
    print("Connecting to Wi-Fi ___", end="")
    frame_number = 0

    while not wifi.isconnected():
        dots = LOADING_FRAMES[frame_number]
        print("\b\b\b" + dots, end="")

        frame_number = frame_number + 1
        if frame_number >= len(LOADING_FRAMES):
            frame_number = 0

        await asyncio.sleep_ms(500)

    print()  # move to a new line when finished

    ip_address = wifi.ifconfig()[0]
    return ip_address