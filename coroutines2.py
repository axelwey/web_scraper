import asyncio
async def taak1():
    teller=0
    while True:
        await asyncio.sleep(2)
        print(teller)
        teller+=1
async def taak2():
    while True:
        await asyncio.sleep(3)
        print("Ik ben taak2.")

async def taak3():
    while True:
        await asyncio.sleep(5)
        print("Ik ben taak3.")


async def main():
    await asyncio.gather(taak1(),taak2(),taak3())

if __name__=="__main__":
    asyncio.run(main())