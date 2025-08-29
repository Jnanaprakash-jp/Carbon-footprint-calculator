def compute_footprint(car_km, bus_km, electricity_kwh, meat_meals, veg_meals):
    """Return total footprint from the given inputs.
    
    Parameters are:
    - car_km: kilometers traveled by car
    - bus_km: kilometers traveled by bus
    - electricity_kwh: electricity used in kWh
    - meat_meals: number of meat-based meals
    - veg_meals: number of vegetarian meals
    """
    footprint = (car_km * 0.2) + (bus_km * 0.05) + (electricity_kwh * 0.85) + (meat_meals * 2.5) + (veg_meals * 0.5)
    return footprint


if __name__ == "__main__":
    # EDIT these example values or import this function into your own code.
    car_km = 10
    bus_km = 5
    electricity_kwh = 3
    meat_meals = 2
    veg_meals = 4

    total = compute_footprint(car_km, bus_km, electricity_kwh, meat_meals, veg_meals)
    print(total)
