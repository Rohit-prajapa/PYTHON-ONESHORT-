#empty set
s=set() 
print(type(s))

s.add(1)
s.add(2)
s.add(3)
s.add(4)
print(s)

s={10,20,30}
s.add(40)
print(s)

s={10,20}
s.update([30,40,50])
print(s)

s = {10, 20, 30}
s.remove(20)
print(s)

s = {10, 20, 30}
s.discard(50)
print(s)

s = {10, 20, 30}
print(s.pop())
print(s)


s = {10, 20, 30}
s.clear()
print(s)

s1={1,2,3,4}
s2=s1.copy()
print(s2)

A={1,2,3}
B={2,3,4,5}
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(A.symmetric_difference(B))
print(A.issubset(B))
print(A.issuperset(B))
print(A.isdisjoint(B))
