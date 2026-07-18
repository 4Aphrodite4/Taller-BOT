from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters
)

from config import TOKEN

from handlers.start import start
from handlers.text import texto
from handlers.audio import audio


def main():

    app = ApplicationBuilder().token(TOKEN).build()

    # Comandos
    app.add_handler(
        CommandHandler("start", start)
    )

    # Mensajes de texto
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            texto
        )
    )

    # Mensajes de audio
    app.add_handler(
        MessageHandler(
            filters.VOICE,
            audio
        )
    )

    print("🤖 Franklin iniciado correctamente...")

    app.run_polling()


if __name__ == "__main__":
    main()