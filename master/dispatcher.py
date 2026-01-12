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
# dispatcher MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from common.models import JobStatus
from utils.logger import Logger


# --------------------------------------------------
# dispatcher
# --------------------------------------------------
class Dispatcher:
    """
    Sends jobs to workers over the chosen transport.
    """

    def __init__(self, worker_registry):
        self.log = Logger("Dispatcher")
        self.worker_registry = worker_registry
    
    def dispatch(self, job):
        worker = self.worker_registry.select_worker()
        if not worker:
            self.log.warning("No active worker found")
            return False
        
        # Send TASK_ASSIGNEMENT to worker
        job.assigned_worker = worker.worker_id
        job.status = JobStatus.RUNNING
        worker.enqueue(job)
        self.log.info(f"Assigned job {job.job_id} to worker {worker.worker_id}")
        return True
