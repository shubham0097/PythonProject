# from functools import singledispatchmethod
# class Test:
#   @singledispatchmethod
#   def show(self , a,b):
#     print("------------")
#     raise NotImplementedError("Unsupported type")
#
#   @show.register
#   def _(self , a:int,b:int):
#     return a+b
# #
#   @show.register
#   def _(self ,a:str,b:str):
#     return a+b
#
#
#   @show.register
#   def _(self , a:float,b:float):
#     print("55555555555")
#     return a+b
#
# obj = Test()
# print(obj.show(3,4))
# print(obj.show("shub", "neet"))
# print(obj.show(7.8 ,3.45))
#
# #this will execute float case bcos single dispatch allows first argument so it matched float case
# print(obj.show(6.9, "fg"))


from functools import singledispatchmethod

class   Test2:
  @singledispatchmethod
  def add(self , a, b):
    raise NotImplementedError("Unsupported Type")

  @add.register
  def _(self, a: int , b: int):
    print("------")
    return a+b

  @add.register
  def _(self , a: str , b: str):
    return  a+b

  @add.register
  # def _(self , a: int , b: str):
  #   return  str(a)+b

  def _(self, a: int, b):
    if isinstance(b, str):
        return str(a) + b
    elif isinstance(b, int):
        return a + b

obj = Test2()
print(obj.add(2,4))
print(obj.add('Shubham',' Bhardwaj'))
print(obj.add(2,'Bhardwaj'))


