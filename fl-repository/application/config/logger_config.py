import logging

def set_up_logger() -> None:
    """
    Method initializes basic application logger.
    """
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s loglevel=%(levelname)-6s logger=%(name)s %(funcName)s() L%(lineno)-4d %(message)s')
    handler.setFormatter(formatter)

    logger = logging.getLogger()
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)