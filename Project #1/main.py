import pygame
import math

pygame.init()

clock = pygame.time.Clock()

pi = 3.1415926535
dr = 0.0174533
dt = clock.tick(60) / 1000

# Show everything we need for the window
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600 # tung tung tung sa hurrr

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Python Raycasting Test")

px, py, pa = 300, 300, 0

pdx = math.cos(pa) * 5

pdy = math.sin(pa) * 5

spd = 15
plr_height = 3# keep negative
turn_spd = 2
num_rays = 60

player_pos = pygame.Vector2(px, py)

map_tile_size = 50
map_scale = 0.2

wall_color = (200, 200, 200)
outline_color = (0, 0, 0)

map_data = [
    [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1],
]

mapS = len(map_data)

def z_axis(screen):
    pass

def draw_map(screen, map_data, tile_size):
    for y, row in enumerate(map_data):
        for x, tile in enumerate(row):
            
            color = (255, 255, 255) if tile == 1 else (0, 0, 0)

            pygame.draw.rect(screen, color, (x * map_tile_size * map_scale, y * map_tile_size * map_scale, map_tile_size * map_scale, map_tile_size * map_scale))

def draw_rays(screen):
    step_size = 4
    max_depth = 200

    fov_rad = math.radians(60)
    half_fov = fov_rad / 2

    start_angle = pa - half_fov
    angle_step = fov_rad / num_rays

    distance: float

    for i in range(num_rays):

        ray_angle = start_angle + i * angle_step

        ray_x = player_pos.x
        ray_y = player_pos.y

        for d in range(max_depth):

            ray_x += math.cos(ray_angle) * step_size
            ray_y += math.sin(ray_angle) * step_size

            map_x = int(ray_x // map_tile_size)
            map_y = int(ray_y // map_tile_size)

            if map_y < 0 or map_y >= len(map_data):
                break
            if map_x < 0 or map_x >= len(map_data[0]):
                break

            if map_data[map_y][map_x] == 1:
                distance = math.hypot(ray_x - player_pos.x, ray_y - player_pos.y)

                break
        
        slice_width = SCREEN_WIDTH / num_rays + 1

        screen_x = int(i * slice_width)

        wall_height = SCREEN_HEIGHT / (distance * 0.1 + 0.0001) * 2

        shade = 255 - int(distance * 2)
        shade = max(50, shade)

        color = (shade, shade, shade)
        
        pygame.draw.rect(screen, color, (screen_x, (SCREEN_HEIGHT / 2) - (wall_height / 2), int(slice_width) + 1, wall_height))
        




# Run the game
run = True
while run:

    screen.fill((20, 20, 20))

    draw_map(screen, map_data, map_tile_size)
    draw_rays(screen)

    pygame.draw.circle(screen, (255, 0, 0), (player_pos.x * map_scale, player_pos.y * map_scale), 3)

    key = pygame.key.get_pressed()

    if key[pygame.K_a] == True:
        pa -= turn_spd * dt
        if pa < 0:
            pa += 2*pi
        pdx = math.cos(pa) * 5
        pdy = math.sin(pa) * 5
    if key[pygame.K_d] == True:
        pa += turn_spd * dt
        if pa > 2*pi:
            pa -= 2*pi
        pdx = math.cos(pa) * 5
        pdy = math.sin(pa) * 5
    if key[pygame.K_w] == True:
        new_px = px + pdx * spd * dt
        new_py = py + pdy * spd * dt
        map_x = int(new_px // map_tile_size)
        map_y = int(new_py // map_tile_size)
        if 0 <= map_x < len(map_data[0]) and 0 <= map_y < len(map_data) and map_data[map_y][map_x] != 1:
            px = new_px
            py = new_py
    if key[pygame.K_s] == True:
        new_px = px - pdx * spd * dt
        new_py = py - pdy * spd * dt
        map_x = int(new_px // map_tile_size)
        map_y = int(new_py // map_tile_size)
        if 0 <= map_x < len(map_data[0]) and 0 <= map_y < len(map_data) and map_data[map_y][map_x] != 1:
            px = new_px
            py = new_py

    player_pos.x = px
    player_pos.y = py
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    
    fps = int(clock.get_fps())

    font = pygame.font.SysFont("Arial", 20)

    fps_text = font.render(f"FPS: {fps}", True, (255, 0, 255))

    screen.blit(fps_text, (SCREEN_WIDTH - 100, 10))

    clock.tick(60)

    pygame.display.update()

pygame.quit()