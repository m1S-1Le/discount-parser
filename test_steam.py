import asyncio
import aiohttp
from bs4 import BeautifulSoup as BS

async def parscuphead():
    inputinggame = input("Введите название игры(Например: 'grand-theft-auto-v-enhanced' или 'terraria'): ")
    url = f"https://iwillplay.ru/steam-sales/{inputinggame}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            if response.status == 200:
                html = await response.text()
                

                soup = BS(html, "html.parser")

                pregame = soup.find("h2", class_ = "ss-title")
                preprice = soup.find("div", class_ = "sale-name")
                presale = soup.find("div", class_ = "sale-status-card is-active")

                game = pregame.find("span").text
                price = preprice.find("span").text
                sale = presale.find("p").text
                print(game)
                print(price)
                print("В стиме: ", sale)
            else:
                print("Ошибка, код: ", response.status)
                
asyncio.run(parscuphead())