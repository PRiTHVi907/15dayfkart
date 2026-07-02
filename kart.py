from car import Car


class Kart(Car):
    def __init__(self, position: tuple[int, int] = (0, 0), size: tuple[int, int] = (50, 50)) -> None:
        super().__init__(size=size, position=position)