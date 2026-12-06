import json 
from keyboards import kb

def start_func(bot):
    
    @bot.on.message(text = 'Начать')
    async def start(message):
        await message.answer('Привет', keyboard=kb.keyboard)

    @bot.on.message()
    async def handle(message):
        payload = message.payload

        if isinstance(payload, str):
            payload = json.loads(payload)

        action = payload.get('action')
        value = payload.get('value')

        if action == "category":
            if value == "python":
                await message.answer("Вы выбрали категорию Python")

            elif value == "design":
                await message.answer("Вы выбрали категорию Дизайн")

            elif value == "games":
                await message.answer("Вы выбрали категорию Разработка игр")

        if action == 'entertaiment':
            if value == 'music':
                await message.answer('Ничего себе я тоже люблю музыку')

            if value == 'game':
                await message.answer('Приколько я тоже люблю играть в видео игры')

            if value == 'study':
                await message.answer('Классно я тоже люблю учится чего нибудь новому')