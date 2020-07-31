from abc import abstractmethod, ABC
from price.time_sensitive_part_price_records import TimeSensitivePartPriceRecords
from decimal import Decimal
import datetime


class AbstractPart(ABC):
    def __init__(self, *args, **kwargs):
        self._default_price = 0

    @abstractmethod
    def __str__(self):
        pass

    def get_default_price(self):
        return self._default_price

    def set_default_price(self, value):
        self._default_price = value

    def get_price(self, date=None):
        if date:
            found, price = TimeSensitivePartPriceRecords.get_price(part=self, date=date)
            if found:
                return price
        return self.get_default_price()