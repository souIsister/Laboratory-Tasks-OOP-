from car import Car

def test_1():
    car1 = Car("red", 19999.85, 'M')
    print(f'Action: Invoking the Car class constructor using Car("{car1.get_color()}", {car1.get_price():.2f}, "{car1.get_size()}").')
    print("Output:")
    print(car1)
    print()

def test_2():
    car2 = Car("blue", 50000.00, 'L')
    print(f'Action: Invoking the Car class constructor using Car("{car2.get_color()}", {car2.get_price():.2f}, "{car2.get_size()}").')
    print("Output:")
    print(car2)
    print()

def test_3():
    car3 = Car("green", 12345.67, 'S')
    print(f'Action: Invoking the Car class constructor using Car("{car3.get_color()}", {car3.get_price():.2f}, "{car3.get_size()}").')
    print("Output:")
    print(car3)
    print()

if __name__ == "__main__":
    print("Sample Output 1")
    test_1()

    print("Sample Output 2")
    test_2()

    print("Sample Output 3")
    test_3()
