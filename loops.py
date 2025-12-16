# while loop
i = 0
n = int(input("Enter an integer : ")) # multiplicative table of a number n 
while i<=12 :
    print(i,"times",n,"=",i*n)
    i += 1

j = 0
list = ["hello","world","I am","A list",456,2025]
while j<len(list) :
    print(list[j])
    j += 1
print(list)

#for printing output with spaces and turning all elements into string and concatening them with a space
output = " ".join(str(i) for i in list)
print(output)
print(*list)

k = 0
tuples = (1,2,3,4,5,6,7,8)
x = int(input("Enter a element you want to find in the tuple : "))
while k<len(tuples) :
    if(x == tuples[k]) :
        print(x,"is present in the tuple at",k," :",tuples)
        break
    k += 1
else:
    print(x,"is not present in the tuple :",tuples)

# for loop

string = "sandeep"
for num in list :
    print(num)
for char in string :
    print(char)
else :
    print("The END")

for i in range(1,10) :
    print(i)
for i in range(1,10,2) : # so it is range(start,stop,steps to add / updation)
    print(i)