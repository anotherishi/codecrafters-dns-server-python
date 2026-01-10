import socket

from .defs import *


def main():
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_socket.bind(("127.0.0.1", 2053))

    while True:
        try:
            buf, source = udp_socket.recvfrom(512)
            header = Header(1234, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0).to_bytes()
            question = Question("codecrafters.io", 1, 1).to_bytes()
            answer = Answer(56, 4, "192.168.1.1").to_bytes()

            response = header + question + question + answer
            udp_socket.sendto(response, source)

        except Exception as e:
            print(f"Error receiving data: {e}")
            break


if __name__ == "__main__":
    main()
