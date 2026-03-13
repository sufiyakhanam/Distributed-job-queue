import socket
import time
import ssl

HOST = '127.0.0.1'
PORT = 5000


def execute_job(job_type, number):
    number = int(number)

    if job_type == "factorial":
        result = 1
        for i in range(1, number + 1):
            result *= i
        return result

    elif job_type == "square":
        return number * number

    return "UNKNOWN"


# Create SSL context that ignores certificate verification
context = ssl._create_unverified_context()

while True:

    # ---- Request Job ----
    worker_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    worker_socket = context.wrap_socket(worker_socket)

    worker_socket.connect((HOST, PORT))

    worker_socket.send("REQUEST_JOB".encode())
    data = worker_socket.recv(1024).decode()

    worker_socket.close()

    if data.startswith("JOB"):

        parts = data.split()

        job_id = parts[1]
        job_type = parts[2]
        number = parts[3]

        print(f"Worker executing job {job_id}")

        result = execute_job(job_type, number)

        # ---- Send Result ----
        result_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result_socket = context.wrap_socket(result_socket)

        result_socket.connect((HOST, PORT))

        message = f"JOB_DONE {job_id} {result}"
        result_socket.send(message.encode())

        ack = result_socket.recv(1024).decode()
        print("Server:", ack)

        result_socket.close()

    time.sleep(2)