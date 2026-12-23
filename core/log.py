import logging
import os
from pathlib import Path


def get_logger():
    worker = os.getenv('PYTEST_XDIST_WORKER', 'main')
    logger = logging.getLogger('toolshop')
    if not logger.handlers:
        folder = Path('logs')
        folder.mkdir(exist_ok=True)
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s %(levelname)s %(message)s')
        for handler in (logging.StreamHandler(), logging.FileHandler(folder / f'{worker}.log')):
            handler.setFormatter(formatter)
            logger.addHandler(handler)
    return logger
