#functions on lists

name = ["Karan","Arjun","Vardhan",65.8,"Captain"]

name.append("Hello") #adds this to the end of the list only one at a time
print(name)

num = ["Hello","Hi","Bye"]
num1 = [92,56,74,56,22,140,15,0]
num.sort() #sorts in ascending order when the data types are identical only
print(num)

num1.sort(reverse=True) #sorts in descending order
num.sort(reverse=True)
print(num1,num)