def calculator(num1,num2):
        add=num1+num2
        sub=num1-num2
        mul=num1*num2
        return add,sub,mul

x = int(input('enter the first number is:'))
y = int(input("enter the second num is"))
ans= calculator(x,y)
calculator(x,y)
print(ans)