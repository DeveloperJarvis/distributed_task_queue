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
# exceptions MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# distributed task queue error
# --------------------------------------------------
class DistributedTaskQueueError(Exception):
    """Base exception for the task queue system."""
    pass


# --------------------------------------------------
# job not found error
# --------------------------------------------------
class JobNotFoundError(DistributedTaskQueueError):
    pass


# --------------------------------------------------
# invalid job state error
# --------------------------------------------------
class InvalidJobStateError(DistributedTaskQueueError):
    pass


# --------------------------------------------------
# worker unavailable error
# --------------------------------------------------
class WorkerUnavailableError(DistributedTaskQueueError):
    pass


# --------------------------------------------------
# retry limit exceeded error
# --------------------------------------------------
class RetryLimitExceededError(DistributedTaskQueueError):
    pass


# --------------------------------------------------
# protocol error
# --------------------------------------------------
class ProtocolError(DistributedTaskQueueError):
    pass
