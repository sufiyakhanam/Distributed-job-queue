# Distributed Job Queue Service

## Overview

This project implements a **distributed job queue system** using **TCP socket programming in Python**.

Multiple clients can submit jobs to a central server. Worker nodes fetch jobs from the server, execute them, and send results back. The system supports concurrent job submission and execution, ensuring that each job is processed reliably.

The architecture demonstrates concepts from **computer networks and distributed systems**, including socket communication, concurrency, job scheduling, and failure recovery.

---

## Features

* TCP-based communication between clients, server, and workers
* Multiple concurrent clients
* Distributed worker nodes
* Centralized job queue management
* Job status tracking
* Worker failure detection and job re-queuing
* SSL/TLS secure communication
* Performance testing under increasing job load

---

## System Architecture

Client → Server → Job Queue → Worker Nodes → Result → Server

### Components

**Client**

* Submits jobs to the server.

**Server**

* Maintains the central job queue.
* Assigns jobs to available workers.
* Tracks job status.
* Handles worker failures.

**Worker Nodes**

* Request jobs from the server.
* Execute tasks.
* Return results to the server.

---

## Job Lifecycle

1. Client submits a job to the server.
2. Server adds the job to the queue.
3. Worker requests a job from the server.
4. Server assigns the job.
5. Worker executes the task.
6. Worker sends the result back to the server.
7. Server marks the job as completed.

---

## Technologies Used

* Python
* TCP Socket Programming
* Threading (Concurrency)
* Queue Data Structure
* SSL/TLS Secure Communication

---

## Project Structure

```
TEAM-12/
│
├── distributed-job-queue/
│ ├── client.py                # Client program to submit jobs
│ ├── worker.py                # Worker node program to execute jobs
│ ├── server.py                # Central server managing the job queue
│ ├── load_test.py             # Performance testing script
│ ├── server.crt               # SSL certificate
│ └── server.key               # SSL private key
│
├── docs/
│ └── architecture_diagram.png # System architecture diagram
│
|
└── README.md                  # Project documentation
```

---

## Installation

### 1. Clone the repository

```
git clone <repository-url>
cd distributed-job-queue
```

### 2. Install Python

Ensure **Python 3.x** is installed on your system.

---

## How to Run the Project

### Step 1: Start the Server

```
python server.py
```

### Step 2: Start Worker Nodes

Open two terminals and run:

```
python worker.py
```

Running multiple workers demonstrates **distributed job processing**.

### Step 3: Submit Jobs from Client

```
python client.py factorial 10
python client.py square 7
```

---

## Performance Testing

Run load testing with multiple jobs:

```
python load_test.py 100
```

Example output:

```
Jobs submitted: 100
Total time: 1.82 seconds
Average time per job: 0.018 seconds
```

---

## Example Output

### Server

```
Job 1 added to queue
Job 1 completed with result: 3628800
```

### Worker

```
Worker executing job 1
Server: ACK
```

### Client

```
Server response: JOB_ACCEPTED 1
```

