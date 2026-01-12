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
# memory_store MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from storage.base import BaseStore
from common.models import Job, Worker
from typing import Optional, List


# --------------------------------------------------
# memory store
# --------------------------------------------------
class MemoryStore(BaseStore):
    """
    In-memory storage backend.
    """

    def __init__(self):
        self.jobs = {}
        self.workers = {}
    
    # ----------- Job methods -----------

    def save_job(self, job) -> None:
        self.jobs[job.job_id] = job

    def get_job(self, job_id) -> Optional[Job]:
        return self.jobs.get(job_id)
    
    def list_jobs(self) -> List[Job]:
        return list(self.jobs.values())
    
    def update_job(self, job) -> None:
        self.jobs[job.job_id] = job
    
    # ----------- Worker methods -----------

    def save_worker(self, worker) -> None:
        self.workers[worker.worker_id] = worker
    
    def get_worker(self, worker_id) -> Optional[Worker]:
        return self.workers.get(worker_id)
    
    def list_workers(self) -> List[Worker]:
        return list(self.workers.values())
