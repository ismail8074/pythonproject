# json: javascript object notation which can be used to work with json data
import json
x =  '{ "name":"John", "age":30, "city":"New York"}'
print(x)
print(type(x))
y = json.loads(x)
print(y["city"])

x = {
  "name": "John",
  "age": 30,
  "city": "New York"
}
y = json.dumps(x)
print(y)
z = json.loads(y)
print(z)
l = [12, 3, 55, 23, 6, 78, 33, 5]
mid_ele = int(len(l)/2)
print(mid_ele)
l1 = [1, 2, 3]
l2 = [4, 5, 6]
l = [a+b for a, b in zip(l1, l2)]
print(l)

str1 = "Listen"
str2 = "Silent"
str1 = str1.replace(" ","").upper()
str2 = str2.replace(" ","").upper()
print(str1)
print(str2)
if sorted(str1) == sorted(str2):
    print("True")
else:
    print("False")

def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
is_leap(2019)

for i in range(1,6):
    print("* " * (2 * i -1))

def multiply(a, b):
    """
    Multiplies two numbers.

    Args:
        a (int): First number
        b (int): Second number

    Returns:
        int: Product
    """

print(multiply(5,7))