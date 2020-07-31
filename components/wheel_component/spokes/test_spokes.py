from components.wheel_component.spokes.blade_spokes import BladeSpokes
from components.wheel_component.spokes.butted_spokes import ButtedSpokes
import unittest


class TestButtedSpokes(unittest.TestCase):
    def setUp(self):
        self._object = ButtedSpokes()


class TestBladeSpokes(unittest.TestCase):
    def setUp(self):
        self._object = BladeSpokes()



if __name__ == "__main__":
    unittest.main()