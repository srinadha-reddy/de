import unittest
from factory.frame_component.frame_factory import FrameFactory

from .frame_builder import FrameBuilder
from .frame_director import FrameDirector


class TestFrameBuilder(unittest.TestCase):

    def setUp(self):
        self._object = FrameBuilder()

    def test_builder_creates_frame(self):
        params_dict = {'name': "DiamondFrame"}
        self.assertEqual(self._object.get_frame(**params_dict).__class__,
                         FrameFactory().create_instance(**params_dict).__class__)


class TestWheelDirector(unittest.TestCase):
    def setUp(self):
        self._object = FrameDirector()
        self.params_dict = {
            "frame": {
                "name": "ProneFrame"
            }
        }
        self.product = self._object.construct_product(self.params_dict)

    def test_product_contains_frame(self):
        self.assertEqual(self.product.get_frame().__class__,
                         FrameFactory().create_instance(**self.params_dict['frame']).__class__)


if __name__ == "__main__":
    unittest.main()