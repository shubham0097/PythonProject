from symtable import Class

# class Person:
#     def __init__(self, name):
#         self.name = name
#
#     # def __str__(self):
#     #     return f"Person with name {self.name}"
#     def __repr__(self):
#         return f"Person with name {self.name}"
#
# p = Person("Alice")
# p
# print(p)
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p = Point(3, 4)
# print(p)            # Uses __repr__ if __str__ is not defined
p