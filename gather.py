import random
import asyncio
async def wait_max_n_seconds_for_max_number(n):
    getallen=[]
    random1=random.randint(0,n)
    await asyncio.sleep(random1)
    random2=random.randint(0,n)
    getallen.append(random2)
    return getallen

getal=input("Geef de maximum seconden: ")
async def main():
    data = await asyncio.gather(*(wait_max_n_seconds_for_max_number(int(getal)) for _ in range(20)))
    print(data)

if __name__=="__main__":
    asyncio.run(main())