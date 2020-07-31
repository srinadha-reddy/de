from builder.abstract_component_builder import AbstractComponentBuilder
import abc


class AbstractWheelBuilder(AbstractComponentBuilder, abc.ABC):
    @abc.abstractmethod
    def get_spokes(self):
        pass

    @abc.abstractmethod
    def get_tyre(self):
            pass
