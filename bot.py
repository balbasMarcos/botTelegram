from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import requests
from telegram import Update

TOKEN = "8534085153:AAGNNyUPFaunG99nagcquekmrc-397MnRk8"



async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args or []  # Si context.args es None, usamos lista vacía

    if len(args) == 0:
        await update.message.reply_text("Por favor, escribe una ciudad. Ejemplo: /weather Madrid")
        return

    ciudad = " ".join(args)
    API_KEY = "7eabbe86d89927fb822cde248545a893"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"
    resp = requests.get(url)
    print(resp.json())
    try:
        respuesta = requests.get(url)
        datos = respuesta.json()

        if datos.get("cod") != 200:
            await update.message.reply_text(f"No pude encontrar la ciudad: {ciudad}")
            return

        descripcion = datos["weather"][0]["description"]
        temp = datos["main"]["temp"]
        humedad = datos["main"]["humidity"]

        mensaje = f"Clima en {ciudad}:\nDescripción: {descripcion}\nTemperatura: {temp}°C\nHumedad: {humedad}%"
        await update.message.reply_text(mensaje)

    except Exception as e:
        await update.message.reply_text("Ocurrió un error al obtener el clima.")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("¡Hola! Soy tu bot Plus 😎")


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    match text:
        case _ if text.startswith("tiempo"):
            # Extraemos la ciudad después de la palabra "tiempo"
            ciudad = text.split()[1:]
            context.args = ciudad
            await weather(update, context)
        case _ if "hola" in text:
            await update.message.reply_text(f"pa ti mi cola chaval")
        case _:
            await update.message.reply_text(f"Me dijiste: {text}")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Comandos disponibles:\n/start\n/help\ntiempo{ciudad}")


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("Bot en marcha ✅")
    app.run_polling()


if __name__ == "__main__":
    main()
