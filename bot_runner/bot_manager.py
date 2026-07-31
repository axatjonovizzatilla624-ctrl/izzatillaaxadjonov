"""Bot manager"""
import logging

logger = logging.getLogger(__name__)

class BotManager:
    def __init__(self):
        self.running_bots = {}
        self.running_count = 0
    
    async def start_all_from_db(self):
        logger.info("🤖 Bot manager initialized")

bot_manager = BotManager()

