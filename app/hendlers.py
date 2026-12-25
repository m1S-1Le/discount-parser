import aiohttp

from aiogram import types, Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from bs4 import BeautifulSoup as BS

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Введите название игры(Например: 'grand theft auto v enhanced' или 'Terraria'), чтобы узнать ее стоимость и скидку в Стим:")

@router.message(F.text)
async def hendle_name_game(message: types.Message):
    user_text_inputinggame = message.text.strip().lower().replace(" ", "-")
    url = f"https://iwillplay.ru/steam-sales/{user_text_inputinggame}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            if response.status == 200:
                html = await response.text()
                

                soup = BS(html, "html.parser")

                pregame = soup.find("h2", class_ = "ss-title")
                preprice = soup.find("div", class_ = "sale-name")
                presale = soup.find("div", class_ = "sale-status-card is-active")

                if pregame and preprice:
                        game = pregame.find("span").text
                        price = preprice.find("span").text
                        sale = presale.find("p").get_text(strip = True) if presale else "Скидки сейчас нет"
                        output = f"🎮 <b>{game}</b>\n💰 Цена: {price}\n🏷 Статус: {sale}"
                        await message.answer(output, parse_mode='HTML')
                else:
                    await message.answer("Ошибка поиска информации о скидках")
            else:
                await message.answer(f'Ошибка, код: {response.status}')
    