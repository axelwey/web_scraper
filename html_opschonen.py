from bs4 import BeautifulSoup
locatie=input("Geef de locatie van een html bestand: ")
with open(locatie,"r",encoding="utf-8") as bestand:
    html=bestand.read()
soup= BeautifulSoup(html,'html.parser')
for link in soup.find_all('img'):
    print(link.get("src"))
