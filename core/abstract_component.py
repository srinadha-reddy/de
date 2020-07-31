import abc


class AbstractComponent(abc.ABC):
    def __init__(self):
        self.children = list()

    def add_child(self, child):
        self.children.append(child)

    def get_price(self, date=None):
        price = 0
        for child in self.children:
            price += child.get_price(date=date)
        return price