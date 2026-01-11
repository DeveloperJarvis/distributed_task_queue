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

    def save_job(self, job):
        self.jobs[job.job_id] = job
    
    def list_jobs(self):
        return list(self.jobs.values())
    
    def update_job(self, job):
        self.jobs[job.job_id] = job
    
    def save_worker(self, worker):
        self.workers[worker.worker_id] = worker
    
    def get_worker(self, worker_id):
        return self.workers.get(worker_id)
    
    def list_workers(self):
        return list(self.workers.values())
