from collections import defaultdict
from collections import namedtuple
import datetime


class TimeSensitivePartPriceRecords(object):
    _records = defaultdict(list)

    class Record:
        def __init__(self, part, start_date, end_date, price):
            self.part = part
            self.start_date = start_date
            self.end_date = end_date
            self.price = price

    @classmethod
    def __is_valid_record(cls, part, start_date, end_date):
        if start_date > end_date:
            return False

        def __are_dates_overlapping(r1, r2):
            latest_start = max(r1.start, r2.start)
            earliest_end = min(r1.end, r2.end)
            delta = 1 + (earliest_end - latest_start).days
            overlap = max(0, delta)
            if overlap > 0:
                return True
            return False

        records = cls._records[part]
        for record in records:
            Range = namedtuple('Range', ['start', 'end'])
            if __are_dates_overlapping(Range(start_date, end_date),
                                          Range(record.start_date, record.end_date)):
                return False
        return True

    @classmethod
    def add_record(cls, part, start_date, end_date, price):
        """
        :param part:
        :param start_date: str (dd/mm/yyyy)
        :param end_date: str (dd/mm/yyyy)
        :param price:
        :return:
        """
        start_date = datetime.datetime.strptime(start_date, '%d/%m/%Y')
        end_date = datetime.datetime.strptime(end_date, '%d/%m/%Y')
        if cls.__is_valid_record(part, start_date, end_date):
            record = TimeSensitivePartPriceRecords.Record(part, start_date, end_date, price)
            cls._records[part].append(record)
        else:
            raise Exception("Invalid Dates")

    @classmethod
    def get_price(cls, part, date):
        found, price = None, None
        for record in cls._records[part]:
            if (date >= record.start_date) and (date <= record.end_date):
                found, price = True, record.price
        return found, price

    def get_records(self):
        return self._records


if __name__ == "__main__":
    from factory.wheel_component.tyre_factory import TyreFactory
    t = TyreFactory().create_instance("TubelessTyre", defaultdict=200)
    c = TyreFactory().create_instance("ClinchersTyre", default_price=300)
    TRecords = TimeSensitivePartPriceRecords
    TRecords.add_record(t, '23/02/2020', '25/03/2020', 350)
    print("added successfully")
    TRecords.add_record(t, '23/06/2020', '25/06/2020', 350)
    print("added successfully")
    print(TRecords._records)
    TRecords.add_record(c, '24/03/2020', '27/03/2020', 350)
