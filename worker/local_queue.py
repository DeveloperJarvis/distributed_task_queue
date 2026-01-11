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
# local_queue MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from queue import Queue


# --------------------------------------------------
# local task queue
# --------------------------------------------------
class LocalTaskQueue:
    """
    Thread-safe local task buffer.
    """

    def __init__(self, max_size=100):
        self.queue = Queue(maxsize=max_size)
    
    def put(self, task):
        self.queue.put(task)
    
    def get(self):
        return self.queue.get()

    def size(self):
        return self.queue.qsize()
