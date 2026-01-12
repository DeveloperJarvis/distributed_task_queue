@echo off

REM Root directory
@REM set ROOT=log_pattern_detection_tool
set ROOT=.

REM Create directories if they do not exist
call :create_folder "%ROOT%"
call :create_folder "%ROOT%\cli"
call :create_folder "%ROOT%\common"
call :create_folder "%ROOT%\config"
call :create_folder "%ROOT%\docs"
call :create_folder "%ROOT%\examples"
call :create_folder "%ROOT%\logs"
call :create_folder "%ROOT%\master"
call :create_folder "%ROOT%\master_async"
call :create_folder "%ROOT%\networking"
call :create_folder "%ROOT%\networking_async"
call :create_folder "%ROOT%\storage"
call :create_folder "%ROOT%\tests"
call :create_folder "%ROOT%\utils"
call :create_folder "%ROOT%\worker"
call :create_folder "%ROOT%\worker_async"
call :create_folder "%ROOT%\networking\rest"
call :create_folder "%ROOT%\networking\socket"
call :create_folder "%ROOT%\networking_async\rest"
call :create_folder "%ROOT%\networking_async\socket"

REM Create files only if they do not exist
REM Python source files (with header)
call :create_py_file "%ROOT%\setup.py"

call :create_py_file "%ROOT%\cli\__init__.py"
call :create_py_file "%ROOT%\cli\master.py"
call :create_py_file "%ROOT%\cli\worker.py"

call :create_py_file "%ROOT%\common\__init__.py"
call :create_py_file "%ROOT%\common\models.py"
call :create_py_file "%ROOT%\common\protocol.py"
call :create_py_file "%ROOT%\common\serialization.py"
call :create_py_file "%ROOT%\common\exceptions.py"

call :create_py_file "%ROOT%\config\__init__.py"
call :create_py_file "%ROOT%\config\settings.py"

call :create_py_file "%ROOT%\examples\simple_task.py"
call :create_py_file "%ROOT%\examples\failing_task.py"
call :create_py_file "%ROOT%\examples\batch_tasks.py"

call :create_py_file "%ROOT%\master\__init__.py"
call :create_py_file "%ROOT%\master\master_server.py"
call :create_py_file "%ROOT%\master\scheduler.py"
call :create_py_file "%ROOT%\master\dispatcher.py"
call :create_py_file "%ROOT%\master\worker_registry.py"
call :create_py_file "%ROOT%\master\retry_manager.py"
call :create_py_file "%ROOT%\master\api.py"

call :create_py_file "%ROOT%\master_async\__init__.py"
call :create_py_file "%ROOT%\master_async\master_async_server.py"
call :create_py_file "%ROOT%\master_async\scheduler.py"
call :create_py_file "%ROOT%\master_async\dispatcher.py"
call :create_py_file "%ROOT%\master_async\worker_registry.py"
call :create_py_file "%ROOT%\master_async\retry_manager.py"
call :create_py_file "%ROOT%\master_async\api.py"

call :create_py_file "%ROOT%\networking\__init__.py"
call :create_py_file "%ROOT%\networking\rest\__init__.py"
call :create_py_file "%ROOT%\networking\rest\server.py"
call :create_py_file "%ROOT%\networking\rest\client.py"
call :create_py_file "%ROOT%\networking\socket\__init__.py"
call :create_py_file "%ROOT%\networking\socket\server.py"
call :create_py_file "%ROOT%\networking\socket\client.py"

call :create_py_file "%ROOT%\networking_async\__init__.py"
call :create_py_file "%ROOT%\networking_async\rest\__init__.py"
call :create_py_file "%ROOT%\networking_async\rest\server.py"
call :create_py_file "%ROOT%\networking_async\rest\client.py"
call :create_py_file "%ROOT%\networking_async\socket\__init__.py"
call :create_py_file "%ROOT%\networking_async\socket\server.py"
call :create_py_file "%ROOT%\networking_async\socket\client.py"

call :create_py_file "%ROOT%\storage\__init__.py"
call :create_py_file "%ROOT%\storage\base.py"
call :create_py_file "%ROOT%\storage\memory_store.py"
call :create_py_file "%ROOT%\storage\sqlite_store.py"
call :create_py_file "%ROOT%\storage\redis_store.py"

call :create_py_file "%ROOT%\tests\__init__.py"
call :create_py_file "%ROOT%\tests\test_scheduler.py"
call :create_py_file "%ROOT%\tests\test_retry_manager.py"
call :create_py_file "%ROOT%\tests\test_worker_registry.py"
call :create_py_file "%ROOT%\tests\test_job_lifecycle.py"
call :create_py_file "%ROOT%\tests\test_integration.py"

call :create_py_file "%ROOT%\utils\__init__.py"
call :create_py_file "%ROOT%\utils\logger.py"
call :create_py_file "%ROOT%\utils\time_utils.py"
call :create_py_file "%ROOT%\utils\concurrency.py"
call :create_py_file "%ROOT%\utils\metrics.py"

call :create_py_file "%ROOT%\worker\__init__.py"
call :create_py_file "%ROOT%\worker\worker_client.py"
call :create_py_file "%ROOT%\worker\executor.py"
call :create_py_file "%ROOT%\worker\heartbeat.py"
call :create_py_file "%ROOT%\worker\result_reporter.py"
call :create_py_file "%ROOT%\worker\local_queue.py"

call :create_py_file "%ROOT%\worker_async\__init__.py"
call :create_py_file "%ROOT%\worker_async\worker_async_client.py"
call :create_py_file "%ROOT%\worker_async\executor.py"
call :create_py_file "%ROOT%\worker_async\heartbeat.py"
call :create_py_file "%ROOT%\worker_async\result_reporter.py"
call :create_py_file "%ROOT%\worker_async\local_queue.py"

REM Non-Python files (empty)
call :create_file "%ROOT%\config\logging.yaml"

call :create_file "%ROOT%\docs\architecture.md"
call :create_file "%ROOT%\docs\lld.md"
call :create_file "%ROOT%\docs\hld.md"
call :create_file "%ROOT%\docs\api.md"

call :create_file "%ROOT%\logs\dtq.log"

call :create_file "%ROOT%\requirements.txt"
call :create_file "%ROOT%\README.md"
call :create_file "%ROOT%\LICENSE"

echo Folder structure created (existing files and folders were preserved).
goto :eof

REM -------------------------------------------
REM Create folders if does not exist
REM -------------------------------------------

:create_folder
if not exist "%~1" (
    mkdir "%~1"
)

REM -------------------------------------------
REM Create empty file if it does not exist
REM -------------------------------------------

:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM -------------------------------------------
REM Create python file with GPL header
REM -------------------------------------------
:create_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Distributed Task Queue Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Distributed Task Queue - Master process distributes jobs to worker nodes using sockets/ REST
echo #                       Includes retry logic and job status tracking
echo #                       Skills: distributed systems, messaging, concurrency
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
) > "%FILEPATH%"

exit /b