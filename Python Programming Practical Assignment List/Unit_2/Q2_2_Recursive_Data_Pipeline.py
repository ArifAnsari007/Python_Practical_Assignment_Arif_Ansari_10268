# Name: __________  Roll No: __________  Unit: 2  Question: 2.2
operations = 0

def factorial(n):
    if n <= 1: return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 0: return 0
    if n == 1: return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(items):
    if not items: return 0
    return items[0] + recursive_sum(items[1:])

def binary_search(items, target, low=0, high=None):
    if high is None: high = len(items) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if items[mid] == target: return mid
    if target < items[mid]: return binary_search(items, target, low, mid - 1)
    return binary_search(items, target, mid + 1, high)

def add(a, b=0):
    global operations
    operations += 1
    return a + b

def show_person(name="Student", course="Python"):
    print("Name:", name, "| Course:", course)

while True:
    print("\n1.Factorial 2.Fibonacci 3.List sum/search 4.Function examples 5.Data pipeline 0.Exit")
    ch = input("Choice: ")
    if ch == "0": break
    elif ch == "1":
        n = int(input("n: "))
        print("Factorial:", factorial(n))
    elif ch == "2":
        n = int(input("Number of terms: "))
        print([fibonacci(i) for i in range(n)])
    elif ch == "3":
        nums = list(map(int, input("Enter sorted numbers: ").split()))
        print("Recursive sum:", recursive_sum(nums))
        target = int(input("Search value: "))
        print("Index:", binary_search(nums, target))
    elif ch == "4":
        print("Default argument:", add(5))
        print("Keyword arguments:", add(b=8, a=2))
        show_person(course="AIML")
        print("Global operation count:", operations)
    elif ch == "5":
        nums = list(map(int, input("Enter numbers: ").split()))
        clean = list(filter(lambda x: x >= 0, nums))
        evens = list(filter(lambda x: x % 2 == 0, clean))
        squared_discounted = list(map(lambda x: round((x * x) * 0.90, 2), evens))
        print("Non-negative:", clean)
        print("Even values:", evens)
        print("Squared values after 10% discount:", squared_discounted)
    else:
        print("Invalid choice.")
