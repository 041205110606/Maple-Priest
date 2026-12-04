import logging

from .core.bot import MaplePriestBot
from .core.config import load_config


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    config = load_config()
    bot = MaplePriestBot(config)
    bot.run(config.discord_token, log_handler=None)


if __name__ == "__main__":
    main()
