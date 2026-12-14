# https://realpython.com/pygame-a-primer/

import pygame  # noqa: I001
import random 

# constants are referenced pygame.K_UP etc, but just importing them from pygame.locals can allow you to drop the pygame. at the beginning
from pygame.locals import (
    K_UP, 
    K_DOWN, 
    K_LEFT, 
    K_RIGHT, 
    K_ESCAPE, 
    KEYDOWN, 
    QUIT
)

pygame.init()

SCREEN_WIDTH = 800 
SCREEN_HEIGHT = 600 

class Player(pygame.sprite.Sprite): 
    def __init__(self): 
        # makes a class that extends from Sprite class default from pygame
        super(Player, self).__init__()  # noqa: UP008

        # defines surface (dimensions), color (fill), and gets dimensions in property called rect
        self.surf = pygame.Surface((75, 25))
        self.surf.fill((255, 255, 255))
        self.rect = self.surf.get_rect()

    def update(self, pressed_keys): 
        if pressed_keys[K_UP]: 
            self.rect.move_ip(0, -5) 
        if pressed_keys[K_DOWN]: 
            self.rect.move_ip(0, 5)
        if pressed_keys[K_LEFT]: 
            self.rect.move_ip(-5, 0)
        if pressed_keys[K_RIGHT]: 
            self.rect.move_ip(5, 0)

        if self.rect.left < 0:  # noqa: PLR1730
            self.rect.left = 0 
        if self.rect.right > SCREEN_WIDTH:  # noqa: PLR1730
            self.rect.right = SCREEN_WIDTH
        if self.rect.top <= 0:  # noqa: PLR1730
            self.rect.top = 0 
        if self.rect.bottom >= SCREEN_HEIGHT:  # noqa: PLR1730
            self.rect.bottom = SCREEN_HEIGHT

class Enemy(pygame.sprite.Sprite): 
    def __init__(self): 
        super(Enemy, self).__init__()  # noqa: UP008
        self.surf = pygame.Surface((20, 10))
        self.surf.fill((255, 255, 255))
        self.rect = self.surf.get_rect(center = (random.randint(SCREEN_WIDTH + 20, SCREEN_WIDTH + 100), 
                                                 random.randint(0, SCREEN_HEIGHT)))
        self.speed = random.randint(5, 20)

    def update(self): 
        self.rect.move_ip(-self.speed, 0)
        if self.rect.right < 0: 
            self.kill()

# establishes screen and dimensions 
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# custom, user-defined event 
# plus one is needed to give it a unique ID 
ADDENEMY = pygame.USEREVENT + 1 
pygame.time.set_timer(ADDENEMY, 250)

# creates a "player" object
player = Player()

enemies = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

clock = pygame.time.Clock()

# variable to keep the loop running 
running = True 

# Main loop 
while running: 
    # Events: user input including key presses, mouse movements, and joystick movements 
    # - All events are placed in the event queue waiting for handling (code is called an event handler)
    # - Every event has a type - KEYDOWN (keypress with variable key), QUIT (closing the window)
    
    for event in pygame.event.get(): 
        if event.type == KEYDOWN: 
            if event.key == K_ESCAPE: 
                running = False 

        elif event.type == QUIT: 
            running = False 

        elif event.type == ADDENEMY: 
            new_enemy = Enemy()
            enemies.add(new_enemy)
            all_sprites.add(new_enemy)

    # listens for any keys pressed
    pressed_keys = pygame.key.get_pressed()
    player.update(pressed_keys)
    enemies.update()

    # screen is black
    screen.fill((0, 0, 0))

    # blit: draws one image (surface) onto another 
    # screen.blit(player.surf, player.rect)

    for entity in all_sprites: 
        screen.blit(entity.surf, entity.rect)

    if pygame.sprite.spritecollideany(player, enemies): 
        player.kill()
        running = False

    # shows the background and the character 
    pygame.display.flip()

    clock.tick(30)

# this line is supposed to place surf in the center, but it's off-center because it places the top-left center at the location given  
# screen.blit(surf, (SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
    
# surf_center = (
#     (SCREEN_WIDTH - surf.get_width())/2, 
#     (SCREEN_HEIGHT - surf.get_height())/2
# )