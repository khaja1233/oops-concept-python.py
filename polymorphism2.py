#duck typing
#objects must have the minimum necessary attributes/methods "If it looks lika duck and speak like duck it must be a duck"

class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print('WOOFU!')
class cat(Animal):
    def speak(self):
        print('MEOW')

class car:
    alive  = False
    def speak(self):
        print('Honk')

animals = [Dog(), cat(),car()]
for animal in animals:
    animal.speak()
    print(animal.alive)