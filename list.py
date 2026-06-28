# cities =["dehli","mumbai","kolkata","pune","surat","chennai"]
# heroes =["batman","kirsh","baalveer","sakatiman","thor","hulk"]
# print(heroes[0],end=" ")
# print(heroes[5],end=" ")

# def print_len(list):
    # print(len(list))

# print_len(cities)
# print_len(heroes)   
n =5
def cal_fact(n):
    fact =1
    for i in range(1,n+1):
        fact*=i
    print(fact)
cal_fact(6)        