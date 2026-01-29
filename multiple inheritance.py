class animal:

    def __init__(self,name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Prey(animal):
    def flee(self):
        print(f"{self.name} is fleeing")

class Predator(animal):
    def hunt(self):
        print(f"{self.name} is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabbit('rare')
hawk = Hawk('red')
fish = Fish('sip')

fish.hunt()

rabbit.eat()

hawk.hunt()
rabbit.eat()
rabbit.sleep()
