class Car :
    def __init__(self,brand):
        Car.brand = brand
    
    def drive(self):
        print(Car.brand,"is driving")

class Student :
    def study(self):
        print(self.name,"is studying")
        
c1 = Car(input("Enter a Car brand : "))
s1 = Student()
s1.name = "S.Sandeep"
s1.roll = 9

c1.drive()
s1.study()