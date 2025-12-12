str = "this is a python code."
str1 = "this is a backup code"

print(str.endswith("code.")) #returns True if if the ending of string is same as mentioned

print(str.capitalize()) #capitalises first character of the string . it makes a new string
print(str)
str = str.capitalize() #but for making changes in old string 
print(str)

print(str.replace("o","a")) #it replaces the old value with a new value
print(str)
print(str.replace(str,str1))

print(str.find("b"))
print(str.find("p"))
#it finds the substring and returns its 1st index of 1st occurrence
#if not found it returns -1

print(str.count("i")) #it returns the number of occurrences of a substring in a string