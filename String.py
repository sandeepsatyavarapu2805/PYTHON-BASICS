str1 = "2"
str2 = "5"

print(str1+str2) # this is called string concatenation
print(len(str1)) # prints the length the length of the string
print(len(str2))
print(str1,"+",str2)
print(len(str1+str2))

str = "This is a python code. "

# this is called string slicing
# and during slicing it ignores the end index element i.e it is not printed
print(str[0:3])
print(str[:6]) #index starts from 0 if not mentioned
print(str[5:]) #index continues till the last if not mentioned where to stop
print(str[-9:-1]) #this is called negative indexing where the last element is given 0 and goes to the beginning by decreasing the value