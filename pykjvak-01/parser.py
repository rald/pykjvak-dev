from token import TokenType, Token
from info import Info
from cite import Cite

class Parser:

    def __init__(self, infos: list[Info], token: list[Token]):
        self.infos: list[Info] = infos
        self.tokens: list[Token] = token
        self.cites: list[Cite] = []
        self.bname: str = ""
        self.bnum: int = 0
        self.scnum: int = 0
        self.ecnum: int = 0
        self.svnum: int = 0
        self.evnum: int = 0
        self.i: int = 0

    def get_token(self, offset: int = 0) -> Token | None:
        idx = self.i + offset
        if idx < 0 or idx >= len(self.tokens):
            return None
        return self.tokens[idx]

    def get_bnum(self, bname: str) -> int:
        target = bname.casefold()
        for info in self.infos:
            if target == info.bname.casefold() or any(target == sname.casefold() for sname in info.snames):
                return info.bnum
        return 0

    def get_bname(self, bnum: int) -> str | None:
        target = bnum
        for info in self.infos:
            if target == info.bnum:
                return info.bname
        return None

    def p0(self) -> None:
        token = self.get_token()
        if token is None:
            return

        if token.type == TokenType.STRING:
            self.bnum = self.get_bnum(self.bname)
            slef.bname = self.get_bname(self.bnum)
            self.i += 1
            self.p1()
            return

        next_token = self.get_token(1)
        if (
            token.type == TokenType.INTEGER
            and next_token is not None
            and next_token.type == TokenType.STRING
        ):
            self.bnum = self.get_bnum(f"{token.text} {next_token.text}")
            self.bname = self.get_bname(self.bnum)
            self.i += 2
            self.p1()

    def p1(self):
        token = self.get_token()
        if token is None:
            return

        if token.type == TokenType.INTEGER:
            self.scnum = int(token.text)
            self.ecnum = int(token.text)
            self.i += 1
            self.p2()

    def p2(self):
        token = self.get_token()
        if token is None:
            return

        if token.type == TokenType.COLON:
            self.i += 1
            self.p3()
            return

    def p3(self):
        token = self.get_token()
        if token is None:
            return

        if token.type == TokenType.INTEGER:
            self.svnum = int(token.text)
            self.evnum = int(token.text)
            self.i += 1
            self.cites.append(Cite(
                self.bname,
                self.bnum,
                self.scnum,
                self.ecnum,
                self.svnum,
                self.evnum
            ))
            return

    def parse(self):
        self.p0()

        return self.cites
