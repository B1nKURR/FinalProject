import telebot
import db
import facts
import tips

API = "8028929927:AAHtwzyyExzaId4z9W_Xz33aWb-KtnITZM4"

bot = telebot.TeleBot("8028929927:AAHtwzyyExzaId4z9W_Xz33aWb-KtnITZM4")


@bot.message_handler(commands=['hello'])
def hello(message):
    bot.reply_to(message, "Привет! 🌿 Я экобот!")

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message,
    "/hello\n/help\n/info\n/tips\n/add\n/week\n/today\n/stats\n/fact")

@bot.message_handler(commands=['info'])
def info(message):
    bot.reply_to(message, "Этот бот помогает сохранять природу 🌎")

@bot.message_handler(commands=['tips'])
def show_tips(message):
    all_tips = tips.get_tips()
    text = "\n".join(all_tips)
    bot.reply_to(message, text)

@bot.message_handler(commands=['fact'])
def fact_cmd(message):
    bot.reply_to(message, facts.get_fact())

@bot.message_handler(commands=['add'])
def add_cmd(message):
    msg = bot.send_message(message.chat.id, "Напиши, что хорошего ты сделал 🌱")
    bot.register_next_step_handler(msg, save_action)

def save_action(message):
    db.add_action(message.from_user.id, message.text)
    bot.send_message(message.chat.id, "Записал! 👍")

@bot.message_handler(commands=['today'])
def today_cmd(message):
    actions = db.get_today(message.from_user.id)
    if not actions:
        bot.reply_to(message, "Сегодня пока ничего 🌤️")
        return
    text = "Сегодня ты сделал:\n" + "\n".join([a[0] for a in actions])
    bot.reply_to(message, text)

@bot.message_handler(commands=['week'])
def week_cmd(message):
    actions = db.get_week(message.from_user.id)
    if not actions:
        bot.reply_to(message, "За неделю нет записей 🌧️")
        return
    text = "За неделю:\n" + "\n".join([f"{a[1]} — {a[0]}" for a in actions])
    bot.reply_to(message, text)

@bot.message_handler(commands=['stats'])
def stats_cmd(message):
    count = db.get_stats(message.from_user.id)
    bot.reply_to(message, f"Ты сделал {count} полезных действий! 💚")

bot.polling()