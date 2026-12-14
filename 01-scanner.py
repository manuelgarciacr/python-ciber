import socket

host = "127.0.0.1"
first_port = 1
last_port = 1000

print("\nOpen ports")
print("__________")

for port in range(first_port, last_port):
    # Adress type (IP) and protocol (TCP)
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # connect to port
    cnn = my_socket.connect_ex((host, port))
    if cnn == 0: print(f"Port {port}: open")
    my_socket.close()

print("\n... Execution end")