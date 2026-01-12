# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Distributed Task Queue Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Distributed Task Queue - Master process distributes jobs to worker nodes using sockets/ REST
#                       Includes retry logic and job status tracking
#                       Skills: distributed systems, messaging, concurrency
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# models MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from enum import Enum
from dataclasses import dataclass, field
from typing import Any, Optional
import time
from threading import Event


# --------------------------------------------------
# job status
# --------------------------------------------------
class JobStatus(Enum):
    SUBMITTED = "SUBMITTED"
    QUEUED = "QUEUED"
    ASSIGNED = "ASSIGNED"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    RETRY_QUEUED = "RETRY_QUEUED"
    DEAD_LETTER = "DEAD_LETTER"


# --------------------------------------------------
# work status
# --------------------------------------------------
class WorkStatus(Enum):
    ACTIVE = "ACTIVE"
    DEAD = "DEAD"


# --------------------------------------------------
# job
# --------------------------------------------------
@dataclass
class Job:
    job_id: str
    payload: Any
    status: JobStatus = JobStatus.SUBMITTED
    retries: int = 0
    max_retries: int = 3
    assigned_worker: Optional[str] = None
    created_at: float = field(default_factory=time.time)
    updated_at: float = field(default_factory=time.time)
    _done: Event = field(default_factory=Event, init=False, repr=False)
    result: Any = None
    error: Any = None


# --------------------------------------------------
# worker
# --------------------------------------------------
@dataclass
class Worker:
    worker_id: str
    status: WorkStatus = WorkStatus.ACTIVE
    last_heartbeat: float = field(default_factory=time.time)
