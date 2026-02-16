from typing import TypedDict, Optional


class Book(TypedDict):
    id: int
    title: Optional[str]
    description: Optional[str]
    pageCount: int
    excerpt: Optional[str]
    publishDate: str