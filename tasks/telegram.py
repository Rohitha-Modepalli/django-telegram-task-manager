import requests
from django.conf import settings

def send_task_to_telegram(task):
    url = f"https://api.telegram.org/bot{settings.BOT_TOKEN}/sendMessage"


    payload = {
        "chat_id": settings.TELEGRAM_CHAT_ID,
        "text": f"📌 New Task\n\n{task.title}\n{task.description}",
        "reply_markup": {
            "inline_keyboard": [
                [
                    {"text": "✅ Accept", "callback_data": f"accept_{task.id}"},
                    {"text": "💬 Comment", "callback_data": f"comment_{task.id}"}
                ]
            ]
        }
    }

    requests.post(url, json=payload)
