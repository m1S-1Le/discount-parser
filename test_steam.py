import aiogram
import aiohttp
import asyncio
import os

from bs4 import BeautifulSoup as BS
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

#потом из енв токен ипортировать надо

load_dotenv()
bot = Bot(token = os.getenv("BOT_TOKEN"))
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Введите название игры(Например: 'grand-theft-auto-v-enhanced' или 'terraria'), чтобы узнать ее стоимость и скидку в Стим:")

@dp.message()
async def hendle_name_game(message: types.Message):
    user_text_inputinggame = message.text
    url = f"https://iwillplay.ru/steam-sales/{user_text_inputinggame}"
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
                await message.answer(game)
                await message.answer(price)
                await message.answer(sale)
            else:
                await message.answer(f'Ошибка, код: {response.status}')
    
async def main():
    await dp.start_polling(bot) 
    
if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')