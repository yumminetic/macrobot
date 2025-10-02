import os
from dotenv import load_dotenv
load_dotenv()
def _parse_ids(val: str):
    if not val: return set()
    return {int(x.strip()) for x in val.split(",") if x.strip().isdigit()}
CFG = {
    "TELEGRAM_BOT_TOKEN": os.environ.get("TELEGRAM_BOT_TOKEN"),
    "FRED_API_KEY": os.environ.get("FRED_API_KEY"),
    "DATABASE_URL": os.environ.get("DATABASE_URL", "sqlite:///macrobot.db"),
    "TZ": os.environ.get("TZ", "Asia/Singapore"),
    "ALLOWED_USER_IDS": _parse_ids(os.environ.get("ALLOWED_USER_IDS","")),
}
