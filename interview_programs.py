from operator import index


# def linear_search(lst, num):
#     for i in lst:
#         if i == num:
#             return lst.index(i)
#     return -1

def linear_search(lst, num):
    for i in range(len(lst)):
        if lst[i] == num:
            print(lst[i])
            return i
    return -1

def binary_search(lst, target):
    low = 0
    high = len(lst) -1

    while low <= high:
        mid = (low + high) //2     #  // gives the floor division removes the decimal part

        if lst[mid] == target:
            print("---1---")
            return mid
        elif lst[mid] < target:
            print("---2---")

            low =  mid + 1
        else:
            print("---3--")

            high = mid -1

    return -1



# lst = [23, 45, 67, 45, 64, 12, 23, 87, 76 ,98,43,52,99,27,89]
# lst.sort()
# print(lst)
# print(binary_search(lst , 87))


# entered_string = input("Enter any string:")
# print(entered_string)
# vowels =   [i for i in entered_string.lower()  if i in 'aeiou']
# print(len(vowels))

#Armstrong numbers are numbers that are equal to the sum of their own digits each raised to the power of
# the number of digits.
# For example, 153 is an Armstrong number because 1^3 + 5^3 + 3^3 = 153.
#3-digit Armstrong numbers: 153, 370, 371, 407
#4-digit Armstrong numbers: 1634, 8208, 9474
# num = int(input("enter any number:"))
# order = len(str(num))    # convert it into string to get len
# val = sum(int(i)**order for i in str(num))
# print("Armstrong" if val == num else "Not Armstrong")


# st = input("Enter any string or number:")
# print(  "palindrome" if st == st[::-1] else "Not Palindrome")

# num =  int(input("Enter the term of terms:"))
# a, b = 0,1
# for _ in range(num):
#     print(a , end=" ")
#     a, b = b , a+b

s = "I love Python"
words = s.split()  ## ['I', 'love', 'Python']
print(reversed(words))   #<list_reverseiterator object at 0x0000019411926C20>
print(" ".join(reversed(words)))  #" ".join(...) joins the reversed list into a single string with spaces

