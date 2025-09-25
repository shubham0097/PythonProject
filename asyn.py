import asyncio
from time import sleep


async def prog1():
    print("-----this is prog1")
    await asyncio.sleep(5)
    print("----end of prog1----")


async def prog2():
    print("-----this is prog2")
    # for i in range (5):
    #     print("----inside prog2---")
    await asyncio.sleep(2)

    print("----end of prog2----")

async def prog3():
    print("-----this is prog3")
    await asyncio.sleep(1)
    print("----end of prog3----")


async def main():
    # task1 = asyncio.create_task(prog1())
    # task2 = asyncio.create_task(prog2())
    # task3 = asyncio.create_task(prog3())
    # await asyncio.gather(task1,
    #                      task2,
    #                      task3
    #                      )
    await asyncio.gather(prog1(),
                         prog2(),
                        prog3()
                         )


asyncio.run(main())
