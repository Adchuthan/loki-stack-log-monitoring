import logging
import time
import random


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("/app/logs/app.log"),
        logging.StreamHandler()
    ]
)


logger = logging.getLogger()


i = 1

while True:

    delay=random.uniform(0.5,2)

    if delay > 1:
        logger.warning(
            f"Request {i} SLOW completed in {delay:.2f}s"
        )
    else:
        logger.info(
            f"Request {i} completed in {delay:.2f}s"
        )

    i += 1
    time.sleep(2)
