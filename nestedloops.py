for i in range(4):
    for j in range(4):
        print("i value is ",i,"j value is ",j,)


#pattern of 5 stars
r=int(input("enter value"))
for i in range(1):
    for j in range(r):
        j="*"*j
        print("*",j,"\n")



#method 2
for x in range(1,r+1):
    print("*"*x)