from pathlib import Path

import pygame as pg


TRACK_IMAGE_PATH = Path(r"C:\Users\jobyr\OneDrive\Pictures\circuit.jpg")


class Track:
    def __init__(self, size: tuple[int, int], image_path: Path = TRACK_IMAGE_PATH) -> None:
        self.size = size
        self.image = pg.image.load(str(image_path)).convert_alpha()
        self.image = pg.transform.scale(self.image, size)

    def draw(self, surface: pg.Surface) -> None:
        surface.blit(self.image, (0, 0))

    def clamp(self, rect: pg.Rect) -> None:
        rect.x = max(0, min(rect.x, self.size[0] - rect.width))
        rect.y = max(0, min(rect.y, self.size[1] - rect.height))

    def has_won(self, rect: pg.Rect) -> bool:
        return rect.x >= self.size[0] - rect.width and rect.y >= self.size[1] - rect.height