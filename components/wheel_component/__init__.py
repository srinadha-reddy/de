from core.abstract_component import AbstractComponent


class WheelComponent(AbstractComponent):
    def __init__(self):
        super().__init__()
        self._spokes = None
        self._tyre = None

    def set_spokes(self, spokes):
        self.add_child(spokes)
        self._spokes = spokes

    def set_tyre(self, tyre):
        self.add_child(tyre)
        self._tyre = tyre

    def get_spokes(self):
        return self._spokes

    def get_tyre(self):
        return self._tyre

    def __str__(self):
        return f"Spokes: {self._spokes}\n" \
               f"Tyre: {self._tyre}\n"


