import pygame as pg

STEER_AXIS = 0
THROTTLE_AXIS = 1
BOOST_BUTTON = 0
BRAKE_BUTTON = 1

DEADZONE = 0.2
BASE_SPEED = 5
BOOST_MULT = 2.0
BRAKE_MULT = 0.5


def get_current_speed(joystick: pg.joystick.Joystick | None) -> int:
    current_speed = BASE_SPEED

    if joystick:
        try:
            if joystick.get_numbuttons() > BOOST_BUTTON and joystick.get_button(BOOST_BUTTON):
                current_speed = int(BASE_SPEED * BOOST_MULT)
            if joystick.get_numbuttons() > BRAKE_BUTTON and joystick.get_button(BRAKE_BUTTON):
                current_speed = max(1, int(BASE_SPEED * BRAKE_MULT))
        except Exception:
            pass

    keys = pg.key.get_pressed()
    if keys[pg.K_SPACE]:
        current_speed = int(BASE_SPEED * BOOST_MULT)
    if keys[pg.K_LSHIFT] or keys[pg.K_RSHIFT]:
        current_speed = max(1, int(BASE_SPEED * BRAKE_MULT))

    return current_speed


def get_movement(keys, joystick: pg.joystick.Joystick | None, current_speed: int) -> tuple[int, int]:
    dx = 0
    dy = 0

    if keys[pg.K_UP]:
        dy -= current_speed
    if keys[pg.K_DOWN]:
        dy += current_speed
    if keys[pg.K_LEFT]:
        dx -= current_speed
    if keys[pg.K_RIGHT]:
        dx += current_speed

    if joystick:
        try:
            ax = joystick.get_axis(STEER_AXIS)
            ay = joystick.get_axis(THROTTLE_AXIS)
            if abs(ax) > DEADZONE:
                dx += int(ax * current_speed)
            if abs(ay) > DEADZONE:
                dy += int(ay * current_speed)
        except Exception:
            pass

    return dx, dy