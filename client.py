import socket
import time

with socket.create_connection(("127.0.0.1", 5025), timeout = 2) as conn:
    answer = conn.makefile("r", encoding = "ascii", newline="\n")

    conn.sendall(b"*IDN?\n")
    print ("1:", answer.readline().strip())

    conn.sendall(b"VOLT 4")
    time.sleep(0.2)
    conn.sendall(b"8.0\n")
    print ("2:", answer.readline().strip())

    conn.sendall(b"VOLT?\nHallo\n")
    print("3:", answer.readline().strip())
    print("4:", answer.readline().strip())