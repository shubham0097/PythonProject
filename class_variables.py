class Student:
    stream = 'cse'

    def __init__(self, name , roll):
        self.name = name
        self.roll = roll

obj1 = Student("Shubham" , 12)
obj2 = Student("Puneet " , 10)

print(obj1.name)       # Shubham
print(obj1.stream)     # cse → found in class
print(Student.stream)  # cse
obj1.stream = "ece"    # creates instance variable for obj1 only {'name': 'Shubham', 'roll': 12, 'stream': 'ece'}

print("----------")
print(obj1.stream)     # ece → now from obj1 instance variable
print(obj2.stream)     # cse → still from class variable
print(Student.stream)  # cse → class variable unchanged



Student.stream = "mech"  # updates class variable
print("----------")
print(obj1.stream)     # ece → instance variable still present
print(obj2.stream)     # mech → obj2 uses class variable (which changed)
print(Student.stream)  # mech
