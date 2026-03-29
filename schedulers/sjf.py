"""
Shortest Job First (SJF) — Non‑preemptive
At each decision point the ready process with the shortest burst is chosen.
"""

from typing import List
from process import Process


def sjf_schedule(processes: List[Process], **kwargs) -> List[dict]:
    procs = sorted(processes, key=lambda p: (p.arrival_time, p.burst_time, p.pid))
    n = len(procs)
    completed = 0
    current_time = 0
    visited = [False] * n
    gantt: List[dict] = []

    while completed < n:
        # find ready processes
        ready = [
            (i, procs[i])
            for i in range(n)
            if not visited[i] and procs[i].arrival_time <= current_time
        ]

        if not ready:
            # jump to next arrival
            next_arrival = min(
                p.arrival_time for i, p in enumerate(procs) if not visited[i]
            )
            gantt.append({"pid": "idle", "start": current_time,
                          "end": next_arrival})
            current_time = next_arrival
            continue

        # pick shortest burst, then earliest arrival, then lowest pid
        ready.sort(key=lambda x: (x[1].burst_time, x[1].arrival_time, x[1].pid))
        idx, p = ready[0]
        visited[idx] = True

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
        completed += 1

    return gantt
