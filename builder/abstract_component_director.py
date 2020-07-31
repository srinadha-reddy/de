import abc


class AbstractComponentDirector(abc.ABC):
    _builder = None

    @abc.abstractmethod
    def set_builder(self, builder):
        pass

    @abc.abstractmethod
    def construct_product(self):
        pass
