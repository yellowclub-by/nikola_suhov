import asyncio
from aiogram import Bot,Dispatcher

Token="8970235832:AAHXVpXbsz9eqFKhL8xoMrIPV3snQgnNSZc"

bot = Bot(token=Token)
dp=Dispatcher()

from handlers4.user_private import user_router
dp.include_router(user_router)
async def main():
    print('бот запущен')
    await dp.start_polling(bot)

from handlers4.user_group import group_router
dp.include_router(group_router)
async def main():
    print('бот запущен')
    await dp.start_polling(bot)

asyncio.run(main())















































