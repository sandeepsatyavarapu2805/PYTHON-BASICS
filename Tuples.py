# tuples are immutable and their initialisation is only different in lists we use '[]' and tuples we use '()'
tup = (64,661.9,1,94,34,3,19,99,954)
print(tup)
print(tup[0])

tup1 = (1) #a comma is must for telling that it is a tuple since without a comma the interpreter takes tup1 as an int
print(type(tup1))
tup2 = (1,)
print(type(tup2))

# slicing in tuples
print(tup[1:6]) #this prints a sub tuple according to the index
print(tup[1:]) #prints the tuple contents from 1 to last 
print(tup[:7]) #prints the tuple from start to mentioned index

#tuples functions
print(tup.index(34)) #returns the index of the first occurrence of the mentioned number or string
print(tup.count(94)) #returns the occurences of the mentioned number or string