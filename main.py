import pygame
import random
import sys

# Inicializar pygame
pygame.init()

# Configuración de pantalla
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Atrapa las flores")

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (200, 0, 0)
BLUE  = (0, 0, 200)
GREEN = (0, 200, 0)

# Fuentes
font = pygame.font.SysFont("Arial", 30)

# El jugador es la canasta, se carga la imagen
basket_img = pygame.image.load("canasta.png")
basket_img = pygame.transform.scale(basket_img, (80, 60))  # ajusta tamaño a tu gusto
basket = basket_img.get_rect()
basket.midbottom = (WIDTH // 2, HEIGHT - 20)
basket_speed = 8 # velocidad de la canasta

# Flor, se carga la imagen de la flor
flower_img = pygame.image.load("flor.png")
flower_img = pygame.transform.scale(flower_img, (40, 40))
flowers = []
flower_speed = 5 # velocidad de la flor

# Estado del juego
score = 0
lives = 3
state = "menu"  #ventana inicial del juego

# ---------------- FUNCIONES ----------------
# Función para escribir en pantalla
def dibujar_texto(text, size, color, x, y, center=True):
    font = pygame.font.SysFont("Arial", size)
    label = font.render(text, True, color)
    rect = label.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(label, rect)
# Función para mover la canasta
def mover_canasta(keys):
    if keys[pygame.K_LEFT] and basket.left > 0:
        basket.x -= basket_speed
    if keys[pygame.K_RIGHT] and basket.right < WIDTH:
        basket.x += basket_speed
# Crear flor en posición aleatoria
def crear_flor():
    x = random.randint(0, WIDTH - 40)
    flowers.append(pygame.Rect(x, 0, 40, 40))
# Función para mover la flor
def mover_flor():
    global lives, score
    new_flowers = []
    for f in flowers:
        f.y += flower_speed
        if f.colliderect(basket):
            score += 1
        elif f.y < HEIGHT:
            new_flowers.append(f)
        else:
            lives -= 1
    return new_flowers
# Función para dibujar en pantalla
def dibujar_pantalla():
    screen.fill(WHITE)
    screen.blit(basket_img, basket)
    for f in flowers:
        screen.blit(flower_img, (f.x, f.y))
    dibujar_texto(f"Puntos: {score}", 24, BLACK, 10, 10, center=False)
    dibujar_texto(f"Vidas: {lives}", 24, BLACK, WIDTH - 100, 10, center=False)
    pygame.display.update()
# Función de menu principal
def menu_principal():
    screen.fill(WHITE)
    dibujar_texto("Atrapa las flores", 50, BLUE, WIDTH//2, HEIGHT//4)
    dibujar_texto("1. Jugar", 30, BLACK, WIDTH//2, HEIGHT//2-40)
    dibujar_texto("2. Instrucciones", 30, BLACK, WIDTH//2, HEIGHT//2)
    dibujar_texto("3. Salir", 30, BLACK, WIDTH//2, HEIGHT//2 + 40)
    pygame.display.update()
# Función de menu de instrucciones
def menu_instrucciones():
    screen.fill(WHITE)
    dibujar_texto("Instrucciones", 40, BLUE, WIDTH//2, HEIGHT//4)
    dibujar_texto("Mueve la canasta con ← y →", 24, BLACK, WIDTH//2, HEIGHT//2 - 30)
    dibujar_texto("Atrapa las flores para sumar puntos", 24, BLACK, WIDTH//2, HEIGHT//2)
    dibujar_texto("No dejes que caigan, perderás vidas", 24, BLACK, WIDTH//2, HEIGHT//2 + 30)
    dibujar_texto("Presiona ENTER para volver al menú", 20, GREEN, WIDTH//2, HEIGHT - 60)
    pygame.display.update()
# Función de menu de pausa
def menu_pausa():
    screen.fill(WHITE)
    dibujar_texto("|| PAUSA", 50, RED, WIDTH//2, HEIGHT//3)
    dibujar_texto("Presiona P para reanudar", 28, BLUE, WIDTH//2, HEIGHT//2)
    dibujar_texto("Presiona ESC para volver al menú", 24, BLACK, WIDTH//2, HEIGHT//1.5)
    pygame.display.update()
# Función de game over
def game_over():
    screen.fill(WHITE)
    dibujar_texto("GAME OVER", 50, RED, WIDTH//2, HEIGHT//3)
    dibujar_texto(f"Puntaje final: {score}", 30, BLACK, WIDTH//2, HEIGHT//2)
    dibujar_texto("Presiona ENTER para volver al menú", 24, BLUE, WIDTH//2, HEIGHT//1.5)
    pygame.display.update()

# ---------------- BUCLE PRINCIPAL ----------------
clock = pygame.time.Clock()
flower_timer = pygame.USEREVENT + 1
pygame.time.set_timer(flower_timer, 1500)  # nueva flor cada 1.5 seg

running = True
while running:
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # -------- MENÚ PRINCIPAL --------
        if state == "menu":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:  # Jugar
                    score, lives, flowers = 0, 3, []
                    basket.x = WIDTH//2 - WIDTH//2
                    state = "game"
                elif event.key == pygame.K_2:  # Instrucciones
                    state = "instructions"
                elif event.key == pygame.K_3:  # Salir
                    running = False

        # -------- INSTRUCCIONES --------
        elif state == "instructions":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                state = "menu"

        # -------- JUEGO ACTIVO --------
        elif state == "game":
            if event.type == flower_timer:
                crear_flor()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                state = "pause"

        # -------- PAUSA --------
        elif state == "pause":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:  # Reanudar
                    state = "game"
                elif event.key == pygame.K_ESCAPE:  # Salir al menú
                    state = "menu"

        # -------- GAME OVER --------
        elif state == "game_over":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                state = "menu"

    # -------- ACTUALIZACIÓN DE ESTADOS --------
    if state == "menu":
        menu_principal()
    elif state == "instructions":
        menu_instrucciones()
    elif state == "game":
        mover_canasta(keys)
        flowers = mover_flor()
        if lives <= 0:
            state = "game_over"
        dibujar_pantalla()
    elif state == "pause":
        menu_pausa()
    elif state == "game_over":
        game_over()

    clock.tick(60)

pygame.quit()
sys.exit()
