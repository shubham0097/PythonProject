import time
def topthousand():
    num = 0
    while num<=1000:
        yield num
        num += 1


val = topthousand()  #val contain generator iterator object to get the values either use next func one by one or use for loop
print("---" , next(val))
print("---" , next(val))
print("---" , next(val))
print("---" , next(val))
# start_time = time.time()
#
# for i in val:
#     print(i)
#
# end_time = time.time()
# print("---------------------")
# print(f"Execution time: {end_time - start_time:.4f} seconds")
def generate_squares(n):
    for i in range(n):
        yield i * i


squares = generate_squares(5)
for num in squares:
    print(num)
