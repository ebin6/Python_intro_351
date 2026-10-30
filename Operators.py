""" 
Arithmetic Operators

+   -   *  /   //   **


Assignment Operator 

+=   -=   *=  /=  //=  **=


Comparison Operator 
==    !=    >   <   >=   <=     


Logical Operator 
and    or     not


Membership operator
in     not in 

Identity Operator

is     is not

"""

age=13
nationality = "Indian"
print(age>=18 or nationality=="Indian")

print(not age>=18)

my_list=[34,12,"Kochi"]
print("kochi" not in my_list)


age=["Kochi"]
a=["Kochi"]
print(id(age))

print(id(a))

print(age is a)