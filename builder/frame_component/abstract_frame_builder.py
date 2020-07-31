from builder.abstract_component_builder import AbstractComponentBuilder
import abc


class AbstractFrameBuilder(AbstractComponentBuilder, abc.ABC):
    @abc.abstractmethod
    def get_frame(self):
        pass
