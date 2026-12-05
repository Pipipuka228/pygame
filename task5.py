import pygame as pg

FPS = 60
WIN_WIDTH, WIN_HEIGHT = 1000, 600
BALL_1_WIDHT = 50
BALL_1_HEIGHT = 50
BALL_2_WIDHT = 100
BALL_2_HEIGHT = 100
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)

pg.init()
screen = pg.display.set_mode((WIN_WIDTH, WIN_HEIGHT))  # экран
pg.display.set_caption("Игра")
clock = pg.time.Clock()

background = pg.Surface((WIN_WIDTH, WIN_HEIGHT))
background.fill(BROWN)
pg.draw.rect(background, GRAY, (0, 100, WIN_WIDTH, 100))
pg.draw.rect(background, GRAY, (0, 350, WIN_WIDTH, 100))

ball_1 = pg.Surface((BALL_1_WIDHT, BALL_1_HEIGHT), pg.SRCALPHA)
pg.draw.circle(ball_1, (*BLUE, 100), (BALL_1_WIDHT / 2, BALL_1_HEIGHT / 2), 25)
speed_1 = 4
ball_2 = pg.Surface((BALL_2_WIDHT, BALL_2_HEIGHT), pg.SRCALPHA)
pg.draw.circle(ball_2, (*YELLOW, 50), (BALL_2_WIDHT / 2, BALL_2_HEIGHT / 2), 40)
speed_2 = 3

x1 = x2 = 0
y1 = 120
y2 = 100

screen.blit(background, (0, 0))
screen.blit(ball_1, (x1, y1))
screen.blit(ball_2, (x2, y2))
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
    # отрисовка:

    x1 += speed_1
    x2 += speed_2

    if x1 >= WIN_WIDTH:
        speed_1 = -speed_1
        y1 = 380

    if x1 <= -BALL_1_WIDHT:
        speed_1 = -speed_1
        y1 = 130

    if x2 >= WIN_WIDTH:
        speed_2 = -speed_2
        y2 = 350

    if x2 <= -BALL_1_WIDHT:
        speed_2 = -speed_2
        y2 = 100

    screen.blit(background, (0, 0))
    screen.blit(ball_1, (x1, y1))
    screen.blit(ball_2, (x2, y2))
    pg.display.update()
# bimbimbambam
