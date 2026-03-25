import os
from pathlib import Path

import pymysql
from dotenv import load_dotenv

# Load local environment variables from the project root.
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# ---------------------------------------
# Database Configuration
# ---------------------------------------

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "movemate_db"),
    "cursorclass": pymysql.cursors.DictCursor
}
