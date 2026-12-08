'''class Parent:
    def display(self):
        print("Hello from parent")

class Child(Parent):
    def display(self):
        print('Hello from Child')

ob=Child()

ob.display()'''

'''class Father:
    def vehicle(self):
        print("Father has a car")

class Son(Father):
    def vehicle(self):
        super().vehicle()
        print("Son has a bike")

obj = Son()
obj.vehicle()'''


'''class Box:
    def __init__(self, items):
        self.items = items

    def __add__(self, other):
        # Defines what `box1 + box2` does
        return Box(self.items + other.items)

    def __str__(self):
        return f"Box with {self.items} items"

b1 = Box(10)
b2 = Box(25)
b3 = b1 + b2 #   b3=Box(35)
print(b3)'''

class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def __sub__(self, other):
        return Wallet(self.balance - other.balance)

    def __str__(self):
        return f"₹{self.balance}"

w1 = Wallet(1000)
w2 = Wallet(350)

diff = w1 - w2     # Calls w1.__sub__(w2)
print(diff)        # ₹650