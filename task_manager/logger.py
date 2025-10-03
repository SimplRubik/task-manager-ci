import logging

logger = logging.getLogger('task_manager')
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

file_handler = logging.FileHandler('task_manager.log')
file_handler.setLevel(logging.DEBUG)

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)

logger.debug('DEBUG сообщение')
logger.info('INFO сообщение')
logger.warning('WARNING сообщение')
logger.error('ERROR сообщение')
logger.critical('CRITICAL сообщение')
