from enum import Enum


class TokenType(Enum):
    STRING = 0
    INTEGER = 1
    COLON = 2
    DASH = 3
    COMMA = 4
    EOF = 5


class Token:
    def __init__(self, type: TokenType, text: str) -> None:
        self.type: TokenType = type
        self.text: str = text

    def __repr__(self) -> str:
        return f"Token({self.type.name}, {self.text!r})"
