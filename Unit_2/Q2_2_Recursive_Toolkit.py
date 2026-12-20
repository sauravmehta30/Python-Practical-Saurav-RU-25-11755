
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 2
# Question: 2.2

operations = 0

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def factorial(n):
    global operations
    operations += 1
    if n <= 1:
        return 1
    return n * factorial(n-1)

def list_sum(arr):
    global operations
    operations += 1
    if not arr:
        return 0
    return arr[0] + list_sum(arr[1:])

def binary_search(arr, target, low, high):
    global operations
    operations += 1
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search(arr, target, low, mid-1)
    else:
        return binary_search(arr, target, mid+1, high)

def greet(name="Student"):
    print("Hello", name)

def student_info(name, course="Python"):
    print("Name:", name, "| Course:", course)

def pipeline(data):
    clean = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: x * 0.9, squared))

    print("Clean Data:", clean)
    print("Even Numbers:", evens)
    print("Squared Values:", squared)
    print("After 10% Discount:", discounted)

while True:
    print("\n--- RECURSIVE TOOLKIT ---")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Pipeline")
    print("7. Total Operations")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("Enter number: "))
        if n < 0:
            print("Enter a non-negative number")
        else:
            print("Fibonacci:", [fibonacci(i) for i in range(n)])

    elif choice == "2":
        n = int(input("Enter number: "))
        if n < 0:
            print("Enter a non-negative number")
        else:
            print("Factorial:", factorial(n))

    elif choice == "3":
        arr = list(map(int, input("Enter numbers: ").split()))
        print("List Sum:", list_sum(arr))

    elif choice == "4":
        arr = sorted(list(map(int, input("Enter numbers: ").split())))
        target = int(input("Enter target: "))
        result = binary_search(arr, target, 0, len(arr)-1)
        print("Index:", result)

    elif choice == "5":
        name = input("Enter name: ")
        greet(name)
        student_info(name=name, course="Python Programming")

    elif choice == "6":
        data = list(map(int, input("Enter numbers: ").split()))
        pipeline(data)

    elif choice == "7":
        print("Total Operations:", operations)

    elif choice == "8":
        print("Program Exited!")
        break

    else:
        print("Invalid Choice!")
