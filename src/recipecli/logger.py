"""Настройка логирования проекта."""

import logging
from pathlib import Path


def setup_logging(log_file: Path, verbose: bool = False) -> logging.Logger:
    """Настраивает логирование в консоль и файл.

    Args:
        log_file: путь к файлу лога
        verbose: если True, в консоли уровень DEBUG, иначе INFO
    """
    logger = logging.getLogger("recipecli")
    logger.setLevel(logging.DEBUG)
    for old in logger.handlers[:]:
        logger.removeHandler(old)
        old.close()

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
    )
    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG if verbose else logging.INFO)
    log_file.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)

    for handler in (console, file_handler):
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger
