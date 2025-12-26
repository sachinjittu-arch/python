a=int(input("1st="))
b=int(input("2nd="))
c=int(input("3rd="))
max=a if a>b & a>c else b if b>a & b>c else c 
print("maximum",max)