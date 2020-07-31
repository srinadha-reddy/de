from components.seat_component.cover import VinylCover
from components.seat_component.cover import LeatherCover
import unittest


class TestLeatherCover(unittest.TestCase):
    def setUp(self):
        self._object = LeatherCover()


class TestVinylCover(unittest.TestCase):
    def setUp(self):
        self._object = VinylCover()


if __name__ == "__main__":
    unittest.main()