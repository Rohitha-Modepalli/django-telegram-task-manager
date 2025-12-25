# Django Telegram Task Management Bot

## Project Overview
This project is a Django backend application integrated with the Telegram Bot API.
It sends task notifications to Telegram and allows users to accept tasks or add comments directly from Telegram.
All actions update the Django database in real time using webhooks.

## Objective
To demonstrate two-way communication between Django and Telegram without using a frontend UI.

## Features
- Create tasks in Django Admin
- Send task details to Telegram
- Accept tasks directly from Telegram
- Add comments from Telegram
- Real-time database updates using Telegram Webhooks

## Tech Stack
- Backend: Django (Python)
- Database: SQLite
- Telegram: Telegram Bot API
- Tools: Ngrok (for webhook testing)

## Project Flow
1. Task is created in Django
2. Task details are sent to Telegram with inline buttons
3. User clicks Accept or Comment
4. Telegram sends callback data to Django webhook
5. Django processes the request and updates the database

## Telegram Bot Setup
1. Open Telegram and search for @BotFather
2. Create a new bot using /newbot
3. Copy the Bot Token
4. Get Chat ID using the getUpdates API
5. Set webhook using the ngrok public URL

## How to Run the Project
1. Download or copy the project folder to your system
2. Navigate to the project directory
3. Install dependencies  
   `pip install -r requirements.txt`
4. Run migrations (required for first-time setup)  
   `python manage.py migrate`
5. Start the Django server  
   `python manage.py runserver`
6. Start ngrok in a separate terminal and configure the Telegram webhook URL


## Screenshots
Screenshots of Telegram task creation, accept action, and comment submission are included in the submission.
