import operator
from collections import defaultdict
from functools import reduce
from itertools import accumulate

# data = [('a', 1), ('b', 2), ('a', 3)]
names = ["Shubham" , "Punnet", "Pardeep" , "Anupam" , "Amrit"]
# Create defaultdict with int as default factory
dd = defaultdict(list)

print(dd)
for k in names:
    dd[k[0]].append(k)

for key, value in dd.items():
    print(f"[{key}] = {value}")


x = ["apple", "banana"]
y = ["apple", "banana"]
print(x is y)
print(x == y)



s1 = "shubham"
s2 = lambda a : a.upper()
print(s2(s1))

l1 = [1,2,3,4,5]
l2 = [  lambda x=i: x*2 for i in l1]
for i in l2:
    print(i())


l3 = reduce(operator.mul , l1)
print(l3)

l4 = accumulate(l1, operator.mul)
print(list(l4))
