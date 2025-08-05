from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext
import json
import os

DB_FILE = 'db.json'
BOT_TOKEN = '8433695892:AAE87RChq9tDcbckHTmfq9qk2hGOH3wEHos'

# Load or create database
if os.path.exists(DB_FILE):
    with open(DB_FILE, 'r') as f:
        users = json.load(f)
else:
    users = {}

def save_db():
    with open(DB_FILE, 'w') as f:
        json.dump(users, f)

def start(update: Update, context: CallbackContext):
    user = update.effective_user
    ref = context.args[0] if context.args else None
    user_id = str(user.id)

    if user_id not in users:
        users[user_id] = {"ref_by": ref, "referrals": [], "balance": 0}
        if ref and ref in users:
            users[ref]["referrals"].append(user_id)
            users[ref]["balance"] += 1
        save_db()

    referral_link = f"https://t.me/{context.bot.username}?start={user_id}"
    update.message.reply_text(f"👋 হাই {user.first_name}!\nআপনার রেফারেল লিংক:\n{referral_link}")

def balance(update: Update, context: CallbackContext):
    user_id = str(update.effective_user.id)
    balance = users.get(user_id, {}).get("balance", 0)
    update.message.reply_text(f"💰 আপনার ব্যালেন্স: {balance}")

def referrals(update: Update, context: CallbackContext):
    user_id = str(update.effective_user.id)
    refs = users.get(user_id, {}).get("referrals", [])
    update.message.reply_text(f"👥 আপনি এখন পর্যন্ত {len(refs)} জনকে ইনভাইট করেছেন।")

updater = Updater(BOT_TOKEN)
dp = updater.dispatcher

dp.add_handler(CommandHandler("start", start))
dp.add_handler(CommandHandler("balance", balance))
dp.add_handler(CommandHandler("referrals", referrals))

updater.start_polling()
updater.idle()
