import pygame as pg
import random

FPS = 60
WIN_WIDTH, WIN_HEIGHT = 1000, 600
BALL_WIDHT = 100
BALL_HEIGHT = 100
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BROWN = (139, 69, 19)


class Chelik:
    def __init__(self):
        self.a = 100
        self.surface = pg.Surface((self.a, self.a), pg.SRCALPHA)
        self.rect = self.surface.get_rect(center=(WIN_WIDTH / 2, WIN_HEIGHT / 2))
        self.r = 7
        self.color = RED
        self.speed = 7
        pg.draw.circle(self.surface, self.color, (self.a / 2, self.a / 2), self.r)
        self.mask = pg.mask.from_surface(self.surface)

    def move(self, dx=0, dy=0):
        if (self.rect.left + dx * self.speed) > 0 and (self.rect.right + dx * self.speed) < WIN_WIDTH:
            self.rect.x += dx * self.speed
        if (self.rect.top + dy * self.speed) > 0 and (self.rect.bottom + dy * self.speed) < WIN_HEIGHT:
            self.rect.y += dy * self.speed


    def draw(self, screen):
        screen.blit(self.surface, self.rect)

class Govno:
    def __init__(self):
        self.a = 50
        self.surface = pg.Surface((self.a, self.a), pg.SRCALPHA)
        x = random.randint(0, WIN_WIDTH)
        y = random.randint(0, WIN_HEIGHT)
        self.rect = self.surface.get_rect(center=(x, y))
        self.r = random.randint(3, 25)
        self.color = BROWN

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
