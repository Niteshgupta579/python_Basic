def find_factorial():
    num=int(input("enter the factorial number"))        
    if num<0:
        print("factorial does not exit for negative numbers")
    else:
        factorial =1
        for i in range(1,num+1):
            factorial*=i
        print(f"the factorial of{num} is{factorial}")
find_factorial()        