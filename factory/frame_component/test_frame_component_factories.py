import unittest
from components.frame_component.frame import DiamondFrame, ProneFrame
from .frame_factory import FrameFactory


class TestFrameFactory(unittest.TestCase):
    def setUp(self) -> None:
        self._object = FrameFactory()

    def test_factory_can_create_diamond_frame(self):
        self.assertEqual(self._object.create_instance("DiamondFrame").__class__, DiamondFrame)

    def test_factory_can_create_prone_frame(self):
        self.assertEqual(self._object.create_instance("ProneFrame").__class__, ProneFrame)


if __name__ == "__main__":
    unittest.main()