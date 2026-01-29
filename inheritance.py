class animal:

    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is sleeping")

class dog(animal):
    def speak(self):
        print("WOOF")

class cat(animal):
    pass

class mouse(animal):
    pass

dog = dog('bob')
cat = cat('pussy')
mouse = mouse('jerry')

print(dog.name)
dog.eat()
dog.speak()