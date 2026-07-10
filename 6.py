def even_odd(num):
    if num % 2 == 0:
        return "Even"
    return "Odd"

n = int(input("Enter a number: "))
print(even_odd(n))