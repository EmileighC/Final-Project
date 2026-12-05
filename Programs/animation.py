# will hold our ghosts walking animation

# 1. make new folders for updated "down", "up", "left", "right" sprites that include the movement
# 2. use time and ticking to make animation happen

import pygame
from sys import exit

pygame.init()
screen = pygame.display.set_mode((400, 400))

class Player:
    def __init__(self, Screen: pygame.Surface, image_path):
        self.screen = Screen
        self.image = {
            'up': [(pygame.image.load(f"{image_path}/Up/{i}.png").convert_alpha()) for i in range(10, 12)],
            'down': [pygame.image.load(f"{image_path}/Down/{i}.png").convert_alpha() for i in range(1, 3)],
            'left': [pygame.image.load(f"{image_path}/Left/{i}.png").convert_alpha() for i in range(4, 6)],
            'right': [pygame.image.load(f"{image_path}/Right/{i}.png").convert_alpha() for i in range(7, 9)]
        }
        self.direction = 'down'
        self.is_pressed = False

    def animate(self, TimePassed):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.direction = 'up'
            self.is_pressed = True
        elif keys[pygame.K_DOWN]:
            self.direction = 'down'
            self.is_pressed = True
        elif keys[pygame.K_LEFT]:
            self.direction = 'left'
            self.is_pressed = True
        elif keys[pygame.K_RIGHT]:
            self.direction = 'right'
            self.is_pressed = True
        else:
            self.is_pressed = False
        rect = [self.image[self.direction][i].get_rect(center=(200, 200)) for i in range(4)]
        if self.is_pressed:
            frame_index = int((int(TimePassed) % 400) / 100)
            self.screen.blit(self.image[self.direction][frame_index], rect[frame_index])
        else:
            self.screen.blit(self.image[self.direction][0], rect[0])


player = Player(screen, "../../Images/Player")
start_ticks = pygame.time.get_ticks()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill("Black")
    player.animate(pygame.time.get_ticks() - start_ticks)

    pygame.display.update()
