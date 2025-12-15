import socket
import threading

HOST = "0.0.0.0"
PORT = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []

def handle_client(client_socket, addr):
    print(f"[+] New connection {addr}")
    while True:
        try:
            message = client_socket.recv(1024).decode("utf-8")
            if not message:
                break

            print(f"[{addr}] {message}")
            broadcast(message, client_socket)

        except:
            break

    clients.remove(client_socket)
    client_socket.close()
    print(f"[-] Disconnected {addr}")

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            client.send(message.encode("utf-8"))

print("[*] Multi-user socket server started...")

while True:
    client_socket, addr = server.accept()
    clients.append(client_socket)
    thread = threading.Thread(target=handle_client, args=(client_socket, addr))
    thread.start()
