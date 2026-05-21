import telebot 
from currency_converter import CurrencyConverter
from telebot import types

bot = telebot.TeleBot('8870294074:AAF5BoNbt2vsSqwIy-PIdRBBVYzg3-gSHLI')
currency = CurrencyConverter()
amount = 0 


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, "Witamy w bocie konwertującym waluty!" + "\n" + "Aby rozpocząć, wpisz kwotę, którą chcesz przeliczyć:")
    bot.register_next_step_handler(message, suma)



def suma(message):
    global amount
    try:
        amount = int(message.text.strip())
    except ValueError:
        bot.send_message(message.chat.id, "Proszę wpisać poprawną kwotę (liczbę całkowitą). Spróbuj ponownie:")
        bot.register_next_step_handler(message, suma)
        return
    
if amount > 0:
     markup = types.InlineKeyboardMarkup(row_width=2)
     button1 = types.InlineKeyboardButton("USD/EUR", callback_data="usd/eur")
     button2 = types.InlineKeyboardButton("EUR/USD", callback_data="eur/usd")
     button3 = types.InlineKeyboardButton("USD/PLN", callback_data="usd/pln")
     button4 = types.InlineKeyboardButton("PLN/USD", callback_data="pln/usd")
     button5 = types.InlineKeyboardButton("EUR/PLN", callback_data="eur/pln")
     button6 = types.InlineKeyboardButton("PLN/EUR", callback_data="pln/eur")
     button7 = types.InlineKeyboardButton("Inna para walut", callback_data="else")
     markup.add(button1, button2, button3, button4, button5, button6, button7)
     bot.send_message(message.chat.id, "Wybierz parę walut do konwersji:", reply_markup=markup)
else:
     bot.send_message(message.chat.id, "Kwota musi być większa od zera. Spróbuj ponownie:")
     bot.register_next_step_handler(message, suma)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    bot.send_message(call.message.chat.id, "Kliknąłeś: " + call.data)


bot.polling(none_stop=True) 



