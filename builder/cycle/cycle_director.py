from builder.frame_component.abstract_frame_director import AbstractFrameDirector
from components.frame_component import FrameComponent
from builder.frame_component.frame_builder import FrameBuilder
import abc
import json

from .cycle_builder import CycleBuilder
from cycle import Cycle


class CycleDirector(AbstractFrameDirector):
    def __init__(self):
        self._builder = CycleBuilder()

    def set_builder(self, builder):
        self._builder = builder

    def construct_product(self, constructor_params):
        """
        constructor_params: defaultdict(dict)
            dict contains various possible parameters to build parts
        """
        cycle = Cycle(constructor_params['make_date'])

        frame_component = self._builder.get_frame_component(constructor_params['frame_component'])
        cycle.set_frame_component(frame_component)

        wheel_component = self._builder.get_wheel_component(constructor_params['wheel_component'])
        cycle.attach_wheel_components(wheel_component)

        return cycle
