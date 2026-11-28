import pygame as pg
import random
import math

FPS = 60
WIDTH, HEIGHT = 600, 500
MINT = (230, 254, 212)
ORANGE = (255, 150, 100)
R_MAX = 150
R_MIN = 10

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Игра")
clock = pg.time.Clock()

# до начала игрового цикла отображаем объекты:
# координаты центра круга
x, y = WIDTH / 2, HEIGHT / 2  # координаты центра круга
r = 30  # радиус круга
pg.draw.circle(screen, ORANGE, (x, y), r)  # рисуем круг
pg.display.update()  # обновляем окно

flag_play = True
while flag_play:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
        elif event.type == pg.MOUSEBUTTONDOWN and event.button in (4, 5):
            dist = math.sqrt((x - event.pos[0]) ** 2 + (y - event.pos[1]) ** 2)
            if event.button == 4:
                x1, y1 = pg.mouse.get_pos()
                dist = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)
                    if dist <= r:
                        r += 1
                    if r >= R_MAX:
                        r = R_MAX

            if event.button == 5:
                r -= 1
                if r <= R_MIN:
                    r = R_MIN
    if not flag_play:
        break


    # изменение состояний объектов:
    pressed = pg.mouse.get_pressed()
    if pressed[1]:
        x1, y1 = pg.mouse.get_pos()
        dist = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)
        if dist <= r:
            x, y = random.randint(r, WIDTH - r), random.randint(r, HEIGHT - r)
            r = 30
    if pressed[0]:
        x1, y1 = pg.mouse.get_pos()
        dist = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)
        if dist <= r:
            r += 1
            if r >= R_MAX:
                r = R_MAX

    if pressed[2]:
        x1, y1 = pg.mouse.get_pos()
        dist = math.sqrt((x1 - x) ** 2 + (y1 - y) ** 2)
        if dist <= r:
            r -= 1
            if r <= R_MIN:
                r = R_MIN

    screen.fill(MINT)  # заливаем фон, стирая предыдущий круг
    pg.draw.circle(screen, ORANGE, (x, y), r)  # рисуем новый, сдвинутый круг

    pg.display.update()  # обновляем окно
