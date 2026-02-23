from pathlib import Path
from changepulse.checker import check_once
from changepulse.config import load_config

BASE_DIR = Path(__file__).resolve().parent.parent  # folder ChangePulse/
STATE_PATH = BASE_DIR / "state.json"
CONFIG_PATH = BASE_DIR / "config.json"

def main() -> None:
    cfg = load_config(str(CONFIG_PATH))
    url = cfg.get("url", "")

    if not isinstance(url, str) or not url.strip():
        print("ERROR: Missing 'url' in config.json")
        print("TIP: copy config.example.json -> config.json and edit the URL")
        return

    check_once(url.strip(), str(STATE_PATH))