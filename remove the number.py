num = 12345
digit = 3

result = 0
place = 1

while num > 0:
    rem = num % 10
    if rem != digit:
        result += rem * place
        place *= 10
    num //= 10

print(result)  