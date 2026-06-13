# Решения

# 1
def mean(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

# 2
def sum_even(n):
    total = 0
    for i in range(0, n + 1, 2):
        total += i
    return total

# 3
def reverse_list(lst):
    result = []
    for i in range(len(lst) - 1, -1, -1):
        result.append(lst[i])
    return result

# 4
def count_types(lst):
    counts = {}
    for item in lst:
        t = type(item)
        counts[t] = counts.get(t, 0) + 1
    return counts

# 5
def first_negative(numbers):
    i = 0
    while i < len(numbers):
        if numbers[i] < 0:
            return numbers[i]
        i += 1
    return None

# 6
def add_lists(a, b):
    result = []
    for x, y in zip(a, b):
        result.append(x + y)
    return result

# 7
def find_indices(lst, value):
    result = []
    for index, item in enumerate(lst):
        if item == value:
            result.append(index)
    return result

# 8
def split_by_type(lst):
    numbers = []
    strings = []
    for item in lst:
        if type(item) in (int, float):
            numbers.append(item)
        elif type(item) == str:
            strings.append(item)
    return numbers, strings

# 9
def factorial(n):
    result = 1
    while n > 1:
        result *= n
        n -= 1
    return result

# 10
def repeat_items(lst, n):
    result = []
    for item in lst:
        for _ in range(n):
            result.append(item)
    return result


# === Проверка ===
if __name__ == "__main__":
    assert mean([1, 2, 3, 4, 5]) == 3.0
    assert sum_even(10) == 30
    assert reverse_list([1, 2, 3]) == [3, 2, 1]
    assert count_types([1, "a", 2, "b", 3.0]) == {int: 2, str: 2, float: 1}
    assert first_negative([3, 7, -2, 5]) == -2
    assert first_negative([1, 2, 3]) is None
    assert add_lists([1, 2, 3], [4, 5, 6]) == [5, 7, 9]
    assert find_indices([1, 3, 3, 1, 3], 3) == [1, 2, 4]
    assert split_by_type([1, "hi", 3.5, "bye", 2]) == ([1, 3.5, 2], ["hi", "bye"])
    assert factorial(5) == 120
    assert factorial(0) == 1
    assert repeat_items(["a", "b"], 3) == ["a", "a", "a", "b", "b", "b"]
    print("Все тесты пройдены ✓")
