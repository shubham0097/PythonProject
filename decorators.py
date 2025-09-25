#
def divison(func):

    def inner(x,y):
        print("---before division----")
        if y==0:
            print("----divisor cannot be zero---")
            return
        return func(x,y)
        print("----Done with division---")
    return inner

@divison
def operands(a,b):
    return a/b

print(operands(60,6))
print(operands(49,0))


# Chaining Decorators

# def stars(func):
#     def inner(x):
#         print("*" * 15)
#         func(x)     #dollars()
#         print("*" * 15)
#     return inner
#
# def dollars(func):
#     def inner(x):
#         print('$' * 15)
#         func(x)
#         print("$" * 15)
#     return inner
#
#
# @stars
# @dollars
# def printer(msg):
#     print(msg)
# # printer = stars(dollars(printer("hello")))
#
# printer("hello")


def print_star(func):
    def inner():
        print("*" * 15)
        func()
        print("*" * 15)
    return inner

@print_star
def printer():
    print("Hello....")

printer()



# Below is an example for closures:
# def secret():
#     key = "TOP_SECRET"
#     def inner():
#         print("Password:" , key)
#     return inner
#
#
# f = secret()
# f()
#

# def secret():
#     password = "TOPSECRET"
#     def inner():
#         return password
#     return inner
#
# f = secret()
# print("password:" , f())


def stars(func):

    def inner():
        print("*" * 5)
        x = func()
        print("*"  * x)
    return inner

@stars
def printer():
    x = int(input("enter any number"))
    return x
printer()




