# ~/msc/YukkiMusic/misc.py

import logging
import socket
import time # <--- Biarkan ini jika 'time' masih digunakan di fungsi lain di misc.py

import heroku3
from pyrogram import filters # Biarkan ini jika 'filters' masih digunakan di tempat lain di misc.py

import config
# --- PERUBAHAN PENTING DI SINI ---
from YukkiMusic import SUDOERS # <--- TAMBAHKAN BARIS INI! (Impor dari __init__.py)
# --- AKHIR PERUBAHAN ---

from YukkiMusic.utils.database.mongodatabase import get_sudoers, add_sudo, remove_sudo # Import SQLite functions

# --- HAPUS BARIS INI (yang dikomentari atau tidak) ---
# SUDOERS = filters.user()
# --- AKHIR HAPUS ---


HAPP = None
# --- HAPUS BARIS INI ---
# _boot_ = time.time() # <--- HAPUS BARIS INI!
# --- AKHIR HAPUS ---
logger = logging.getLogger(__name__)


def is_heroku():
    # This function remains unchanged as it checks the environment
    return "heroku" in socket.getfqdn()


XCB = [
    "/",
    "@",
    ".",
    "com",
    ":",
    "git",
    "heroku",
    "push",
    str(config.HEROKU_API_KEY),
    "https",
    str(config.HEROKU_APP_NAME),
    "HEAD",
    "main",
]


def dbb():
    global db
    db = {}
    logger.info(f"Database Initialization Placeholder Executed (SQLite handled by core/sqlite.py).")


async def sudo():
    # Load sudoers from config.OWNER_ID and then from the database

    # Always add OWNER_ID from config to SUDOERS filter and database
    for user_id in config.OWNER_ID:
        SUDOERS.add(user_id) # Ini akan menggunakan SUDOERS yang diimpor dari __init__.py
        # Add to SQLite database if not already present
        # The add_sudo function handles the upsert logic
        await add_sudo(user_id)

    # Fetch all sudoers from the SQLite database
    db_sudoers = await get_sudoers()

    # Add all database sudoers to the SUDOERS filter
    for x in db_sudoers:
        SUDOERS.add(x)

    logger.info("Sudoers Loaded.")


def heroku():
    global HAPP
    if is_heroku():
        if config.HEROKU_API_KEY and config.HEROKU_APP_NAME:
            try:
                Heroku = heroku3.from_key(config.HEROKU_API_KEY)
                HAPP = Heroku.app(config.HEROKU_APP_NAME)
                logger.info(f"Heroku App Configured")
            except Exception as e:
                logger.warning(
                    f"Please make sure your Heroku API Key and Your App name are configured correctly in the heroku. Error: {e}"
                )
