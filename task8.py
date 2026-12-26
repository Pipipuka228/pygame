import pygame as pg
import random

FPS = 60
WIN_WIDTH, WIN_HEIGHT = 1000, 600
WHITE = (255, 255, 255)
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
        self.color = BLUE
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
        self.a = 70
        self.surface = pg.Surface((self.a, self.a), pg.SRCALPHA)
        self.r = random.randint(15, 35)
        x = random.randint(self.r, WIN_WIDTH - self.r)
        y = random.randint(self.r, WIN_HEIGHT - self.r)
        self.rect = self.surface.get_rect(center=(x, y))
        self.color = BROWN
        pg.draw.circle(self.surface, self.color, (self.a / 2, self.a / 2), self.r)
        self.mask = pg.mask.from_surface(self.surface)

    def draw(self, screen):
        screen.blit(self.surface, self.rect)

pg.init()
screen = pg.display.set_mode((WIN_WIDTH, WIN_HEIGHT))  # экран
pg.display.set_caption("Игра")
clock = pg.time.Clock()

background = pg.Surface((WIN_WIDTH, WIN_HEIGHT))
background.fill(WHITE)
pg.draw.rect(background, WHITE, (0, 100, WIN_WIDTH, 100))
pg.draw.rect(background, WHITE, (0, 350, WIN_WIDTH, 100))

govno = [Govno(), Govno(), Govno(), Govno(), Govno()]
chelik = Chelik()

screen.blit(background, (0, 0))
chelik.draw(screen)
for elem in govno:
    elem.draw(screen)
pg.display.update()  # обновляем окно, чтобы отобразить

flag_play = True
while flag_play:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
    if not flag_play:
        break

    keys = pg.key.get_pressed()
    if keys[pg.K_a]:
        chelik.move(dx=-1)
    if keys[pg.K_d]:
        chelik.move(dx=1)
    if keys[pg.K_w]:
        chelik.move(dy=-1)
    if keys[pg.K_s]:
        chelik.move(dy=1)

    for elem in govno:
        elem.draw(screen)

    screen.blit(background, (0, 0))
    chelik.draw(screen)
    for elem in govno:
        elem.draw(screen)
    pg.display.update()  # обновляем окно, чтобы отобразить
# bimbimbambam
