from vkbottle import Bot
from vkbottle.bot import Message
from keyboards import dinamik_kb
from keyboards import kb3

BAD_WORDS = ['67', 'блин', 'какашка', 'дибил']
ADMINISTRATORS_ID = [845063409]
message_count = 0
tap_on_button_count = 0

def constans_bad_words(message:Message):
    text = message.text.lower()
    for words in BAD_WORDS:
        if words in text:
            return True
        return False

def check_admin_id(message:Message):
        user_id = message.from_id
        for admin_id in ADMINISTRATORS_ID:
            if user_id == admin_id:
                return True
            return False


def start_func(bot):

    @bot.on.message(text='жанр')
    async def genre(message:Message):
        await message.answer('Вот все наши жанры', keyboard=dinamik_kb.get_keyboard())


    @bot.on.message(func=constans_bad_words)
    async def check_bad_words(message:Message):
        await message.answer('⚠️ Внимание! Ваше сообщение содержит запрещённое слово. Пожалуйста, соблюдайте правила сообщества')

    @bot.on.message()
    async def message_count(message:Message):
        MESSAGE_COUNT += 1

    @bot.on.message(text=['menu', 'меню'])
    async def menu(message:Message):
        await message.answer('Добро пожаловать', keyboard = kb3.get_keyboard().get_json())

    @bot.on.message(payload = {'action': 'back'})
    async def menu(message:Message):
        await message.answer('Главное меню', keyboard = kb3.get_keyboard().get_json())

    @bot.on.message(payload = {'action':'rules'})
    async def rules(message:Message):
        await message.answer('запрещено оскорблять участников, использовать ненормативную лексику и отправлять спам; необходимо уважать других участников.')

    @bot.on.messsage(payload = {'action': 'moderation'})
    async def moderation(message:Message):
        await message.answer('Модерация', keyboard = kb3.moderation_kb().get_json())

    @bot.on.message(payload={'action': 'bad_words'})
    async def bad_words(message:Message):
        await message.answer(f'Плохие слова: {BAD_WORDS}', keyboard = kb3.back_keyboard().get_json())

    @bot.on.message(payload={'action': 'statistic'})
    async def statistic(message:Message):
        if check_admin_id():
            await message.answer(f'📊 Статистика \n -Количество сообщений {message_count} \n')
        else: 
            await message.answer('⛔ У вас недостаточно прав для выполнения этой команды')

