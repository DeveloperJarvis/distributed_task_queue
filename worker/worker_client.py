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
# worker_client MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import uuid
from worker.local_queue import LocalQueue
from worker.executor import WorkerExecutor
from common.models import Worker
import threading
import time
from config.settings import Settings
from utils.logger import Logger


# --------------------------------------------------
# worker client
# --------------------------------------------------
class WorkerClient(Worker):
    """
    Handles communication with the Master node.
    """

    def __init__(self):
        super().__init__(worker_id=str(uuid.uuid4()))
        self.queue = LocalQueue()
        # self.executor = WorkerExecutor(self)
        self.log = Logger(f"WorkerClient[{self.worker_id}]")
        self._heartbeat_thread = None
        self._running = False
        self.executors = [
            WorkerExecutor(self)
            for _ in range(Settings.WORKER_CONCURRENCY)
        ]
        self.master = None
    
    def register(self, master):
        """
        Register worker with the Master.
        """
        master.register_worker(self)

    def fetch_task(self):
        """
        Request a new task from the Master.
        """
        return None     # push-based model

    def report_result(self, result):
        """
        Send task execution result.
        """
        pass    # handled via shared Job object

    def start(self, master=None):
        self._running = True
        self.master = master
        # self.executor.start()

        for exe in self.executors:
            exe.start()

        if master:
            self._heartbeat_thread = threading.Thread(
                target=self._heartbeat_loop,
                # args=(master,),
                daemon=True,
            )
            self._heartbeat_thread.start()
    
    def enqueue(self, job):
        self.queue.put(job)
    
    def send_heartbeat(
            self,
            # master
        ):
        # master.worker_registry.heartbeat(self.worker_id)
        if self.master:
            self.master.worker_registry.heartbeat(self.worker_id)
        self.log.debug("Hearbeat send")
    
    def _heartbeat_loop(
            self,
            # master
        ):
        # while self._running:
        #     self.send_heartbeat(master)
        while self._running:
            self.send_heartbeat()
            time.sleep(Settings.WORKER_HEARTBEAT_INTERVAL)
