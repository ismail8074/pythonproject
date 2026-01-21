# a="hello shaik"
# print(a)
# def prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# for i in range(1, 100):
#     if prime(i):
#         print(i,end=" ")
#
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
print(factorial(5))

def fib(n):
    a,b = 0,1
    for i in range(n):
        a,b = b,a+b
    return a

print(fib(5))

a,b = 0,1
for i in range(10):
    print(a, end=" ")
    a,b = b,a+b


for i in range(1,6):
    print("* " * i)
print()
s = 4
for i in range(1,6):
    print(("  " * s) + ("* " * i))
    s-=1
print()
for i in range(5,0,-1):
    print("* " * i)
print()
for i in range(1,6):
    print((str(i) + " ") * i)
print()
for i in range(5, 0, -1):
    print((str(i) + " ") * i)
print()
for i in range(5,0,-1):
    print((str(i) + " ") * (6-i))
print()
for i in range(1,6):
    print((str(i) + " ") * 5)
print()
for i in range(1,6):
    print((str(i) + " ") * (6-i))
print()
for i in range(5,0,-1):
    print((" " + str(i)) * (6-i))
print()
for i in range(1,5):
    for j in range(5,0,-1):
        print(j,end=" ")
    print()
print()
for i in range(5,0,-1):
    print(i,end=" ")
print()
for i in range(1,6):
    for j in range(5,i,-1):
        print(j,end=" ")
    print()
print()
for i in range(1,6):
    for j in range(i,6):
        print(j,end=" ")
    print()
print()
n  = 1
for i in range(1,6):
    for j in range(1,i+1):
        print(n,end=" ")
        n += 1
    print()
print()
for i in range(1,6):
    print(i)
print()
s = 4
for i in range(1,6):
    print(("  " * s) + "* " * (2*i-1))
























# def prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# for i in range(1, 100):
#     if prime(i):
#         print(i,end=" ")
#
# def greet(n):
#     if n == 0:
#         return
#     print("hello shaik")
#     greet(n - 1)
# greet(5)
# def factorial(n):
#     if n == 0:
#         return 1
#     return n * factorial(n - 1)
# print(factorial(5))
#
# fact = 1
# for i in range(1,6):
#     fact = fact * i
#     print(fact)
#
# def fib(n):
#     a,b = 0,1
#     for i in range(n):
#         a,b = b,a+b
#     return a
# print(fib(5))
#
# def f(n):
#     fib_series = []
#     a,b = 0,1
#     for i in range(n):
#         fib_series.append(a)
#         a,b = b,a+b
#     return fib_series
#
# print(f(10))
#
# # recursion: it is also a function which calls itself un till the condition has been executed
#
# def prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# print(prime(6))
# for i in range(1,100):
#     if prime(i):
#         print(i)
#
# for i in range(1,6):
#     print("* " * i)
# print()
# s = 4
# for i in range(1, 6):
#     print(("  " * s) + ("* " * i))
#     s -= 1
# print()
# for i in range(5,0,-1):
#     print("* " * i)
# print()
#
# for i in range(1,6):
#     print((str(i) + " ") * i)
# print()
# for i in range(5, 0, -1):
#     print((str(i) + " ") * i)
# for i in range(5,0,-1):
#     print((str(i) + " ") * (6-i))
# print()
# for i in range(1,6):
#     print((str(i) + " ") * 5)
# print()
# n=5
# for i in range(1,6):
#     print((str(i) + " ") * (6-i))
# print()
# for i in range(5,0,-1):
#     print((" " + str(i)) * (6-i))
# print()
# for i in range(1,5):
#     for j in range(5,0,-1):
#         print(j,end=" ")
#     print()
# print()
# for i in range(1,6):
#     for j in range(5,i,-1):
#         print(j,end=" ")
#     print()
# print()
# for i in range(1,6):
#     for j in range(i,6):
#         print(j,end=" ")
#     print()
# print()
# n = 1
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(n,end=" ")
#         n += 1
#     print()