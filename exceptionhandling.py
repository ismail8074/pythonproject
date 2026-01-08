# exception handling is used to handle runtime errors so that the program does not crash and continues execution smoothly
# handling ZeroDivisionError
# try:
#     a = int(input("enter value: "))
#     b= 10/a
#     print(b)
# except ZeroDivisionError:
#     print("cannot divide by zero")
# except ValueError:
#     print("invalid input")
# else:
#     print("no error occurred")
# finally:
#     print("all done")
import datetime
from itertools import count

# handling index error
# try:
#     l = [9, 4, 7, 3]
#     print(l[int(input("enter the index: "))])
# except IndexError:
#     print("index out of range")
# handling TypeError
try:
    x = 10
    y = "3"
    z = x + y
except TypeError:
    print("type error : unsupported operator")
# handling FileExistsError
# try:
#     filename = input("enter filename: ")
#     with open(filename) as f:
#         res  = f.read()
#         print("file contents:")
#         print(res)
# except FileNotFoundError:
#     print("please check the file")
# handling ValueError and NameError

l = [3,8,9,5,6]
# try:
#     l.remove(int(input("enter the value: ")))
#     print("shaikh")
# except ValueError:
#     print("ValueError : the number is not present, please try with different numbers")
# except NameError:
#     print("NameError: name is not found")

# raise keyword
username = "admin"
password = "pwd"
if username == "admin" and password == "pwd":
    print("login successfully")
else:
    raise Exception("invalid username or password")
print("home functionalities")

# file handling: it is used to reading from file and writing into the file in your computer storage
# creating file
# with open("sample.txt","x") as f1:
#     print(f1)
# writing into the file
with open("sample.txt","w") as f1:
    f1.write("hi shaikh ismail")
    print(f1)
print(f1.closed)
with open("sample.txt","w") as f1:
    f1.write("hi shaikh ismail")
    print(f1)
    f1.close()
    print(f1.closed)

with open("sample.txt","w") as f1:
    f1.write("hi shaikh\n")
    print(f1)
with open("sample.txt","w") as f2:
    f2.write("hi shaikh\n")
    print(f2)
with open("sample.txt","a") as f3:
    f3.write("good morning\n")
    print(f3)
with open("sample.txt","r") as f:
    print(f.read())
with open("sample.txt","r") as f:
    print(f.readline())
with open("sample.txt","r") as f:
    print(f.readlines())

# regular expression or regex : it is a tool for finding pattern in the strings
# regex is used to check if the string contains specified pattern
# re.search(pattern,  string)
# re.match(pattern, string)
# re.findall(pattern, string)
# re.finditer(pattern, string)
# re.sub(pattern, repl, string, count)
import re
#mathc only the uppercase characters
sentence = "ThE tHeORY of RelaTIVIty"
result = re.findall("[A-Z]", sentence )
print(result)
#match the white spaces
sentence2 = "Hello! How are you* , doing today::1928"
result = re.findall(r" ", sentence2)
print(result)
#\s--> matching the whitespace
result = re.findall(r"\s", sentence2)
print(result)
#match the non-white space
match = re.findall(r"\S", sentence2)
print(match)
#matching the special sequence
match = re.findall(r"[^\w\s]", sentence2)
print(match)
#mathing non-special sequence
match = re.findall(r"[\w\s]", sentence2)
print(match)

#match the words
sentence1 = "The Cost of the * ! BOOK is Rs 100."
result = re.findall(r"[a-zA-Z]+", sentence1)
print(result)
#match the number
match = re.findall(r"[0-9]+", sentence1)
print(match)
match = re.findall(r"\d+", sentence1)
print(match)
#"\w+"-->it is matching the words and given number as well
match = re.findall(r"\w+", sentence1)
print(match)
#match non digits
match = re.findall(r"\D+", sentence1)
print(match)
mathc = re.findall(r"[^0-9]+", sentence1)
print(match)

path = r"C:\Users\shaik\PycharmProjects\PythonProject\opps.py"
# with open(path) as f1:
#     res = f1.read()
#     print(res)
#     print(type(res))


with open(path) as f1:
    res = f1.readline()
    print(res)

with open(path) as f1:
    res = f1.readlines()
    print(res)
    print(type(res))

#to count number of lines has "d" in the file
with open(path) as f1:
    count = 0
    for i in f1:
        if "d" in i:
            count += 1
print(count)
#to count number of lines has "d" in the file
# with open(path) as f1:
#     for i in f1:
#         print(i.count("d"))
#count all the words which are starting with vowels
print()
with open(path) as f1:
    count = 0
    for i in f1:
        l = i.split()
        for j  in l:
            if j[0] in "aeiouAEIOU":
                count += 1
print(count)
print()
#count words in each line in file
with open(path) as f1:
    for i in f1:
        l = i.split()
        print(len(l))
print()
with open(path) as f1:
    count = 0
    for i in f1:
        l = i.split()
        count += len(l)
    print(count)

#how to create a file with current date and time
# import datetime
# current_date = f"{datetime.datetime.now() : %d-%m-%Y}"
# current_time = f"{datetime.datetime.now() : %H_%M_%S}"
# file = f"python {current_date}({current_time}).txt"
# with open(file, "w") as f1:
#     f1.write("file has been created with current date and time")
#     print(f"file {f1} has been created")

#print nth line from the file
# n = int(input("enter the number: "))
# with open(path) as f1:
#     for line_no, line in enumerate(f1):
#         if line_no == n:
#             print(line_no, line)
#             break
#     else:
#         print(f"line_no {n} doesnt exist")
#
# #print mth to nth line
# s_line = int(input("enter the start number: "))
# e_line = int(input("enter the end number: "))
# with open(path) as f1:
#     for line_no, line in enumerate(f1):
#         if line_no >= s_line and line_no <= e_line:
#             print(line_no, line)
s = 'hello hai'
n = "".join(["_"if s.count(i)> 1 else i for i in s])
print(n)
# **Write a function which takes a list of strings and integers.If the item is a string it should print as
# is and if the item is integer of float it should reverse it.**
def spam(items):
    for i in items:
        if isinstance(i, str):
            print(i)
        else:
            temp = str(i)
            print(temp[::-1])
spam(['apple', 'yahoo', '1234', 100, 123.76, '26.23'])

# ** Write a program to find the duplicate elements in the list without using inbuilt functions**
names = ['apple', 'google', 'apple', 'yahoo', 'google']
unique = set(names)
print(unique)
d = {}
for i in unique:
    count = 0
    for j in names:
        if i == j:
            count += 1
    d[i] = count
print(d)
numbers = [10, 20, 30, 40, 50]
largest  = 0
for i in numbers:
    if i > largest:
        largest =  i
print(largest)
#**Write a program to check if the year is leap year or not**
# import calendar
# print(calendar.isleap(2025))
#
# year = int(input("enter the year: "))
# print(calendar.calendar(year))
# year = int(input("enter the year: "))
# month = int(input("enter the month(1-12): "))
# print(calendar.month(year, month))
# year = int(input("enter the year: "))
# month = int(input("enter the month(1-12): "))
# day = int(input("enter the day(1-31): "))
# print(calendar.day_name[calendar.weekday(year, month, day)])
# now = datetime.datetime.now()
# print(calendar.month(now.year, now.month))
print()
import time
print(time.time())



