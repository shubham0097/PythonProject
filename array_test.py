
import array as arr
a = arr.array('i', [1,2,3,4])
# print(a)
# print(a[2])
# for i in a:
#     print(i , end=' ')

res = [print(i) for i in a]
print(res)
# q = [i for i in a]
# print(q)

str1 ='''"this is 'testing' string"'''    #quotation of the string
str2 = "named as str2"
print(f"{str1} and {str2}")

# Backlash case: Either we can put // in variable or use double backlash slash
backslash ='\\'
print(f"Url od site: C:folder{backslash}double{backslash}")

str= "List is dynamic sized array{automatically shrinks and grows}"
print(f"{{Also ,mutable in nature}}")
print(f"{{Hello, Geek}}")

Geek = { 'Id': 100, 'Name': 'Om'}
print(f"Id of {Geek['Name']} is {Geek['Id']}")

a='Shubham'
b='Bhardwaj'
print("My name is {0} {1}".format(a,b))


# Python program to demonstrate the use of formatting using %

# Initialize variable as a string
variable = '15'
string = "Variable as string = %s" %(variable)
print (string )

# Printing as raw data
# Thanks to Himanshu Pant for this
print ("Variable as raw data = %r" %(variable))

# Convert the variable to integer
# And perform check other formatting options

variable = int(variable) # Without this the below statement
						# will give error.
string = "Variable as integer = %d" %(variable)
print (string)
print ("Variable as float = %f" %(variable))

# printing as any string or char after a mark
# here i use mayank as a string
print ("Variable as printing with special char = %c" %(variable))

print ("Variable as hexadecimal = %x" %(variable))
print ("Variable as octal = %o" %(variable))
