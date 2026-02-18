from pydantic import BaseModel, Field, RootModel, ConfigDict
from typing import Optional, List
from datetime import datetime


class Book(BaseModel):
    model_config = ConfigDict(extra="forbid") # If the API response returns an extra field that isn't defined in the model, throw an error.

    id: int = Field(..., ge=1)          # id: int → must be an integer, Field(...) → required field, ge=1 → greater than or equal to 1, Cannot be null or a string or 0 or negative
    title: Optional[str] = None         # It could be str or none. If none is available, the default will be None
    description: Optional[str] = None   # It could be str or none. If none is available, the default will be None
    pageCount: int = Field(..., ge=0)   # id: int → must be an integer, Field(...) → required field, ge=0 → greater than or equal to 0, Cannot be null or a string or negative
    excerpt: Optional[str] = None       # It could be str or none. If none is available, the default will be None
    publishDate: datetime               #


class BookList(RootModel[List[Book]]):
    pass