from pathlib import Path
import os

import yaml
from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")


def load_config() -> dict:
    with (ROOT_DIR / "config" / "config.yaml").open(encoding="utf-8") as config_file:
        config = yaml.safe_load(config_file)
    config["browser"] = os.getenv("ROKOMARI_BROWSER", config["browser"])
    config["headless"] = os.getenv("ROKOMARI_HEADLESS", str(config["headless"])).lower() == "true"
    config["environment"] = os.getenv("ROKOMARI_ENVIRONMENT", config["environment"])
    return config


def get_credential(name: str) -> str:
    return os.getenv(name, "")
