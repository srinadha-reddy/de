import abc
from inspect import isabstract, isclass, getmembers
from price.time_sensitive_part_price_records import TimeSensitivePartPriceRecords


class AbstractFactory(abc.ABC):
    _objects = {}
    target_module = None
    target_super = None

    def __init__(self):
        self.load_objects()

    @staticmethod
    def _is_concrete_class(_class):
        if isclass(_class) and not isabstract(_class):
            return True
        return False

    def load_objects(self):
        if (not self.target_module) and (not self.target_super):
            raise NotImplementedError("target module and super class need to be defined.")
        classes = getmembers(self.target_module, self._is_concrete_class)
        for cname, ctype in classes: # cname -> str ctype -> class
            if isclass(ctype) and issubclass(ctype, self.target_super):
                self._objects.update({cname: ctype})

    def get_objects(self):
        return self._objects

    def create_instance(self, name, *args, **kwargs):
        ob = self._objects[name](*args, **kwargs)
        if 'default_price' in kwargs:
            ob.set_default_price(kwargs['default_price'])
        if 'varying_prices' in kwargs:
            for record in kwargs['varying_prices']:
                start_date, end_date = record['start_date'], record['end_date']
                price = record['price']
                try:
                    TimeSensitivePartPriceRecords.add_record(ob, start_date, end_date, price)
                except Exception as e:
                    print(e)
                    pass

        return ob