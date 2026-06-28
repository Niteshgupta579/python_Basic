register = input("Enter the student: ")
branch = input("Enter the branch number: ")

if branch == "IT":
    if register == "class":
        print("You are registered for class")
    else:
        print("You are not eligible for class")
else:
    print("You are not eligible for class")
