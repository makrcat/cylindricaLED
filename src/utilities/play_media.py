import asyncio
import time

import config
from display import driver
from utilities import media_files


async def play_media(file_name):
    path = media_files.get_path(file_name)
    frame_data = bytearray(driver.FRAME_SIZE_BYTES)

    with open(path, "rb") as animation:
        frames_per_second = animation.read(1)[0]
        frame_time_ms = 1000 // frames_per_second

        while True:
            start_time = time.ticks_ms()
            bytes_read = animation.readinto(frame_data)

            if bytes_read != driver.FRAME_SIZE_BYTES:
                animation.seek(1)  # back to the first frame, skipping the FPS
                await asyncio.sleep_ms(10)
                continue

            driver.show_frame(frame_data)

            time_used = time.ticks_diff(time.ticks_ms(), start_time)
            await asyncio.sleep_ms(max(frame_time_ms - time_used, 1))