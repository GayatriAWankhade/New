from math import sqrt

class Calculator:

    def __init__(self):
        self.num = int(input("Enter a number: "))

    def cal(self):
        sqr = self.num**2
        cube = self.num**3
        sqr_root = sqrt(self.num)
        print(f"Square: {sqr}, cube: {cube} and sqr_root: {sqr_root}")

obj = Calculator()
obj.cal()