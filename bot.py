import uuid
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from config import BOT_TOKEN, DEFAULT_INBOUND_ID, SUB_URL_BASE
from services.xui_api import XUIApi

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)
xui = XUIApi()
xui.login()

@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    await msg.answer("Привет! Я бот для выдачи VPN-доступа.\n\n"
                     "Чтобы получить ключ, напиши /getkey")

@dp.message_handler(commands=['getkey'])
async def get_key(msg: types.Message):
    email = f"user_{msg.from_user.id}"
    uuid_str = str(uuid.uuid4())
    sub_id = uuid.uuid4().hex[:16]

    res = xui.add_client(DEFAULT_INBOUND_ID, email, uuid_str, sub_id)
    if res.get("success"):
        link = f"{SUB_URL_BASE}{sub_id}"
        text = f"✅ Ваш VPN доступ готов!\n\n" \
               f"Ссылка на подписку:\n`{link}`\n\n" \
               f"📱 Установите Outline:\n" \
               f"iOS: streisand\n" \
               f"Android: [Play Market](https://play.google.com/store/apps/details?id=org.outline.android.client)\n" \
               f"Дополнительно: [APK](https://s3.amazonaws.com/outline-releases/client/android/stable/Outline-Client.apk)"
        await msg.answer(text, parse_mode="Markdown")
    else:
        await msg.answer("Ошибка при генерации ключа. Попробуйте позже.")

if __name__ == '__main__':
    executor.start_polling(dp)