from builder.frame_component.abstract_frame_director import AbstractFrameDirector
from components.frame_component import FrameComponent
from builder.frame_component.frame_builder import FrameBuilder
import abc
import json


class FrameDirector(AbstractFrameDirector):
    def __init__(self):
        self._builder = FrameBuilder()

    def set_builder(self, builder):
        self._builder = builder

    def construct_product(self, constructor_params):
        """
        constructor_params: defaultdict(dict)
            dict contains various possible parameters to build parts
        """
        frame_component = FrameComponent()
        frame = self._builder.get_frame(**constructor_params['frame'])
        frame_component.set_frame(frame)

        return frame_component
