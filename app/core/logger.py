from loguru import logger

logger.add("logs/file_service.log", rotation="1 week", level="INFO")
