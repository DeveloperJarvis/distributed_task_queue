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
# base MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from abc import ABC, abstractmethod
from typing import Optional, List
from common.models import Job, Worker


# --------------------------------------------------
# base store
# --------------------------------------------------
class BaseStore(ABC):
    """
    Abstract interface for state storage backends.
    """
    
    # ------------------------
    # Job Operations
    # ------------------------
    @abstractmethod
    def save_job(self, job: Job) -> None:
        pass

    @abstractmethod
    def get_job(self, job_id: str) -> Optional[Job]:
        pass

    @abstractmethod
    def list_jobs(self) -> List[Job]:
        pass

    @abstractmethod
    def update_job(self, job: Job) -> None:
        pass
    
    # ------------------------
    # Worker Operations
    # ------------------------
    @abstractmethod
    def save_worker(self, worker: Worker) -> None:
        pass

    @abstractmethod
    def get_worker(self, worker_id: str) -> Optional[Worker]:
        pass

    @abstractmethod
    def list_workers(self) -> List[Worker]:
        pass

