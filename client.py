import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5000))

client.send("Hello from client!".encode())

reply = client.recv(1024)
print("Server says:", reply.decode())

client.close()