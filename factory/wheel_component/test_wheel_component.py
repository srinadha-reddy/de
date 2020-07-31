import unittest

from components.wheel_component.spokes import BladeSpokes, ButtedSpokes
from components.wheel_component.tyre import ClinchersTyre, TubelessTyre
from factory.wheel_component.spokes_factory import SpokesFactory
from factory.wheel_component.tyre_factory import TyreFactory


class TestSpokesFactory(unittest.TestCase):
    def setUp(self):
        self._object = SpokesFactory()

    def test_factory_can_create_blade_spokes(self):
        self.assertEqual(self._object.create_instance("BladeSpokes").__class__, BladeSpokes)

    def test_factory_can_create_butted_spokes(self):
        self.assertEqual(self._object.create_instance("ButtedSpokes").__class__, ButtedSpokes)


class TestTyreFactory(unittest.TestCase):
    def setUp(self):
        self._object = TyreFactory()

    def test_factory_can_create_clinchers_tyre(self):
        self.assertEqual(self._object.create_instance("ClinchersTyre").__class__, ClinchersTyre)

    def test_factory_can_create_tubeless_tyre(self):
        self.assertEqual(self._object.create_instance("TubelessTyre").__class__, TubelessTyre)


if __name__ == "__main__":
    unittest.main()