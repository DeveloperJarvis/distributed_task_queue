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
# scheduler MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import time
from common.models import Job, JobStatus
from utils.logger import Logger


# --------------------------------------------------
# scheduler
# --------------------------------------------------
class Scheduler:
    """
    Responsible for selecting jobs and assigning them to workers.
    """

    def __init__(self, worker_registry):
        self.log = Logger("Scheduler")
        self.worker_registry = worker_registry
        self.pending_jobs = []
        self.running = False
    
    def submit_job(self, job: Job):
        job.status = JobStatus.QUEUED
        self.pending_jobs.append(job)
        self.log.debug(f"Job queued: {job.job_id}")
    
    def start(self):
        self.running = True
    
    def stop(self):
        self.running = False

    def select_next_job(self):
        if not self.pending_jobs:
            return None
        return self.pending_jobs.pop(0)
