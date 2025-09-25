# from collections import namedtuple
#
# emp = namedtuple( 'Employee' , ['name' , 'Profile'])
# emp1 = emp('Shubbham' , 'ROR')
# emp2 = emp('Puneet' , 'Full Stack')
# print(emp1)
# print(emp2)
# li =["Cherry" , "bseh"]
# emp3 = emp._make(li)
# print(emp3)


# # Write a Python program where one coroutine starts another coroutine in the background but doesn’t wait for it.
#
# import asyncio
#
#
# async def task_A():
#     print("-------started A")
#     await asyncio.sleep(2)
#     print("-----ended A")
# async def task_B():
#     print("-------started B")
#     t = asyncio.create_task(task_A())
#
#     print("-----ended B")
#
# asyncio.run(task_B())


#Write an example showing how asyncio.gather() stops waiting if one of the tasks raises an exception.


import asyncio


async def task_A():
     print("started A")
     a = 4/0
     await asyncio.sleep(2)
     print(a)

     print("-----ended A")

async def task_B():
    try:
     print("-------started B")
     await asyncio.sleep(3)
     print("-----ended B")

    except asyncio.CancelledError:
       print("B got cancelled")

async  def main():
    try:
     await asyncio.gather(task_A() , task_B())  #this runs both tasks simultaneously
     # await task_A()
     # await task_B()
    except Exception as e:
        print(e)
asyncio.run(main())