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
        self.ID = bin(ID)[2:].zfill(16)
        self.QR = bin(QR)[2:].zfill(1)
        self.OPCODE = bin(OPCODE)[2:].zfill(4)
        self.AA = bin(AA)[2:].zfill(1)
        self.TC = bin(TC)[2:].zfill(1)
        self.RD = bin(RD)[2:].zfill(1)
        self.RA = bin(RA)[2:].zfill(1)
        self.Z = bin(Z)[2:].zfill(3)
        self.RCODE = bin(RCODE)[2:].zfill(4)
        self.QDCOUNT = bin(QDCOUNT)[2:].zfill(16)
        self.ANCOUNT = bin(ANCOUNT)[2:].zfill(16)
        self.NSCOUNT = bin(NSCOUNT)[2:].zfill(16)
        self.ARCOUNT = bin(ARCOUNT)[2:].zfill(16)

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
        print(
            self.ID
            + self.QR
            + self.OPCODE
            + self.AA
            + self.TC
            + self.RD
            + self.RA
            + self.Z
            + self.RCODE
            + self.QDCOUNT
            + self.ANCOUNT
            + self.NSCOUNT
            + self.ARCOUNT
        )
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


def main():
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_socket.bind(("127.0.0.1", 2053))

    while True:
        try:
            print("start listening")

            buf, source = udp_socket.recvfrom(512)
            response = Header(1234, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0).to_bytes()
            a = bin(int.from_bytes(response))[2:]

            print("len", len(a))
            print(a[:16])
            print(a[16:32])
            print(a[32:48])
            print(a[48:64])
            print(a[64:80])
            print(a[80:96])

            udp_socket.sendto(response, source)

        except Exception as e:
            print(f"Error receiving data: {e}")
            break


if __name__ == "__main__":
    main()
