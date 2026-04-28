from enum import Enum
from dataclasses import dataclass


class TokenType(Enum):
    """
    Fixed set of all supported token categories.

    Each token created later must belong to one
    of these types.
    """

    IDENTIFIER = 1
    NUMBER = 2
    STRING = 3
    OPERATOR = 4
    BRACKET = 5
    ERROR = 6


@dataclass
class Token:
    """
    Token data structure.

    type: one of the types defined in TokenType
    value: the actual string value of the token
    start: the starting index of the token in the source code
    end: the ending index of the token in the source code
    """

    type: TokenType
    value: str
    start: int
    end: int
