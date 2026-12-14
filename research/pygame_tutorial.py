#  import and initialize the pygame library 
import pygame

pygame.init()

# set up the drawing window, square with 500 pixels on each side 
screen = pygame.display.set_mode([500, 500])

# run until the user asks to quit, GAME LOOP 
running = True 
while running: 

    # did the user click on the window close button?
    # EVENT 
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            running = False 

    # fill the background with white 
    screen.fill((255, 255, 255))

    # draw a solid blue circle in the center
    # screen: the window on which to draw 
    # (0, 0, 255): a tuple containing RGB color values 
    # (250, 250): a tuple specifiying the center coordinates of the circle
    # 75: the radius of the circle 
    # pygame.draw.circle(window, color, center, radius)
    pygame.draw.circle(screen, (0, 0, 255), (250, 250), 75)

    # flip the display 
    pygame.display.flip()


pygame.quit()