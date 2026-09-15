# Python Learning Progress

Current Status: Project 1 (Ready to Start)

## Phase 1 — Core Syntax & Types
- [x] 1. Variables, dynamic typing, basic types, type hints basics
- [x] 2. Strings, f-strings, common string methods
- [x] 3. Collections: list, tuple, dict, set — and their core methods
- [x] 4. Control flow syntax differences (`if/elif/else`, `for`/`while`, `range`, unpacking)
- [x] 5. Functions: default args, `*args`/`**kwargs`, mutable default argument trap

## Phase 2 — Python-Specific Paradigms
- [x] 6. Comprehensions (list/dict/set) as the Pythonic alternative to LINQ-style loops
- [x] 7. Iterators and generators (`yield`)
- [x] 8. Modules, packages, imports, `__name__ == "__main__"`

## Phase 3 — OOP the Python Way
- [x] 9. Classes, `__init__`, instance vs class attributes
- [x] 10. Dunder methods (`__repr__`, `__eq__`, `__len__`, etc.)
- [x] 11. Inheritance, `super()`, duck typing vs interfaces
- [x] 12. `typing.Protocol` / ABCs as the closest equivalent to C# interfaces
- [x] 13. Dataclasses

## Phase 4 — Modern Typing & Data Validation
- [x] 14. Type hints in depth (`Optional`, `Union`, generics, `TypeVar`)
- [x] 15. `mypy`/`pyright` static checking
- [x] 16. `Pydantic v2` basics for structured data validation

## Phase 5 — Error Handling & Context Management
- [x] 17. Exceptions: `try/except/else/finally`, custom exception classes
- [x] 18. Context managers (`with`, `contextlib`)
- [x] 19. Decorators

## Phase 6 — Concurrency
- [x] 20. `asyncio` fundamentals vs `async/await` in C# (event loop model)
- [x] 21. Threading vs multiprocessing vs asyncio, and where the GIL matters

## Phase 7 — Tooling & Ecosystem
- [x] 22. `uv` for environment and dependency management
- [x] 23. `pytest` basics (fixtures, parametrize)
- [x] 24. Project structure conventions (`pyproject.toml`, src layout)

## Phase 8 — Practice Projects (Easy to Hard)
- [ ] **Project 1 (Easy):** **Structured Log & Metrics Analyzer CLI**
  - *Focus:* File I/O, regex, streaming line generators (`yield`), dataclasses/Pydantic, statistics aggregation, `pyproject.toml` CLI entrypoint.
- [ ] **Project 2 (Easy-Medium):** **Concurrent API Data Scraper & Validator**
  - *Focus:* `asyncio`, `httpx`, `Pydantic v2` model validation, custom retry decorator with exponential backoff, JSON/CSV exports.
- [ ] **Project 3 (Medium):** **In-Memory Cache & Key-Value Engine with TTL & Persistence**
  - *Focus:* Custom dunder methods (`__getitem__`, `__setitem__`, `__len__`, `__contains__`), context managers for atomic transactions (`with db.transaction():`), memoization decorators (`@cache_ttl`), disk snapshots.
- [ ] **Project 4 (Medium-Hard):** **High-Throughput Parallel Data Pipeline (ETL)**
  - *Focus:* `ProcessPoolExecutor`, batch streaming generators, `typing.Protocol` transformation pipeline stages, CPU-bound matrix/numeric batch operations (bridge to data/AI workloads).
- [ ] **Project 5 (Hard):** **Async Distributed Task Worker Queue & Job Scheduler**
  - *Focus:* `asyncio.TaskGroup`, structured concurrency, background worker loops, graceful shutdown signals, retry policies, comprehensive `pytest` test suite with fixtures and parametrized edge cases.
