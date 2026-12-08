
'''
file=open("intro.txt","a")
file.write("\nSimple programming language")
file.close()

'''


with open("file_handling.txt","r") as file:
    data=file.read()
    print(data)

