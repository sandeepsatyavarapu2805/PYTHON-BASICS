# initialisation of functions

def sum(a=0,b=0) :
    return a+b
print(sum("hello ","world"),type(sum))

print(sum()) # if nothing is directed in the function then we can define the default values in the function like i did in sum a=0,b=0

def print_hello() : # no return
    print("hello")

output = print_hello() # but nothing is stored in output since the function does not return anything
print(output,type(output))

# user defined 
print("Sandeep",end=" ") # end is defined as '\n' already in the code you can redefine it to anything you want
print("Satyavarapu")

# recursion
def print_till_1(n):
    if(n==0):
        return
    print(n)
    print_till_1(n-1)

print_till_1(5)

def fac(n):
    if(n==0 or n==1):
        return 1
    return n*fac(n-1)
print(fac(5))

def sum_of_n(n):
    if(n==0):
        return 0
    return n+sum_of_n(n-1)
print(sum_of_n(9))