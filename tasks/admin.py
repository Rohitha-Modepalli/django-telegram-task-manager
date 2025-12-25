from django.contrib import admin
from .models import Task
from .telegram import send_task_to_telegram


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        send_task_to_telegram(obj)
