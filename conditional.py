age = int(input("Enter your age : "))

if(age >= 18 and age<=100):
    print("He is eligible to vote and have drver license")
elif(age <= 0):
    print("Enter a valid age from (1-100)")
else:
    print("He is not eligible")

if(age%2==0):
    print("The age is even")
else:
    print("The age is odd")

a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))

if(a>b):
    if(a>c):
        print("a =",a,"is maximum")
    else:
        print("c =",c,"is maximum")
elif(b>a):
    if(b>c):
        print("b =",b,"is maximum")
    else:
        print("c",c,"is maximum")
else:
    print("a =",a,"and b =",b,"and c =",c,"all are equal")