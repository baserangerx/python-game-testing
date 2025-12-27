import pygame
from constants import *

class Entity(pygame.sprite.Sprite):
    def __init__(self, colour, size, position, group):
        super().__init__(group)

        self.image = pygame.Surface(size)
        self.image.fill(colour)
        self.rect = self.image.get_rect()
        self.pos = pygame.Vector2(position)
        self.rect.center = round(self.pos)

class Player(Entity):
    speed = 64
    def __init__(self, colour, size, position, group):
        super().__init__(colour, size, position, group)
    
    def update(self, dt):
        self.velocity = pygame.Vector2(0,0)

        keys = pygame.key.get_pressed()

        direction = pygame.Vector2(-keys[pygame.K_a] + keys[pygame.K_d],-keys[pygame.K_w] + keys[pygame.K_s])
        if direction.xy != (0,0):
            direction = direction.normalize()

        self.velocity.xy = direction * self.speed * dt

        self.pos += self.velocity
        
        screen_pos = pygame.Vector2(self.pos - self.groups()[0].offset)
        if screen_pos.x < 16:
            self.groups()[0].offset.x -= (SCREEN_SIZE[0]-64)
        if screen_pos.x > (SCREEN_SIZE[0]-16):
            self.groups()[0].offset.x += (SCREEN_SIZE[0]-64)



        self.rect.center = round(self.pos)

class Test_Dummy(Entity):
    path_n = 0
    speed = 32
    wait = 0
    path = []

    def __init__(self, position, path, group):
        super().__init__("Red", (8,8), position, group)
        self.path = [self.pos + path[0]]
        for i in range(len(path)-1):
            self.path.append(self.path[i] + path[i+1])
    
    def update(self, dt):
        if self.wait > 0:
            self.wait -= dt
            return

        self.pos.xy = move_to(self.pos, self.path[self.path_n], self.speed * dt)
        self.rect.center = round(self.pos)
        if round(self.pos.xy) == self.path[self.path_n]:
            self.wait = 1
            self.path_n = (self.path_n + 1) % len(self.path)


def move_to(current_pos, target_pos, speed):
    dp = pygame.Vector2(target_pos - current_pos)

    return current_pos + dp.normalize() * speed