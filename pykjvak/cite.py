class Cite:
    def __init__(
        self,
        bname: str,
        bnum: int,
        schap: int,
        echap: int,
        svers: int,
        evers: int,
    ) -> None:
        self.bname = bname
        self.bnum = bnum
        self.schap = schap
        self.echap = echap
        self.svers = svers
        self.evers = evers

    def __repr__(self) -> str:
        return (
            f"Cite(bname={self.bname!r}, bnum={self.bnum!r}, "
            f"schap={self.schap!r}, echap={self.echap!r}, "
            f"svers={self.svers!r}, evers={self.evers!r})"
        )
