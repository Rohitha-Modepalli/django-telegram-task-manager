import json
import requests
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from .models import Task

USER_STATE = {}  # user_id → task_id


def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{settings.BOT_TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": chat_id,
        "text": text
    })


@csrf_exempt
def telegram_webhook(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request"}, status=405)

    try:
        data = json.loads(request.body.decode("utf-8"))
    except Exception:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    # Button click
    if "callback_query" in data:
        callback = data["callback_query"]
        callback_data = callback.get("data")

        if not callback_data:
            return JsonResponse({"ok": True})

        action, task_id = callback_data.split("_")
        task = Task.objects.get(id=int(task_id))

        if action == "accept":
            task.status = "accepted"
            task.save()
            send_message(callback["from"]["id"], "✅ Task accepted")

        elif action == "comment":
            USER_STATE[callback["from"]["id"]] = task.id
            send_message(callback["from"]["id"], "💬 Send your comment")

    # Comment message
    elif "message" in data:
        user_id = data["message"]["from"]["id"]
        comment = data["message"].get("text")

        if user_id in USER_STATE and comment:
            task_id = USER_STATE[user_id]
            task = Task.objects.get(id=task_id)
            task.comment = comment
            task.save()
            del USER_STATE[user_id]
            send_message(user_id, "✅ Comment saved")

    return JsonResponse({"ok": True})
