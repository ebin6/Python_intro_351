"""
Numbers 
   int 
   float
   complex

string 

list    ---->   Mutable 

tuple   ---->   Immutable

set     ----> Mutable , Unordered , Repeatation not allowed

dictionary   --->  Key and value pairs

Boolean --->    True   False

"""

age=28
p=3.14
c=7j

language = "Python"
print(language[3])

my_list=["Ebin",12,'Python',[45,"Kochi",12.34],78.12]

print(my_list[3][1])

my_list[1]=90
print(my_list)

t=("Ebin",12,'Python',[45,"Kochi",12.34],78.12)



s={"Ebin",45,9,"Kochi",12,9,"Python",32.5}
print(s)

student={"name":"Ebin","age":28,"Hobbies":["Cycling","Travel","Code"],7:"Kochi"}

print(student['Hobbies'][1])

student[7]="Sunday"
print(student)

status=True
is_authenticated=False