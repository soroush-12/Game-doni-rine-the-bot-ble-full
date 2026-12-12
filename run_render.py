"""Render entrypoint: serve Flask and run Bale long-polling in one process."""
import logging
import os
import threading
import time

from waitress import serve
import app as botapp


def run_bot():
    if not botapp.TOKEN:
        logging.error("Missing BALE_BOT_TOKEN. Set it in Render Environment settings.")
        return
    botapp.bot_loop()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    threading.Thread(target=run_bot, daemon=True, name="bale-polling").start()
    logging.info("Starting Dinorine web service on port %s", port)
    serve(botapp.app, host="0.0.0.0", port=port, threads=8)
