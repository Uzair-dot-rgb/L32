class Ferrari:
    def fuel_type(self):
        print("Fuel Type: Petrol")

    def max_speed(self):
        print("Max Speed: 350 mph")

class BMW:
    def fuel_type(self):
        print("Fuel Type: Diesel")

    def max_speed(self):
        print("Max Speed: 240 mph")

def car_details(car):
    print("Car Details:")
    car.fuel_type()
    car.max_speed()

ferrari_car = Ferrari()
bmw_car = BMW()

car_details(ferrari_car)
car_details(bmw_car)