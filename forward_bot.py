#!/usr/bin/env python3
import telebot

BOT_TOKEN = "8372361952:AAH9e_BAtoVpj6rreP-JptT44uQ2vptaRBE"
SOURCE_CHANNEL = -1002527061282   # Channel A (use numeric ID)
TARGET_CHANNELS = [-1002288176092, -1002588956565]  # Channel B, C...

bot = telebot.TeleBot(BOT_TOKEN)

@bot.channel_post_handler(func=lambda m: True)
def forward_message(message):
    for target in TARGET_CHANNELS:
        try:
            bot.copy_message(chat_id=target, from_chat_id=SOURCE_CHANNEL, message_id=message.message_id)
            print(f"Forwarded to {target}")
        except Exception as e:
            print(f"Error sending to {target}: {e}")

print("Bot running...")
bot.polling()
