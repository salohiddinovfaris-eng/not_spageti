from vkbottle import Bot
from vkbottle.bot import Message
from keyboards import dinamik_kb, kb3


BAD_WORDS = ['67', 'дурак', 'тупой']
ID_ADMIN = []

def bad_word(message:Message):
    for bad_word in BAD_WORDS:
        if bad_word in message.text():
            return True
    return False

def start_func(bot):

    @bot.on.message(text=['Меню', 'меню', 'Menu', 'menu'])
    async def menu(message:Message):
        await message('Меню сообщества', keyboard=kb3.get_keyboard().get_json())

    @bot.on.message(payload={'action': 'back'})
    async def menu(message:Message):
        await message('Меню сообщества', keyboard=kb3.get_keyboard().get_json())

    @bot.on.message(payload={'action': 'rules'})
    async def rules(message:Message):
        await message('запрещено оскорблять участников, использовать ненормативную лексику и отправлять спам; необходимо уважать других участников.', keyboard=kb3.back_keyboard().get_json())

    @bot.on.message(payload={'action': 'moderation'})
    async def moderation(message:Message):
        await message(keyboard=kb3.moderation_kb().get_json())

    @bot.on.message(payload={'action': 'bad_words'})
    async def bad_words(message:Message):
        await message.answer('Плохие слова:', BAD_WORDS)

    @bot.on.message()
    async def bad_words(message:Message):
        succed = bad_word()
        if succed:
            await message.answer('⚠️ Внимание! Ваше сообщение содержит запрещённое слово. Пожалуйста, соблюдайте правила сообщества')
            # Тут должна быть реализация подсчета нарушений человека

    
