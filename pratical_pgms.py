num_count=int(input("How many numbers you wish to enter : "))

numbers=[]

for num in range(num_count):
    n=int(input("Enter the number : "))
    numbers=numbers+[n]

for i in numbers:
    for j in range(2,int(i//2)+1):
        if i%j==0:
            break
    else:
        print(i)