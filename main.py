import pygame as pg
from sys import exit

pg.init()
pg.joystick.init()

# Joystick init
joystick = None
if pg.joystick.get_count() > 0:
    joystick = pg.joystick.Joystick(0)
    joystick.init()
    print('Joystick found: axes', joystick.get_numaxes(), 'buttons', joystick.get_numbuttons())
else:
    print('No joystick found; keyboard only')

# Control mapping (adjust these indices for your controller)
STEER_AXIS = 0      # left/right
THROTTLE_AXIS = 1   # up/down
BOOST_BUTTON = 0    # usually A / bottom button
BRAKE_BUTTON = 1    # usually B / right button

DEADZONE = 0.2
BASE_SPEED = 5
BOOST_MULT = 2.0
BRAKE_MULT = 0.5

screen = pg.display.set_mode((400, 300))
pg.display.set_caption("fkart")
clock = pg.time.Clock()
kartx = karty = 0

while True:
    screen.fill((0, 0, 0))

    # Determine speed based on buttons (joystick or keyboard)
    current_speed = BASE_SPEED
    # Joystick buttons
    if joystick:
        try:
            if joystick.get_numbuttons() > BOOST_BUTTON and joystick.get_button(BOOST_BUTTON):
                current_speed = int(BASE_SPEED * BOOST_MULT)
            if joystick.get_numbuttons() > BRAKE_BUTTON and joystick.get_button(BRAKE_BUTTON):
                current_speed = max(1, int(BASE_SPEED * BRAKE_MULT))
        except Exception:
            pass

    # Keyboard fallback for boost/brake
    keys = pg.key.get_pressed()
    if keys[pg.K_SPACE]:
        current_speed = int(BASE_SPEED * BOOST_MULT)
    if keys[pg.K_LSHIFT] or keys[pg.K_RSHIFT]:
        current_speed = max(1, int(BASE_SPEED * BRAKE_MULT))

    # Keyboard movement
    if keys[pg.K_UP]:
        karty -= current_speed
    if keys[pg.K_DOWN]:
        karty += current_speed
    if keys[pg.K_LEFT]:
        kartx -= current_speed
    if keys[pg.K_RIGHT]:
        kartx += current_speed

    # Joystick axes input (if available)
    if joystick:
        # Axis indices are configurable above
        try:
            ax = joystick.get_axis(STEER_AXIS)
            ay = joystick.get_axis(THROTTLE_AXIS)
            if abs(ax) > DEADZONE:
                kartx += int(ax * current_speed)
            if abs(ay) > DEADZONE:
                karty += int(ay * current_speed)
        except Exception:
            pass

    # Clamp to screen bounds
    kartx = max(0, min(kartx, 350))
    karty = max(0, min(karty, 250))

    for event in pg.event.get():
        if kartx == 350 and karty == 250:
            print("You Win!")
            pg.quit()
            exit()
        if event.type == pg.QUIT:
            pg.quit()
            exit()

    pg.draw.rect(screen, (255, 255, 255), (kartx, karty, 50, 50))
    pg.display.update()
    clock.tick(60)