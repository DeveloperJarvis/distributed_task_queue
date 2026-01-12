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
# retry_manager MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import time
from common.models import JobStatus


# --------------------------------------------------
# retry manager
# --------------------------------------------------
class RetryManager:
    """
    Manages retrying failed jobs.
    """

    def __init__(self):
        self.retry_queue = []
    
    def schedule_retry(self, job):
        if job.retries >= job.max_retries:
            job.status = JobStatus.DEAD_LETTER
            return

        job.retries += 1
        job.status = JobStatus.RETRY_QUEUED
        self.retry_queue.append(job)
    
    def process(self, scheduler):
        for job in list(self.retry_queue):
            self.retry_queue.remove(job)
            scheduler.submit_job(job)
