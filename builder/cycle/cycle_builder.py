from builder.abstract_component_builder import AbstractComponentBuilder
from builder.wheel_component.wheel_director import WheelDirector
from builder.frame_component.frame_director import FrameDirector
import abc


class AbstractCycleBuilder(abc.ABC):
    @abc.abstractmethod
    def get_wheel_component(self):
        pass

    @abc.abstractmethod
    def get_frame_component(self):
            pass

    @abc.abstractmethod
    def get_price(self, date=None):
        pass


class CycleBuilder(AbstractCycleBuilder):
    def __init__(self):
        self._wheel_director = WheelDirector()
        self._frame_director = FrameDirector()

    def get_wheel_component(self, *args, **kwargs):
        return self._wheel_director.construct_product(*args, **kwargs)

    def get_frame_component(self, *args, **kwargs):
        return self._frame_director.construct_product(*args, **kwargs)

    def get_price(self, date=None):
        pass

    def __str__(self):
        pass


if __name__ == "__main__":
    cb = CycleBuilder()
    params = {"frame": {"name": "DiamondFrame"}}
    cb.get_frame_component(params)