TOKEN = "YOUR_BOT_TOKEN_HERE"

bot = Bot(token=TOKEN) dp = Dispatcher()

@dp.message(CommandStart())

async def cmd_start(message: types.Message): await message.reply( "Salom! Bot ishga tushdi." ) # Bot ishga tushdi.")

async def main(): await dp.start_polling(bot)

if name == "main": asyncio.run(main())
