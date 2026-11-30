import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


class Log:

    def __init__(self):
        log_dir = Path(__file__).parent / "logs"
        log_dir.mkdir(exist_ok=True)

        self.logger = logging.getLogger("py_CLI")
        self.logger.setLevel(logging.DEBUG)

        if not self.logger.handlers:

            handler = RotatingFileHandler(
                log_dir / "application.log",
                maxBytes=5 * 1024 * 1024,
                backupCount=5,
                encoding="utf-8"
            )

            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
            )

            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            
            console = logging.StreamHandler()
            console.setFormatter(formatter)
            self.logger.addHandler(console)

    def info(self, message):
        self.logger.info(message)

    def error(self, message):
        self.logger.error(message)

    def warning(self, message):
        self.logger.warning(message)

    def debug(self, message):
        self.logger.debug(message)
    def exception(self, message):
        self.logger.exception(message)


log = Log()