import time
from tenacity import RetryError


def retry_llm_call(func, *args, attempts: int = 3, base_delay: int = 2, **kwargs):
    """Simple retry helper for LLM calls.

    Tries `attempts` times with exponential backoff. If all attempts fail,
    returns None so callers can fall back safely instead of raising.
    """
    delay = base_delay
    last_exc = None
    for _ in range(attempts):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            last_exc = e
            time.sleep(delay)
            delay *= 2
    # All attempts failed — return None to signal failure to caller
    return None