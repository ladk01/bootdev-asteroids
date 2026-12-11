from turtle import screensize
import pygame
import asteroidfield
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_SPEED
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from circleshape import CircleShape
import sys
from shot import Shot

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Screen height: {SCREEN_HEIGHT}")
    print(f"Screen width: {SCREEN_WIDTH}")
    clock = pygame.time.Clock()
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    player = Player(SCREEN_WIDTH / 2 , SCREEN_HEIGHT / 2)
    AsteroidField()
    lives = 3
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for a in asteroids:
            if a.collides_with(player) == True:
                if player.invuln > 0:
                    continue
                log_event("player_hit")
                lives -= 1
                a.kill()
                player.respawn()
                if lives == 0:
                    print("Game over!")
                    sys.exit()
        for a in asteroids:
            for s in shots:
                if a.collides_with(s) == True:
                    log_event("asteroid_shot")
                    s.kill()
                    a.split()




        for i in drawable:
            i.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
