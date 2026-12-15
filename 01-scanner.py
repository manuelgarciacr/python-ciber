import socket
import sys

host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
first_port = int(sys.argv[2]) if len(sys.argv) > 2 else 1
last_port = int(sys.argv[3]) if len(sys.argv) > 3 else 1025

def scanPorts(host, first_port, last_port):
    open_ports = []
    socket.setdefaulttimeout(.1)

    print("\nOpen ports")
    print("__________")

    for port in range(first_port, last_port):
        # Address type (IP) and protocol (TCP)
        my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # connect to port
        cnn = my_socket.connect_ex((host, port))

        if cnn == 0:
            open_ports.append(port) 
            print(f"Port {port}: open")

        my_socket.close()

    print("\n... Execution end\n")

if __name__ == "__main__": # Executed only on a terminal
    scanPorts(host, first_port, last_port)