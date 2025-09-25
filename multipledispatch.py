from multipledispatch import dispatch

@dispatch(int, int)
def add(x,y):
    return x + y
@dispatch(str, str)
def add (x,y):
    return x+y
@dispatch(int, str)
def add (x,y):
    return x+y

print(add(7,8))
print(add('c','y'))
print(add('8','y'))



from multipledispatch  import dispatch

@dispatch(int, int)
def add(l, b):
    return  l*b

@dispatch(str , str)
def add(a,b):
    return (a*b

@dispatch(str , int))
def add(a,b):
    return a*b


print(add(3,6))
print(add('Shubham','Bhardwaj'))
print(add('Sharma',6))
