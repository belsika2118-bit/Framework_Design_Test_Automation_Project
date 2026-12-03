import configparser
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
APP_FILE = ROOT_DIR / "app" / "index.html"

config = configparser.ConfigParser()
config.read(ROOT_DIR / "config" / "config.ini")

BASE_URL = config.get("DEFAULT", "base_url").format(app_url=APP_FILE.as_uri())
BROWSER = config.get("DEFAULT", "browser")
USERNAME = config.get("DEFAULT", "username")
PASSWORD = config.get("DEFAULT", "password")

IMPLICIT_WAIT = 10

EXPLICIT_WAIT = 15