#method 1
a=int(input("enter num "))

#method 2 
a,b=input("enter 2 num ").split()
a=int(a)
b=int(b)

#method 3
num=[int(x) for x in input("enter any no of values").split()]
for x in num:
    print(x)

#method 4
a,b,c=[int(x) for x in input(" ").split(",")]
print("sum=",a+b+c)