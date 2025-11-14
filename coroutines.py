import asyncio
async def async_hello():
    await asyncio.sleep(3)
    print("hello world")

async def main():
    await async_hello()

if __name__=="__main__":
    asyncio.run(main())