from research_and_analyst.logger.logging_config import get_logger

logger = get_logger("test")

logger.info("Research started")
logger.warning("LLM response delayed")
logger.error("Research operation failed")