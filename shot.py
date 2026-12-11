from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH, SCREEN_WIDTH, SCREEN_HEIGHT
import pygame


class Shot(CircleShape):
    def __init__(self, x: float, y: float):
        super().__init__(x, y, SHOT_RADIUS)


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt
        if self.position.x < 0:
            self.kill()
        if self.position.x > SCREEN_WIDTH:
            self.kill()
        if self.position.y < 0:
            self.kill()
        if self.position.y > SCREEN_HEIGHT:
            self.kill()
