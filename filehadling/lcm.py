def find_lcm(a, b):
    # Get the greater of the two numbers
    greater = max(a, b)

    while True:
        if greater % a == 0 and greater % b == 0:
            return greater
        greater += 1

# Take user input
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Call function and display result
lcm = find_lcm(num1, num2)
print(f"The LCM of {num1} and {num2} is {lcm}.")
