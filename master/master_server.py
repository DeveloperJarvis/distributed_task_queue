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
# master_server MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import time
from master.scheduler import Scheduler
from master.dispatcher import Dispatcher
from master.worker_registry import WorkerRegistry
from master.retry_manager import RetryManager
from common.models import JobStatus
from utils.logger import Logger
from config.settings import Settings
from storage.memory_store import MemoryStore
from networking.rest.server import RestServer


# --------------------------------------------------
# master server
# --------------------------------------------------
class MasterServer:
    """
    Coordinates all master-side components.
    """

    def __init__(self):
        self.log = Logger("MasterServer")
        self.worker_registry = WorkerRegistry()
        self.scheduler = Scheduler(self.worker_registry)
        self.disptcher = Dispatcher(self.worker_registry)
        self.retry_manager = RetryManager()
        self.running = False
        self.running_jobs = {}
        self.store = MemoryStore()
    
    def register_worker(self, worker):
        self.worker_registry.register_worker(worker)
    
    def submit_job(self, job):
        self.store.save_job(job)
        self.scheduler.submit_job(job)
    
    def start(self):
        """
        Starts the master process and background services.
        """
        self.running = True
        self.scheduler.start()

        self.log.info("Master started")

        RestServer(
            Settings.MASTER_HOST,
            Settings.MASTER_PORT,
            self
        ).start()

        while self.running:
            self.worker_registry.reap_dead_workers()

            job = self.scheduler.select_next_job()
            if not job:
                time.sleep(0.05)
                continue

            self.log.info(f"Dispatching job {job.job_id}")

            dispatched = self.disptcher.dispatch(job)
            if not dispatched:
                self.log.warning("No workers available, re-queueing job")
                self.scheduler.submit_job(job)
                continue

            if dispatched:
                self.running_jobs[job.job_id] = job
            
            # WAIT for worker to finish
            while job.status == JobStatus.RUNNING:
                time.sleep(0.01)
            
            if job.status == JobStatus.COMPLETED:
                self.store.update_job(job)
                self.log.info(f"Job {job.job_id} completed")

            if job.status == JobStatus.FAILED:
                self.log.error(f"Job {job.job_id} failed, scheduling retry")
                self.retry_manager.schedule_retry(job)
            
            self.retry_manager.process(self.scheduler)

            dead_workers = self.worker_registry.reap_dead_workers()
            for worker_id in dead_workers:
                self._requeue_jobs_from_worker(worker_id)
        
    def _requeue_jobs_from_worker(self, worker_id):
        for job in list(self.running_jobs.values()):
            if job.assigned_worker == worker_id:
                job.status = JobStatus.QUEUED
                job.assigned_worker = None
                self.scheduler.submit_job(job)
                del self.running_jobs[job.job_id]
    
    def regiser_worker(self, worker):
        self.worker_registry.register_worker(worker)
        self.store.save_worker(worker)
