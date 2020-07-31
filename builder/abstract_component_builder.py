import abc


class AbstractComponentBuilder(abc.ABC):
    @abc.abstractmethod
    def __str__(self):
        pass
