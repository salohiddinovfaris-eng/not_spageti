from vkbottle.bot import Message
import aiohttp

async def get_dog():
    async with aiohttp.ClientSession() as session:
        async with session.get('https://dog.ceo/api/breeds/image/random') as responce:
            dog = await responce.json()
            return dog['message']


def start_func(bot):
    @bot.on.message(text='фото')
    async def get_photo(message:Message):
        photo = await get_dog() 
        uploud_photo = await bot.api.upload_messages_photo(peer_id=message.peer_id, photo=photo)
        await message.answer("Ваша собака", attachment=uploud_photo)