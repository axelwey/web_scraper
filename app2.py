import requests
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urlparse, urljoin
import click
import asyncio
import aiohttp


# ---------- Gemeenschappelijke hulpfunctie ----------
def paginas_bezocht(aantal, url, aantal_paginas_bezocht):
    """Controleer of het maximum bereikt is en update de bezochte URLs."""
    if aantal_paginas_bezocht is None:
        aantal_paginas_bezocht = set()

    if len(aantal_paginas_bezocht) >= aantal:
        return True, aantal_paginas_bezocht

    aantal_paginas_bezocht.add(url)
    return False, aantal_paginas_bezocht


# ---------- Synchrone fetch ----------
def fetch_sync(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        return soup, Counter(soup.get_text().split())
    except Exception as e:
        print(f"⚠️ Fout bij {url}: {e}")
        return None, Counter()


# ---------- Asynchrone fetch ----------
async def fetch_async(session, url):
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
            response.raise_for_status()
            html = await response.text()
            soup = BeautifulSoup(html, "html.parser")
            return soup, Counter(soup.get_text().split())
    except Exception as e:
        print(f"⚠️ Fout bij {url}: {e}")
        return None, Counter()


@click.command()
@click.option('--url', required=True, help="start url")
@click.option('--mode', default='synchroon', help="--mode (asynchroon/synchroon)")
@click.option('--aantal', default=2, type=int, help="--aantal (aantal websites die bezocht moeten worden)")
def recursief_buiten(url, mode, aantal=2):

    async def recursief(url=url, eerste=True, aantal_paginas_bezocht=None, session=None):
        stop, aantal_paginas_bezocht = paginas_bezocht(aantal, url, aantal_paginas_bezocht)
        if stop:
            return Counter()

        url_a_part = urlparse(url)
        url_begin = url_a_part.scheme + "://" + url_a_part.netloc

        # ---------- Synchrone modus ----------
        if mode == 'synchroon':
            soup, aantal_main = fetch_sync(url)
        # ---------- Asynchrone modus ----------
        else:
            if session is None:
                async with aiohttp.ClientSession() as new_session:
                    return await recursief(url, eerste, aantal_paginas_bezocht, new_session)
            soup, aantal_main = await fetch_async(session, url)

        if soup is None:
            return Counter()

        taken = []
        if eerste:
            for link in soup.find_all("a"):
                href = link.get("href")
                if not href:
                    continue
                link_a_part = urlparse(href)
                if link_a_part.netloc == "":
                    href = urljoin(url_begin, href)
                if href not in aantal_paginas_bezocht:
                    if mode == 'synchroon':
                        sub_soup, sub_counter = fetch_sync(href)
                        if sub_soup:
                            aantal_main += sub_counter

                    else:
                        taken.append(recursief(href, False, aantal_paginas_bezocht, session))

            if mode == 'asynchroon' and taken:
                resultaten = await asyncio.gather(*taken, return_exceptions=True)
                for r in resultaten:
                    if isinstance(r, Counter):
                        aantal_main += r

        return aantal_main

    result = asyncio.run(recursief())
    print(result.most_common(10))


if __name__ == "__main__":
    recursief_buiten()
