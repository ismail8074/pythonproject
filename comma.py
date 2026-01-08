import csv
# path = r"C:\Users\shaik\OneDrive\Documents\test.csv"
# # reading csv file we have two methods
# # 1.csv.reader()
# with open(path) as file:
#     res = csv.reader(file)
#     print(res)
#     for i in res:
#         print(i)
# # 2.csv.DictReader()
# with open(path) as file:
#     res = csv.DictReader(file)
#     print(res)
#     for i in res:
#         print(i)
# writing into the csv file we have two methods
# 1.csv.writer(file): some supporting method to write data into csv file
#writer_obj.writerow():writes a single data into the file, data can be list or dictionary
# with open(path,"a") as file:
#     res = csv.writer(file)
#     res.writerow(["name", "age", "address", "number"])
#     # res.writerow(["shaik ismail", 26, "Bangalore", 987654321])
#     res.writerows((["xyz", 23,"btm",9867354],
#                   ["add",34,"dfg", 76452748],
#                    ["jej",15,"hej",8279805264]))
#     print(res)
#writer.obj.writerows():writes multiple data into the file, data should be list of iterable
#writer_obj.writeheader():write header in the file using the field names specified

# 2.csv.DictReader(file)

# generator: it is also a function used to generate values lazily(one at a time)
# which saves memory and improves performance when working with large or infinite data

# lambda expression or anonymous function:it is a function that is defined without name
#lambda expression to check is the string is palindrome or not
# res = lambda string:"it is a palindrome" if string == string[::-1] else "it is not a palindrome"
# print(res("shaik"))
# print(res("level"))
# # map(): applies a function to all the items in an iterable
# result = lambda string: string == string[::-1]
# print(result("level"))
# names = ["eve", "steve", "bob", "anna", "john"]
# res1 = map(result, names)
# print(list(res1))
# filter: it is also a function used to filter the elements in an iterable based on the function
res = lambda n: "even" if n % 2 == 0 else "odd"
print(res(9))
num = [2,9,34,5,6,3,4,5,77,7]
res1 = map(res,num)
print(tuple(res1))
# decorator: decorator is a function which takes another function as argument
# and add some extra functionalities
def smart_div(func):
    def wrapper(a,b):
        if a < b:
            a,b = b,a
        return func(a,b)
    return wrapper
@smart_div
def div(a,b):
    return a/b
print(div(2,3))
print(div(3,4))
print(div(3,9))
#positive decorator
def positive(func):
    def wrapper(*args,**kwargs):
        res = func(*args,**kwargs)
        return abs(res)
    return wrapper
@positive
def sub(a,b):
    return a - b
print(sub(2,3))
#decorator to accept only positional arguments
def positional(func):
    def wrapper(*args):
        return func(*args)
    return wrapper
@positional
def mul(a,b):
    return a*b
print(mul(2,3))
# print(mul(a=2,b=3))

def execute(func):
    def wrapper(*args,**kwargs):
        for i in range(4):
            print(func(*args,**kwargs))
    return wrapper
@execute
def greet():
    return "Hello"
greet()
print()
import time
def sleep(func):
    def wrapper(*args,**kwargs):
        time.sleep(5)
        return func(*args,**kwargs)
    return wrapper
@sleep
def greet():
    return "Hello"
print(greet())
def add(a,b):
    return a+b
print(add(2,3))
#decorator to check for even number input
def even_number(func):
    def wrapper(n):
        if n % 2 == 0:
            return func(n)
        else:
            return "number is not even"
    return wrapper
@even_number
def square(n):
    return n*n
print(square(2))
print(square(3))

#write a decorator to double a number
def double(func):
    def wrapper(n):
        res = n* 2
        return func(res)
    return wrapper
@double
def dou(d):
    return d
print(dou(2))
#decorator that reverse the output of a function only if the
def reverse(func):
    def wrapper(n):
        res = n[::-1]
        return func(res)
    return wrapper
@reverse
def rev(d):
    return d
print(rev("shaik"))
print(rev("ismail"))
#decorator to convert the string output of a function to uppercase
def upper(func):
    def wrapper(n):
        res = n.upper()
        return func(res)
    return wrapper
@upper
def uppercase(d):
    return d
print(uppercase("banglore"))
print(uppercase("hyderabad"))




path = r"C:\Users\shaik\OneDrive\Documents\student.csv"
with open(path,"w") as file:
    res = csv.writer(file)
    res.writerow(["r_number", "name","maths","english","science"])
    res.writerows(([30,"shaikh",95,90,85],
                   [31,"ismail",76,84,90],
                   [32,"somu",94,78,90],
                   [33,"basha",87,78,56],
                   [34,"satya",67,78,77],
                   [35,"hanumanth",90,80,70]))
    res.writerow([36,"sridhar",89,79,87])
    res.writerow([37, "sai", 0, 79, 87])

