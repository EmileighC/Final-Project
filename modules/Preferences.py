# Will hold our preferences for music (turning it on/off) but is mostly just the screen/menu!
import pygame


class Preferences:
    def __init__(self, screen: pygame.Surface, MusicState: bool = True):
        self.screen = screen
        self.MusicState = MusicState
        self.is_active = False
