# A list serves as array which can store both homogeneous and heterogeneous data

marks = [56,76,54,33]

name = input("Enter your name : ")
age = input("Enter your age : ")
cgpa = input("Enter your CGPA : ")
student = [name,age,cgpa]
print(student)
print(len(student))

#and lists can be modified i python while arrays and structures in C cannot be changed
student[0] = "Arjun"
print(student)

#slicing in lists
name = ["Karan","Arjun","Vardhan",65.8,"Captain"]

print(name[1:3]) #it prints sublist
print(name[:4]) #start to 4 with 4 excluded
print(name[2:]) #2 to final length of the list