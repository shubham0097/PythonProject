from collections import UserDict

class Subdict(UserDict):
    def __setitem__(self, key, value):
        print("------Set ITEM -------")
        key = key.upper()
        super().__setitem__(key, value)

    def __getitem__(self, item):
        print("-----get item-----")
        return super().__getitem__(item)
obj1 = Subdict()
obj1["name"] = "Shubham"
obj1["age"] = "28"
obj1["rollno"] = "150388"
obj1["city"] = "Ludhiana"

# print(obj1["name"])
print(obj1)


class Employee(UserDict):
    def __setitem__(self, key, value):
        print("-------------")
        # key = key.upper()
        # value = value.upper()
        # super().__setitem__(key, value)
        key = key.upper()
        value = value.upper()
        self.data[key] = value


emp = Employee()
emp["name"] = "Shubham"
emp["age"] = '28'
emp["Profile"] = "Software Developer"
print(emp)