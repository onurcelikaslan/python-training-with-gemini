from contextlib import contextmanager
class DatabaseTransaction:
    def __init__(self, connection_name: str):
        self.connection_name = connection_name
    
    def __enter__(self):
        print(f"[DB: {self.connection_name} Transaction BEGIN]")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        if exc_type is not None:
            print(f"[DB: {self.connection_name}] Transaction ROLLBACK due to: {exc_val}")
        else:
            print(f"[DB: {self.connection_name}] Transaction COMMIT")
        return False

@contextmanager
def measure_memory_delta():
    mock_memory: list[str] = []
    print("Starting memory allocation tracking")
    try:
        yield mock_memory
    finally:
        print("Stopping memory allocation tracking")

# Test both:

# Run a successful block with DatabaseTransaction.
with DatabaseTransaction("MyDatabase") as transaction:
    print("Executing database operations")

# Run a failing block with DatabaseTransaction inside a try/except to verify ROLLBACK prints and the error still bubbles up.
try:
    with DatabaseTransaction("MyDatabase") as transaction:
        print("Executing database operations")
        raise ValueError("Something went wrong")
except ValueError as e:
    print(f"Caught error outside with: {e}")

