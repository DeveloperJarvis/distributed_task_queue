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
# redis_store MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import json
from storage.base import BaseStore
from common.models import Job, Worker


# --------------------------------------------------
# redis store
# --------------------------------------------------
class RedisStore(BaseStore):
    """
    Redis-backed storage backend.
    """

    def __init__(self, redis_client):
        self.redis = redis_client
    
    def _initialize_schema(self):
        pass

    def save_job(self, job):
        key = f"job:{job.job_id}"
        self.redis.hset(key, mapping=job.__dict__)
        self.redis.sadd("jobs", job.job_id)

    def get_job(self, job_id):
        data = self.redis.hgetall(f"job:{job_id}")
        if not data:
            return None
        return Job(**self._decode(data))

    def list_jobs(self):
        return [
            self.get_job(jid.decod())
            for jid in self.redis.smembers("jobs")
        ]

    def update_job(self, job):
        self.save_job(job)

    def save_worker(self, worker):
        key = f"worker:{worker.worker_id}"
        self.redis.hset(key, mapping=worker.__dict__)
        self.redis.sadd("workers", worker.worker_id)

    def get_worker(self, worker_id):
        data = self.redis.hgetall(f"worker:{worker_id}")
        if not data:
            return None
        return Worker(**self._decode(data))

    def list_workers(self):
        return [
            self.get_worker(w.decode())
            for w in self.redis.smembers("workers")
        ]
    
    def _decode(self, data):
        return {k.decode(): self._auto(v.decode()) 
                for k, v in data.items()}
    
    def _auto(self, v):
        for cast in (int, float):
            try:
                return cast(v)
            except ValueError:
                pass
        return v
