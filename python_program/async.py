# import asyncio
# async def display():    #defines an asynchronous function
#     print('Hello')
#     await asyncio.sleep(2)  #waits for 2 seconds without blocking the event loop
#     print('All')
# asyncio.run(display())      #executes the function

import asyncio
async def task1():
    print('Task 1 started')
    await asyncio.sleep(2)
    print('Task 1 ended')
async def task2():
    print('Task 2 started')
    await asyncio.sleep(1)
    print('Task 2 ended')
async def main():
    await asyncio.gather(task1(),task2())
asyncio.run(main())