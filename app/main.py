import socket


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
        (self.dom, self.tld) = name.split(".")
        self.name = (
            len(self.dom).to_bytes(1)
            + bytes(self.dom, "utf-8")
            + len(self.tld).to_bytes(1)
            + bytes(self.tld, "utf-8")
        )
        self.type = _type.to_bytes(2)
        self._class = _class.to_bytes(2)

    def to_bytes(self):
        return self.name + self.type + self._class + (0).to_bytes(1)


def main():
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_socket.bind(("127.0.0.1", 2053))

    while True:
        try:
            buf, source = udp_socket.recvfrom(512)
            header = Header(1234, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0).to_bytes()
            question = Question("codecrafters.io", 1, 1).to_bytes()
            response = header + question
            udp_socket.sendto(response, source)

        except Exception as e:
            print(f"Error receiving data: {e}")
            break


if __name__ == "__main__":
    main()
