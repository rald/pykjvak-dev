from enum import Enum
from token import TokenType, Token


class LexerState(Enum):
    DEFAULT = 0
    STRING = 1
    INTEGER = 2


class Lexer:

    @staticmethod
    def lex(code: str) -> list[Token]:
        state: LexerState = LexerState.DEFAULT
        n: int = len(code)
        i: int = 0
        text: str = ""
        tokens: list[Token] = []

        def flush_token() -> None:
            nonlocal state, text
            if state == LexerState.STRING:
            	tokens.append(Token(TokenType.STRING, text.strip()))
            elif state == LexerState.INTEGER:
                tokens.append(Token(TokenType.INTEGER, text))
            text = ""
            state = LexerState.DEFAULT

        while i < n:
            c: str = code[i]

            if state == LexerState.DEFAULT:
                if c.isalpha():
                    state = LexerState.STRING
                    text = c
                elif c.isdigit():
                    state = LexerState.INTEGER
                    text = c
                elif c == ":":
                    tokens.append(Token(TokenType.COLON, c))
                elif c == "-":
                    tokens.append(Token(TokenType.DASH, c))
                elif c == ",":
                    tokens.append(Token(TokenType.COMMA, c))
            elif state == LexerState.STRING:
                if c.isalpha() or c.isspace():
                    text += c
                else:
                    flush_token()
                    i -= 1
            elif state == LexerState.INTEGER:
                if c.isdigit():
                    text += c
                else:
                    flush_token()
                    i -= 1

            i += 1

        flush_token()
        tokens.append(Token(TokenType.EOF, ""))
        return tokens
