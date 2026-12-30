from vkbottle import Bot
from vkbottle.bot import Message
from keyboards import dinamik_kb, kb3
from data_base import record, get_status
import sqlite3 as sql
import re


conn = sql.connect('List.db')
cur = conn.cursor()


BAD_WORDS = ['67', 'дурак', 'тупой']
ID_ADMIN = [845063409]

def bad_word(message:Message):
    words = re.findall(r"\W+",(message.text or "").lower())
    for word in words:
        if word in BAD_WORDS:
            return True
        return False

def start_func(bot, db):

    @bot.on.message(text=['Меню', 'меню', 'Menu', 'menu'])
    async def menu(message:Message):
        await message.answer('Меню сообщества', keyboard=kb3.get_keyboard().get_json())

    @bot.on.message(payload={'action': 'back'})
    async def menu(message:Message):
        record(db, 'button', message.from_id)
        await message.answer('Меню сообщества', keyboard=kb3.get_keyboard().get_json())

    @bot.on.message(payload={'action': 'rules'})
    async def rules(message:Message):
        record(db, 'button', message.from_id)
        await message.answer('запрещено оскорблять участников, использовать ненормативную лексику и отправлять спам; необходимо уважать других участников.', keyboard=kb3.get_keyboard().get_json())

    @bot.on.message(payload={'action': 'moderation'})
    async def moderation(message:Message):
        record(db, 'button', message.from_id)
        await message.answer('Меню модерации', keyboard=kb3.moderation_kb().get_json())

    @bot.on.message(payload={'action': 'bad_words'})
    async def bad_words(message:Message):
        record(db, 'button', message.from_id)
        await message.answer(f'Плохие слова: {BAD_WORDS}')

    @bot.on.message(payload={'action': 'statistic'})
    async def statistic(message:Message):
        record(db, 'button', message.from_id)
        if message.from_id not in ID_ADMIN:
            await message.answer('⛔ У вас недостаточно прав для выполнения этой команды')

            return 
        messages, buttons, violations, joins, users = get_status(db)

        await message.answer(f' Статистика бота \n\n-Сообщения: {messages}\n -Нажатий: {buttons}\n-Нарушений: {violations}\n-Новых участников: {joins}\n-Уникальных нарушителей: {users}')

    @bot.on.message()
    async def violation(message:Message):
        record(db, 'violation', message.from_id)
        words = re.findall(r"\W+",(message.text or "").lower())
        for word in words:
            if word in BAD_WORDS:
                await message.answer('⚠️ Внимание! Ваше сообщение содержит запрещённое слово. Пожалуйста, соблюдайте правила сообщества')
            else:
                pass

    @bot.on.message(action='chat_invite_user')
    async def invite_user(message:Message):
        user_id = message.action.member_id
        users = await message.ctx_api.users.get(user_ids = user_id)
        user = users[0]

        if user_id is not None:
            record(db, 'join', user_id)

        await message.answer(f'Добро подаловать в чат {user.first_name}')

    @bot.on.message(payload={'action':'help'})
    async def help(message:Message):
        record(db, 'button', message.from_id)
        await message.answer('Я бот помощник обычным пользователям помогаю общатся ,а модерам следить')