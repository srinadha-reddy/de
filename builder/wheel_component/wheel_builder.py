from factory.wheel_component import SpokesFactory, TyreFactory
from .abstract_wheel_builder import AbstractWheelBuilder


class WheelBuilder(AbstractWheelBuilder):
    def get_spokes(self, name, *args, **kwargs):
        return SpokesFactory().create_instance(name, *args, **kwargs)

    def get_tyre(self, name, *args, **kwargs):
        return TyreFactory().create_instance(name, *args, **kwargs)

    def __str__(self):
        pass


