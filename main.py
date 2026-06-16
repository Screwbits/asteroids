import pygame
from constants import *
from logger import log_state
from player import *
# I'm going to be making a python game =D

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt:float = 0.0
    player_triangle = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    # This is for the screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # This will be the game Loop
    while True:
        player_triangle.update(dt)
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")

        # The player
        player_triangle.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
