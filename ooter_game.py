import pygame
from random import randint
from time import time as timer 

pygame.init()
win_width = 1920
win_height = 1080
display = pygame.display.set_mode((win_width, win_height))
pygame.display.set_mode((1920, 1080), pygame.FULLSCREEN)
pygame.display.set_caption("Шутер")

background = pygame.Surface((win_width, win_height)) 
background.fill((0, 0, 50)) 

score = 0
lost = 0
max_lost = 10 
life = 3 

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        display.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.x < win_width - 85:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet("bullet.png", self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

ship = Player("rocket.png", 5, win_height - 100, 80, 100, 10)

monsters = pygame.sprite.Group()
for i in range(1, 6):
    monster = Enemy("ufo.png", randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monsters.add(monster)

asteroids = pygame.sprite.Group()
for i in range(1, 3):
    asteroid = Enemy("asteroid.png", randint(30, win_width - 30), -40, 80, 50, randint(1, 7))
    asteroids.add(asteroid)

bullets = pygame.sprite.Group()

font = pygame.font.SysFont('Arial', 36)
font_end = pygame.font.SysFont('Arial', 72)

run = True
finish = False
clock = pygame.time.Clock()

num_fire = 0
rel_time = False

while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
               
                if num_fire < 10 and rel_time == False:
                    num_fire += 1
                    ship.fire()
                
                if num_fire >= 10 and rel_time == False:
                    last_time = timer() 
                    rel_time = True

    if not finish:
        display.blit(background, (0, 0))
        
        
        text_score = font.render("Счет: " + str(score), 1, (255, 255, 255))
        display.blit(text_score, (10, 20))
        text_lost = font.render("Пропущено: " + str(lost), 1, (255, 255, 255))
        display.blit(text_lost, (10, 50))
        
        
        if life == 3: color_life = (0, 255, 0)
        if life == 2: color_life = (255, 255, 0)
        if life == 1: color_life = (255, 0, 0)
        text_life = font_end.render(str(life), 1, color_life)
        display.blit(text_life, (650, 10))

        ship.update()
        monsters.update()
        asteroids.update()
        bullets.update()

        ship.reset()
        monsters.draw(display)
        asteroids.draw(display)
        bullets.draw(display)

        
        if rel_time == True:
            now_time = timer()
            if now_time - last_time < 1: 
                reload_text = font.render("Подожди, перезарядка...", 1, (255, 0, 0))
                display.blit(reload_text, (260, 460))
            else:
                num_fire = 0
                rel_time = False

        
        collides = pygame.sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:


            score += 1
            monster = Enemy("ufo.png", randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)

        
        pygame.sprite.groupcollide(asteroids, bullets, False, True)

        
        if pygame.sprite.spritecollide(ship, monsters, True) or pygame.sprite.spritecollide(ship, asteroids, True):
            life -= 1
            
            monster = Enemy("ufo.png", randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)

        
        if life == 0 or lost >= max_lost:
            finish = True
            display.blit(font_end.render("ВЫ ПРОИГРАЛИ!", True, (255, 0, 0)), (100, 200))

        
        if score >= 20:
            finish = True
            display.blit(font_end.render("ВЫ ВЫИГРАЛИ!", True, (0, 255, 0)), (100, 200))

        pygame.display.update()

    clock.tick(60)

pygame.quit()