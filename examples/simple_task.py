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
# simple_task MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os
import sys
import time
import threading

# PROJECT_ROOT = os.path.abspath(
#     os.path.join(os.path.dirname(__file__), "..")
# )
# sys.path.insert(0, PROJECT_ROOT)

from utils.logger import setup_logging
from config.settings import Settings

PROJECT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
logfile_path = os.path.join(PROJECT_DIR, "logs", "dtq.log")

setup_logging(logfile_path, Settings.LOG_LEVEL)

from master.master_server import MasterServer
from worker.worker_client import WorkerClient
from common.models import Job


def task():
    return "hello world"

master = MasterServer()
worker = WorkerClient()

# Start master FIRST (dispatch loop must run)
threading.Thread(target=master.start, daemon=True).start()

# Register + start worker
worker.start(master)
master.register_worker(worker)

# Submit job
job = Job(job_id="job1", payload=task)
master.submit_job(job)

# time.sleep(0.5)
job._done.wait(timeout=10)

print("STATUS: ", job.status)
print("RESULT: ", job.result)
