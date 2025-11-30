import telebot
from config import keys, TOKEN
from extensions import ConvertionException, CryptoConverter

# подключкние к боту по токену
bot = telebot.TeleBot(TOKEN)

# обработчик приветствия (start и help)
@bot.message_handler(commands=['start', 'help'])
def help(message: telebot.types.Message):
    text = 'Чтобы начать работу введите команду бота в следующем формате: \n<имя валюты>\
<в какую валюту перевести>\
<количество переводимой валюты>\nУвидить список всех доступных валют: /values'
    bot.reply_to(message, text)

# обработчик для команды "values" (показывает список всех доступных валют)
@bot.message_handler(commands=['values'])
def values(message: telebot.types.Message):
    text = 'Доступные валюты:'
    for key in keys.keys():
        text = '\n'.join((text, key,))
    bot.reply_to(message, text)

# расшифровка сообщения от пользователя, в соответствии с шаблоном
# проверка исключений, если текст пользователя не соответствует шаблону
# вывод итогового сообщения в telegram-бот
@bot.message_handler(content_types=['text', ])
def convert(message: telebot.types.Message):
    try:
        values = message.text.split(' ')
        if len(values) != 3:
            raise ConvertionException('Слишком много параметров.')
        quote, base, amount = values
        quote = quote.lower()
        base = base.lower()
        total_base = CryptoConverter.get_price(quote, base, amount)
    except ConvertionException as e:
        bot.reply_to(message, f'Ошибка пользователя.\n{e}')
    except Exception as e:
        bot.reply_to(message, f'Не удалось обработать команду\n{e}')
    else:
        text = f'Цена {amount} {quote} в {base} - {total_base}'
        bot.send_message(message.chat.id, text)

# вызов бота
bot.polling()