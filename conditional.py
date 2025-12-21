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

# rook moving problem

"""
a,b,c,d = int(input("Enter first number : ")),int(input("Enter second number : ")),int(input("Enter third number : ")),int(input("Enter fourth number : "))

if all(0 < x < 9 for x in (a,b,c,d)) :
    if ((a==c and b!=d) or (a!=c and b==d)) :
        print("The rook can move from",str(a)+','+str(b),"to",str(c)+','+str(d))
    else :
        print("The rook cannot move from",str(a)+','+str(b),"to",str(c)+','+str(d))
else :
    print("Enter possible values of a/b/c/d")
"""

# color checking of two squares in a chess board

"""
a,b,c,d = int(input("Enter first number : ")),int(input("Enter second number : ")),int(input("Enter third number : ")),int(input("Enter fourth number : "))

if all(0 < x < 9 for x in (a,b,c,d)) :
    if all(x%2==0 for x in (a,b)) or all(x%2!=0 for x in (a,b)):
        color1 = "Black"
    else:
        color1 = "White"

    if all(x%2==0 for x in (c,d)) or all(x%2!=0 for x in (c,d)):
        color2 = "Black"
    else:
        color2 = "White"

    if color1 == color2 :
        print("The colors of both the squares in",str(a)+','+str(b),"and",str(c)+','+str(d),"is",color1,"and",color2,"which is same")
    else :
        print("The colors of both the squares in",str(a)+','+str(b),"and",str(c)+','+str(d),"is",color1,"and",color2,"which is different")
else :
    print("Enter possible values of a/b/c/d")
"""