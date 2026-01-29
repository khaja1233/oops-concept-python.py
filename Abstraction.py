from abc import ABC, abstractmethod

class Vehicles(ABC):

    @abstractmethod
    def go(self):
        pass
    @abstractmethod
    def stop(self):
        pass

class car(Vehicles):
    def go(self):
        print("you drive the car")
    def stop(self):
        print('you stop the car')

Car = car()
Car.go()
Car.stop()



