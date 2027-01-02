from utilities.play_media import play_media


class PlayMediaMode:
    def __init__(self, file_name):
        self.file_name = file_name

    async def run(self):
        await play_media(self.file_name)