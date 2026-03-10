def sum_n(n):
    return n * (n + 1) // 2

print("Sum of the first 5 numbers:", sum_n(9999999))

def array_sum(a):
    total = 0
    for i in a:
        total += i
    return total

a = [12, 3, 4, 9999]
print("Array sum:", array_sum(a))

def summ(n):
    if n <= 0:
        return 0
    return n + summ(n - 1)

print("recursive sum (n-5):", summ(600))