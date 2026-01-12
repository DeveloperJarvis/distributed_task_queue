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
# settings MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os


# --------------------------------------------------
# settings
# --------------------------------------------------
class Settings:
    """
    Central configuration for the Distributed Task Queue.
    """

    # -----------------------------
    # Environment
    # -----------------------------
    ENV = os.getenv("DIQ_ENV", "development")

    # -----------------------------
    # Master Node Configuration
    # -----------------------------
    MASTER_HOST = os.getenv("DIQ_MASTER_HOST", "127.0.0.1")
    MASTER_PORT = int(os.getenv("DIQ_MASTER_PORT", "8000"))

    # -----------------------------
    # Worker Configuration
    # -----------------------------
    WORKER_CONCURRENCY = int(os.getenv("DIQ_WORKER_CONCURRENCY", "4"))
    WORKER_HEARTBEAT_INTERVAL = int(
        os.getenv("DIQ_WORKER_HEARTBEAT_INTERVAL", "5")
    )

    # -----------------------------
    # Job Queue & Retry Policy
    # -----------------------------
    MAX_RETRIES = int(os.getenv("DIQ_MAX_RETRIES", "3"))
    RETRY_BACKOFF_SECONDS = int(
        os.getenv("DIQ_RETRY_BACKOFF_SECONDS", "2")
    )

    # -----------------------------
    # Timeouts
    # -----------------------------
    TASK_EXECUTION_TIMEOUT = int(
        os.getenv("DIQ_TASK_EXECUTION_TIMEOUT", "30")
    )
    WORKER_DEAD_TIMEOUT = int(
        os.getenv("DIQ_WORKER_DEAD_TIMEOUT", "30")
    )

    # -----------------------------
    # Persistence (optional)
    # -----------------------------
    STATE_BACKEND = os.getenv(
        "DIQ_STATE_BACKEND", "memory"   # memory | redis | db
    )

    # -----------------------------
    # Logging
    # -----------------------------
    LOG_LEVEL = os.getenv("DIQ_LOG_LEVEL", "INFO")

    # -----------------------------
    # REDIS
    # -----------------------------
    REDIS_HOST = os.getenv("DIQ_REDIS_HOST", "localhost")
    REDIS_PORT = int(os.getenv("DIQ_REDIS_PORT", "6379"))
