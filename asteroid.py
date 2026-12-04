import random

import pygame

from circleshape import CircleShape
from constants import *
from logger import *


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        color: str = "white"
        pygame.draw.circle(screen, color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        split_angle = random.uniform(20,50)
        positive_velocity = self.velocity.rotate(split_angle) * 1.2
        negative_velocity = self.velocity.rotate(-split_angle) * 1.2
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        for v in (positive_velocity, negative_velocity):
            asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid.velocity = v
