#greater among 4
a,b,c,d=[int(x) for x in input("enter 4 no>>").split()]
if a>b & a>c and a>d:
    print("a is greater")
elif b>c and b>d:
     print("b is greater")
elif c>d:
     print("c is greater")
else :
      print("d is greater") 