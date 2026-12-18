from src.stringwalk.window import window
import pygame


class Menu:
    def __init__(self, properties):
        self.properties = {
            "background": (25, 25, 25)
            # "background": "assets/video/lobby.mp4"
        }
    
    def frame(self):
        window.fill(self.properties["background"])


class MainMenu(Menu):
    def __init__(self):
        super().__init__(properties={})

class SettingsMenu(Menu):
    def __init__(self):
        super().__init__(properties={})