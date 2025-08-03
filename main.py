import calculator

if __name__ == '__main__':
    calc = calculator.Calculator()
    calc.add_car(
        calculator.Car('Toyota Corolla', 30000, 7, 1200, 2500),
    )
    calc.add_car(
        calculator.ElectricCar(name='Tesla Model 3',
                               price=200000,
                               insurance_cost=5500,
                               power_consumption=150,
                               fuel_economy=0,
                               service_cost=0),
    )
    calc.add_car(
        calculator.Car('Range Rover', 650000, 3, 3000, 7000),
    )
    calc.print_cars()
