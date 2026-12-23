import pygame as pg
import random

FPS = 60
WIN_WIDTH, WIN_HEIGHT = 1000, 600
BALL_WIDHT = 100
BALL_HEIGHT = 100
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)


class Sharik:
    def __init__(self):
        self.a = 100
        self.surface = pg.Surface((self.a, self.a), pg.SRCALPHA)
        self.rect = self.surface.get_rect(centery=150)
        self.rect.x = 0
        self.r = random.randint(10, 50)
        self.color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255), random.randint(50, 175))
        self.speed = random.randint(3, 10)
        pg.draw.circle(self.surface, self.color, (self.a / 2, self.a / 2), self.r)

    def move(self):
        self.rect.x += self.speed

        if self.rect.x >= WIN_WIDTH:
            self.speed = -self.speed
            self.rect.centery = 400

        if self.rect.right <= 0:
            self.speed = -self.speed
            self.rect.centery = 150

    def draw(self, screen):
        screen.blit(self.surface, self.rect)

pg.init()
screen = pg.display.set_mode((WIN_WIDTH, WIN_HEIGHT))  # экран
pg.display.set_caption("Игра")
clock = pg.time.Clock()

background = pg.Surface((WIN_WIDTH, WIN_HEIGHT))
background.fill(BROWN)
pg.draw.rect(background, GRAY, (0, 100, WIN_WIDTH, 100))
pg.draw.rect(background, GRAY, (0, 350, WIN_WIDTH, 100))

sharik = []
sharik.append(Sharik())
sharik.append(Sharik())
cnt = 0

screen.blit(background, (0, 0))
for elem in sharik:
    elem.draw(screen)
pg.display.update()  # обновляем окно, чтобы отобразить

flag_play = True
while flag_play:
    cnt += 1
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
    if not flag_play:
        break

    pressed = pg.mouse.get_pressed()
    if pressed[0] and cnt >= 15:
        sharik.append(Sharik())
        cnt = 0
    screen.blit(background, (0, 0))
    for elem in sharik:
        elem.move()
        elem.draw(screen)

    pg.display.update()
# bimbimbambam
