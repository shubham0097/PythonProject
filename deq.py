from collections import deque

d = deque([1,2,3,4,5,6])

d.append(8)
d.appendleft(2)
print(d)
d.extend([4,5])
d.extendleft([4,5])
print(d)
d.rotate(2)
print(d)
d.rotate(-2)
print(d)

d1 = deque([1,2,3,4 , 5] ,maxlen=3)
print(d1)