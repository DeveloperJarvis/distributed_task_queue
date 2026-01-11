## 📁 Project Structure

```
distributed_task_queue/
│
├── README.md
├── LICENSE
├── pyproject.toml / setup.py
│
├── config/
│   ├── __init__.py
│   ├── settings.py            # Global configuration
│   └── logging.yaml           # Logging configuration
│
├── master/
│   ├── __init__.py
│   ├── master_server.py       # Master entry point
│   ├── scheduler.py           # Job scheduling logic
│   ├── dispatcher.py          # Task assignment to workers
│   ├── worker_registry.py     # Worker registration & health
│   ├── retry_manager.py       # Retry & backoff logic
│   └── api.py                 # REST / socket endpoints
│
├── worker/
│   ├── __init__.py
│   ├── worker_client.py       # Worker entry point
│   ├── executor.py            # Task execution engine
│   ├── heartbeat.py           # Heartbeat sender
│   ├── result_reporter.py     # Task result submission
│   └── local_queue.py         # Worker-side task queue
│
├── common/
│   ├── __init__.py
│   ├── models.py              # Job, Worker, Status enums
│   ├── protocol.py            # Message / API contracts
│   ├── serialization.py       # JSON / msgpack utilities
│   └── exceptions.py          # Shared exception types
│
├── storage/
│   ├── __init__.py
│   ├── base.py                # Storage interface
│   ├── memory_store.py        # In-memory job store
│   ├── sqlite_store.py        # SQLite backend
│   └── redis_store.py         # Redis backend (optional)
│
├── networking/
│   ├── __init__.py
│   ├── rest/
│   │   ├── __init__.py
│   │   ├── server.py          # REST server
│   │   └── client.py          # REST client
│   └── socket/
│       ├── __init__.py
│       ├── server.py          # TCP socket server
│       └── client.py          # TCP socket client
│
├── utils/
│   ├── __init__.py
│   ├── logger.py              # Logging utilities
│   ├── time_utils.py          # Backoff & timeout helpers
│   └── concurrency.py         # Thread / process helpers
│
├── cli/
│   ├── __init__.py
│   ├── master.py              # CLI for master
│   └── worker.py              # CLI for worker
│
├── examples/
│   ├── simple_task.py
│   ├── failing_task.py
│   └── batch_tasks.py
│
├── tests/
│   ├── __init__.py
│   ├── test_scheduler.py
│   ├── test_retry_manager.py
│   ├── test_worker_registry.py
│   ├── test_job_lifecycle.py
│   └── test_integration.py
│
└── docs/
    ├── architecture.md
    ├── lld.md
    ├── hld.md
    └── api.md
```

---

## 🔍 Key Design Rationale

### Separation of Concerns

- **master/**: coordination, scheduling, retries
- **worker/**: execution and reporting
- **common/**: shared contracts and models
- **storage/**: pluggable persistence
- **networking/**: transport abstraction

---

### Extensibility

- Swap REST ↔ sockets without touching business logic
- Add new storage backends easily
- Introduce priorities, DAGs, or scheduling policies later

---

### Interview Angle (Why this structure works)

- Mirrors real systems like Celery, Sidekiq, Airflow
- Clean boundaries between components
- Supports horizontal scalability
- Encourages testability and fault isolation

---

## 🧠 Execution Flow (Mapping to Structure)

1. `cli/master.py` starts the master
2. `master/api.py` accepts jobs
3. `scheduler.py` queues jobs
4. `dispatcher.py` assigns tasks
5. `worker/worker_client.py` fetches tasks
6. `executor.py` executes them
7. `result_reporter.py` updates job state
8. `retry_manager.py` handles failures
