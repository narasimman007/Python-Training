def binary_to_decimal(s):
    decimal = 0

    for ch in s:
        decimal = decimal * 2 + int(ch)

    return decimal

print(binary_to_decimal("101"))
print(binary_to_decimal("1101"))
print(binary_to_decimal("0"))
