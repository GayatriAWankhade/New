class Programmer:

    def __init__(self, name, salary, position):
        self.name = name
        self.salary = salary
        self.position = position

    def information(self):
        print(f"Name: {self.name}, Salary: {self.salary}, Position: {self.position}")


obj1 = Programmer("Gayatr", 1900000, "Manager")
obj1.information()