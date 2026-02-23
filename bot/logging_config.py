import logging
from pathlib import Path
from logging import FileHandler, StreamHandler, Formatter

LOG_DIR = "logs"
LOG_FILE = "bot.log"

Path(LOG_DIR).mkdir(exist_ok=True)

root_logger = logging.getLogger()
root_logger.setLevel(logging.INFO)

file_handler = FileHandler(f"{LOG_DIR}/{LOG_FILE}")
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(Formatter("%(asctime)s | %(name)s | %(levelname)s | %(message)s"))

stream_handler = StreamHandler()
stream_handler.setLevel(logging.INFO)
stream_handler.setFormatter(Formatter("%(asctime)s | %(name)s | %(levelname)s | %(message)s"))

root_logger.addHandler(file_handler)
root_logger.addHandler(stream_handler)