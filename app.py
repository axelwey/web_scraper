import requests
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urlparse,urljoin
import click
import asyncio
import aiohttp


async def url_aanvraag(url,):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                html= await response.text()
                soup=BeautifulSoup(html,"html.parser")
                return soup,Counter(soup.get_text().split())
    except Exception as e:
        print(f"error: {e}")
def paginas_bezocht(aantal,url,tussen_aantal,aantal_paginas_bezocht):
    if aantal_paginas_bezocht == None:
        aantal_paginas_bezocht=set()
            #print(aantal_paginas_bezocht)
    if len(aantal_paginas_bezocht) >= aantal:
        return True,aantal_paginas_bezocht
    aantal_paginas_bezocht.add(url)
    return False,aantal_paginas_bezocht
            

@click.command()
@click.option('--url',required=True,help="start url")
@click.option('--mode',default='synchroon',help="--mode (asynchroon/synchroon)")
@click.option('--aantal',default=2,help="--aantal (aantal websites die bezocht moeten worden)")
def recursief_buiten(url,mode,aantal=2):
    async def recursief(url=url,tussen_aantal=None,eerste=True,aantal_paginas_bezocht=None):
        if mode =='synchroon':
            stop,aantal_paginas_bezocht=paginas_bezocht(aantal,url,tussen_aantal,aantal_paginas_bezocht)
            if stop:
                return tussen_aantal or Counter()
            url_a_part=urlparse(url)
            url_begin=url_a_part.scheme + "://" + url_a_part.netloc
            try:
                response = requests.get(url,timeout=10)
                response.raise_for_status()
                soup=BeautifulSoup(response.text,"html.parser")
            except Exception as e:
                print(f"Error: {e}")
                return None
            if tussen_aantal==None:
                aantal_main=Counter(soup.get_text().split())
            else:
                aantal_main=Counter(soup.get_text().split())+tussen_aantal
            if(eerste):
                for link in soup.find_all("a"):
                    link_a_part=urlparse(link.get("href"))
                    link2=link.get("href")
                    if link2 not in aantal_paginas_bezocht:
                        if link_a_part.netloc=="":
                            link2=urljoin(url_begin,link.get("href"))
                        recursief(link2,aantal_main,False,aantal_paginas_bezocht,aantal)
            return aantal_main
        else:
            stop,aantal_paginas_bezocht=paginas_bezocht(aantal,url,tussen_aantal,aantal_paginas_bezocht)
            if stop:
                return tussen_aantal or Counter()
            soup,aantal_async= await url_aanvraag(url)
            url_a_part = urlparse(url)
            url_begin = url_a_part.scheme + "://" + url_a_part.netloc
            taken=[]
            if eerste:
                for link in soup.find_all("a"):
                    link2 = link.get("href")
                    link_a_part = urlparse(link2)
                    if link_a_part.netloc == "":
                        link2 = urljoin(url_begin, link2)
                    if link2 not in aantal_paginas_bezocht:
                        # voeg async taak toe
                        taken.append(recursief(link2, aantal_async, False, aantal_paginas_bezocht))
                resultaten = await asyncio.gather(*taken, return_exceptions=True)

                for r in resultaten:
                    if isinstance(r, Counter):
                        aantal_async += r
                return aantal_async

    result= asyncio.run(recursief())
    print(result)


if __name__=="__main__":
    recursief_buiten()