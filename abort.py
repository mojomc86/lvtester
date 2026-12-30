import socket
import struct

conn = socket.create_connection(("127.0.0.1", 5025))
conn.sendall(b"VOLT 1")

linger = struct.pack("hh", 1, 0)
conn.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, linger)
conn.close()
