a=10
b=10
print(id(a))
print(id(b))
print(a is b)
print(a is not b)

a="madeeasy"
b='madeeasy'
print(id(a))
print(id(b))
print(a is b)
print(a is not b)

l1=[1,4,45,768]
l2=[1,4,45,768]
print(id(l1))
print(id(l2))
print(l1 is l2)
print(l1 is not l2)