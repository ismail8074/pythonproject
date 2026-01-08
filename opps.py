# multiple inheritance: in a derived class inherits more than one base class it is called multiple inheritance.
#create a base class Vehicle and pass an argument model,brand and one method display
#create a base class Car and pass argument year and one method which display
#create a child class Electric car and pass argument speed and one method display
import decimal


class Vehicle:

    def __init__(self,model, brand):
        self.model = model
        self.brand = brand

    def display(self):
        print(f"model : {self.model}, brand : {self.brand}")

class Car:

    def __init__(self, year):
        self.year = year

    def display(self):
        print(f"year : {self.year}")

class Electric_car(Vehicle, Car):

    def __init__(self, model, brand, year, speed):
       Vehicle.__init__(self, model, brand)
       Car.__init__(self, year)
       self.speed =  speed

    def display(self):
        Vehicle.display(self)
        Car.display(self)
        print(f"speed : {self.speed}")

e1 = Electric_car("subaru", "outback", 2020, "5mph")
e1.display()

class Employee:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"name: {self.name}, age: {self.age}")

class Designation(Employee):

    def __init__(self, name, age, role):
        super().__init__(name, age)
        self.role = role

    def display(self):
        print(f"name: {self.name}, role: {self.role}")
        super().display()

d1 = Designation("shaikh", 21, "Mathematics")
d1.display()

# encapsulation: wrapping the data and methods in one class
# the main advantage of encapsulation is data hiding

class Student:

    def __init__(self,name):
        self.name = name

    def display(self):
        print(f"my self {self.name} from andhra pradesh")

s1 = Student("shaikh")
print(s1.name)
s1.display()

class Student:

    def __init__(self,name, number):
        self.name = name
        self._number = number

    def display(self):
        print(f"my self {self.name} from andhra pradesh, please contact {self._number}")

s1 = Student("shaikh", 987657873)
print(s1.name)
s1.display()

class Student:

    def __init__(self,name,age):
        self.name = name
        self.__age = age

    def __display(self):
        print(f"name : {self.name}, age: {self.__age}")

    def private_data(self):
        self.__display()

s1 = Student("shaikh",26)
print(s1.name)
s1.private_data()

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    @property
    def salary(self):
        print("getting the salary")
        return self.__salary

    @salary.setter
    def salary(self, new_salary):
        print("setting the salary")
        self.__salary = new_salary

    @salary.deleter
    def salary(self):
        print("deleting salary")
        del self.__salary

e1 = Employee("shaikh", 40000)
print(e1.name)
print(e1.salary)
e1.salary = 30000
print(e1.salary)
del e1.salary

# polymorphism refers to the ability of an object with same name but different functionalities
# method overloading: with in the same class we have many methods with same name but different parameters

# class Demo:
#
#     def add(self, a, b,):
#         return a + b
#     def add(self, a, b, c):
#         return a + b +c
# d1 = Demo()
#
# print(d1.add(1,2))
# print(d1.add(1,2,3))

class String:

    def concatenate(self, *args):
        result = ""
        for i in args:
            result += i
            return result
s = String()
print(s.concatenate("hello", "world"))
# print(s.concatenate("python"," ", "is"," ", "a", " ",
# "programming", " ", "language"))

# method overloading: if object are with same name in different classes, then the latest one will retain
class Vehicle:
    def start_engine(self):
        print("engine has started")

    def stop_engine(self):
        print("engine has stopped")

class Car(Vehicle):

    def start_engine(self):
        super().start_engine()
        print("engine is not working")

    def stop_engine(self):
        super().stop_engine()
        print("already stopped")

c1 = Car()
c1.start_engine()
c1.stop_engine()

# operator overloading:Operator overloading in Python allows same operator to work in different ways depending on data type.
# to overcome operator overloading we will use magic method
print(1 + 2)
print("1" + "2")
print(int.__add__(1, 2))
print(str.__add__("1", "2"))

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __gt__(self, other):
        if self.age > other.age:
            return True
        else:
            return False
p1 = Person("shaikh", 26)
p2 = Person("ismail", 27)
if p1 > p2:
    print("p1 is elder")
else:
    print("p2 is elder")

a=30
b=40
print(a+b)
print(a.__add__(b))
print(a.__sub__(b))
print(a.__mul__(b))
print(a.__truediv__(b))
print(a.__floordiv__(b))
print(a.__mod__(b))
print(a.__lt__(b))
print(a.__le__(b))
print(a.__eq__(b))
print(a.__ne__(b))
print(a.__gt__(b))
print(a.__ge__(b))
print(a.__and__(b))
print(a.__or__(b))

# abstraction: is the process of hiding unnecessary and complex implementation details
# from the users while showing only essential details and functionalities

from abc import ABC, abstractmethod
class Vehicle(ABC):

    def __init__(self, vehicle_name):
        self.vehicle_name = vehicle_name

    @abstractmethod
    def start_engine(self):
        pass
    @abstractmethod
    def stop_engine(self):
        pass

    def common_features(self):
        print("All vehicles are having wheels ")

class Car(Vehicle):

    def __init__(self, vehicle_name, model):
        super().__init__(vehicle_name)
        self.model = model

    def start_engine(self):
        print("car engine has been started ")

    def stop_engine(self):
        print("car engine has been stopped ")

class Motor_Cycle(Vehicle):

    def __init__(self, vehicle_name, brand):
        super().__init__(vehicle_name)
        self.brand = brand

    def start_engine(self):
        print("motor cycle engine has been started ")

    def stop_engine(self):
        print("motor cycle engine has been stopped ")

m1 = Motor_Cycle("shine", "honda")
c1 = Car("creta", "2024")
m1.start_engine()
m1.stop_engine()
m1.common_features()
c1.start_engine()
c1.stop_engine()
c1.common_features()
# class: it is a blueprint of entity
# object or instance : represents physical entity, we can create number of objects using class
# __init__: it will set the initial variables to the object
# self: address of the object which is calling
# inheritance: it is the capability of one class inherit the properties of another class
# single level inheritance: when a derived class inherit from only one base class
# multilevel inheritance: a class is inherited another derived class
# multiple level inheritance: when a derived class inherit more than one base class
# hierarchical inheritance: when a single base class inherit more than one derived class
# hybrid inheritance: the combination of more than one type of inheritance
# abstraction: hiding unnecessary and complex implementation details from the user while showing only essential details and functionalities
# polymorphism:it is refers to ability of an object with same name with different functionalities
# encapsulation means hiding internal details of a class and only exposing what’s necessary.
# It helps to protect important data from being changed directly and keeps the code secure and organized.
print()
class Employee:
    def __init__(self, salary):
        self.__salary = salary

    # getter
    @property

    def salary(self):
        return self.__salary

    # setter
    @salary.setter

    def salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary
        else:
            print("salary is negative")
    # deleter
    @salary.deleter

    def salary(self):
        del self.__salary
        print("salary deleted")
e1 = Employee("56000")
print(e1.salary)
# e1.salary = -98
# e1.salary=90000
# print(e1.salary)
#
# del e1.salary
# print(e1.salary)
print()
s1 = 'Geeks for Geeks'
s2 = lambda s1 :  s1.upper()
print(s2(s1))

# import decimal
integer = 10
print(decimal.Decimal(integer))
print(type(decimal.Decimal(integer)))
string = "1234"
print(decimal.Decimal(string))