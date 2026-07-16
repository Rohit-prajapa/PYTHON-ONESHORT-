# a=(1,)
# print(type(a))

# tup=(1,3,4,5,6,8)
# print(tup)
# print(tup[1:4])

t = (10, 20, 30, 20, 40, 20)

print(t.count(20))

t = (10, 20, 30, 40, 50)

print(t.index(30))

t = (10, 20, 30, 40)

print(len(t))      # 4
print(max(t))      # 40
print(min(t))      # 10
print(sum(t))      # 100
print(sorted(t))   # [10, 20, 30, 40]