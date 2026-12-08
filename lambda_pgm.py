'''def add(a,b):
    return a+b

print(add(34,12))


add=lambda a,b:a+b

print(add(5,9))

numbers=[4,5,1,9,24,8]'''

# evens=[num for num in numbers if num%2==0] # list comprehension

# squares=[num**2 for num in numbers]
# print(squares)




'''def squares(num):
    return num**2

numbers=[4,7,8,2,3]

sqs=[]

for n in numbers:
    sqs.append(squares(n))

print(sqs)'''

numbers=[4,7,8,2,3]

squares=list(map(lambda num:num**2,numbers))
print(squares)


evens=list(filter(lambda num:num%2==0,numbers))
print(evens)

from functools import reduce

s=reduce(lambda a,b:a+b,numbers)
print(s)