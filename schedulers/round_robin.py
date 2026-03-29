"""
Round Robin (RR)
Each process gets a fixed time quantum; preempted after that slice.
"""

from typing import List
from collections import deque
from process import Process


def round_robin_schedule(processes: List[Process], quantum: int = 2,
                         **kwargs) -> List[dict]:
    procs = sorted(processes, key=lambda p: (p.arrival_time, p.pid))
    n = len(procs)
    queue: deque = deque()
    gantt: List[dict] = []
    current_time = 0
    completed = 0
    idx = 0  # pointer into sorted procs by arrival

    # enqueue processes arriving at time 0
    while idx < n and procs[idx].arrival_time <= current_time:
        queue.append(procs[idx])
        idx += 1

    while completed < n:
        if not queue:
            # idle until next arrival
            if idx < n:
                next_arr = procs[idx].arrival_time
                gantt.append({"pid": "idle", "start": current_time,
                              "end": next_arr})
                current_time = next_arr
                while idx < n and procs[idx].arrival_time <= current_time:
                    queue.append(procs[idx])
                    idx += 1
            continue

        p = queue.popleft()

        if p.start_time == -1:
            p.start_time = current_time
            p.response_time = current_time - p.arrival_time

        exec_time = min(quantum, p.remaining_time)
        gantt.append({"pid": p.pid, "start": current_time,
                       "end": current_time + exec_time})
        p.execution_spans.append((current_time, current_time + exec_time))
        p.remaining_time -= exec_time
        current_time += exec_time

        # enqueue newly arrived processes BEFORE re‑enqueueing current
        while idx < n and procs[idx].arrival_time <= current_time:
            queue.append(procs[idx])
            idx += 1

        if p.remaining_time == 0:
            p.completion_time = current_time
            p.turnaround_time = p.completion_time - p.arrival_time
            p.waiting_time = p.turnaround_time - p.burst_time
            completed += 1
        else:
            queue.append(p)

    return gantt
