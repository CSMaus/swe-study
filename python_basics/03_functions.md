# `def` - functions and methods

- key word is: `def`
- control keywords inside: `return`, `pass`

**Function vs method**

- function - a standalone block of code defined with `def` that is not inside a class
- method - same thing but defined inside a class, always gets the instance as first argument (`self`)
- calling a function: `do_something(arg)`
- calling a method: `object.do_something(arg)` - the dot means it belongs to that object

```python
def greet(name):  # this is a function - standalone, not inside any class
    print("hello " + name)

greet("world")  # calling a function directly


class Dog:
    def bark(self):  # this is a method - inside a class, first argument is always self
        print("woof")

my_dog = Dog()
my_dog.bark()  # calling a method on an object


class MathExample:
    def power(self, number, exponent):  # method with two arguments (besides self)
        return number ** exponent  # ** is the power operator

math = MathExample()
math.power(2, 3)  # returns 8 (2 to the power of 3)
```
---
## **`def` syntax**

```python
def function_name(arg1, arg2):
    """
    def is followed by function name and parentheses with arguments
    arguments are inputs the function receives when called
    function body must be indented (same rule as loops - 4 spaces or 1 tab)
    """
    result = arg1 + arg2
    return result  # sends the result back to where the function was called

def no_return():
    print("this function does something but returns nothing")
    # if there is no return statement, function returns None by default

def with_default(name, greeting="hello"):
    """
    arguments can have default values
    arguments with defaults must go after arguments without defaults
    when calling: with_default("world") uses default greeting
    when calling: with_default("world", "hi") overrides the default
    """
    print(greeting + " " + name)

def multi_return():
    return 1, 2, 3  # returns a tuple, can be unpacked: a, b, c = multi_return()
```
---
### **Control keywords inside functions**

```python
def find_item(items, target):
    for item in items:
        if item == target:
            return item  # exits the function immediately and returns the value
    return None  # runs only if loop finished without hitting return above

def placeholder():
    pass  # does nothing, placeholder for a function not yet implemented
```
---
## **Deeper into functions**
It is possible to define explicitly type of parameters and return value.

**_Type_** hints:
- it is a way to tell what types of values function expects and returns
- works in both functions and methods
- not enforced by python (code runs even if wrong type is passed) but helps readability and tools catch errors


```python
def get_user(user_id: int) -> dict:
    """
    user_id: int - means this argument should be an integer
    -> dict - means this function should return only a dictionary
    """
    return {"id": user_id, "name": "someone"}

def add(a: int, b: int) -> int:
    return a + b

def get_names(users: list) -> list:
    return [user["name"] for user in users]


class MathExample:
    def power(self, number: int, exponent: int) -> int:  # type hints work in methods too
        return number ** exponent
```

`yield` - makes a function into a generator. calling such function does not run it - it creates a generator object. the function body runs only when values are requested from that object, one at a time.

```python
def count_up(n: int):
    """
    each time yield is hit, function pauses and gives out the value
    next time the value is requested, function continues from where it paused
    """
    i = 0
    while i < n:
        yield i
        i += 1

gen = count_up(3)  # nothing runs yet, just creates the generator object
next(gen)  # runs until first yield, returns 0, pauses
next(gen)  # continues from pause, returns 1, pauses
next(gen)  # continues from pause, returns 2, pauses
next(gen)  # no more values, raises StopIteration error

# for loop does the same thing automatically - calls next() under the hood
# and stops when StopIteration is raised - i e hits max limit in range:
for number in count_up(3):
    print(number)

# output:
# 0
# 1
# 2
```

---
## **Decorators**

a decorator is a function that takes another function as input, adds something to it, and returns a modified version. applied with `@` symbol above the function definition.

```python
def my_decorator(func):
    """
    func - the function being decorated (passed automatically)
    wrapper - the new function that replaces the original
    """
    def wrapper():
        print("before")
        func()  # calls the original function
        print("after")
    return wrapper

@my_decorator
def say_hello():
    print("hello")

say_hello()

# output:
# before
# hello
# after
```

**With arguments**

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):  # *args and **kwargs accept any arguments
        print("before")
        result = func(*args, **kwargs)  # passes all arguments to the original function
        print("after")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

add(2, 3)

# output:
# before
# after
# (returns 5)
```

**Common real use cases**

```python
import time

def measure_time(func):
    """
    measures how long a function takes to run
    """
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start} seconds")
        return result
    return wrapper

@measure_time
def slow_function():
    time.sleep(1)

slow_function()  # prints: slow_function took 1.00... seconds
```

**Multiple decorators**

```python
@decorator_one
@decorator_two
def my_function():
    pass

# applied bottom to top: decorator_two wraps first, then decorator_one wraps the result
```

---
**Standard decorators (built-in, used often)**

instance - a specific object created from a class. the class is a blueprint, the instance is a real thing made from it:

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):  # regular method - needs an instance, uses self to access instance data
        print(self.name + " says woof")

    @staticmethod  # does not need an instance, does not use self, just lives inside the class
    def legs():
        return 4

# regular method - must create an instance first:
my_dog = Dog("rex")  # this is an instance
my_dog.bark()  # prints "rex says woof" - works only on an instance

# static method - no instance needed:
Dog.legs()  # returns 4 - called directly on the class without creating any object
my_dog.legs()  # returns 4 - can be called on an instance too, but it ignores the instance completely and works the same way
```

```python
class MyClass:
    def __init__(self, name):
        self._name = name

    @property  # makes a method accessible like an attribute, without ()
    def name(self):
        return self._name

obj = MyClass("alice")
obj.name  # returns "alice" - called without (), looks like an attribute


class MyClass:
    count = 0

    @classmethod  # method that gets the class itself as first argument (cls), not the instance
    def get_count(cls):
        return cls.count

MyClass.get_count()  # returns 0 - called on the class, not on an instance


from functools import lru_cache

@lru_cache  # caches results - if same arguments are passed again, returns saved result instead of recalculating
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

fib(100)  # instant - without cache this would take forever due to repeated calculations
```
