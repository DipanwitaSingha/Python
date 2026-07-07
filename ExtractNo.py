num = int(input("Enter a number: "))
ssum = 0
nnum = num

while nnum != 0:
    digit = nnum % 10      # Get the last digit
    ssum += digit          # Add it to the sum
    nnum = nnum // 10      # Remove the last digit

print("Sum of digits of number", num, "is:", ssum)