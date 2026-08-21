import functools
from collections.abc import Callable

def audit_log(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[Audit] Executing: {func.__name__} with args={args} kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[Audit] Finished: {func.__name__} -> Result: {result}")
        return result
    return wrapper

@audit_log  # No parentheses needed!
def add(a: int, b: int) -> int:
    return a + b


def rate_limit(max_calls: int):
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if wrapper.call_count >= max_calls:
                raise PermissionError(f"Rate limit exceeded: max {max_calls} calls allowed")
            wrapper.call_count += 1
            return func(*args, **kwargs)
        wrapper.call_count = 0
        return wrapper
    return decorator

@rate_limit(max_calls=2)
def fetch_data() -> str:
    print("Fetching data from remote server...")
    return "DATA_PAYLOAD"

if __name__ == "__main__":
    print(add(1, 2))
    fetch_data()
    fetch_data()
    try:
        fetch_data()  # 3rd call triggers rate limit
    except PermissionError as e:
        print(f"Caught expected error: {e}")