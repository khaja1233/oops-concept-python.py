#composition the composed object owns its components, which cannot exists independently "owns-a" reletaiuonship


class Engine:
    def __init__(self,hp):
        self.hp = hp

class Wheels:
    def __init__(self, size):
        self.size = size


class Car:
    def __init__(self, make, model, hp,wheel_size):
        self.make = make
        self.model = model
        self.engine = Engine(hp)
        self.wheels = [Wheels(wheel_size) for wheel in range(4)]
    def display_car(self):
        return f"{self.make} {self.model} {self.engine.hp}(horse_power) {self.wheels[0].size}in"

car1 = Car(make='ford', model='mustang',hp=500, wheel_size=18)
car2 = Car(make='BMW', model='M4',hp=600, wheel_size=16)


print(car1.display_car())
print(car2.display_car())
