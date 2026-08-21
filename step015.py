from collections.abc import Callable


def transform_and_format(
    items: list[int],
    transform: Callable[[int], str],
    prefix: str | None = None,
) -> list[str]:
    tag = f"{prefix.upper()}: " if prefix is not None else ""
    return [f"{tag}{transform(item)}" for item in items]



print(transform_and_format([1,2,3,4], lambda x: str(x)))
print(transform_and_format([1,2,3,4], lambda x: str(x), "prefix"))