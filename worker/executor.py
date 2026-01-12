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
# executor MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import threading
import traceback
from common.models import JobStatus
from utils.logger import Logger


# --------------------------------------------------
# worker executor
# --------------------------------------------------
class WorkerExecutor(threading.Thread):
    """
    Executes tasks received from the Master.
    """

    def __init__(self, worker):
        super().__init__(daemon=True)
        self.log = Logger(f"WorkerExecutor[{worker.worker_id}]")
        self.worker = worker
    
    def run(self):
        while True:
            job = self.worker.queue.get(timeout=1)
            if job is None:
                continue

            try:
                self.log.info(f"Executing job {job.job_id}")
                job.status = JobStatus.RUNNING
                result = job.payload()
                job.result = result
                job.status = JobStatus.COMPLETED
                job._done.set()
                self.log.info(f"Job {job.job_id} finished")
            except Exception:
                job.error = traceback.format_exc()
                job.status = JobStatus.FAILED
                job._done.set()
                self.log.error(f"Job {job.job_id} failed\n{job.error}")
