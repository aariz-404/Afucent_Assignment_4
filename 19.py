def maximum(lst):
    return max(lst)

numbers = list(map(int, input("Enter numbers separated by space: ").split()))

print("Maximum =", maximum(numbers))