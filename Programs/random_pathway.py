import pygame
import random
import numpy as np
import matplotlib.pyplot as plt

# 1. define the grid style/size
# 2. define our clock/time
# 3. make our game loop
# 4. use matplotlib for graph
# Keep note that our graphics are 32x32

n = 50
cell_size = 10
width, height = n * cell_size, n * cell_size

pygame.init()
screen = pygame.display.set_mode((width, height))

WHITE = (255, 255, 255)
GREEN = (0, 0, 255)

# Keep note of our possible movements for later...
movement = [(0, 1), (1, 0), (-1, 0), (0, -1)]

def draw_grid():
    for X in range(0, width, cell_size):
        for Y in range(0, height, cell_size):
            rect = pygame.Rect(X, Y, cell_size, cell_size)
            pygame.draw.rect(screen, WHITE, rect, 1)

def draw_cell(X, Y):
    rect = pygame.Rect(X * cell_size, Y * cell_size, cell_size, cell_size)
    pygame.draw.rect(screen, GREEN, rect)

# our game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
