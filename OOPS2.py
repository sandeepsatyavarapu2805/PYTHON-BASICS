# inheritance : where a class 'a' can be used and and its methods can be accessed by the objects created through another class 'b'

class Car:
    
    def __init__(self,type):
        self.type = type
    
    @staticmethod # it is a method that does not take in arguements from the class or inside the method
    def start():
        print("Car has started")
        
    @staticmethod
    def stop():
        print("Car has stopped")
        
    @staticmethod
    def brake():
        print("Break has been pressed")
        
class Toyota(Car):
    __com_name = "Toyota" # double under dashes means that the data or method is private in the class not public they can be used inside or within the class only
    
    def __init__(self,name,color,type):
        super().__init__(type) # super method in inheritance where the parent level constructor is called and it takes its input
        # the parent class init input cannot be taken until it is mentioned in the child class init using a super method
        self.car_name = name
        self.car_color = color
    
    @classmethod
    def com_name(cls):
        print(cls.__com_name,end=" ")

    def car_prop(self):
        self.com_name()
        print("company's car is",self.car_name,"which is of",self.car_color,"color and it runs on",self.type)

c1 = Toyota("Prius","Black","Diesel")
c1.car_prop()

c1.start()
c1.brake()
c1.stop()