from vkbottle.bot import Message, Bot
from vkbottle import BaseStateGroup

class Anketa(BaseStateGroup):
    NAME = 'name'
    AGE = 'age'
    EMAIL = 'email'

def start_func(bot:Bot):

    @bot.on.message(text = 'Анкета')
    async def anketa(message:Message):

        await bot.state_dispenser.set(message.peer_id, Anketa.NAME)
        await message.answer('Как тебя зовут?')

    @bot.on.message(state = Anketa.NAME)
    async def get_name(message:Message):

        name = message.text
        await bot.state_dispenser.set(message.peer_id, Anketa.AGE, name = name)

        await message.answer('Введите возраст')

    @bot.on.message(state = Anketa.AGE)
    async def get_age(message:Message):

        age = message.text
        await bot.state_dispenser.set(message.peer_id, Anketa.EMAIL,name = message.state_peer.payload['name'] , age = age)

        await message.answer('Введите почту')

    @bot.on.message(state = Anketa.EMAIL)
    async def get_email(message:Message):

        email = message.text

        data = message.state_peer.payload
        await message.answer(f'Анкета заполнена! \n\nПроверьте ваши данные: \n— Имя: {data['name']} \n— Возраст: {data['age']} \n— Почта: {email}')

        await bot.state_dispenser.delete(message.peer_id)