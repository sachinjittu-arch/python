l={23,7,23,"ghar",54,46,65,54}
print(type(l))

print(l)
l.add(55)
l.remove(7)
print(l)
for x in l:
    print(x)

l={23,7,23,"ghar",54,46,65,54}
f=frozenset(l)
print(f) 