import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen_color = 'white'

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Game screen')

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(screen_color) 
    pygame.display.update()
pygame.quit()
sys.exit()
