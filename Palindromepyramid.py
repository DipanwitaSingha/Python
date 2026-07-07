n = 5               # Number of lines
s = n * 2 - 2       # Initial spaces

for i in range(1, n + 1):
    # Print leading spaces
    for j in range(s):
        print(" ", end="")

    # Print descending numbers
    for j in range(i, 0, -1):
        print(j, end="")

    # Print ascending numbers
    for j in range(2, i + 1):
        print(j, end="")

    print()
    s -= 2