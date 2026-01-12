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
# server MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from common.models import Job
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import threading


# --------------------------------------------------
# rest server
# --------------------------------------------------
class RestServer:
    """
    HTTP server for handling REST requests.
    """

    def __init__(self, host, port, master):
        self.host = host
        self.port = port
        self.master = master
        self.server = HTTPServer((host, port), self._handler())
    
    def _handler(self):
        master = self.master

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                if self.path == "/submit":
                    length = int(self.headers["Content-Length"])
                    body = json.loads(self.rfile.read(length))
                    job = Job(
                        job_id=body["job_id"],
                        payload=lambda: body["payload"]
                    )
                
            def do_GET(self):
                if self.path.startswith("/job/"):
                    job_id = self.path.split("/")[-1]
                    job = master.store.get_job(job_id)
                    self._send(job.__dict__ if job else 
                               {"error": "not found"})
            
            def _send(self, data):
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(data).encode())
        
        return Handler
    
    def start(self):
        """
        Start REST server loop.
        """
        threading.Thread(
            target=self.server.serve_forever,
            daemon=True,
        ).start()
