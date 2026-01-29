class students:

    count = 0
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        students.count += 1


    #Instance Method

    def get_info(self):
        return f"{self.name}  {self.gpa}"

    @classmethod

    def get_count(cls):
        return f"Total # of students: {cls.count}"


Student1 = students('bro',9.0)
Student1 = students('dro',7.0)
Student1 = students('roo',8.0)


print(students.get_count())


