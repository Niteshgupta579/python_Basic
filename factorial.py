 
def factorial(num):
    if num > 0:
        return num * factorial(num - 1)  # Correct recursive call and return
    else:
        return 1  # Base case: factorial of 0 is 1

num = int(input("Enter the factorial number: "))
print(factorial(num))
