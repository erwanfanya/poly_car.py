
class BMW:
    def fuel_type(self):
        print("BMW: Uses Petrol/Diesel.")

    def max_speed(self):
        print("BMW: Max speed is 240 km/h.")

class Ferrari:
    def fuel_type(self):
        print("Ferrari: Uses High-octane Petrol.")

    def max_speed(self):
        print("Ferrari: Max speed is 350 km/h.")

car1 = BMW()
car2 = Ferrari()


for car in (car1, car2):
    car.fuel_type()
    car.max_speed()
    print("-" * 20)
