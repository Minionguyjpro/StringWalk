from src.stringwalk.menu import MainMenu, SettingsMenu
import pygame, sys


class Game:
    MENUS = {
        "main": MainMenu(),
        "settings": SettingsMenu()
    }

    def __init__(self):
        self.events = []
        self.active_menu = self.MENUS["main"]

    def tick(self):
        self.events = pygame.event.get()
        for event in self.events:
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit() 

    def frame(self):
        self.active_menu.frame()
        pygame.display.flip()

    def loop(self):
        while True:
            self.tick()
            self.frame()