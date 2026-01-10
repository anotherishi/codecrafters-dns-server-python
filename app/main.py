import socket

from .defs import *


def main():
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_socket.bind(("127.0.0.1", 2053))

    while True:
        try:
            buf, source = udp_socket.recvfrom(512)

            _id = buf[0] << 8 | buf[1]
            opcode = (buf[2] >> 3) & 0b1111
            rd = buf[2] & 0b1
            rcode = 0 if opcode == 0 else 4
            reply = buf[12:]
            null_idx = reply.find(0)
            name = reply[:null_idx]

            print(name)

            header = Header(
                _id, 1, opcode, 0, 0, rd, 0, 0, rcode, 1, 1, 0, 0
            ).to_bytes()
            question = Question2(name, 1, 1).to_bytes()
            answer = Answer(56, 4, "192.168.1.1").to_bytes()

            response = header + question + question + answer
            udp_socket.sendto(response, source)

        except Exception as e:
            print(f"Error receiving data: {e}")
            break


if __name__ == "__main__":
    main()
