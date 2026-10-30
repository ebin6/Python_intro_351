'''
number=int(input("Enter the number : "))
if number%2==0:
    print(number,"is Even")
else:
    print(number,"is odd")
    
'''
'''
# To find person is eligible to vote
age=int(input("Enter your age : "))
if age>0:
    if age >=18:
        print("Eligible to vote")
    else:
        print("Not eligible to vote")
else:
    print("age must be a positive number")

'''    
'''
# Program to print stdent grade as per user input

mark=int(input("Enter your mark : "))

if mark>=95:
    print("A+ grade")
elif mark>=90:
    print("A grade")
elif mark>=80:
    print("B+ grade")
elif mark>=75:
    print("B grade")
else:
    print("Fail")
 '''

'''
a=int(input("Enter the number : "))
b=int(input("Enter the number : "))
print("1.Addition\n2.Substraction\n3.Multiplication\n4.Division")
choice=int(input("Enter your choice ( 1 , 2 , 3 , 4) : "))
if choice==1:
    print(f"{a} + {b} = {a+b}")
elif choice==2:
    print(f"{a} - {b} = {a-b}")
elif choice==3:
    print(f"{a} X {b} = {a*b}")
elif choice==4:
    print(f"{a} / {b} = {a/b}")
else:
    print("Invalid input")'''