from factory.abstract_factory import AbstractFactory
from components.frame_component import frame


class FrameFactory(AbstractFactory):
    target_super = frame.AbstractFrame
    target_module = frame
