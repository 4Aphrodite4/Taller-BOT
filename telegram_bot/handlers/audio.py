import tempfile

from telegram import Update
from telegram.ext import ContextTypes

from services.whisper_service import transcribir_audio
from services.inventory_service import buscar_producto


async def audio(update: Update, context: ContextTypes.DEFAULT_TYPE):

    archivo = await update.message.voice.get_file()

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".ogg"
    ) as f:

        await archivo.download_to_drive(f.name)
        ruta_audio = f.name


    texto = transcribir_audio(ruta_audio)

    resultado = buscar_producto(texto)


    await update.message.reply_text(
        f"🎤 Entendí:\n{texto}\n\n"
        f"📦 Resultado:\n{resultado}"
    )
    