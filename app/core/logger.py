from loguru import logger

# 1. Configuration (Logger Sink)
logger.add("logs/file_service.log", rotation="1 week", level="INFO")

# 2. Action (Write a Log Message)
logger.info("The application log file is now being created and written to.")