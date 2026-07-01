import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from secretfile import Token
from aiogram import F
from random import randint

random_nunbers = randint(1, 3)
a = 'звезды говорят - определенно нет'
b = 'запомни - а то забудешь'
v = 'брат не брат если не брат, а брат - брат если брат'

bot = Bot(token=Token)
dp = Dispatcher()


@dp.message(Command('start'))
async def start_command(message: types.Message):
    await message.answer('Привет!')


@dp.message(Command('help'))
async def help_command(message: types.Message):
    await message.answer('/start - начать беседу\n'
                         '/hear - проверить слышить ли тебя бот\n'
                         '/i - просто говорит я\n'
                         '/predict - предсказания')


@dp.message(F.text == "/i")
async def i_command(message: types.Message):
    await message.answer('я')


@dp.message(Command('hear'))
async def sosal_command(message: types.Message):
    await message.answer('да!')


@dp.message(Command('predict'))
async def predict_command(message: types.Message):
    number = randint(1, 3)

    if number == 1:
        await message.answer(a)
    elif number == 2:
        await message.answer(b)
    else:
        await message.answer(v)


async def main():
    print('bot active')
    await dp.start_polling(bot)


@dp.message()
async def all_other_messages(message: types.Message):
    await message.answer(f"команда {message.text} не известна, напишите /help для помощи")


if __name__ == '__main__':
    asyncio.run(main())
