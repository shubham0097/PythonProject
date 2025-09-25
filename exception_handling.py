# def child(age):
#    if age < 0 :
#        print("Invalid age. age cannot be negative")
#    elif age >=0 and age<18:
#         print("Child is underage .You are not fit for this exercise")
#    else:
#        print("Welcome to the worldwide exercise.")
#
#
# # val = int(input("enter the child age:"))
#
# # try:
# #     child(val)
# # except Exception as e:
# #     print(e)
#
#
# def div(a,b):
#     return a/b
# a,b = input("enter the values").split()
# try:
#     print(div(int(a),int(b)))
# except Exception as e:
#     print(e)

# -------------------------------USER DEFINED EXCEPTION-------------------------------

class InvalidAmountError(Exception):

    def __init__(self , amount , msg = "Please add valid amount"):
        self.amount = amount
        self.msg = msg
        # super().__init__(self.msg)

AmountError = InvalidAmountError   # if we want different name of error with class name

def entered_amount():
    amt = input("Please enter value:")
    is_str =     any (char.isalpha() for char in amt)     #check if entered val contains special character or alphabets
    has_spec =     any (not char.isalnum() for char in amt)
    print(is_str , has_spec)
    if is_str or has_spec  or  int(amt)<=0:
        raise  AmountError(amt)
    return f'Processing Details............'



try:
  entered_amount()
except AmountError as e:
    print(e.msg)    # e is an instance of the class
else:
    print("here is your withdrawal money")




