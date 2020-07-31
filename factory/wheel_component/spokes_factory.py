from factory.abstract_factory import AbstractFactory
from components.wheel_component import spokes


class SpokesFactory(AbstractFactory):
    target_super = spokes.AbstractSpokes
    target_module = spokes


if __name__ == "__main__":
    from price.time_sensitive_part_price_records import TimeSensitivePartPriceRecords
    sf = SpokesFactory()
    bs = sf.create_instance("BladeSpokes", default_price="200")
    TimeSensitivePartPriceRecords.add_record(bs, start_date="22/04/2020", end_date="30/05/2020", price=500)
    print(bs)
    print(bs.get_price())
    print(bs.get_price("01/05/2020"))
    print(bs.get_price("30/05/2020"))
    print(bs.get_price("31/05/2020"))
    print(bs.get_price("21/04/2020"))