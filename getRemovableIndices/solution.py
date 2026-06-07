def getRemovableIndices(str1, str2):
    len_str1 = len(str1)
    len_str2 = len(str2)

    if len_str1 != len_str2 + 1:
        return [-1]

    # find first mismatch from left
    l_i = 0
    while l_i < len_str2 and str1[l_i] == str2[l_i]:
        l_i += 1

    # find first mismatch from right
    r_i = -1
    while len_str2 + r_i >= 0 and str1[r_i] == str2[r_i]:
        r_i -= 1

    right_boundary = len_str1 + r_i

    if right_boundary == l_i:
        return [l_i]
    elif right_boundary > l_i:
        # validate by checking removal of right_boundary works
        i1 = right_boundary
        i2 = right_boundary - 1
        while i1 >= 0 and i2 >= 0:
            if str1[i1] != str2[i2]:
                return [-1]
            i1 -= 1
            i2 -= 1
        return list(range(l_i, right_boundary + 1))
    else:
        # validate by checking removal of right_boundary works
        i1 = right_boundary + 1
        i2 = right_boundary
        while i1 < len_str1 and i2 < len_str2:
            if str1[i1] != str2[i2]:
                return [-1]
            i1 += 1
            i2 += 1
        return list(range(right_boundary, l_i + 1))


if __name__ == '__main__':
    str1 = input()
    str2 = input()
    result = getRemovableIndices(str1, str2)
    print('\n'.join(map(str, result)))
