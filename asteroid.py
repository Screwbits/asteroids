from circleshape import *
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def split(self) -> None:
        self.kill() # It'll always destroy itself even if it splits

        if self.radius <= ASTEROID_MIN_RADIUS: # Base case for the smallest one
            return
        else:
            log_event("asteroid_split")
            new_direction_angle = random.uniform(20, 50) # This just grabs the new angle
            new_vecolity_asteroid_1 = self.velocity.rotate(new_direction_angle)
            new_vecolity_asteroid_2 = self.velocity.rotate(-1*new_direction_angle)

            new_asteroids_radius = self.radius - ASTEROID_MIN_RADIUS

            # Now for some new asteroids
            asteroid_1 = Asteroid(self.position.x, self.position.y, new_asteroids_radius)
            asteroid_2 = Asteroid(self.position.x, self.position.y, new_asteroids_radius)

            asteroid_1.velocity = new_vecolity_asteroid_1 * 1.2
            asteroid_2.velocity = new_vecolity_asteroid_2 * 1.2


    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)