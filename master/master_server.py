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
from master.scheduler import Scheduler
from master.dispatcher import Dispatcher
from master.worker_registry import WorkerRegistry
from master.retry_manager import RetryManager


# --------------------------------------------------
# master server
# --------------------------------------------------
class MasterServer:
    """
    Coordinates all master-side components.
    """

    def __init__(self):
        self.worker_registry = WorkerRegistry()
        self.scheduler = Scheduler(self.worker_registry)
        self.disptcher = Dispatcher(self.worker_registry)
        self.retry_manager = RetryManager()
    
    def start(self):
        """
        Starts the master process and background services.
        """
        self.scheduler.start()
        self.retry_manager.start()
        # API server started separately
