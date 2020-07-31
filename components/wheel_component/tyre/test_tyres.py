import unittest
from .clinchers_tyre import ClinchersTyre
from .tubeless_tyre import TubelessTyre


class TestClinchersTyre(unittest.TestCase):
    def setUp(self):
        self._object = ClinchersTyre()


class TestTubelessTyre(unittest.TestCase):
    def setUp(self):
        self._object = TubelessTyre()
