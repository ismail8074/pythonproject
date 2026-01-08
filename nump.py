# numerical python is a core python library used for fast numerical computing it's the foundation for libraries like pandas
import numpy
from numpy.ma.core import ndim

print(numpy.__version__)
import pandas
print(pandas.__version__)
marks = numpy.array([45,78,98,75,23,67])
print(marks)
print("Average:", numpy.mean(marks))
print("Highest:", numpy.max(marks))
print("Lowest:", numpy.min(marks))
print("Passed:",marks[marks>=35])
a = numpy.array([1,2,3,4,5])
print(a.shape)
print(a.size)
print(a.ndim)
print(a.itemsize)
print(a.dtype)
print(a.nbytes)
s = numpy.zeros(5,)
print(s)
s = numpy.ones(5,)
print(s)
s = numpy.arange(1,10,2)
print(s)
arr = numpy.array([1,2,3,4,5,6])
s  = arr.reshape(2,3)
print(s)
print(s.ndim)
print()
# pandas: it is one of the most popular python libraries for data manipulation and analysis.
# it makes working with structured data (like CSV, Excel, SQL tables) very easy.
# path = r"C:\Users\shaik\OneDrive\Documents\student.csv"
# with open(path,"r") as file:
#     print(file.read())
# s = pandas.Series([10, 20, 30], index=['A', 'B', 'C'])
# print(s)
# res = pandas.read_csv(file)
# res.to_csv("output.csv", index=False)
# print(res)

arr = numpy.array([1,2,3,4,5,6])
print(arr)
print(type(arr))
a = numpy.array(42)
b = numpy.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
c = numpy.array([[1, 2, 3, 4],
                [5, 6, 7, 8]])
d = numpy.array([[[1, 2, 3, 4],[5, 6, 9, 8]],[[1, 2, 3, 4],[5, 6, 7, 8]]])
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

res = numpy.array([1, 2, 3, 4], ndmin = 5)
print(res)
print(f"Number of dimensions: {res.ndim}")
print(b[0])
print(b[1])
print(b[2] + b[3])
print("2nd element on 1st row:", c[0,1])
print("4th element on 2nd row:", c[1,3])
print(d[1,1,2])

arr = numpy.array([1,2,3,4,5,6,7,8,9])
print(arr[1:5])
print(arr[3:])
print(arr[0:4])
print(arr[-3:-1])
print(arr[1:5:2])
print(arr[0:5:2])
print(arr[::2])
print(c[1,1:4])

num = {45, 21}
nums = {21, 64}
print(num.union(nums))
python_students = {"A", "B", "C"}
java_students = {"C", "D", "E"}

all_students = python_students.union(java_students)
print(all_students)