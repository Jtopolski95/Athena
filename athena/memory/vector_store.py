from typing import List


class VectorStore:
    def __init__(self) -> None:
        self._store: List[str] = []

    def add(self, text: str) -> None:
        self._store.append(text)

    def query(self, text: str) -> list[str]:
        _ = text
        return self._store[:5]

