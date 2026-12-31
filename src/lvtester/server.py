import socket

from lvtester.device import LVTester

HOST = "127.0.0.1"
PORT = 5025


def handle_client(conn: socket.socket, device: LVTester) -> None:
    buffer = b""
    while True:
        data = conn.recv(1024)
        if not data:
            return
        buffer += data
        while b"\n" in buffer:
            line, buffer = buffer.split(b"\n", 1)
            try:
                text = line.decode("utf-8").strip()
            except UnicodeDecodeError:
                conn.sendall(b"ERR ENCODING\n")
                continue
            if line:
                response = device.handle(text)
                conn.sendall((response + "\n").encode("utf-8"))


def main() -> None:
    device = LVTester()
    with socket.create_server((HOST, PORT)) as server:
        print(f"Warte auf Verbindung auf {HOST}:{PORT}")
        while True:
            conn, _ = server.accept()
            with conn:
                try:
                    handle_client(conn, device)
                except ConnectionError:
                    print("Verbindung zurückgesetzt. Warte auf neue Verbindung...")


if __name__ == "__main__":
    main()
