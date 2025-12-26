def sum_sub(a,b):
    sum=a+b
    sub=a-b
    return sum,sub
a,b=[int(x) for x in input().split()]
x,y=sum_sub(a,b)
print("the sum is",x)
print("the sub is",y)
