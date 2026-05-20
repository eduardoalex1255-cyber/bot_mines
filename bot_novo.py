import telebot

TOKEN = "8696750780:AAE64tAO5ekvFJKvr_zWB9qHXCSCJfOyw20"
CANAL_ID = "-1003945865350" # Exemplo: @SniperMinesVIP

bot = telebot.TeleBot(TOKEN)

try:
    bot.send_message(CANAL_ID, "Bot a funcionar!")
    print("Sucesso! Mensagem enviada.")
except Exception as e:
    print(f"Erro: {e}")