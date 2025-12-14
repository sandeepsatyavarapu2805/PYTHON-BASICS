# while loop
i = 0

n = int(input("Enter an integer : ")) # multiplicative table of a number n 
while i<=12 :
    print(i,"times",n,"=",i*n)
    i += 1

j = 0
list = ["hello","world","I am","A list",456,2025]
while j<len(list) :
    print(list[j],)
    j += 1
print(list)

k = 0
tuples = (1,2,3,4,5,6,7,8)
x = int(input("Enter a element you want to find in the tuple : "))
while k<len(tuples) :
    if(x == tuples[k]) :
        print(x,"is present in the tuple :",tuples)
        break
    k += 1
else:
    print(x,"is not present in the tuple :",tuples)

# for loop