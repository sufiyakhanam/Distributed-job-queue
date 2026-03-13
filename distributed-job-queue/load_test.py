import socket
import sys
import time

HOST = '127.0.0.1'
PORT = 5000

if len(sys.argv) != 2:
    print("Usage: python load_test.py <number_of_jobs>")
    sys.exit()

num_jobs = int(sys.argv[1])

start_time = time.time()

for i in range(num_jobs):

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    job = f"SUBMIT_JOB square {i}"

    client_socket.send(job.encode())

    response = client_socket.recv(1024).decode()

    client_socket.close()

end_time = time.time()

total_time = end_time - start_time

print("\nLoad Test Complete")
print("------------------")
print(f"Jobs submitted: {num_jobs}")
print(f"Total time: {total_time:.2f} seconds")
print(f"Average time per job: {total_time/num_jobs:.4f} seconds")