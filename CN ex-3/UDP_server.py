import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

HOST = "127.0.0.1"
PORT = 5000

server_socket.bind((HOST, PORT))

print("UDP Server is running...")
print("Waiting for client messages...")

while True:
    data, address = server_socket.recvfrom(1024)

    message = data.decode()

    if message.lower() == "exit":
        print("Client disconnected.")
        continue
    print("Client:", message)
    print("Client Address:", address)