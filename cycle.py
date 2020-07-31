from collections.abc import Iterable
import datetime


class Cycle:
    def __init__(self, make_date):
        self.make_date = datetime.datetime.strptime(make_date, "%d/%m/%Y")

        self.__wheel_components = []
        self.__frame_component = None

    def get_price(self):
        #
        from collections import defaultdict
        pricing_dict = defaultdict(int)
        for wheel in self.__wheel_components:
            price = wheel.get_price(date=self.make_date)
            pricing_dict['price'] += price
            pricing_dict['wheel_component'] += price
        price = self.__frame_component.get_price(date=self.make_date)
        pricing_dict['price'] += price
        pricing_dict['frame_component'] = price
        return pricing_dict

    def attach_wheel_components(self, wheel_component):
        for i in range(2):
            self.__wheel_components.append(wheel_component)

    def set_frame_component(self, frame_component):
        self.__frame_component = frame_component

    def get_wheel_component(self):
        return self.__wheel_components

    def get_frame_component(self):
        return self.__frame_component

    def __str__(self):
        return f"Wheel Component: {self.__wheel_components}\n" \
               f"Frame Component: {self.__frame_component}\n"

