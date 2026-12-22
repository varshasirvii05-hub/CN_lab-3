import socket

# Create UDP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

HOST = "127.0.0.1"
PORT = 5000

print("UDP Client Started")

while True:
    message = input("Enter message (exit to quit): ")

    client_socket.sendto(
        message.encode(),
        (HOST, PORT)
    )

    if message.lower() == "exit":
        break

client_socket.close()