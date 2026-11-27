from datetime import date
from typing import Literal


Size = Literal["small", "big"]


def order(size: Size) -> date:
    raise NotImplementedError()
