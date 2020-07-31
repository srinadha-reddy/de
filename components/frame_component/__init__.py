from core.abstract_component import AbstractComponent


class FrameComponent(AbstractComponent):
    def __init__(self):
        super().__init__()
        self.__frame = None

    def set_frame(self, frame):
        self.add_child(frame)
        self.__frame = frame

    def get_frame(self):
        return self.__frame

    def __str__(self):
        return f"Frame: {self.get_frame()}\n"


