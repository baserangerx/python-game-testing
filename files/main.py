import pygame
from entity import *
from constants import *

pygame.init()

screen = pygame.Surface(SCREEN_SIZE)


display = pygame.display.set_mode(tuple(4*x for x in SCREEN_SIZE))
clock = pygame.time.Clock()

dt = 0

class CameraGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.display_surface = screen
        self.offset = pygame.Vector2()

        self.ground_surface = pygame.surface.Surface(SCREEN_SIZE)
        self.ground_surface.fill("Black")

    def draw_scene(self):
        self.display_surface.blit(self.ground_surface)
        for sprite in self.sprites():
            self.display_surface.blit(sprite.image, sprite.rect.topleft - self.offset)


camera_group = CameraGroup()
player=Player("White",(8,8),(64,64), camera_group)

all_npc_sprites = pygame.sprite.Group()
#test_dummy_1 = 
all_npc_sprites.add(
    Test_Dummy((64,64), [(0,64), (64,0), (0,-64), (-64,0)], camera_group),
    Test_Dummy((64,64), [(64,64), (-64,-64)], camera_group)
    )

running = True

# def draw_screen():
#     screen.fill("Black")

#     screen.blit(player.image, player.pos)
#     all_npc_sprites.draw(screen)

#     pygame.transform.scale(screen,tuple(4*x for x in SCREEN_SIZE),display)
#     pygame.display.flip()



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #pygame.draw.rect(screen, "white", (*entity.player.pos,1,1))

    player.update(dt)
    all_npc_sprites.update(dt)
    #camera_group.offset.x += 1*dt
    camera_group.draw_scene()
    pygame.transform.scale(camera_group.display_surface,tuple(4*x for x in SCREEN_SIZE),display)
    pygame.display.flip()

    dt = clock.tick(60) / 1000
pygame.quit()