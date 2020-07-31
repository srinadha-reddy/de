from .abstract_cover import AbstractCover


class VinylCover(AbstractCover):
    def __str__(self):
        return f"Vinyl Cover"
