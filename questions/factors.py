r=int(input())

for i in range(2,r):
    if r%i==0:
        print(i,"is a factor of ",r)
        i+=1
