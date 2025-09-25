from collections import defaultdict

d_d = defaultdict(int)
print(d_d)
for i in range(5):
    d_d[i] = i

print(d_d)
print(d_d[6])   #default value for int is zero


d_list = defaultdict(list)
print(d_list)
for i in range(5):
    d_list[i].append(i)

print(d_list)
print(d_list[6])   # default value of list factory function is emppty list


d_str = defaultdict(str)
print(d_str)
for i in "Shubham":
    d_str[i] = i
    print(type(d_str[i]))

print(d_str)
print(d_str[6])     # default value for string is empty str


def default_val():
    print(f"this is custom default value in order to overide built-in factory_function")

d_custom = defaultdict(lambda: 'Not found')
print(d_custom['missing'])


d = defaultdict(lambda: "Not Present")
d["a"] = 1
d["b"] = 2

print(d.__missing__('a'))
print(d.__missing__('d'))