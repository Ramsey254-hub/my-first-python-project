import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))
server.listen()
print("Server waiting for a connection...")

conn, addr = server.accept()          # blocks until a client connects
print("Connected by", addr)

data = conn.recv(1024)                # receive up to 1024 bytes
print("Received:", data.decode())

conn.send("Hello from server!".encode())
conn.close()
server.close()