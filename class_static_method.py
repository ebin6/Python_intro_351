'''class Calculator:

    @staticmethod
    def add(a, b):
        return a + b


obj=Calculator()

result =obj.add(10, 20)

print(result)'''

class Ride:
    base_fare = 30          # Class variable (shared by all rides)

    def __init__(self, km):
        self.km = km

    def fare(self):
        return Ride.base_fare + (self.km * 12)

    @classmethod
    def update_base_fare(cls, new_fare):
        cls.base_fare = new_fare   # Updates the class attribute directly

r1 = Ride(5)
r2 = Ride(10)

print(r1.fare())                 # 30 + 60 = 90
Ride.update_base_fare(40)      # Calls class method with `cls = Ride`
print(r1.fare())                 # 40 + 60 = 100
print(r2.fare())                 # 40 + 120 = 160