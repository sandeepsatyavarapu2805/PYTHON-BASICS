# WAP to takeinput of three movie names into a list

name1 = input("Enter a movie name : ")
name2 = input("Enter a movie name : ")
name3 = input("Enter a movie name : ")
movie = [name1,name2,name3]

# or we can directly append the inputs to the list directly

print(movie)

# WAP to find whether a list contains a palindrome of elements

first = [1,2,3,2,1]

second = first[::-1]

if(first == second):
    print("The original list is a palindrome ", first)
else:
    print("The original list is not a palindrome ", first)

# WAP to take an input and sort the inputs in the list

english = []
english.append(input("Enter character : "))
english.append(input("Enter character : "))
english.append(input("Enter character : "))
english.append(input("Enter character : "))

english.sort()
print(english)