x=1
while x<=10:
    print(x)
    x=x+1
else:
    print("complete")  

#sum of n num in while loop   
n=int(input("enter any number "))
i=1
sum=0
while i<=n:
    sum=sum+i
    i=i+1
print("sum of all first",n,"numbers",sum)