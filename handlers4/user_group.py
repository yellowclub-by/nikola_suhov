from aiogram import types,Router,F
group_router = Router()
bad_words=['67','антон чигур','чигурчик','тетеньки','/catalog','/about','/download','/info','/sovet','/good','/idbankov','фитнес','тамаев','привет']
@group_router.message(F.text)
async def cleaner(message: types.Message):
    message_lst=message.text.split(" ")
    for word in message_lst:
        if word in bad_words:
            await message.delete()
            await message


















