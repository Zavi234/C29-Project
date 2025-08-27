import pygame
import random

pygame.init()

WIDTH = 600
HEIGHT = 300

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Digital Photo Frame")

images = [
    pygame.image.load("image1.jpg"),
    pygame.image.load("image2.jpg"),
    pygame.image.load("image3.jpg"),
    pygame.image.load("image4.jpg"),
    pygame.image.load("image5.jpg")
]

random_img = random.choice(images)

running = True

while running:
    screen.blit(random_img, (0,0))
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            random_img = random.choice(images)

pygame.quit()