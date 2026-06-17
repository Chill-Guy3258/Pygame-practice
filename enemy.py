import pygame
import random
import math


class proceduralenemy(pygame.sprite.Sprite):
    def __init__(self,game_width,game_height,frames_f,frames_b):
        super().__init__()

        self.frames_f = frames_f
        self.frames_b = frames_b

        self.image = self.frames_f[0]
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)
 
        self.spawn = random.choice(["left","right"])
        self.end = random.choice(["left","right"])

        self.velocity_x = random.randint(1,2)
        self.jump_power = random.randint(-3,-2)
        self.gravity = 0.2
        self.velocity_y = self.jump_power

        self.jitter_interval_major = [400,500,600]
        self.jitter_interval_minor = [50,100,150]

        if self.spawn == "left":
            self.rect.right = 0
        elif self.spawn == "right":
            self.rect.left = 150
            self.velocity_x = -self.velocity_x
        
        self.rect.bottom = random.randint(50,100)

        self.character = random.choice(["normal","jumping","jittering"])

        self.current_time = pygame.time.get_ticks()
        self.next_jitter_time = self.current_time + random.choice(self.jitter_interval_major)
        self.facing_target_dir = True

        if self.spawn == "left":
            self.facing_right = True
        else:
            self.facing_right = False
        self.frame = 0 
        self.animation_speed = 0.2

    def animate(self):
        self.frame += self.animation_speed
        if self.frame >= len(self.frames_f):
            self.frame = 0

        if self.facing_right:
            self.image = self.frames_f[int(self.frame)]
        else:
            self.image = self.frames_b[int(self.frame)]

    def update(self):
        self.current_time = pygame.time.get_ticks()

        self.rect.left += self.velocity_x

        if self.spawn == "left":
            if self.end == "left":
                if self.rect.right >= 150:
                    self.velocity_x = -self.velocity_x
                    self.end = "done"
                    self.facing_right = not self.facing_right
        if self.spawn == "right":
            if self.end == "right":
                if self.rect.left <= 0:
                    self.velocity_x = -self.velocity_x
                    self.end = "done"
                    self.facing_right = not self.facing_right

        if self.character == "normal":
            self.rect.bottom += self.velocity_y
            self.velocity_y += self.gravity
            if self.rect.bottom >= 100:
                self.velocity_y = 0
                self.rect.bottom = 100

        if self.character == "jumping":
            self.rect.bottom += self.velocity_y
            self.velocity_y += self.gravity
            if self.rect.bottom >= 100:
                self.velocity_y = self.jump_power

        if self.character == "jittering":
            self.rect.bottom += self.velocity_y
            self.velocity_y += self.gravity
            if self.rect.bottom >= 100:
                self.velocity_y = 0
                self.rect.bottom = 100
            if self.current_time >= self.next_jitter_time:
                self.velocity_x = -self.velocity_x
                if self.facing_target_dir:
                    self.next_jitter_time = self.current_time + random.choice(self.jitter_interval_minor)
                    self.facing_target_dir = not self.facing_target_dir
                else:
                    self.next_jitter_time = self.current_time + random.choice(self.jitter_interval_major)
                    self.facing_target_dir = not self.facing_target_dir

        self.animate()

        if self.rect.left > 150 or self.rect.right < 0:
            self.kill()
