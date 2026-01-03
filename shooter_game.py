#Create your own shooter

from pygame import *
from random import *


font.init()
font1 = font.Font(None, 80)
win = font1.render("you win", True, (255, 255, 255))
lose = font1.render("you lost", True,(180,0,0))
font2 = font.Font(None, 36)

score = 0
lost = 0
goal = 10
max_lost = 3

class Character(sprite.Sprite):
    def __init__(self, picture, x, y, w, h, speed):
        super().__init__()
        self.image = transform.scale(image.load(picture),(w,h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def update(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(Character):
    def move(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < win_wight - 80:
            self.rect.x += self.speed
    def shoot(self):
        bullet = Bullet("bullet1.png", self.rect.centerx, self.rect.top, 15, 20, -15) 
        bullets.add(bullet)

class Enemy(Character):
    def update(self):
        self.rect.y += self.speed
        #3self.rect.x += self.speed
        global lost


        if self.rect.y > win_height:
            self.rect.x = randint(80, win_wight - 80)
            self.rect.y = 0 
            lost = lost + 1
        window.blit(self.image, self.rect)
        

class Bullet(Character):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()
clock = time.Clock()
win_wight = 700
win_height = 500
window = display.set_mode((win_wight, win_height))
display.set_caption("shooter game")
background = transform.scale(
    image.load("galaxy1.png"),
    (win_wight, win_height)
)
char1 = Player("rocket1.png" , 5, win_height -100, 80, 100, 10)
monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy("ufo1.png", randint(80, win_wight - 80),-40, 80, 50, randint(1,3))
    monsters.add(monster)

bullets = sprite.Group()
mixer.init()
music = mixer.Sound("space.ogg")
music.play()
run = True
finish = False
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                char1.shoot()
    if not finish:
        window.blit(background,(0,0))
        
        text = font2.render("Score:"+ str(score), 1, (255,255,255))
        window.blit(text,(10,20))

        text_lose = font2.render("Missed:"+ str(lost),1,(255, 255, 255))


        window.blit(text_lose, (10,50))

        
        char1.move()
        char1.update()


        monsters.update()
        bullets.update()

        bullets.draw(window)
        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score = score + 1
            monster = Enemy("ufo1.png", randint(80, win_wight - 80), -40,80, 50, randint(1,3))
            monsters.add(monster)
        if sprite.spritecollide(char1,monsters,False) or lost >= max_lost :
            finish = True
            window.blit(lose,(200,200))

        if score >= goal:
            finish = True
            window.blit(win,(200,200))
        display.update()
    clock.tick(50)