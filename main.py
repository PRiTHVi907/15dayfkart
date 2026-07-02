import pygame as pg
from sys import exit

from controls import get_current_speed, get_movement
from kart import Kart
from track import Track


def main() -> None:
    pg.init()
    pg.joystick.init()

    joystick = None
    if pg.joystick.get_count() > 0:
        joystick = pg.joystick.Joystick(0)
        joystick.init()
        print("Joystick found: axes", joystick.get_numaxes(), "buttons", joystick.get_numbuttons())
    else:
        print("No joystick found; keyboard only")

    screen = pg.display.set_mode((500, 1000))
    pg.display.set_caption("fkart")
    clock = pg.time.Clock()

    track = Track((500, 1000))
    kart = Kart()

    while True:
        track.draw(screen)

        current_speed = get_current_speed(joystick)
        keys = pg.key.get_pressed()
        dx, dy = get_movement(keys, joystick, current_speed)
        kart.move(dx, dy)
        track.clamp(kart.rect)

        if track.has_won(kart.rect):
            print("You Win!")
            pg.quit()
            exit()

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                exit()

        kart.draw(screen)
        pg.display.update()
        clock.tick(60)


if __name__ == "__main__":
    main()