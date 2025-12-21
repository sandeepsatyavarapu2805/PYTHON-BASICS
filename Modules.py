# Deleting a file using the os module
# module is code library  which is a file writtem by another programmer that has functions we use

# import os
# os.remove("demo.txt")

# Q1
def check_for_word(word) :
    with open("practice.txt","r") as f:
        data = f.read()
        found = data.find(word)

    if found != -1:
        print(word,"is found in the file\n")
    else:
        print(word,"is not found in the file\n")

def check_for_line(word) :
    with open("practice.txt","r") as f:
        line_no = 1
        data = True
        found = 0

        while data:
            data = f.readline()
            if(word in data):
                print(word,"is found in line number",line_no,'\n')
                found = 1
                return
            else:
                line_no += 1
    if found != 1:
        print("The word given",word,"is not present in the file\n")

with open("practice.txt","w") as f:
    f.write("Hi everyone\nwe are learning File I/O\nusing Java\nI like programming in Java")

with open("practice.txt","r") as f:
    data = f.read()
    print(data,'\n')

check_for_word(input("Enter a word to find in the file : "))
check_for_line(input("Enter a word to check in which line it occurs first : "))

new_data = data.replace(input("Enter something in the file to be replaced : "),input("What to replace in the place of the word you selected : "))
with open("practice.txt","w") as f:
    f.write(new_data)
    print('\n'+new_data)

# Q2
with open("numbers.txt","r") as f:
    for i in f.read().split(","):
        if int(i)%2==0:
            print(i,)
        else:
            continue

print('\n')
# or we can write all the numbers in a set so that repeated numbers are not printed many times
with open("numbers.txt","r") as f:
    set1 = set(int(num.strip()) for num in f.read().split(","))
    for i in set1:
        if int(i)%2==0:
            print(i,)
        else:
            continue