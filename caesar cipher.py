def caesar_cipher(s, k):
    result = ""

    k = k % 26

    for ch in s:
        if 'a' <= ch <= 'z':
            new_char = chr((ord(ch) - ord('a') + k) % 26 + ord('a'))
            result += new_char
        else:
            result += ch

    return result

print(caesar_cipher("abc", 3))
print(caesar_cipher("xyz", 3))
print(caesar_cipher("hello world", 1))
