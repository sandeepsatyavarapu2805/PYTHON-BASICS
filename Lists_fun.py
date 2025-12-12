#functions on lists

# appends the list

name = ["Karan","Arjun","Vardhan",65.8,"Captain"]
name.append("Hello") #adds this to the end of the list only one at a time
print(name)

#sorts the list

num = ["Hello","Hi","Bye"]
num1 = [92,56,74,50,22,140,15,0]
num.sort() #sorts in ascending order when the data types are identical only
print(num)

num1.sort(reverse=True) #sorts in descending order
num.sort(reverse=True)
print(num1,num)

#reverses the list
num1.reverse()
print(num1)

#inserts an element at provided index
print(name)
index = int(input("Enter a number from 0 to "+ str(len(name)-1) + " : ")) #or we can write index = int(input(f"Enter a number from 0 to {len(name)-1} :"))
char = input("Enter a character or string : ")
name.insert(index,char) #it inserts a new element in the list
print(name)

#remove function removes the first occurrence of the element in the list
num1.remove(92)
print(num1)

#pop function element at an index
num1.pop(4)
print(num1)