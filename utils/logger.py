import logging
from pathlib import Path


def get_logger(name: str = "rokomari") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        log_path = Path(__file__).resolve().parents[1] / "logs" / "automation.log"
        log_path.parent.mkdir(exist_ok=True)
        handler = logging.FileHandler(log_path, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger
