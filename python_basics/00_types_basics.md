# Basic data types and default functions/methods in python

## Data types

**Numeric**

```python
x = 5  # int - whole number, no decimal point
y = 3.14  # float - number with decimal point
z = 2 + 3j  # complex - number with imaginary part, rarely used in basic code
```

**Text**

```python
name = "hello"  # str - string, a sequence of characters
char = "a"  # there is no separate char type in python, single character is just a str of length 1
```

**Bytes**

```python
data = b"hello"  # bytes - raw binary data, each character stored as its byte code
"""
used when working with files (images, audio), network responses, encryption
cannot mix with regular strings directly:
"""
print(data)  # prints b'hello' - the b prefix stays
text = data.decode("utf-8")  # converts bytes to regular string: "hello"
back = text.encode("utf-8")  # converts string back to bytes: b"hello"

# reading a binary file (image, pdf, etc):
with open("photo.jpg", "rb") as f:  # "rb" means read as bytes
    content = f.read()  # content is bytes, not string
```

**Boolean**

```python
flag = True  # bool - only two values: True or False
```

**None**

```python
result = None  # NoneType - means "nothing", "empty", "no value"
```

---

**Collections**

```python
my_list = [1, 2, 3]  # list - ordered, mutable (can change elements), allows duplicates
my_tuple = (1, 2, 3)  # tuple - ordered, immutable (cannot change after creation), allows duplicates
my_dict = {"key": "value"}  # dict - key-value pairs, keys must be unique, mutable
my_set = {1, 2, 3}  # set - unordered, no duplicates, mutable
```

```python
# list - access by index, can add/remove/change elements
my_list[0]  # returns 1 (indexing starts from 0)
my_list.append(4)  # adds 4 to the end
my_list[1] = 99  # changes second element to 99

# tuple - access by index, but cannot change
my_tuple[0]  # returns 1
# my_tuple[0] = 99  # ERROR - tuples cannot be modified

# dict - access by key
my_dict = {"name": "alice", "age": 25, 1: "one", (0, 0): "origin"}
"""
keys can be any immutable type: str, int, float, tuple, bool
keys CANNOT be list, dict, or set - because they are mutable
values can be anything: str, int, list, dict, another object, etc
"""
my_dict["name"]  # returns "alice"
my_dict[1]  # returns "one"

# calling a key using a variable:
key = "age"
my_dict[key]  # returns 25 - same as my_dict["age"]

# different value types in one dict:
user = {
    "name": "alice",
    "scores": [95, 87, 100],  # value is a list
    "address": {"city": "tokyo", "zip": "123"},  # value is another dict
    "active": True  # value is a bool
}

# set - no index access, used to check if something is in the collection
my_set = {1, 2, 3}  # set - unordered, no duplicates, mutable
3 in my_set  # returns True
my_set.add(4)  # adds 4

# removing duplicates from a list using set():
items = [1, 2, 2, 3, 3, 3, 4]
unique = set(items)  # returns {1, 2, 3, 4} - all duplicates removed
unique_list = list(unique)  # convert back to list if needed: [1, 2, 3, 4]
```

---

**numpy array** (not built-in, comes from numpy library)

```python
import numpy as np
arr = np.array([1, 2, 3])  # like a list but optimized for math operations on large data
arr * 2  # returns array([2, 4, 6]) - multiplies every element, list cannot do this
```

---

## Default functions/methods

```python
print("hello")  # outputs text to the console
print(1, 2, 3)  # can print multiple values separated by space: 1 2 3
print("a", "b", sep="-")  # custom separator: a-b
print("hello", end="")  # no new line at the end (by default print adds new line)

len([1, 2, 3])  # returns 3 - length of a list, string, dict, tuple, set
len("hello")  # returns 5

type(42)  # returns <class 'int'> - shows what type the value is
type("hi")  # returns <class 'str'>

range(5)  # generates sequence 0,1,2,3,4 - used in for loops (see 01_loops.md)

input("enter name: ")  # waits for user to type something, returns it as a string

int("5")  # converts string to integer: 5
float("3.14")  # converts string to float: 3.14
str(42)  # converts integer to string: "42"
list((1, 2, 3))  # converts tuple to list: [1, 2, 3]
tuple([1, 2, 3])  # converts list to tuple: (1, 2, 3)
set([1, 1, 2])  # converts list to set: {1, 2}

sorted([3, 1, 2])  # returns new sorted list: [1, 2, 3] - does not change the original
reversed([1, 2, 3])  # returns reversed iterator - use list(reversed(...)) to get [3, 2, 1]

min(1, 2, 3)  # returns 1 - smallest value
max(1, 2, 3)  # returns 3 - largest value
sum([1, 2, 3])  # returns 6 - sum of all elements

abs(-5)  # returns 5 - absolute value
round(3.14159, 2)  # returns 3.14 - rounds to 2 decimal places

isinstance(5, int)  # returns True - checks if value is of given type
isinstance("hi", int)  # returns False
```
