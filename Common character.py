def most_common_char(s):
    if s == "":
        return ""

    max_count = 0
    result = ""

    for ch in s:
        count = s.count(ch)

        if count > max_count:
            max_count = count
            result = ch

    return result

print(most_common_char("banana"))
print(most_common_char("abcabc"))
print(most_common_char("x"))
