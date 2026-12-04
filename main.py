import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import *
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():

    # print welcome message
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # set position to center screen
    x: float = SCREEN_WIDTH / 2
    y: float = SCREEN_HEIGHT / 2

    # create sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # add groups to object containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)


    # intialize objects
    player = Player(x,y)
    AsteroidField()
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # game loop
    while True:
        log_state()
        # check for game quit
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # wipe screen to remove previous drawings
        screen.fill("black")

        # update objects
        updatable.update(dt)

        # check for collisions
        for obj in asteroids:
            if player.collides_with(obj):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(obj):
                    log_event("asteroid_shot")
                    shot.kill()
                    obj.split()

        # draw objects on screen
        for sprite in drawable:
            sprite.draw(screen)

        # ???
        pygame.display.flip()

        # clock tick
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
