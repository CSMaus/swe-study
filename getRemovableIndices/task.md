# Get Removable Indices

## Problem

Given two strings, `str1` and `str2`, where `str1` contains exactly one character more than `str2`, find the indices of the characters in `str1` that can be removed to make `str1` equal to `str2`. Return the array of indices in increasing order. If it is not possible, return the array `[-1]`.

**Note:** Use 0-based indexing.

## Example

```
str1 = "abdgggda"
str2 = "abdggda"
```

Any `"g"` character at positions 3, 4, or 5 can be deleted to obtain `str2`. Return `[3, 4, 5]`.

## Function Description

Complete the function `getRemovableIndices`.

**Parameters:**
- `string str1`: the string to modify
- `string str2`: the target string

**Returns:**
- `int[]`: the indices of characters that can be removed from `str1` in ascending order, or `[-1]` if it is not possible to match `str2`

## Constraints

- 2 ≤ |str1| ≤ 2 * 10^5
- 1 ≤ |str2| ≤ 2 * 10^5
- |str1| = |str2| + 1
- `str1` and `str2` only contain lowercase English letters.

## Sample Input/Output

### Sample 0

**Input:**
```
aabbb
aabb
```

**Output:**
```
2
3
4
```

**Explanation:** From `str1`, a character at indices 2, 3, or 4 can be removed to make it equal to `str2`.

### Sample 1

**Input:**
```
mmgghh
mfggh
```

**Output:**
```
-1
```

**Explanation:** There is no way to make `str1` equal to `str2` by removing any 1 character.
