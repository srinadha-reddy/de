from components.seat_component.shell import NylonShell
from components.seat_component.shell import PlasticShell
import unittest


class TestNylonShell(unittest.TestCase):
    def setUp(self):
        self._object = NylonShell()


class TestPlasticShell(unittest.TestCase):
    def setUp(self):
        self._object = PlasticShell()


if __name__ == "__main__":
    unittest.main()