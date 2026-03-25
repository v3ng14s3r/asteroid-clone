import random

from logger import log_event
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            first_new_asteroid_velocity = self.velocity.rotate(angle)
            second_new_asteroid_velocity = self.velocity.rotate(-angle)
            smaller_asteroids_radius = self.radius - ASTEROID_MIN_RADIUS
            first_asteroid = Asteroid(self.position.x, self.position.y, smaller_asteroids_radius)
            second_asteroid = Asteroid(self.position.x, self.position.y, smaller_asteroids_radius)
            first_asteroid.velocity = first_new_asteroid_velocity * 1.2
            second_asteroid.velocity = second_new_asteroid_velocity * 1.2