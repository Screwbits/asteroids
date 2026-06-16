import pygame
from constants import *
from logger import log_state
from player import *
# I'm going to be making a python game =D

def main():
    pygame.init() # The whole reason this works
    clock = pygame.time.Clock() # We calculating the FPS in this Beyotch
    dt:float = 0.0 # Delta Time
    updatable = pygame.sprite.Group() # The updatable objects
    drawable = pygame.sprite.Group() # The drawable objects
    Player.containers = (updatable, drawable) # Groups the player in these two containers
    player_triangle = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2) # The player is a triangle, duh
    
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    # This is for the screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # This will be the game Loop
    while True:
        for thing in updatable: # updates whatever thing is in the "updatable" group
            thing.update(dt)
        
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")

        for thing in drawable: # updates whatever thing is in the "drawable" group
            thing.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
