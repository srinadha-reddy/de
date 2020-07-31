
d = {
    "make_date": "20/07/2020",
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
            "name": "BladeSpokes"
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


def main():
    from price.time_sensitive_part_price_records import TimeSensitivePartPriceRecords
    from builder.cycle.cycle_director import CycleDirector
    cycle = CycleDirector().construct_product(d)

    print(cycle)
    print(cycle.get_price())


if __name__ == "__main__":
    main()