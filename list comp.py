# list comprehension:it is a simple way to define and create new list from the existing list
# comprehension can be written for mutable datatypes
#create a list of first character
names = ["bob", "steve", "john", "hannah", "eve"]
res = [i[0] for i in names]
print(res)
#create a list of even numbers from 1 to 20
even = [i for i in range(1,21) if i % 2 ==0]

print(even)
#creating the list of words starting with vowels
sentence = "Hello everyone how are you doing this evening"
s = sentence.split()
res = [i for i in s if i[0] in "aeiouAEIOU"]
print(res)
#create a list of palindromes
words = ["level", "hello", "malayalam", "mom", "python"]
p = [i for i in words if i == i[::-1]]
print(p)
# create a list of True or False
#if word is palindrome append True
#else append False
words = ["level", "hello", "malayalam", "mom", "python"]
pa = ["True" if i == i[::-1] else "False" for i in words]
print(pa)
#create a list of words
#if the word is of even length -->reverse the word and append
#else-->keep it as it is
words = ["leve", "hell", "malayalam", "mom", "python"]
e =  [i[::-1] if len(i) % 2 == 0 else i for i in words]
print(e)
# assignment
#create a list of last character for each word
sentence = "hi good evening"
ch = sentence.split()
last = [i[-1] for i in ch]
print(last)
#create a list of only odd length words
sentence = "Hello everyone how are you doing good evening"
o = sentence.split()
odd = [i for i in o if len(i) % 2 == 1 ]
print(odd)

# dictionary comprehension: it is a simple way to define and create a new dictionary from the existing dictionary
# comprehension can be written for mutable datatypes
#create a dictionary of word and its length pair
sentence = "hi how are you"
s = sentence.split()
d = {i : len(i) for i in s}
print(d)
#create a dictionary of index and word pair
sentence = "hi how are you"
s = sentence.split()
d = {index : value for index,value in enumerate(s)}
print(d)
#create a dictionary of character and ascii pair
s = "hello world"
# a = s.split()
d = {i : ord(i) for i in s}
print(d)
#create a dictionary of word and its count
sentence = "hi how are you hello how did you get here"
s = sentence.split()
d = {i : s.count(i) for i in s}
print(d)
#create a dictionary of character and its count pair
s = "it is raining today and i love rain"
d = {i : s.count(i) for i in s}
print(d)
#create a dictionary of only repeated words and their count pair
sentence = "hi how are you hello how did you get here hi you"
s = sentence.split()
d = {i : s.count(i) for i in s if s.count(i) > 1}
print(d)
#create a dictionary of index and element pair for only even index
names = ["bob", "max", "john", "hannah", "steve", "hari"]
d = { index :  value for index, value in enumerate(names) if index % 2 ==0}
print(d)
#create a dictionary of vowels and count pair
string = "hi Iam steve good evening"
res = {}
for char in string:
    if char in "aeiouAEIOU":
        res[char] = string.count(char)
print(res)
d = {char : string.count(char) for char in string if char in
"aeiouAEIOU"}
print(d)

# s = string.split()
d = {i : string.count(i) for i in string if i in "aeiouAEIOU"}
print(d)
#create a dictionary
#if the words of even length keep the word same
#else reverse the word and make it as its value
statement = "python is a programming language"
words = statement.split()
res = {}
for word in words:
    if len(word) % 2 == 0:
        res[word] = word
    else:
        res[word] = word[::-1]
print(res)

s = statement.split()
d = {i : i if len(i) % 2 == 0 else  i[::-1] for i in s}
print(d)
#create a dictionary
#if the word is repeated, then add its count as its value
#else: add 0 as its value
words = ["gmail", "yahoo", "google", "microsoft", "Akamai",
"google", "Akamai", "google"]
d = {i : words.count(i) if words.count(i) > 1 else 0 for i in words}
print(d)
#create a dictionary of numbers and numbers to the power of their indices
l = [1, 2, 3, 4]
d = {value : (index ** value) for index, value in enumerate(l) }
print(d)
#create a dictionary of word and their first character pair
sentence = "hello everyone good afternoon"
s = sentence.split()
d = {i : i[0] for i in s}
print(d)
#create a dictionary of index and character pair
string = "Hi python class"
d = {index : value for index,value in enumerate(string)}
print(d)
##create a dictionary of word and their last character pair
sentence = "hello everyone good afternoon"
s = sentence.split()
d = {i : i[-1] for i in s}
print(d)
##create a dictionary of only consonants and their count
string = "hello all welcome"
d = {i : string.count(i) for i in string if i not in "aeiouAEIOU"}
print(d)

def duplicates(l):
    res = set()
    for i in l:
        if i in res:
            return i
        res.add(i)
    return res
print(duplicates([1, 2, 3, 4, 3, 5, 4]))

def prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def list_string(n):
    return "".join([str(i) for i in n])
print(list_string([1, 3, 2, 6]))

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

print(fib(6))

year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("it is a leap year")
else:
    print("it is not a leap year")

x = int(5)
print(x)
y = 'hello'
print(y)
x = "hello"[0]
print(x)
