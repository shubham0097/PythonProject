# file = open("C:\\Users\\Puneet Bhardwaj\\OneDrive\\Desktop\\reading_file.txt",'')
# print(file.read())
# print(file.readline())
# print(file.readline())
# print(file.readline())

# file.write("I M ADDING SOME LINES TO CHECK WHETHER IT IS ADDING OR NOT..............!!!!")
# file = open("C:\\Users\\Puneet Bhardwaj\\OneDrive\\Desktop\\reading_file.txt",'r')
with open("C:\\Users\\Shubham\\Coding\\Documents\\reading_file.txt", "a") as f:
    f.write("I M ADDING SOME LINES TO CHECK WHETHER IT IS ADDING OR NOT......EEEEEE........!!!!\n")
    # print(f.tell())

with open("C:\\Users\\Shubham\\Coding\\Documents\\reading_file.txt", "r+") as f:
    # f.seek(10,0)
    # f.write("&&&&&&&&&&&&&&&&&")
    print(f.read(10))
    f.close()
