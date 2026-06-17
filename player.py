from circleshape import *
from constants import *
from shot import *

# Responsible for player variables
class Player(CircleShape):
    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_cooldown_timer = 0

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt: float):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        forward_face = self.triangle()[0] # Get the front part of the triangle
        shot = Shot(forward_face[0], forward_face[1]) # This will spawn it in

        shot_vector = pygame.Vector2(0,1) # Initalize a velocity for the shot
        rotated_shot_vector = shot_vector.rotate(self.rotation) # rotates the shot here
        shot.velocity = rotated_shot_vector # Sets the velocity in the new position
        
        shot.velocity *= PLAYER_SHOOT_SPEED # Makes it go faster

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shoot_cooldown_timer -= dt # decreases shoot timer by Delta Time

        if keys[pygame.K_a]:
            self.rotate(dt*-1 + 0.005)
        if keys[pygame.K_d]:
            self.rotate(dt - 0.005)
        if keys[pygame.K_w]:
            self.move(dt + 0.005)
        if keys[pygame.K_s]:
            self.move(dt*-1 - 0.005)
        if keys[pygame.K_SPACE]:
            if self.shoot_cooldown_timer > 0:
                pass
            else:
                self.shoot()
                self.shoot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS