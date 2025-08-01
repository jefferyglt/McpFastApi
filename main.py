import os
import json
import logging
from api.endpoint import mcp
from config.settings import settings

os.chdir('/home/McpFastApi')  # set cwd


def main():
    with open('config/logger.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
        config['handlers']['file']['filename'] = settings.LOG_FILEPATH
        config['loggers']['llmcp']['level'] = settings.LOG_LEVEL
        logging.config.dictConfig(config)

    mcp.run(
        transport=settings.TRANSPORT,
        port=settings.PORT,
    )


if __name__ == '__main__':
    main()
