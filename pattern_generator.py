def pyramid(n):
    for i in range(1, n + 1):
        for j in range(1, n - i + 1):
            print(" ", end=" ")
        for j in range(1, i * 2):
            print("*", end=" ")
        print()

def diamond(n):
    for i in range(1, n + 1):
        for j in range(1, n - i + 1):
            print(" ", end=" ")
        for j in range(1, i * 2):
            print("*", end=" ")
        print()
    for i in range(n - 1, 0, -1):
        for j in range(1, n - i + 1):
            print(" ", end=" ")
        for j in range(1, i * 2):
            print("*", end=" ")
        print()

def right_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print("*", end=" ")
        print()

while True:
    print("\n--- Pattern Generator ---")
    print("1. Pyramid")
    print("2. Diamond")
    print("3. Right Triangle")
    print("4. Exit")
    choice = int(input("Choose one: "))
    if choice == 4:
        print("Thank you!")
        break
    n = int(input("Enter size: "))
    if choice == 1:
        pyramid(n)
    elif choice == 2:
        diamond(n)
    elif choice == 3:
        right_triangle(n)
    else:
        print("Wrong choice!")
