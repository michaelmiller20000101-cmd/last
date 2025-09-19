from telethon import TelegramClient, events
from telethon.sessions import StringSession
import os

API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
SESSION = os.environ.get("SESSION")

client = TelegramClient(StringSession(SESSION), API_ID, API_HASH)

# Список, чтобы не отвечать дважды одному пользователю
replied_users = set()

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    sender = await event.get_sender()
    user_id = sender.id

    if user_id not in replied_users:
        await client.send_message(
            user_id,
            "yo 😉 I share binary signals\n\n"
            
            "and i can show you how to grow your account fast, even in an hour 🚀\n\n"
            
            "curious to check it out?"
        )
        replied_users.add(user_id)

print("✅ Userbot запущен...")
client.start()
client.run_until_disconnected()
