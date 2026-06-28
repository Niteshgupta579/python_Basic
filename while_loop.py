num =(1,4,9,16,25,36,49,64,81,100)
x =int(input('enter the number is:'))
i=0;
while i<len(num):
    if(num[i]==x):
     print("found at indx",i)
    i+=1 
else:
   print("not found")

   
