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
# worker_registry MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import time
from common.models import Worker, WorkStatus
from utils.logger import Logger
from config.settings import Settings


# --------------------------------------------------
# worker registry
# --------------------------------------------------
class WorkerRegistry:
    """
    Maintains worker state and availability.
    """

    def __init__(self):
        self.log = Logger("WorkerRegistry")
        self.workers = {}
    
    def register_worker(self, worker):
        self.workers[worker.worker_id] = worker
        self.log.info(f"Worker registered: {worker.worker_id}")
    
    def heartbeat(self, worker_id):
        worker = self.workers.get(worker_id)
        if worker:
            worker.last_heartbeat = time.time()
            self.log.debug(f"Heartbeat received from {worker_id}")
    
    def select_worker(self):
        for worker in self.workers.values():
            if worker.status == WorkStatus.ACTIVE:
                return worker
        return None
    
    def reap_dead_workers(self):
        now = time.time()
        dead = []
        for worker in self.workers.values():
            if (
                worker.status == WorkStatus.ACTIVE
                and now - worker.last_heartbeat > Settings.WORKER_DEAD_TIMEOUT
            ):
                worker.status = WorkStatus.DEAD
                dead.append(worker.worker_id)
                self.log.warning(f"Worker marked DEAD: {worker.worker_id}")
        return dead
