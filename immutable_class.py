from dataclasses import dataclass

# @dataclass(frozen =True)
# class Immutable:
#     name : str
#     age : int
#     profession : str
#
#     def print_details(self):
#         print(f'{self.name} is a {self.profession} in the age of {self.age} ')
#
# imm = Immutable(name = "Shubham" , age = 28 , profession = "Software Developer" )
#
# print(imm.name , imm.age)
# imm.print_details()
#
# # Here we are trying to change value of immutable class but unfortunately it won't change
# try:
#     imm.name = 'Puneet'
# except AttributeError as e:
#     print(e)


class Soluton_2:

  __slots__ =['name' , 'acc_no']  # __slots__ only blocks adding new attributes, not modifying existing ones

  def __init__(self , name, acc_no ):
     super().__setattr__('name' ,name)
     super().__setattr__('acc_no' ,acc_no)

  def __setattr__(self, name, acc_no):   # it works as setter for the attributes
      raise AttributeError(f"{self.__class__.__name__} is immutable!")

imm2 = Soluton_2(name = 'SHubham' , acc_no = '234XXXX')
print(imm2.name)
print(imm2.acc_no)

imm2.name = 'Punnet'


