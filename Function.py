from functools import reduce


def doc_string():
    ''''First string after the function is called document string,
    which is convenient way to describe the functionality of function '''
    return None

print(doc_string().__doc__)
help(doc_string)
x = 1000
y = 1000
print(x is y)

a = [1, 2, 3, 4, 5]
res = reduce(lambda x, y: x + y, a)
print(res)

fil = list(filter(lambda x: x%2==0 , [2,3,4,5,6,7,8,9]))
print(fil)

set1 = set([(1,2,3,4)])
print(set1)
