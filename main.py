import pygame
import sys
import new_config as cf
from new_entities import Player, Ghost, Gem, Wall

# Inicialización
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((cf.ANCHO_VENTANA, cf.ALTO_VENTANA))
pygame.display.set_caption("Juego de Gemas")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# Sonidos
try:
    sound_coin = pygame.mixer.Sound("assets/sounds/shoot.mp3") 
    sound_die = pygame.mixer.Sound("assets/sounds/explosion.mp3")
    sound_win = pygame.mixer.Sound("assets/sounds/victory.mp3")
except:
    print("Advertencia: No se pudieron cargar algunos sonidos")
    sound_coin = None
    sound_die = None
    sound_win = None

# Grupos de Sprites
all_sprites = pygame.sprite.Group()
walls = pygame.sprite.Group()
gems = pygame.sprite.Group()
ghosts = pygame.sprite.Group()
player = None

# Estado del juego
STATE_MENU = 0
STATE_PLAYING = 1
STATE_GAMEOVER = 2
STATE_WIN = 3
current_state = STATE_MENU

score = 0

def load_level(map_data):
    global player
    all_sprites.empty()
    walls.empty()
    gems.empty()
    ghosts.empty()
    
    for row_idx, row in enumerate(map_data):
        for col_idx, col in enumerate(row):
            x = col_idx * cf.TILE_SIZE
            y = row_idx * cf.TILE_SIZE
            
            if col == 'M':
                w = Wall(x, y)
                walls.add(w)
                all_sprites.add(w)
            elif col == 'P':
                player = Player(x, y)
                all_sprites.add(player)
            elif col == 'G':
                g = Gem(x, y)
                gems.add(g)
                all_sprites.add(g)
            elif col == 'E':
                e = Ghost(x, y)
                ghosts.add(e)
                all_sprites.add(e)

def draw_text(text, color, x, y):
    img = font.render(text, True, color)
    rect = img.get_rect(center=(x, y))
    screen.blit(img, rect)

# Bucle principal
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.KEYDOWN:
            if current_state == STATE_MENU:
                if event.key == pygame.K_RETURN:
                    load_level(cf.MAPA_NIVEL_1)
                    score = 0
                    current_state = STATE_PLAYING
            
            elif current_state == STATE_GAMEOVER or current_state == STATE_WIN:
                if event.key == pygame.K_r:
                    current_state = STATE_MENU

    screen.fill(cf.NEGRO)

    if current_state == STATE_MENU:
        draw_text("Juego de Gemas", cf.BLANCO, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//3)
        draw_text("Presiona ENTER para jugar", cf.VERDE, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//2)
        draw_text("Controles: Flechas", cf.GRIS, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//2 + 50)
    
    elif current_state == STATE_PLAYING:
        # Actualizar
        player.update(walls)
        ghosts.update(walls)
        
        # Colisión Gema
        hits = pygame.sprite.spritecollide(player, gems, True)
        for hit in hits:
            score += 10
            if sound_coin: sound_coin.play()
        
        # Colisión Enemigo
        if pygame.sprite.spritecollideany(player, ghosts):
            if sound_die: sound_die.play()
            current_state = STATE_GAMEOVER
            
        # Victoria
        if len(gems) == 0:
            if sound_win: sound_win.play()
            current_state = STATE_WIN

        # Dibujar
        all_sprites.draw(screen)
        
        # UI
        text_surf = font.render(f"Puntaje: {score}", True, cf.BLANCO)
        screen.blit(text_surf, (10, 10))
        
    elif current_state == STATE_GAMEOVER:
        draw_text("¡FIN DEL JUEGO!", cf.ROJO, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//3)
        draw_text(f"Puntaje Final: {score}", cf.BLANCO, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//2)
        draw_text("Presiona R para reiniciar", cf.GRIS, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//2 + 50)
        
    elif current_state == STATE_WIN:
        draw_text("¡VICTORIA!", cf.AZUL, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//3)
        draw_text(f"Puntaje Final: {score}", cf.BLANCO, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//2)
        draw_text("Presiona R para reiniciar", cf.GRIS, cf.ANCHO_VENTANA//2, cf.ALTO_VENTANA//2 + 50)

    pygame.display.flip()
    clock.tick(cf.FPS)
