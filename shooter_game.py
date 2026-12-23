

from pygame import *
from random import randint

win_width = 700
win_hieght =500
window = display.set_mode((
    win_width , win_hieght
))

display.set_caption("FPS SHOOTER")
background = transform.scale(
    image.load("galaxy.jpg"),
    (win_width , win_hieght)
)

font.init()
font1 = font.Font(None , 80)
win = font1.render('YOU WIN!' , True ,  (255 ,255 , 255))
lose = font1.render('YOU LOSE' , True , (180 , 0 ,0))

font2 = font.Font(None, 36)
im_back = "galaxy.jpg"
im_hero = "rocket.png"
im_enemy = "ufo.png"
img_bullet = 'bullet.png'


bullets = sprite.Group()
max_lost = 3 

class GameSprite(sprite.Sprite):

    def __init__(self , player_image , player_x , player_y ,playersizex , playersizey , player_speed):

        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image),(playersizex , playersizey))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y


    def reset(self):
        window.blit(self.image ,(self.rect.x , self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x >  5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width -80:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet(img_bullet , self.rect.centerx , self.rect.top , 15 , 20 , -15)
        bullets.add(bullet)

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()


class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost 
        
        if self.rect.y > win_hieght:
            self.rect.x =randint(80 , win_width - 80)
            self.rect.y = 0
            lost = lost +1
        
keys = key.get_pressed()
rocket = Player("rocket.png", 5 , win_hieght - 100 ,80 ,100  ,10)
monsters = sprite.Group()
for i in range(1 , 6):
    monster = Enemy(im_enemy , randint(80, win_width -80) ,-  40  , 80, 50 , randint(1, 5))
    monsters.add(monster)

mixer.init()
mixer.music.load("space.ogg")
mixer.music.play()
fire_sound = mixer.music.load("fire.ogg")
FPS = 60
clock = time.Clock()
game = True
finish = False
score = 0
lost = 0
goal = 50
shots = 0
allow = True
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE and allow == True :
                rocket.fire()
                shots += 1
    if not finish:
       #обновляем фон
        window.blit(background,(0,0))

       #производим движения спрайтов
        rocket.update()
        monsters.update()
        bullets.update()

       #обновляем их в новом местоположении при каждой итерации цикла
        rocket.reset()
        monsters.draw(window)
        bullets.draw(window)
       #проверка столкновения пули и монстров (и монстр, и пуля при касании исчезают)
        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
           #этот цикл повторится столько раз, сколько монстров подбито
            score = score + 1
            monster = Enemy(im_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)
#возможный проигрыш: пропустили слишком много или герой столкнулся с врагом
        if sprite.spritecollide(rocket, monsters, False) or lost >= max_lost:
            finish = True #проиграли, ставим фон и больше не управляем спрайтами.
            window.blit(lose, (200, 200))

       #проверка выигрыша: сколько очков набрали?
        if score >= goal:
            finish = True
            window.blit(win, (200, 200))

       #пишем текст на экране
        text = font2.render("Счет: " + str(score), 1, (255, 255, 255))
        window.blit(text, (10, 20))

        text_lose = font2.render("Пропущено: " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))
        display.update()
    else:
        finish = False
        score = 0
        lost = 0
        for b in bullets:
             b.kill()
        for m in monsters:
             m.kill()

        time.delay(3000)
        for i in range(1, 6):
            monster = Enemy(im_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)


            
            
    
    clock.tick(FPS)

    time.delay(50)

