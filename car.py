from pathlib import Path

import pygame as pg


CAR_IMAGE_PATH = Path(r"C:\Users\jobyr\OneDrive\Pictures\img.png")


class Car:
    def __init__(self, image_path: Path = CAR_IMAGE_PATH, size: tuple[int, int] = (50, 50), position: tuple[int, int] = (0, 0)) -> None:
        self.image = pg.image.load(str(image_path)).convert_alpha()
        self.image = pg.transform.scale(self.image, size)
        self.rect = self.image.get_rect(topleft=position)

    def move(self, dx: int, dy: int) -> None:
        self.rect.x += dx
        self.rect.y += dy

    def draw(self, surface: pg.Surface) -> None:
        surface.blit(self.image, self.rect.topleft)