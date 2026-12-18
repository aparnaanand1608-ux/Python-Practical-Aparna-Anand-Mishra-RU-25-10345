# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

operations = 0

def fib(n):
    return n if n <= 1 else fib(n - 1) + fib(n - 2)

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    global operations
    operations += 1
    return "Hello, " + name

def describe(*, topic):
    return "Topic: " + topic

print("1. Fibonacci  2. Factorial  3. Recursive sum  4. Binary search")
choice = input("Choose: ")
try:
    if choice == "1":
        n = int(input("How many terms? "))
        print([fib(i) for i in range(n)])
    elif choice == "2":
        print("Factorial:", factorial(int(input("Enter n: "))))
    elif choice == "3":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Sum:", recursive_sum(nums))
    elif choice == "4":
        nums = sorted(map(int, input("Enter sorted numbers: ").split()))
        print("Index:", binary_search(nums, int(input("Target: "))))
    else:
        print("Invalid choice")
    print(greet())
    print(describe(topic="Python functions"))
    nums = list(map(int, input("Enter numbers for pipeline: ").split()))
    clean = list(filter(lambda x: x >= 0, nums))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    print("Non-negative:", clean)
    print("Even values:", evens)
    print("Discounted then squared:", list(map(lambda x: round((x * 0.9) ** 2, 2), evens)))
    print("Operations executed:", operations)
except ValueError:
    print("Please enter valid numeric input.")
