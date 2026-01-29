class Employee:

    def __init__(self, name, position):
        self.name = name
        self.position = position


    def get_info(self):
        return f"{self.name} = {self.position}"

    @staticmethod
    def valid_position(position):
        valid_positions = ['Manager','cook','cashier']
        return position in valid_positions


employee1 = Employee('bob', 'Manager')
employee2 = Employee('bro','code')

print(employee2.get_info())
print(employee1.get_info())
