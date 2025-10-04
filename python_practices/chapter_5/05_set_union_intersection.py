s1 = {1,2,35,5,5,5}
s2 = {23,43,34,5,5,5,3}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))
print(s2.difference(s1))
print(s2.symmetric_difference(s1))

print({1,2,50}.issubset(s1))
print(s1.issuperset({1,2}))