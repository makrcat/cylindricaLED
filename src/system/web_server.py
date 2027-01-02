import asyncio

from modes.play_media_mode import PlayMediaMode
from utilities import media_files


def build_page():
    page = "<meta name='viewport' content='width=device-width'>"
    page += "<h1>LED lamp</h1>"
    for file_name in media_files.list_animations():
        button = "<p><button onclick=\"fetch('/play/" + file_name + "')\">"
        button += file_name
        button += "</button></p>"
        page += button
    return page


class WebServer:
    def __init__(self, mode_manager):
        self.mode_manager = mode_manager

    async def start(self, port):
        await asyncio.start_server(self.handle_request, "0.0.0.0", port)

    async def handle_request(self, reader, writer):
        request_line = await reader.readline()

        while True:
            header_line = await reader.readline()
            # header line done!!!
            if header_line == b"\r\n" or header_line == b"":
                break

        self.handle_command(request_line.decode())

        writer.write("HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n")
        writer.write(build_page())
        await writer.drain()
        writer.close()
        await writer.wait_closed()

    def handle_command(self, request_line):
        parts = request_line.split(" ")
        if len(parts) < 2:
            return

        path = parts[1]
        if path.startswith("/play/"):
            requested_file = path[len("/play/"):]
            if requested_file in media_files.list_animations():
                self.mode_manager.switch_to(PlayMediaMode(requested_file))