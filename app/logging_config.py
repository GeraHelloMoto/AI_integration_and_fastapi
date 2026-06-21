import logging
import sys
from pathlib import Path 
from logging.handlers import RotatingFileHandler 

def setup_logging():
	log_dir = Path("logs")
	log_dir.mkdir(exist_ok=True)

	logger = logging.getLogger("app")
	logger.setLevel(logging.INFO)

	formatter = logging.Formatter(
		"%(asctime)s - %(levelname)s - %(name)s - %(message)s"
	)

	console_handler = logging.StreamHandler(sys.stdout)
	console_handler.setLevel(logging.DEBUG)
	console_handler.setFormatter(formatter)

	file_handler = RotatingFileHandler(
		log_dir / "app.log", maxBytes=5*1024*1024, backupCount=3
	)
	file_handler.setLevel(logging.INFO)
	file_handler.setFormatter(formatter)

	logger.addHandler(console_handler)
	logger.addHandler(file_handler)

	return logger 

logger = setup_logging()