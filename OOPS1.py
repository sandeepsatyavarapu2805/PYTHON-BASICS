class Car :
    def __init__(self,brand):
        Car.brand = brand
    
    def drive(self):
        print(Car.brand,"is driving")

class Student :
    College = "GITAM"
    def __init__(self,name,roll):
        self.name = name
        self.roll = roll
        print(self.name,self.roll,"is studying at",Student.College)
    
    def avg_score(self,a,b,c): # or we can use a list called marks and take input for the list or append and we can use a loop to add and divide by 3
        self.math = a
        self.phy = b
        self.chem = c
        result = (self.math+self.chem+self.phy)/3
        print(f"{result:.2f}","is the average score of the student",s1.name) # or we can use "{:.2f}".format(result) or round(result,2)
        
c1 = Car(input("Enter a Car brand : "))
s1 = Student("S.Sandeep",9)
s2 = Student("Leeharsha",10)

c1.drive()
s1.avg_score(int(input("Enter Maths marks : ")),int(input("Enter Physics marks : ")),int(input("Enter Chemistry marks : ")))