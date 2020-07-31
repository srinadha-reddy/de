import unittest
from builder.cycle.cycle_director import CycleDirector

plain_pricing = {
"make_date": "20/11/2020",
    "frame_component": {
        "frame": {
            "name": "ProneFrame",
            "default_price": 500,
        },
    },
    "wheel_component": {
        "spokes": {
            "name": "BladeSpokes",
            "default_price": 100
        },
        "tyre": {
            "name": "ClinchersTyre",
            "default_price": 200,
        }
    }
}
sensitive_pricing = {
    "make_date": "20/11/2020",
    "frame_component": {
        "frame": {
            "name": "ProneFrame",
            "default_price": 500,
            "varying_prices":
                [
                    {
                        "start_date": "23/07/2020",
                        "end_date": "25/09/2020",
                        "price": 600
                    },
                    {
                        "start_date": "25/10/2020",
                        "end_date": "25/12/2020",
                        "price": 700
                    },
                ]
        },
    },
    "wheel_component": {
        "spokes": {
            "name": "BladeSpokes",
            "default_price": 100
        },
        "tyre": {
            "name": "ClinchersTyre",
            "default_price": 200,
            "varying_prices":
                [
                    {
                        "start_date": "10/09/2020",
                        "end_date": "12/09/2020",
                        "price": 400
                    },
                    {
                        "start_date": "10/10/2020",
                        "end_date": "09/12/2020",
                        "price": 700
                    },
                ]
        }
    }
}


class TestSensitivePricingCycle(unittest.TestCase):

    def setUp(self):
        self.cycle = CycleDirector().construct_product(sensitive_pricing)

    def test_cycle_price_equals_2300(self):
        self.assertEqual(self.cycle.get_price()['price'], 2300)

    def test_cycle_wheel_set_price_equals_1600(self):
        #  each one 700+100, two tyres => 1600
        self.assertEqual(self.cycle.get_price()['wheel_component'], 1600)

    def test_cycle_default_frame_set_price_equals_700(self):
        self.assertEqual(self.cycle.get_price()['frame_component'], 700)


class TestPlainPricingCycle(unittest.TestCase):

    def setUp(self):
        self.cycle = CycleDirector().construct_product(plain_pricing)

    def test_cycle_price_equals_1100(self):
        self.assertEqual(self.cycle.get_price()['price'], 1100)

    def test_cycle_wheel_set_price_equals_600(self):
        #  each one 200+100, two tyres => 600
        self.assertEqual(self.cycle.get_price()['wheel_component'], 600)

    def test_cycle_default_frame_set_price_equals_500(self):
        self.assertEqual(self.cycle.get_price()['frame_component'], 500)


if __name__ == "__main__":
    unittest.main()