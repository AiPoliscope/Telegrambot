import os
import requests

TOKEN = os.getenv("7968523831:AAGurWGSbE9T4_Y0r8OldJJpNQE1dF3Vqck")
CHAT_ID = os.getenv("441488083")

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

send("🚀 البوت اشتغل بنجاح!")
