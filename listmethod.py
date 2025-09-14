# l=[33,67,45,23,1,7,9,7,45,4,1,2]
# print(l)
# print(l[:])
# print(l[0:9])
# print(l[0:8:2])

#list methods
l=[1,4,6,7,8,9,34,56,67,23,45,56,78]
print(l)
l.append(66)
print(l)
l.sort()
print(l)
l.sort(reverse=True)
print(l)
l.reverse()
print(l.index(1))
print(l.count(1))
m=l.copy()
print(l)
print(l)
print(l.insert(1,666))
m=[222,644,245,455]
l.extend(m)
k=l+m     #concatenate two string into new third string
print(k)
print(l)