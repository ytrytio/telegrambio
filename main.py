from aiogram import Bot, Dispatcher, F, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

from datetime import datetime
from dotenv import dotenv_values
from typing import Dict
import asyncio

secrets: Dict[str, str | None] = dotenv_values('.env')

TOKEN: str = secrets["BOT_TOKEN"] or ""
CHANNEL_ID: int = -1001619143302
BIO_ID: int = 124

dp = Dispatcher()

class Me:
    # None. Just none.
    none = "There's nothing here"

    # Main info (0)
    name = "[ ☃️ ] \n┗━Slava"
    username = "[ 🕹️ ] \n┗━@cyber_glor" # useless
    _id = 1432248216
    alias = "[ ⚡ ] \n┗━GLOR"

    # Main info (1)
    _birth_date = 1234051200
    born = f"[ ♒️ ] \n┗━{datetime.fromtimestamp(_birth_date).strftime("%d.%m.%Y")}"
    hobby = "[ 💻 ] \n┗━Programming"
    origin = "[ 🇺🇦 ] \n┗━Ukraine"

    # Main info (2)
    music_type = "[ 🥷🏾 ] \n┗━[Subgenre: Memphis] Phonk"
    relationship = "[ 👠 ] \n┗━Under the heel"

    # Links
    github = "https://github.com/ytrytio"
    kernelsyndicate = "https://t.me/KernelSyndicate"
    notes = "https://t.me/+issjToWOV0FkZDU6"
    easteregg = "" # TODO

    # Another
    license = "[ 🔏 ] \n┣━The MIT License \n┗━Copyright 2025 @cyber_glor"
    source = "https://github.com/ytrytio/telegrambio"
    important = "[ 📛 ] \n┣━Я не занимаюсь доксингом. \n┗━Я никого не дефаю."

bio_text = """
⠀⣴⣿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀( <i>Ayo</i> )⠀
⠀⣼⣿⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣼⣿⣿⣿⣿⣿⣿⣿⣦⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣤⣤⣶⣶⣿⣿⡗
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠀⠀
⣿⣿⡇⠜⠙⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿ ⠀
⣿⣿⣿⣶⣿⣿⣿⣿⣿⠋⡹⠙⣿⣿⣿⡇⠀⠀
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣾⣿⣿⠛⠀⠀⠀⠀⠀
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠛⠁⠀⠀⠀⠀⠀⠀
⣿⣿⡿⠻⠿⠿⠿⠿⠛⠹⠑⠀⠀
⠟

<blockquote expandable><b>Services</b>
┣━<b>[</b> <i>Telegram Бот - $5+</i> <b>]</b>
┗━<b>[</b> <i>Matrix Бот - $5+</i> <b>]</b></blockquote>
<blockquote expandable><b>ToS</b>
┣━<b>[</b> <i>Я не отвечаю за сделанных мной ботов на заказ.</i> <b>]</b>
┣━<b>[</b> <i>Код отправляется только после оплаты.</i> <b>]</b>
┣━<b>[</b> <i>Цена, оплата и ТЗ обсуждаются в начале.</i> <b>]</b>
┗━<b>[</b> <i>Нужно полное ТЗ, много правок не принимаю.</i> <b>]</b></blockquote>
<blockquote expandable><b>Homies</b>
┣━<b>[</b> daniel_engineer.t.me <b>]</b>
┣━<b>[</b> admt_450.t.me <b>]</b>
┣━<b>[</b> sheo_mad.t.me <b>]</b>
┣━<b>[</b> coderonov.t.me <b>]</b>
┣━<b>[</b> iam_den.t.me <b>]</b>
┣━<b>[</b> coolden300.t.me <b>]</b>
┣━<b>[</b> acemany.t.me <b>]</b>
┣━<b>[</b> pwwslll.t.me <b>]</b>
┗━<b>[</b> <span class=\"tg-spoiler\"><i>You?</i></span> <b>]</b></blockquote>
"""

buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Name", callback_data="name"),
            InlineKeyboardButton(text="ME", url=f"tg://user?id={str(Me._id)}"),
            InlineKeyboardButton(text="Alias", callback_data="alias"),
        ],
        [
            InlineKeyboardButton(text="Birth date", callback_data="born"),
            InlineKeyboardButton(text="Hobby", callback_data="hobby"),
            InlineKeyboardButton(text="Origin", callback_data="origin"),
        ],
        [
            InlineKeyboardButton(text="Fav. music", callback_data="music_type"),
            InlineKeyboardButton(text="Relationship", callback_data="relationship"),
            InlineKeyboardButton(text="Important!!!", callback_data="important"),
        ],
        [
            InlineKeyboardButton(text="ㅤ", callback_data="none"),
        ],
        [
            InlineKeyboardButton(text="Kernel Syndicate", url=Me.kernelsyndicate),
            InlineKeyboardButton(text="My notes", url=Me.notes),
        ],
        [
            InlineKeyboardButton(text="GitHub", url=Me.github),
        ],
        [
            InlineKeyboardButton(text="ㅤ", callback_data="none"),
        ],
        [
            InlineKeyboardButton(text="Source code", url=Me.source),
            InlineKeyboardButton(text="LICENSE", callback_data="license"),
        ],
    ]
)

async def get_text(data: str) -> str:
    user_attrs = {k: v for k, v in Me.__dict__.items() if not k.startswith("_")}
    return user_attrs.get(data, "Unknown data")

@dp.message(Command("edit"))
async def echo_handler(message: Message, bot: Bot) -> None:
    if message.chat.type != "private": return
    if message.from_user.id != Me._id: return
    try:
        await bot.edit_message_text(
            chat_id=CHANNEL_ID,
            message_id=BIO_ID,
            text=bio_text,
            reply_markup=buttons
        )
        await message.reply("Successful.")
    except Exception as e:
        await message.reply(f"<blockquote>{e}</blockquote>")


@dp.callback_query()
async def callback_handler(callback: CallbackQuery) -> None:
    text = await get_text(callback.data)
    await callback.answer(text, show_alert=True)


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot) # type: ignore


if __name__ == "__main__":
    asyncio.run(main())
