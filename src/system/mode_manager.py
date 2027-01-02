import asyncio


class ModeManager:
    def __init__(self):
        self.current_task = None

    def switch_to(self, mode):
        if self.current_task is not None:
            self.current_task.cancel()

        self.current_task = asyncio.create_task(mode.run())