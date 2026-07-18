from telegram import Update
from telegram.ext import ContextTypes


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    mensaje = (
        "🤖 Franklin listo.\n\n"
        "Bienvenido al sistema de inventario del taller.\n\n"
        "Muy pronto podrás:\n"
        "🔍 Buscar repuestos\n"
        "🛠 Buscar herramientas\n"
        "🛢 Consultar lubricantes\n"
        "🎤 Consultar por audio"
    )

    await update.message.reply_text(mensaje)