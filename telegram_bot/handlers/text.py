from telegram import Update
from telegram.ext import ContextTypes

from services.inventory_service import buscar_producto


async def texto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    consulta = update.message.text

    resultado = buscar_producto(consulta)

    await update.message.reply_text(
        f"📦 Resultado:\n{resultado}"
    )