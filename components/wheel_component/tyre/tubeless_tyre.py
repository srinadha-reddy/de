from .abstract_tyre import AbstractTyre


class TubelessTyre(AbstractTyre):
    def __str__(self):
        return f"Tubeless Tyre"

    def get_default_price(self):
        return 20