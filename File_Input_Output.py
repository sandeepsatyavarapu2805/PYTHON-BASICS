# opening and closing a file

f = open("Hello.py","r")
data1 = f.readline() # reads one line at a time
data2 = f.readline()
data3 = f.read() # it reads the rest of the text of the file after readline
print(data1,data2,sep="")
print(data3)
f.close()

# a better way to open a file
with open("Sum.py","r") as f :
    output = f.read() # and it has a good side of always closing the file rather than we writing f.close()

f = open("Hello.py","r")
chars = f.read(15) # reads only 15 characters
print(chars)
f.close()

# r+
f = open("sample.txt","r+")
print(f.read())
f.seek(0) # this seeks to the starting of the file and '0' is a value to tell to move the pointer to the beginning
f.write("Hi! ") # this rewrites the number of newly added words with already existing file
print(f.read()) # this prints the rest of the file from where the pointer is after rewriting the characters in write function
f.close()

# w+
f = open("sample.txt","w+") # in w+ the file is emptied and we can fill it our new information
print(f.read())
f.write("This is a sample text")
print(f.tell()) # tells the current pointer position
f.seek(0)
print(f.read())
f.close()

# a+
f = open("sample.txt","a+") # this opens the file with the pointer positioned at the end of the file
print(f.tell())
f.write(" . Hello!")
f.seek(0)
print(f.read())
f.close()