from datetime import datetime
from pathlib import Path


def capture_screenshot(driver, name: str) -> Path:
    directory = Path(__file__).resolve().parents[1] / "screenshots"
    directory.mkdir(exist_ok=True)
    path = directory / f"{datetime.now():%Y%m%d_%H%M%S}_{name}.png"
    driver.save_screenshot(str(path))
    return path
