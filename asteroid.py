from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.wrap()
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event('asteroid_split')
        rot = random.uniform(20,50)
        new1 = self.velocity.rotate(rot)
        new2 = self.velocity.rotate(-rot)
        newrad = self.radius - ASTEROID_MIN_RADIUS
        newa1 = Asteroid(self.position.x, self.position.y, newrad)
        newa2 = Asteroid(self.position.x, self.position.y, newrad)
        newa1.velocity = new1 * 1.2
        newa2.velocity = new2 * 1.2
