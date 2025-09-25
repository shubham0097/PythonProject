from collections import ChainMap

dict1 = {1:"a"  , 2:"b" , 3:"c"}
dict2 = {3:"ae"  , 12:"bd" , 13:"cf"}
dict3 = {31:"af"  , 22:"bg" ,33:"ch"}

chain1 = ChainMap(dict1 , dict2)

print(chain1)
print(chain1.maps)
print(list(chain1.keys()))
print(list(chain1.values()))

chain2 = chain1.new_child(dict3)
print(chain2)
reversed_chain = ChainMap(*reversed(chain2.maps))

print(reversed_chain)