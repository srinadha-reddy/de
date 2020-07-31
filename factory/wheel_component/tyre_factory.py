from factory.abstract_factory import AbstractFactory
from components.wheel_component import tyre


class TyreFactory(AbstractFactory):
    target_module = tyre
    target_super = tyre.AbstractTyre