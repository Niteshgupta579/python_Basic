sale=int(input("enter the number sale is:"))
if(sale>=100000):
    basic =4000
    HR = 20*basic/100
    DA =110*sale/100
    convence =500
    insentive =10*sale/100
    bonous =1000
    total1 = basic+HR+DA+convence+insentive+bonous
    print("the total salary is",total1)
else:
      basic =4000
      HR = 10*basic/100
      DA =110*sale/100
      convence =500
      insentive =4*sale/100
      bonous =500
      total2 = basic+HR+DA+convence+insentive+bonous
      print("the total salary is :",total2)
