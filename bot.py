import telebot
import math

BOT_TOKEN = "8474372360:AAEhZRJvbA2lWNwmZcSfYCq2F1g-nBPXDsI"

# настройки стоимости
MIN_PRICE = 80
PRICE_PER_KM = 12
PRICE_PER_MIN = 6
COMMISSION = 0.22  # 22% комиссия
GAS_PRICE = 20
KM_PER_28L = 200
COST_PER_KM = (28 * GAS_PRICE) / KM_PER_28L

bot = telebot.TeleBot(BOT_TOKEN)

def predict_price(distance_km, time_min):
    raw_price = max(MIN_PRICE, distance_km * PRICE_PER_KM + time_min * PRICE_PER_MIN)
    final_price = raw_price * (1 - COMMISSION)
    return final_price

def is_profitable(distance_km, time_min):
    profit = predict_price(distance_km, time_min)
    expenses = distance_km * COST_PER_KM
    return profit - expenses

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 
                     "Отправь данные в формате:\n\n"
                     "`км время(мин)`\n\nПример: `7.5 14`", 
                     parse_mode="Markdown")

@bot.message_handler(func=lambda m: True)
def analyze(message):
    try:
        km, t = map(float, message.text.split())
        profit = is_profitable(km, t)
        price = predict_price(km, t)

        if profit > 0:
            bot.send_message(message.chat.id, 
                             f"💰 *Выгодно!*\nЦена: ~{price:.0f}₽\nПрофит: +{profit:.0f}₽", 
                             parse_mode="Markdown")
        else:
            bot.send_message(message.chat.id, 
                             f"❌ *Не выгодно*\nЦена: ~{price:.0f}₽\nМинус: {profit:.0f}₽", 
                             parse_mode="Markdown")
    except:
        bot.send_message(message.chat.id, "Ошибка. Формат: `км время`.")

bot.polling()
