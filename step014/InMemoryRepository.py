from collections.abc import Callable
from typing import Generic, TypeVar

T = TypeVar("T")

class InMemoryRepository(Generic[T]):
    def __init__(self) -> None:
        self._items: dict[str, T] = {}

    def add(self, key: str, item: T) -> None:
        self._items[key] = item

    def get(self, key: str) -> T | None:
        return self._items.get(key)

    def filter(self, predicate: Callable[[T], bool]) -> list[T]:
        return [item for item in self._items.values() if predicate(item)]


if __name__ == "__main__":
    repo = InMemoryRepository[str]()
    repo.add("u1", "alice")
    repo.add("u2", "bob")
    repo.add("u3", "alex")

    print(repo.get("u1"))       # 'alice'
    print(repo.get("missing"))  # None
    print(repo.filter(lambda name: name.startswith("al")))  # ['alice', 'alex']
