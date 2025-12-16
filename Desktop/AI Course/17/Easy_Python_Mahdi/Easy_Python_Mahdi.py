# task1
def greet_user(name):
    print("Hello,", name)


# function call
greet_user("Ali")

# task2


def add_numbers(a, b):
    return a+b


result = add_numbers(5, 3)
print(result)

# task3


def print_numbers(n):
    i = 1
    while i <= n:
        print(i)
        i += 1


print_numbers(5)
# task4


def print_even_numbers():
    for i in range(1, 51):
        if i % 2 == 0:
            print(i)


print_even_numbers()

# task5


def print_Adult(n):
    if n >= 18:
        print("Adult")
    else:
        print("Minor")


print_Adult(15)

# task6


def sum_greater_than_10(numbers):
    total = 0
    for num in numbers:
        if num > 10:
            total += num
    return total


print(sum_greater_than_10([5, 12, 30, 7]))
