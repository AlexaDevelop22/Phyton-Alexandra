import pygame
import random
import math

# Inicializar pygame
pygame.init()

# Crear pantalla
screen = pygame.display.set_mode((800, 600))

# Título e ícono
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("icon.png") if False else pygame.Surface((1,1))
pygame.display.set_icon(icon)

# Jugador
player_img = pygame.Surface((40, 40))
player_img.fill((0, 255, 0))
player_x = 370
player_y = 480
player_x_change = 0

# Enemigos
enemy_img = []
enemy_x = []
enemy_y = []
enemy_x_change = []
enemy_y_change = []
num_of_enemies = 6

for i in range(num_of_enemies):
    enemy_img.append(pygame.Surface((40, 40)))
    enemy_img[i].fill((255, 0, 0))
    enemy_x.append(random.randint(0, 760))
    enemy_y.append(random.randint(50, 150))
    enemy_x_change.append(3)
    enemy_y_change.append(30)

# Bala
bullet_img = pygame.Surface((8, 20))
bullet_img.fill((255, 255, 0))
bullet_x = 0
bullet_y = 480
bullet_y_change = 10
bullet_state = "ready"  # ready / fire

# Puntaje
score = 0
font = pygame.font.Font(None, 36)

def show_score():
    text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(text, (10, 10))

def player(x, y):
    screen.blit(player_img, (x, y))

def enemy(x, y, i):
    screen.blit(enemy_img[i], (x, y))

def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_img, (x + 16, y - 20))

def is_collision(enemy_x, enemy_y, bullet_x, bullet_y):
    distance = math.sqrt(math.pow(enemy_x - bullet_x, 2) + math.pow(enemy_y - bullet_y, 2))
    return distance < 27

# Loop del juego
running = True
while running:

    screen.fill((0, 0, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Movimiento del jugador
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_x_change = -5
            if event.key == pygame.K_RIGHT:
                player_x_change = 5
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bullet_x = player_x
                    fire_bullet(bullet_x, bullet_y)

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                player_x_change = 0

    # Mover jugador
    player_x += player_x_change
    player_x = max(0, min(player_x, 760))

    # Mover enemigos
    for i in range(num_of_enemies):

        # Fin del juego
        if enemy_y[i] > 440:
            for j in range(num_of_enemies):
                enemy_y[j] = 2000  # esconderlos
            game_over_text = font.render("GAME OVER", True, (255, 0, 0))
            screen.blit(game_over_text, (300, 250))
            pygame.display.update()
            pygame.time.wait(3000)
            running = False

        enemy_x[i] += enemy_x_change[i]
        if enemy_x[i] <= 0 or enemy_x[i] >= 760:
            enemy_x_change[i] *= -1
            enemy_y_change[i] = random.randint(20, 40)
            enemy_y[i] += enemy_y_change[i]

        # Colisión
        if is_collision(enemy_x[i], enemy_y[i], bullet_x, bullet_y):
            bullet_y = 480
            bullet_state = "ready"
            score += 1
            enemy_x[i] = random.randint(0, 760)
            enemy_y[i] = random.randint(50, 150)

        enemy(enemy_x[i], enemy_y[i], i)

    # Mover bala
    if bullet_state == "fire":
        fire_bullet(bullet_x, bullet_y)
        bullet_y -= bullet_y_change

    if bullet_y <= 0:
        bullet_y = 480
        bullet_state = "ready"

    player(player_x, player_y)
    show_score()

    pygame.display.update()
