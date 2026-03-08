from pygame import *
import random
import math

class Player:
    def __init__(self, color):
        self.area = Surface((20,20), SRCALPHA)
        self.x = 250
        self.y = 250
        self.hp = 100
        draw.circle(self.area, color, (10,10), 10)

    def movemment(self,screen):
        screen.blit(self.area, (self.x,self.y))

class Enemy:
    def __init__(self):
        self.enemylist =  []
        for e in range(random.randint(40, 100)):
            self.enemylist.append(Player((189, 59, 26)))
            self.enemylist[-1].x = random.randint(-1000, 1500)
            self.enemylist[-1].y = random.randint(-1000, 1500)

    def update(self, screen):
        for e in self.enemylist:
            e.movemment(screen)

    def move(self, d_x, d_y):
        for e in self.enemylist:
            e.x += d_x
            e.y += d_y


class Bullet:
    def __init__(self,x,y,targetx,targety):
        self.x = x
        self.y = y

        dx = targetx - x
        dy = targety - y
        dist = math.sqrt(dx*dx + dy*dy)

        self.vx = dx/dist * 8
        self.vy = dy/dist * 8

    def move(self):
        self.x += self.vx
        self.y += self.vy

    def draw(self,screen):
        draw.circle(screen,(255,170,0),(int(self.x),int(self.y)),3)


init()
screen = display.set_mode((500,500))
font1 = font.SysFont(None,24)

player = Player((38, 204, 27))
enemies = Enemy()
bullets = []

kills = 0

running = True
clock = time.Clock()


while running:

    for e in event.get():
        if e.type == QUIT:
            running = False

        if e.type == MOUSEBUTTONDOWN:
            mx,my = mouse.get_pos()
            bullets.append(Bullet(player.x+10,player.y+10,mx,my))

    keys = key.get_pressed()

    if keys[K_w]:
        enemies.move(0,3)
    if keys[K_s]:
        enemies.move(0,-3)
    if keys[K_a]:
        enemies.move(3,0)
    if keys[K_d]:
        enemies.move(-3,0)

    for bullet in bullets:
        bullet.move()


    for bullet in bullets[:]:
        for enemy in enemies.enemylist[:]:

            dist = math.hypot(bullet.x - (enemy.x+10), bullet.y - (enemy.y+10))

            if dist < 12:
                bullets.remove(bullet)
                enemies.enemylist.remove(enemy)
                kills += 1
                break


    screen.fill((30,30,30))

    player.movemment(screen)
    enemies.update(screen)

    for bullet in bullets:
        bullet.draw(screen)

    hp_text = font1.render(f"HP: {player.hp}",True,(255,255,255))
    weapon_text = font1.render("Weapon: Shotgun",True,(255,255,255))
    kill_text = font1.render(f"Killed: {kills}",True,(255,255,255))

    screen.blit(hp_text,(10,10))
    screen.blit(weapon_text,(10,30))
    screen.blit(kill_text,(10,50))

    display.flip()
    clock.tick(60)

quit()