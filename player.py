import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_COOLDOWN_SECONDS, PLAYER_RADIUS, PLAYER_SHOOT_SPEED, PLAYER_SPEED, PLAYER_TURN_SPEED, SHOT_RADIUS
from shot import Shot

# How works the update position cycle:
# The main loop calls player.update(dt) every frame, which checks for key presses 
# and updates the player's rotation accordingly. 
# The player.draw(screen) method is called every frame 
# to render the player's triangle on the screen based on its 
# current position and rotation. 
# The player's position is not updated in this code snippet, 
# but it can be added later to allow movement.
class Player(CircleShape):
    """ Player is represented as a triangle but the hitbox is a circle for simplicity. """
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
    
    def rotate(self, dt):
        self.rotation += dt * PLAYER_TURN_SPEED
    
    def move(self, dt):
        # This makes the unit vector point in the direction the player is facing.
        unit_vector = pygame.Vector2(0, 1).rotate(self.rotation)
        # This scales the unit vector by the player's speed to get the velocity vector.
        # A greater vector (high speed) will change the position more than a smaller vector (low speed).
        # This is point product of the unit vector and the speed scalar.
        unit_vector_with_speed = unit_vector * PLAYER_SPEED * dt
        # now we update the position adding vectors
        self.position += unit_vector_with_speed
    
    def shoot(self):
        # This makes the unit vector point in the direction the player is facing.
        unit_vector = pygame.Vector2(0, 1).rotate(self.rotation)
        # This scales the unit vector by the player's shoot speed to get the velocity vector.
        # A greater vector (high speed) will change the position more than a smaller vector (low speed).
        # This is point product of the unit vector and the shoot speed scalar.
        unit_vector_with_speed = unit_vector * PLAYER_SHOOT_SPEED
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot.velocity = unit_vector_with_speed
    
    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotation -= dt * PLAYER_TURN_SPEED
        if keys[pygame.K_d]:
            self.rotation += dt * PLAYER_TURN_SPEED
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.cooldown <= 0:
                self.shoot()
                self.cooldown = PLAYER_COOLDOWN_SECONDS    
        self.cooldown -= dt
