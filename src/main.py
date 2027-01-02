import asyncio
import random

from system import wifi
from system.mode_manager import ModeManager
from system.web_server import WebServer


async def main():
    ip_address = await wifi.connect()

    mode_manager = ModeManager()
    web_server = WebServer(mode_manager)
    
    port = random.randint(8000, 9000)
    await web_server.start(port)

    print("page: http://" + ip_address + ":" + str(port))

    while True:
        await asyncio.sleep(1)


asyncio.run(main())