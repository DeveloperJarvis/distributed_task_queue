# Low-Level Design (LLD): Distributed Task Queue System

## 1. System Overview

The system consists of a **Master (Coordinator)** process and multiple **Worker Nodes**.
The Master distributes tasks to Workers using **Sockets or REST**, tracks job status, and retries failed jobs.
Workers execute tasks concurrently and report results back to the Master.

---

## 2. Goals & Non-Goals

### Goals

- Reliable task execution
- Job retry on failure
- Worker health tracking
- Horizontal scalability
- Concurrent task processing
- At-least-once delivery semantics

### Non-Goals

- Exactly-once execution
- Long-term persistence (can be added later)
- Task dependency graph (DAG)

---

## 3. High-Level Architecture

```
+-------------+        REST / TCP        +-------------+
|             |  -------------------->  |             |
|   Master    |  <--------------------  |   Worker    |
|             |     Status Updates       |   Node      |
+-------------+                          +-------------+
       |
       |  (Job State Store)
       v
+------------------+
| In-Memory / DB   |
| Job Repository   |
+------------------+
```

---

## 4. Core Components

### 4.1 Master Process

**Responsibilities**

- Accept job submissions
- Maintain job lifecycle
- Assign jobs to workers
- Retry failed jobs
- Monitor worker health

**Subcomponents**

- Job Scheduler
- Worker Registry
- Job State Manager
- Retry Manager
- Communication Layer

---

### 4.2 Worker Node

**Responsibilities**

- Register with Master
- Poll or accept jobs
- Execute tasks concurrently
- Report results and heartbeat

**Subcomponents**

- Task Executor
- Local Worker Queue
- Heartbeat Sender
- Result Reporter

---

## 5. Communication Layer

### Supported Protocols

- REST (HTTP/JSON)
- TCP sockets (custom protocol)

### Master Endpoints / Commands

- `POST /submit_job`
- `GET /get_task`
- `POST /task_result`
- `POST /heartbeat`

### Worker Responsibilities

- Periodic heartbeat
- Pull-based or push-based task receipt
- Result acknowledgment

---

## 6. Job Model

### Job Metadata

- Job ID (UUID)
- Payload (task parameters)
- Status
- Retry count
- Max retries
- Assigned worker
- Timestamps (created, started, completed)

---

## 7. Job Lifecycle States

```
SUBMITTED
   ↓
QUEUED
   ↓
ASSIGNED
   ↓
RUNNING
   ↓
COMPLETED
   ↓
FAILED ──→ RETRY_QUEUED (if retries left)
   ↓
DEAD_LETTER (max retries exceeded)
```

---

## 8. Job State Tracking

### Storage Options

- In-memory (development)
- SQLite / PostgreSQL (production)
- Redis (fast state updates)

### State Guarantees

- State transitions are atomic
- Worker acknowledgments required
- Timeout-based recovery

---

## 9. Retry Logic

### Retry Triggers

- Worker reports failure
- Worker heartbeat timeout
- Network failure

### Retry Strategy

- Configurable max retries
- Exponential backoff
- Job reassigned to different worker

### Retry Flow

1. Job marked FAILED
2. Retry count incremented
3. Job re-queued if retries available
4. Job moved to DEAD_LETTER otherwise

---

## 10. Worker Management

### Worker Registration

- Worker sends registration request on startup
- Master assigns worker ID

### Health Monitoring

- Heartbeat interval (e.g., 5s)
- Missed heartbeat threshold
- Worker marked DEAD on timeout

### Failure Handling

- Reassign in-progress jobs
- Mark worker unavailable

---

## 11. Scheduling Strategy

### Task Assignment

- Round-robin
- Least-loaded worker
- Priority-based scheduling

### Backpressure Handling

- Worker capacity limits
- Master pauses assignment when overloaded

---

## 12. Concurrency Model

### Master

- Multi-threaded or async event loop
- Thread-safe job state updates
- Lock-free queues where possible

### Worker

- Thread pool or process pool
- Concurrent task execution
- Isolated task failures

---

## 13. Fault Tolerance

### Master Failures

- Persist job state periodically
- Leader election (future enhancement)

### Worker Failures

- Heartbeat-based detection
- Job reassignment

### Network Failures

- Idempotent task assignment
- Timeout-based recovery

---

## 14. Security Considerations

- API authentication (token-based)
- TLS for communication
- Job payload validation
- Worker identity verification

---

## 15. Observability

### Metrics

- Jobs processed/sec
- Success/failure rate
- Retry count
- Worker uptime

### Logging

- Job state transitions
- Worker registration/removal
- Failure reasons

---

## 16. Scalability

### Horizontal Scaling

- Multiple workers
- Sharded job queues
- Stateless workers

### Vertical Scaling

- Increase worker concurrency
- Increase master resources

---

## 17. Extensions (Future Work)

- Job priorities
- Scheduled (delayed) jobs
- DAG-based workflows
- Exactly-once semantics
- Web dashboard

---

## 18. Summary

This design provides:

- Reliable task execution
- Robust retry logic
- Worker fault tolerance
- Concurrent processing
- Clear job state tracking

It is suitable for:

- Background processing
- Distributed batch jobs
- Microservice task execution
