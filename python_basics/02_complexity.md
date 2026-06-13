# Complexity basics

## What is complexity

complexity describes how much time or memory an algorithm needs as the input grows. written as O(...) where ... shows how the work scales with input size n.

## Common complexities (from fastest to slowest)

```python
O(1)        # constant - does not depend on input size at all
O(log n)    # logarithmic - grows very slowly (binary search)
O(n)        # linear - grows proportionally to input size
O(n log n)  # linearithmic - typical for efficient sorting (merge sort, timsort)
O(n^2)      # quadratic - nested loop over same data
O(n^3)      # cubic - triple nested loop
O(2^n)      # exponential - doubles with each new element (brute force subsets)
```

## How to estimate

count how many times the code touches each element depending on input size:

```python
# O(1) - constant
def get_first(items):
    return items[0]  # always one operation regardless of list size

# O(n) - linear
def find_max(items):
    result = items[0]
    for item in items:  # goes through every element once
        if item > result:
            result = item
    return result

# O(n^2) - quadratic
def has_duplicate(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):  # nested loop - for each element checks all others
            if items[i] == items[j]:
                return True
    return False

# O(n) - same task but faster with a set
def has_duplicate_fast(items):
    seen = set()
    for item in items:  # single pass
        if item in seen:  # set lookup is O(1)
            return True
        seen.add(item)
    return False
```

## Key idea

when input is 200000 elements:
- O(n) does ~200000 operations
- O(n^2) does ~40000000000 operations

that is the difference between instant and timeout.

## Example: optimizing from O(n^2) to O(n)

task: find if two lists have any common element.

```python
# O(n^2) - naive: compare every element of list_1 with every element of list_2
def has_common_naive(list_1, list_2):
    for item in list_1:
        for other in list_2:
            if item == other:
                return True
    return False

# O(n) - optimized: convert one list to set, then check each element of the other
def has_common_fast(list_1, list_2):
    set_1 = set(list_1)  # O(n) to build
    for item in list_2:  # O(n) to iterate
        if item in set_1:  # O(1) lookup in set
            return True
    return False
```
