import asyncio
import os
import requests
from bs4 import BeautifulSoup

from aiogram import types, Router, Dispatcher, Bot
from aiogram.filters import Command

from dotenv import find_dotenv, load_dotenv
load_dotenv(find_dotenv())

bot = Bot(token=os.getenv("TOKEN"))
dp = Dispatcher()

cmd = Router()

@cmd.message(Command("start"))
async def send_start(message: types.Message):
    await message.reply("Привет, для получения списка угроз испол. команду /check")

@cmd.message(Command("check"))
async def check_threats(message: types.Message):
    await message.reply("Начинаю проверку, подождите...")

    def parse_fstec():

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        result = []

        for page in range(1, 24):
            print(f"Страница: {page}")

            url = "https://bdu.fstec.ru/threat?page=" + str(page)
            response = requests.get(url, headers=headers, verify=False)
            soup = BeautifulSoup(response.text, "lxml")

            rows = soup.find_all("tr")

            for td in rows:
                td_name = td.find("td", class_="col-lg-2 col-xs-4")
                td_description = td.find("td", class_="col-lg-10 col-xs-8")

                if td_name and td_description:
                    name = td_name.get_text(strip=True)
                    description = td_description.get_text(strip=True)
                    result.append((name, description))
                    print(name, "\n", description)

        return result

    results = await asyncio.to_thread(parse_fstec)

    await message.reply(f"Готово! Найдено угроз: {len(results)}\nСписок угроз взят с сайта - https://bdu.fstec.ru/threat")

    chunk = ""
    for name, desc in results:
        block = f"<b>{name}</b>\n{desc}\n\n"

        if len(chunk) + len(block) >= 4000:
            await message.reply(chunk, parse_mode="HTML")
            chunk = block
        else:
            chunk += block

    if chunk:
        await message.reply(chunk, parse_mode="HTML")

dp.include_routers(cmd)

async def main():
    await dp.start_polling(bot)

asyncio.run(main())
