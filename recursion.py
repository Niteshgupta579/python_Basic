def factroial_find(num):
    if num>0:
        return num*factroial_find(num-1)
    else:
        return 1
num =int(input("enter the factorial number"))
print(factroial_find(num))    