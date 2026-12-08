import pickle

student = {
   "name":"Ebin",
   "course":"Python",
   }

'''file=open("detail.pkl","wb")

pickle.dump(student,file)'''

file=open("detail.pkl","rb")
print(pickle.load(file))