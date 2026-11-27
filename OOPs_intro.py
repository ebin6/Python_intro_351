class Student:
    institute="OneTeam"  # class variable

    def __init__(self,std_name):  # method
        self.name=std_name   # attribute

    def display_details(self):
        print("Name : ",self.name)


class CyberSecurityStd(Student):
    def work(self):
        print(f"{self.name} works on protecting my system ")

obj_1=CyberSecurityStd("Amal")
obj_2=CyberSecurityStd("Ashlin")

obj_1.display_details()

obj_1.work()