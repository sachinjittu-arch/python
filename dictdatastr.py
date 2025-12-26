d={100:"sachin",101:"shivam",102:"rajnish",103:"bhanu"}
print(type(d))
print(d)
d[103]="sameer"
d["modi"]="niranjan"
d[146.7]="bhanu"
print(d)

del d["modi"]
print(d)

d.clear()
print(d)