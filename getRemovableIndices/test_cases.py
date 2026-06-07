from solution import getRemovableIndices

def test(str1, str2, expected, name):
    result = getRemovableIndices(str1, str2)
    status = "✓" if result == expected else "✗"
    print(f"{status} {name}: getRemovableIndices({str1!r}, {str2!r})")
    if result != expected:
        print(f"  Expected: {expected}")
        print(f"  Got:      {result}")
    return result == expected

passed = 0
total = 0

cases = [
    # Basic examples from problem statement
    ("abdgggda", "abdggda", [3, 4, 5], "multiple removable in middle (g's)"),
    ("aabbb", "aabb", [2, 3, 4], "sample 0 - removable b's"),
    ("mmgghh", "mfggh", [-1], "sample 1 - impossible"),

    # Single removable index
    ("abc", "ac", [1], "single removal in middle"),
    ("abc", "ab", [2], "removal at end"),
    ("abc", "bc", [0], "removal at start"),

    # Removal at boundaries
    ("xaaaa", "aaaa", [0], "remove first char"),
    ("aaaax", "aaaa", [4], "remove last char"),

    # All same characters
    ("aaaaa", "aaaa", [0, 1, 2, 3, 4], "all same - any index works"),
    ("aaa", "aa", [0, 1, 2], "all same shorter"),

    # The branch that had the off-by-one bug (right_boundary > l_i)
    # This is the key edge case: prefix matching overshoots suffix matching
    ("abba", "aba", [1, 2], "overlapping prefix/suffix match"),
    ("abcba", "acba", [1], "single removal despite similar chars"),
    ("aabba", "aaba", [2, 3], "right_boundary > l_i case"),

    # Cases hitting the else branch (right_boundary < l_i)
    ("abbbbcd", "abbbcd", [1, 2, 3, 4], "consecutive repeats in middle"),
    ("abbc", "abc", [1, 2], "double b removal"),
    ("baa", "ba", [1, 2], "trailing repeated chars"),

    # Impossible cases
    ("abc", "ad", [-1], "impossible - different chars"),
    ("abcd", "aed", [-1], "impossible - mismatch in middle"),
    ("xyz", "ab", [-1], "impossible - completely different"),

    # Edge: minimum lengths
    ("ab", "a", [1], "minimum length - remove last"),
    ("ab", "b", [0], "minimum length - remove first"),
    ("aa", "a", [0, 1], "minimum length - both valid"),

    # Longer repeated sequences
    ("aaaaab", "aaaab", [0, 1, 2, 3, 4], "long prefix of same char"),
    ("baaaaa", "baaaa", [1, 2, 3, 4, 5], "long suffix of same char"),
]

for str1, str2, expected, name in cases:
    total += 1
    if test(str1, str2, expected, name):
        passed += 1

print(f"\n{passed}/{total} tests passed")
