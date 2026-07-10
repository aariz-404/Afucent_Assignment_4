def minimum(lst):
    return min(lst)

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("Minimum =", minimum(numbers))