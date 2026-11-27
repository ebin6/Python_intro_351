'''
def is_even(num):
    if num%2==0:
        print(num,"is even")


num=89
is_even(num)
'''


'''
def greet(name,age,place="Unknown"):
    print(f"My name is {name}.I am {age} years old")
    print("Place : ",place)
greet(age=28,name="Ebin",place="Kochi")
greet(name="Amal",age=26)
'''

'''
def total(*args):
    total=0
    for k in args:
        total+=k
    return total
    print("hELLO")

print(total(23,12,98,12))
s=total(45,1,7,90)
print(s)'''

'''
def greet(**kwargs):
    print(kwargs)
greet(age=28,name="Ebin",place="Kochi")
greet(name="Amal",age=26)'''

'''
def hello():
    print("Hi")
    hello()

hello()'''

'''
def fact(num):
    if num==1:
        return num
    else:
        return num*fact(num-1)

print(fact(5))
'''

'''def add(a,b):
    return a+b

print(add(34,12))'''

'''add=lambda a,b:a+b
print(add(34,12))'''

is_even=lambda num:"Even " if num%2==0 else "Odd"
print(is_even(37))