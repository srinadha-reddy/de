import unittest

from builder.frame_component.frame_director import FrameDirector
from builder.wheel_component.wheel_director import WheelDirector
from .cycle_builder import CycleBuilder


class TestCycleBuilder(unittest.TestCase):
    def setUp(self):
        self._object = CycleBuilder()

    def test_builder_creates_frame_component(self):
        params_dict = {
            "frame":
                {
                    "name": "DiamondFrame"
                }
        }
        self.assertEqual(self._object.get_frame_component(params_dict).__class__,
                         FrameDirector().construct_product(params_dict).__class__)

    def test_builder_creates_wheel_component(self):
        params_dict = {
            "spokes": {
                "name": "BladeSpokes"
            },
            "tyre": {
                "name": "ClinchersTyre"
            }
        }
        self.assertEqual(self._object.get_wheel_component(params_dict).__class__,
                         WheelDirector().construct_product(params_dict).__class__)


if __name__ == "__main__":
    unittest.main()