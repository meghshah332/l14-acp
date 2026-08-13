# Loop Art Designer

# 1. Right Angle Pattern
print("Right Angle Pattern:")
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()


# 2. Floyd's Triangle
print("\nFloyd's Triangle:")
number = 1

for i in range(1, 6):
    for j in range(i):
        print(number, end=" ")
        number += 1
    print()


# 3. Diamond Pattern
print("\nDiamond Pattern:")

# Upper half
for i in range(1, 6):
    print(" " * (5 - i), end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()

# Lower half
for i in range(4, 0, -1):
    print(" " * (5 - i), end="")
    for j in range(2 * i - 1):
        print("*", end="")
    print()