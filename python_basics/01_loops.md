# `for` loops

- key words are: `for`, `in`
- key methods are: `range()`, `zip()`, `enumerate()`
- loop control keywords: `break`, `continue`, `pass`, `else`

**Explanation**

- all variable names below (`i`, `value`, `index`, etc.) can be named anything - these are just conventional names
- everything inside the loop body must be indented (4 spaces or 1 tab). the indented block is what runs on each iteration

```python
for i in range(min, max, step):
    """
    iterates from min to max-1 with a given step
    min defaults to 0, step defaults to 1
    often only max value is passed to look like range(max) and iteration goes from default 0 to max-1 with default step 1
    step can be negative: range(10, 0, -1) gives 10,9,8,...,1 - goes backwards from max towards min+1
    """
    print(i)

for _ in range(5):  # just runs 5 iterations, _ means the value is not needed
    print("hello")  # prints "hello" 5 times, each on a new line

for value in list_of_items:  # takes elements from list_of_items one by one
    print(value)

for index, value in enumerate(items):  # takes both the index and the element on each iteration
    print(index, value)

for i in zip(list_1, list_2):  # i is a tuple: (val_from_list_1, val_from_list_2), one pair per iteration
    print(i)  # types of values in the pair can be different - strings, numbers, json, etc
```
---
## **Loop control**

Using `if` with these keywords is not required, but in practice they almost always go together - without a condition `break` would stop on first iteration and `continue` would skip everything always.

```python
for i in range(10):
    if i == 5:
        break  # exits the loop immediately, no more iterations run

for i in range(10):
    if i == 3:
        continue  # skips the rest of this iteration, jumps to next one
    print(i)  # prints 0,1,2,4,5,6,7,8,9 - skips 3

for i in range(10):
    pass  # does nothing, just a placeholder when the body is not written yet
```
---
**Single line loop**

```python
squares = [i ** 2 for i in range(5)]  # creates list [0, 1, 4, 9, 16] in one line
# this is called list comprehension - a short way to create a list from a loop

# same thing written as a regular loop:
squares = []
for i in range(5):
    squares.append(i ** 2)

# with condition:
evens = [i for i in range(10) if i % 2 == 0]  # creates list [0, 2, 4, 6, 8]
```
---
## **Rare construction: `for...else`**

`else` block after a for loop runs only if the loop finished without hitting `break` - used as a "not found" handler. if there is no `break` inside the loop, `else` will always run making it pointless.

```python
for user in users:
    if user.name == "admin":
        break
else:
    print("admin not found")  # runs only if break was never hit, meaning no admin in the list
```

---
# `while` loops

- key word is: `while`
- core difference from `for`: while loop runs as long as a condition is true, for loop works directly with a range of values
- loop control keywords: `break`, `continue`, `pass`, `else`

**Explanation**

while loop checks the condition before each iteration - if condition is true, runs the body, then checks again. loop stops when condition becomes false OR when `break` is hit.

```python
counter = 0
while counter < 5:
    """
    runs as long as counter < 5 is true
    something inside the loop must eventually make the condition false
    otherwise the loop runs forever - this is called an infinite loop
    """
    print(counter)  # prints 0,1,2,3,4
    counter += 1  # without this line the loop would run forever because counter stays 0

while True:
    """
    runs forever until explicitly stopped with break
    useful when the number of iterations is not known in advance
    for example: waiting for user input, retrying until success, reading data until end
    """
    user_input = input("type something: ")
    if user_input == "quit":
        break  # immediately exits the loop
```
---
### **Loop control**

same keywords as in for loops, same rules - using `if` is not required but in practice they almost always go together.

```python
while True:
    data = get_next_item()
    if data is None:
        break  # exits the loop immediately when there is no more data

while True:
    value = get_value()
    if value < 0:
        continue  # skips the rest of this iteration, jumps back to condition check
    process(value)

while some_condition:
    pass  # does nothing, placeholder when the body is not written yet
```
---
### **Rare construction: `while...else`**

same as with for loops - `else` block runs only if the loop finished without hitting `break`.

```python
attempts = 0
while attempts < 3:
    result = try_connect()
    if result == "success":
        break
    attempts += 1
else:
    print("all attempts failed")  # runs only if break was never hit, meaning never connected
```
