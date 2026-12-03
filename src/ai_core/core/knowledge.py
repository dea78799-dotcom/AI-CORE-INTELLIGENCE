"""A small in-memory knowledge store for local prototypes."""

from dataclasses import dataclass


@dataclass(frozen=True)
class KnowledgeItem:
    """One text item stored by the prototype knowledge store."""

    identifier: str
    text: str


class InMemoryKnowledgeStore:
    """Store and search short text items in process memory.

    Data is lost when the process stops. Use a persistent database for production.
    """

    def __init__(self) -> None:
        self._items: dict[str, KnowledgeItem] = {}

    def add(self, identifier: str, text: str) -> KnowledgeItem:
        key = identifier.strip()
        body = text.strip()
        if not key:
            raise ValueError("identifier must not be empty")
        if not body:
            raise ValueError("text must not be empty")

        item = KnowledgeItem(identifier=key, text=body)
        self._items[key] = item
        return item

    def search(self, query: str, limit: int = 5) -> list[KnowledgeItem]:
        terms = {term.casefold() for term in query.split() if term.strip()}
        if not terms or limit <= 0:
            return []

        matches = []
        for item in self._items.values():
            haystack = item.text.casefold()
            score = sum(term in haystack for term in terms)
            if score:
                matches.append((score, item))

        matches.sort(key=lambda result: (-result[0], result[1].identifier))
        return [item for _, item in matches[:limit]]
