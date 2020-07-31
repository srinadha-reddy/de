from builder.wheel_component.abstract_wheel_director import AbstractWheelDirector
from components.wheel_component import WheelComponent
from builder.wheel_component.wheel_builder import WheelBuilder
import abc
import json


class WheelDirector(AbstractWheelDirector):
    def __init__(self):
        self._builder = WheelBuilder()

    def set_builder(self, builder):
        self._builder = builder

    def construct_product(self, constructor_params):
        """
        constructor_params: defaultdict(dict)
            dict contains various possible parameters to build parts
        """
        wheel_component = WheelComponent()
        spokes = self._builder.get_spokes(**constructor_params['spokes'])
        wheel_component.set_spokes(spokes)

        tyre = self._builder.get_tyre(**constructor_params['tyre'])
        wheel_component.set_tyre(tyre)

        return wheel_component
