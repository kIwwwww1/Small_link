import asyncio
import pyshorteners

s = pyshorteners.Shortener()

async def small_url(user_url):
    loop = asyncio.get_event_loop()
    short_url = await loop.run_in_executor(None, s.tinyurl.short, user_url)
    print("Короткая ссылка:", short_url)

async def main():
    while True:
        user_map = int(input('''Выберите пункт:
1: Укоротить ссылку
0: Выйти
'''))

        if user_map == 1:
            user_url = input('Укажите ссылку: ')
            print('Получили ваш URL')
            task = asyncio.create_task(small_url(user_url))
            await task
            print('Завершение работы с URL')

        elif user_map == 0:
            print('Завершение работы')
            break

        else:
            print('Я тебя не понимаю')

if __name__ == '__main__':
    asyncio.run(main())
