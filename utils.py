import logging
from typing import List

def setup_logging(log_file: str = "debate_log.txt"):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    return logging.getLogger()

def log_message(logger, message: str):
    logger.info(message)
    print(message)  # Also print to console

def validate_turn(current_round: int, agent: str) -> bool:
    if agent == "A" and current_round % 2 != 1:
        return False
    if agent == "B" and current_round % 2 != 0:
        return False
    return True

def check_no_repeat(arguments: List[str], new_arg: str) -> bool:
    # Simple check: if new_arg is too similar to any previous
    for arg in arguments:
        if new_arg.lower() in arg.lower() or arg.lower() in new_arg.lower():
            return False
    return True

def validate_coherence(arguments: List[str]) -> bool:
    # Placeholder for coherence check, could use LLM
    return len(arguments) <= 8  # Basic check
