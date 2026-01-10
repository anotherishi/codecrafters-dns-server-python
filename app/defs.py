class Header:
    def __init__(
        self,
        ID,
        QR,
        OPCODE,
        AA,
        TC,
        RD,
        RA,
        Z,
        RCODE,
        QDCOUNT,
        ANCOUNT,
        NSCOUNT,
        ARCOUNT,
    ):
        self.word_0 = ID.to_bytes(2, "big")
        self.word_1 = (
            (
                (((((QR << 4 | OPCODE) << 1 | AA) << 1 | TC) << 1 | RD) << 1 | RA) << 3
                | Z
            )
            << 4
            | RCODE
        ).to_bytes(2, "big")
        self.word_2 = QDCOUNT.to_bytes(2, "big")
        self.word_3 = ANCOUNT.to_bytes(2, "big")
        self.word_4 = NSCOUNT.to_bytes(2, "big")
        self.word_5 = ARCOUNT.to_bytes(2, "big")

    def to_bytes(self):
        return b"".join(
            [
                self.word_0,
                self.word_1,
                self.word_2,
                self.word_3,
                self.word_4,
                self.word_5,
            ]
        )


class Question:
    def __init__(self, name, _type, _class):
        self.name = b''
        for i in name.split("."):
            self.name += (len(i).to_bytes(1) + bytes(i, "utf-8"))
        self.name += (0).to_bytes(1)
        self.type = _type.to_bytes(2)
        self._class = _class.to_bytes(2)

    def to_bytes(self):
        return self.name + self.type + self._class

class Question2:
    def __init__(self, name, _type, _class):
        self.name = name + (0).to_bytes(1)
        self.type = _type.to_bytes(2)
        self._class = _class.to_bytes(2)

    def to_bytes(self):
        return self.name + self.type + self._class



class Answer:
    def __init__(self, ttl, _len, ip):
        self.ttl = ttl.to_bytes(4)
        self.len = _len.to_bytes(2)
        self.data = b"".join(int(i).to_bytes(1) for i in ip.split("."))

    def to_bytes(self):
        return self.ttl + self.len + self.data
