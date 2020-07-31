import unittest
from factory.wheel_component.spokes_factory import SpokesFactory
from factory.wheel_component.tyre_factory import TyreFactory
from .wheel_builder import WheelBuilder
from .wheel_director import WheelDirector


class TestWheelBuilder(unittest.TestCase):

    def setUp(self):
        self._object = WheelBuilder()

    def test_builder_creates_spokes(self):
        params_dict = {'name': "BladeSpokes"}
        self.assertEqual(self._object.get_spokes(**params_dict).__class__,
                         SpokesFactory().create_instance(**params_dict).__class__)

    def test_builder_creates_tyre(self):
        params_dict = {'name': "ClinchersTyre"}
        self.assertEqual(self._object.get_tyre(**params_dict).__class__,
                         TyreFactory().create_instance(**params_dict).__class__)


class TestWheelDirector(unittest.TestCase):
    def setUp(self):
        self._object = WheelDirector()
        self._object.set_builder(WheelBuilder())
        self.params_dict = {
            "spokes": {
                "name": "BladeSpokes"
            },
            "tyre": {
                "name": "ClinchersTyre"
            }
        }
        self.product = self._object.construct_product(self.params_dict)

    def test_product_contains_spokes(self):
        self.assertEqual(self.product.get_spokes().__class__,
                         SpokesFactory().create_instance(**self.params_dict['spokes']).__class__)

    def test_product_contains_tyre(self):
        self.assertEqual(self.product.get_tyre().__class__,
                         TyreFactory().create_instance(**self.params_dict['tyre']).__class__)

if __name__ == "__main__":
    unittest.main()