from factory.frame_component.frame_factory import FrameFactory
from .abstract_frame_builder import AbstractFrameBuilder


class FrameBuilder(AbstractFrameBuilder):
    def get_frame(self, name, *args, **kwargs):
        return FrameFactory().create_instance(name, *args, **kwargs)

    def __str__(self):
        pass


