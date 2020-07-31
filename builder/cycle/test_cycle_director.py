import unittest

from components.frame_component import FrameComponent
from .cycle_builder import CycleBuilder
from .cycle_director import CycleDirector


class TestCycleDirector(unittest.TestCase):
    def setUp(self):
        self.params_dict = {
                "make_date": "20/07/2020",
                "frame_component": {
                    "frame": {
                        "name": "ProneFrame"
                    },
                },
                "wheel_component": {
                    "spokes": {
                        "name": "BladeSpokes"
                    },
                    "tyre": {
                        "name": "ClinchersTyre"
                    }
                }
            }
        self._object = CycleDirector()
        self._object.set_builder(CycleBuilder())
        self.product = self._object.construct_product(self.params_dict)

    def test_product_contains_frame(self):
        self.product.get_frame_component()
        self.assertEqual(self.product.get_frame_component().__class__,
                         FrameComponent)
        self.assertEqual(self.product.get_wheel_component().__class__,
                         list)


if __name__ == "__main__":
    unittest.main()