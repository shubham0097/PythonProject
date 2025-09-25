import copy
lst1 = [1,2,[3,4]]

lst2 = copy.copy(lst1)

print(lst1 is lst2)
print(lst1 == lst2)
print(id(lst1))
print(id(lst2))

print(id(lst1[2]))   #for nested elements memory is  shared  b/w original and shallow copy
print(id(lst2[2]))

lst1[2].append(5)

print(lst1 , lst2)

lst2[2].append(6)
print(lst1 , "*********************",lst2)


lst2.extend([8])
lst2.append([9,9,0])
print(lst1 ,"****************", lst2)
lst2[2].append(7)
print(lst1 ,"****************", lst2)
lst1.append(10)

# **********************************DEEP COPY *****************************


# dpt1 = [2,3,4,[6,7,8]]
# dpt2 = copy.deepcopy(dpt1)
#
# print(id(dpt1) , id(dpt2))
# print(id(dpt1[3]) , id(dpt2[3]))  # memory is not shared b/w original and deep copy  that's why different ids
#
# dpt1[3].append(9)
#
# print(dpt1 , '****' , dpt2)
#
# dpt2[3].append(10)
# print(dpt1 , '****' , dpt2)
