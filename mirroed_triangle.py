n = int(input("Enter the number of rows: "))

# Top triangle: 1 up to n
for i in range(n):
    for j in range(i + 1):
        print("o ", end="")
    print("")

# Mirrored bottom half: n - 1 down to 1
for i in range(n - 1, 0, -1):
    for j in range(i):
        print("o ", end="")
    print("")