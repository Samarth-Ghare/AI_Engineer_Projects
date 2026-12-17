import logging
from pathlib import Path

#Create a Log Directory
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
  level = logging.INFO,   #Configure logging
  format = "%(asctime)s - %(levelname)s - %(name)s - %(message)s",  #Log format
  handlers=[
    logging.FileHandler(LOG_DIR / "application.log", encoding="utf-8"),    #saves logs in a file.
    logging.StreamHandler()  #displays logs in the terminal.
  ]
)

def get_logger(name: str) -> logging.Logger:
  return logging.getLogger(name)