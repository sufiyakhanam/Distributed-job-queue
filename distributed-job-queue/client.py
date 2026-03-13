import socket
import sys
import ssl

HOST = '127.0.0.1'   # server IP
PORT = 5000          # server port

# Check command line arguments
if len(sys.argv) < 3:
    print("Usage: python client.py <job_type> <number>")
    sys.exit()

job_type = sys.argv[1]
number = sys.argv[2]

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Create SSL context that ignores certificate verification
context = ssl._create_unverified_context()

# Wrap the socket with SSL
client_socket = context.wrap_socket(client_socket)

# Connect to server
client_socket.connect((HOST, PORT))

# Create job message
message = f"SUBMIT_JOB {job_type} {number}"

# Send job to server
client_socket.send(message.encode())

# Receive response
response = client_socket.recv(1024).decode()

print("Server response:", response)

# Close connection
client_socket.close()