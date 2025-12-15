import pygame
import new_config as cf

class Entity(pygame.sprite.Sprite):
    def __init__(self, x, y, image_path):
        super().__init__()
        # Cargar imagen y escalar al tamaño del tile
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (cf.TILE_SIZE, cf.TILE_SIZE))
        self.rect = self.image.get_rect(topleft=(x, y))

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((cf.TILE_SIZE, cf.TILE_SIZE))
        self.image.fill(cf.GRIS)
        self.rect = self.image.get_rect(topleft=(x, y))

class Gem(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, "assets/sprites/gem.png")

class Ghost(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, "assets/sprites/ghost.png")
        self.speed = 2
        self.direction = 1 # 1 derecha, -1 izquierda

    def update(self, walls):
        # Moverse
        self.rect.x += self.speed * self.direction
        
        # Chocar con paredes
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                # Si choca, invertir dirección
                if self.direction > 0:
                    self.rect.right = wall.rect.left
                else:
                    self.rect.left = wall.rect.right
                self.direction *= -1

class Player(Entity):
    def __init__(self, x, y):
        # Usamos el sprite existente del caballero
        super().__init__(x, y, "assets/sprites/Walking_KG_1.png")
        # Recortar solo el primer frame si es una hoja de sprites, o usarlo tal cual 
        # (Para simplificar, usaremos un recorte simple o la imagen entera escalada si es un solo frame)
        # Nota: El sprite original es una hoja, vamos a intentar recortar un frame estático para simplificar
        # O mejor, cargamos de nuevo para hacerlo bien
        original_sheet = pygame.image.load("assets/sprites/Walking_KG_1.png").convert_alpha()
        # Tomar el primer frame (asumiendo 100x64 como en el ejemplo anterior)
        frame = original_sheet.subsurface(pygame.Rect(0, 0, 100, 64))
        self.image = pygame.transform.scale(frame, (cf.TILE_SIZE, cf.TILE_SIZE))
        self.rect = self.image.get_rect(topleft=(x, y))
        
        self.speed = 4
        self.velocity = pygame.math.Vector2(0, 0)

    def input(self):
        keys = pygame.key.get_pressed()
        self.velocity.x = 0
        self.velocity.y = 0
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.velocity.x = -self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.velocity.x = self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.velocity.y = -self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.velocity.y = self.speed

    def update(self, walls):
        self.input()
        
        # Movimiento X
        self.rect.x += self.velocity.x
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                if self.velocity.x > 0:
                    self.rect.right = wall.rect.left
                if self.velocity.x < 0:
                    self.rect.left = wall.rect.right
                    
        # Movimiento Y
        self.rect.y += self.velocity.y
        for wall in walls:
            if self.rect.colliderect(wall.rect):
                if self.velocity.y > 0:
                    self.rect.bottom = wall.rect.top
                if self.velocity.y < 0:
                    self.rect.top = wall.rect.bottom
