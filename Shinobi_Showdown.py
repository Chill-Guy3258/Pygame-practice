import pygame
import sys
from enemy import proceduralenemy

pygame.init()

full_screen = False                                    #for the display 
clock = pygame.time.Clock()
pygame.display.set_caption("Ninja Escape")
def screen_change():
    if full_screen:
        return pygame.display.set_mode((600,500),pygame.FULLSCREEN|pygame.SCALED)  
    else:
        return pygame.display.set_mode((600,500))  

display = screen_change()

game_height = 125
game_width = 150

surface = pygame.Surface((game_width,game_height))

walk_frames_f_enemy = [pygame.image.load(r"E:\Pixel Art\enemy\enemy(standing).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking F1).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking F2).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking F3).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking F4).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking F5).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking F6).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking F7).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking F8).png").convert_alpha(),]

walk_frames_b_enemy = [pygame.image.load(r"E:\Pixel Art\enemy\enemy(standing back).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking back F1).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking back F2).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking back F3).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking back F4).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking back F5).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking back F6).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking back F7).png").convert_alpha(),
                       pygame.image.load(r"E:\Pixel Art\enemy\enemy(walking back F8).png").convert_alpha(),]

enemy_group = pygame.sprite.Group()

walk_frames_f = [pygame.image.load(r"E:\Pixel Art\player\player(standing).png").convert_alpha(),  #frames for animating the player
               pygame.image.load(r"E:\Pixel Art\player\player(walking F1).png").convert_alpha(),
               pygame.image.load(r"E:\Pixel Art\player\player(walking F2).png").convert_alpha(),
               pygame.image.load(r"E:\Pixel Art\player\player(walking F3).png").convert_alpha(),
               pygame.image.load(r"E:\Pixel Art\player\player(walking F4).png").convert_alpha(),
               pygame.image.load(r"E:\Pixel Art\player\player(walking F5).png").convert_alpha(),
               pygame.image.load(r"E:\Pixel Art\player\player(walking F6).png").convert_alpha(),
               pygame.image.load(r"E:\Pixel Art\player\player(walking F7).png").convert_alpha(),
               pygame.image.load(r"E:\Pixel Art\player\player(walking F8).png").convert_alpha(),]

walk_frames_b = [pygame.image.load(r"E:\Pixel Art\player\player(standing back).png").convert_alpha(),
                 pygame.image.load(r"E:\Pixel Art\player\player(walking back F1).png").convert_alpha(),
                 pygame.image.load(r"E:\Pixel Art\player\player(walking back F2).png").convert_alpha(),
                 pygame.image.load(r"E:\Pixel Art\player\player(walking back F3).png").convert_alpha(),
                 pygame.image.load(r"E:\Pixel Art\player\player(walking back F4).png").convert_alpha(),
                 pygame.image.load(r"E:\Pixel Art\player\player(walking back F5).png").convert_alpha(),
                 pygame.image.load(r"E:\Pixel Art\player\player(walking back F6).png").convert_alpha(),
                 pygame.image.load(r"E:\Pixel Art\player\player(walking back F7).png").convert_alpha(),
                 pygame.image.load(r"E:\Pixel Art\player\player(walking back F8).png").convert_alpha(),]

Grass = pygame.image.load(r"E:\Pixel Art\grassblock.png").convert()                          #backgroung,groung,player and enemy sprite
Sky = pygame.image.load(r"E:\Pixel Art\sky-noon.png").convert()
player = pygame.image.load(r"E:\Pixel Art\player\player(standing).png").convert_alpha()

player_x = 10                           #positions of player and enemy
player_y = 100
player_rect = player.get_rect(bottomleft = (player_x,player_y))

gravity_x = 0.2                        #gravity selection
gravity_y = 0.2
velocity_y = 0
velocity_x = 1

frame = 0                             #animation
animation_speed = 0.2
facing_right = True

Spawn_Enemy_Event = pygame.USEREVENT + 1
pygame.time.set_timer(Spawn_Enemy_Event,2000)

health = 3

attacking = False
hitbox_width = 10
hitbox_height = 10

running = True
while running:

    for enemy in enemy_group:
        if player_rect.colliderect(enemy.rect):
            health -= 1
            enemy.kill()
            break

    if health == 0:
        pygame.quit()
        sys.exit()

    for event in pygame.event.get():             #for closing game window
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == Spawn_Enemy_Event:
            new_enemy = proceduralenemy(game_width,game_height,walk_frames_f_enemy,walk_frames_b_enemy)
            enemy_group.add(new_enemy)

    keys_press = pygame.key.get_pressed()
    keys_click = pygame.key.get_just_pressed()
    mouse_click = pygame.mouse.get_just_pressed()

    velocity_y += gravity_y                    #gravity system
    player_rect.bottom += velocity_y

    if player_rect.bottom >= 100:             #to make the ground solid
        player_rect.bottom = 100
        if keys_click[pygame.K_SPACE]:
            velocity_y = -3

    if mouse_click[0] and not attacking:    #attack system
        attacking = True
        attack_timer = 30

    if attacking:
        attack_timer -= 1
        if facing_right:
            hitbox_x = player_rect.right
        else:
            hitbox_x = player_rect.left - hitbox_width
        hitbox_y = player_rect.top
        hitbox = pygame.Rect(hitbox_x,hitbox_y,hitbox_width,hitbox_height)

        if hitbox.colliderect(enemy.rect):
            enemy.kill()
            pygame.quit()
            sys.exit()
        if attack_timer <= 0:
            attacking = False
        else:
            hitbox = None
    
    if (keys_press[pygame.K_RIGHT] or keys_press[pygame.K_d]) and keys_press[pygame.K_LSHIFT]:    #movement system
        player_rect.left += 2
        
    if (keys_press[pygame.K_LEFT] or keys_press[pygame.K_a]) and keys_press[pygame.K_LSHIFT]:
        player_rect.left -= 2

    if keys_press[pygame.K_RIGHT] or keys_press[pygame.K_d]:                          #animation system for player
        player_rect.left += velocity_x
        facing_right = True
        frame += animation_speed
        if player_rect.bottom >= 100:
            if int(frame) > len(walk_frames_f)-1:
                player = walk_frames_f[0]
                frame = 0
            else:
                player = walk_frames_f[int(frame)]
    elif keys_press[pygame.K_LEFT] or keys_press[pygame.K_a]:
        player_rect.left -= velocity_x                                       
        facing_right = False
        frame += animation_speed
        if player_rect.bottom >= 100:
            if int(frame) > len(walk_frames_b)-1:

                player = walk_frames_b[0]
                frame = 0
            else:
                player = walk_frames_b[int(frame)]
    else:
        frame = 0
        if facing_right == True:
            player = walk_frames_f[0]
        else:
            player = walk_frames_b[0]

    if player_rect.left >= 150: player_rect.right = 0

    if keys_click[pygame.K_f]:                                   #display change system
        full_screen = not full_screen
        display = screen_change()

    surface.blit(Grass,(0,100))                                #displaying images on the screen
    surface.blit(Sky,(0,0))
    surface.blit(player,(player_rect))

    enemy_group.update()
    enemy_group.draw(surface)    

    scale_surface = pygame.transform.scale(surface,(600,500))

    display.blit(scale_surface,(0,0))

    clock.tick(60)  
    
    pygame.display.update()    