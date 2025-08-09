import pygame
import random
pygame.init()

screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Two Sprites with Changing Colors")

RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)

class MySprite(pygame.sprite.Sprite):
    def __init__(self, color, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.original_color = color  

    def change_color(self, new_color):
        self.image.fill(new_color)

sprite1 = MySprite(RED, 100, 200, 50, 50)
sprite2 = MySprite(BLUE, 300, 200, 50, 50)

all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1, sprite2)

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:  
                
                colors = [RED, BLUE, GREEN]
                sprite1.change_color(random.choice(colors)) 
                sprite2.change_color(random.choice(colors)) 
    all_sprites.update()

    screen.fill(WHITE)

    all_sprites.draw(screen)

    pygame.display.flip()

    clock.tick(60)
pygame.quit()