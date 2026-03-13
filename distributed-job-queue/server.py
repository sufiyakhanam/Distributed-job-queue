import socket
import threading
import time
from queue import Queue
import ssl


HOST = '127.0.0.1'
PORT = 5000

# Job storage
job_queue = Queue()
job_id_counter = 1
job_status = {}
assigned_jobs = {}

lock = threading.Lock()


def handle_client(client_socket, addr):
    global job_id_counter

    print(f"Connection from {addr}")

    data = client_socket.recv(1024).decode("utf-8", errors="ignore")

    if not data:
        client_socket.close()
        return

    print("Received:", data)

    # =========================
    # CLIENT SUBMITTING JOB
    # =========================
    if data.startswith("SUBMIT_JOB"):

        parts = data.split()
        job_type = parts[1]
        number = parts[2]

        with lock:
            job_id = job_id_counter
            job_id_counter += 1

        job = (job_id, job_type, number)
        job_queue.put(job)

        job_status[job_id] = "QUEUED"

        print(f"Job {job_id} added to queue")

        response = f"JOB_ACCEPTED {job_id}"
        client_socket.send(response.encode())

    # =========================
    # WORKER REQUESTING JOB
    # =========================
    elif data == "REQUEST_JOB":

        if not job_queue.empty():

            job = job_queue.get()
            job_id, job_type, number = job

            assigned_jobs[job_id] = job
            job_status[job_id] = "ASSIGNED"

            message = f"JOB {job_id} {job_type} {number}"
            client_socket.send(message.encode())

        else:
            client_socket.send("NO_JOB".encode())

    # =========================
    # WORKER FINISHED JOB
    # =========================
    elif data.startswith("JOB_DONE"):

        parts = data.split()

        job_id = int(parts[1])
        result = parts[2]

        job_status[job_id] = "COMPLETED"

        if job_id in assigned_jobs:
            del assigned_jobs[job_id]

        print(f"Job {job_id} completed with result: {result}")

        client_socket.send("ACK".encode())

    client_socket.close()


# =========================
# MONITOR WORKER FAILURES
# =========================
def monitor_jobs():

    while True:

        time.sleep(10)

        for job_id in list(assigned_jobs.keys()):

            print(f"Worker may have failed. Requeuing job {job_id}")

            job_queue.put(assigned_jobs[job_id])

            job_status[job_id] = "QUEUED"

            del assigned_jobs[job_id]


# =========================
# SERVER STARTUP
# =========================
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="server.crt", keyfile="server.key")

server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"Server listening on {HOST}:{PORT}")

# start failure monitor
threading.Thread(target=monitor_jobs, daemon=True).start()

while True:

    client_socket, addr = server_socket.accept()
    client_socket = context.wrap_socket(client_socket, server_side=True)

    thread = threading.Thread(target=handle_client, args=(client_socket, addr))
    thread.start()