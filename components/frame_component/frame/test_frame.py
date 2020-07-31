from components.frame_component.frame.diamond_frame import DiamondFrame
from components.frame_component.frame.prone_frame import ProneFrame
import unittest


class TestDiamondFrame(unittest.TestCase):
    def setUp(self):
        self._object = DiamondFrame()


class TestProneFrame(unittest.TestCase):
    def setUp(self):
        self._object = ProneFrame()


if __name__ == "__main__":
    unittest.main()