"""
First Come First Serve (FCFS) — Non‑preemptive
Processes are executed in order of arrival.
"""

from typing import List
from process import Process


def fcfs_schedule(processes: List[Process], **kwargs) -> List[dict]:
    """
    Returns a Gantt‑chart list: [{"pid": int|"idle", "start": int, "end": int}, ...]
    Side‑effect: fills each process's metric fields.
    """
    procs = sorted(processes, key=lambda p: (p.arrival_time, p.pid))
    gantt: List[dict] = []
    current_time = 0

    for p in procs:
        # CPU idle gap
        if current_time < p.arrival_time:
            gantt.append({"pid": "idle", "start": current_time,
                          "end": p.arrival_time})
            current_time = p.arrival_time

        p.start_time = current_time
        p.response_time = p.start_time - p.arrival_time
        p.completion_time = current_time + p.burst_time
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
        p.remaining_time = 0
        p.execution_spans = [(current_time, p.completion_time)]

        gantt.append({"pid": p.pid, "start": current_time,
                       "end": p.completion_time})
        current_time = p.completion_time

    return gantt
