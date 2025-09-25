from collections import namedtuple
s = namedtuple('Area' , ('length' , 'breadth'))
s = s(100 , 200)
print("Values of length and breadth of rectangle are")
print(f'Length = {s[0]} and Breadth = {s[1]}')
print(f'Area of rectangle is {s.length * s.breadth}')
#using getattr method to access the value by giving namedtuple and key value as its argument
print(f'Getting val by using getattr method = {getattr(s , 'breadth')}')

# Conversion methods :

s2 = namedtuple('Area' , ['length' , 'breadth','height'])
tup = s2(30,10,90)    # named instance created
li = [40,50,60]
s3 = s2(60,39,50)    # named instance created
di ={'length': 10 , 'breadth': 50 , 'height': 20}
# below method convert iterable list or tuple into nametuple
print(s2._make(li))
print(s2._make(tup))
# ** double star used to convert given dict into namedtuple
print(s2(**di))
# asdict method used to convert any namedtuple instance in to ordered dictionary
print(s2._asdict(tup))

print(s2._fields)
tup2 = tup._replace(length=200)
print(tup._replace(length=200))
print(tup)   # original tuple length's value remain same
print(tup2)   # new tuple length's value

#This function returns the named tuple as a plain tuple.
print(s3.__getnewargs__())
x = namedtuple('Area' , ['length' , 'breadth','height'])

# returns new instance of named tuple
print(x.__new__(x , 50,30,80))



#**************** Write a function that takes a list of (name, marks) and returns a list of namedtuples sorted by marks.

def get_data(data):
    m = namedtuple('Marks' , ['name' , 'number'])

    stu = [ m(i[0] , i[1]) for i in data]
    sorted_data = sorted(stu , key = lambda s: s.number)
    print(sorted_data)
data  = [('shubham' , 34) , ('puneet' , 50) , ('cherry' , 45)]
get_data(data)



#********************     Practice     *****************************************
emp = namedtuple('Employee' , ['name' , 'ID' , 'Profile'])

emp1 = emp("Shubham" , 120 , "Software Deveolper")
emp2 = emp("Puneet" , 122 , "Full Stack Deveolper")
emp3 = ["Riya" , 125 , "ROR"]
emp4 = {'name':"Riyat" , "ID":128 , 'Profile':"ROR"}
print(emp1)
print(emp2)

print(emp1.Profile)
print(emp1[1])
print(getattr(emp2, 'Profile'))

print(emp._make(emp3))

print(emp1._asdict())
print(emp(**emp4))

print(emp._fields)
new_data = emp(**emp4)._replace(Profile = "ReactJs")
print(new_data)
emp5 = emp.__new__(emp ,"Guneet" , 234 , "Java")
print(emp5)
print(emp5.__getnewargs__())