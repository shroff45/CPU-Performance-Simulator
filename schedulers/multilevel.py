"""
Multilevel Queue Scheduling
───────────────────────────
Queue 0 (priority 0‑1): Round Robin (quantum)   — highest priority
Queue 1 (priority 2‑3): SJF Non‑preemptive
Queue 2 (priority 4+) : FCFS                    — lowest priority

Higher‑priority queue is served first; lower queues only run when all higher queues are empty.
"""

from typing import List, Dict
from collections import deque
from process import Process


def multilevel_queue_schedule(processes: List[Process],
                              quantum: int = 2, **kwargs) -> List[dict]:
    procs = sorted(processes, key=lambda p: (p.arrival_time, p.pid))
    n = len(procs)
    gantt: List[dict] = []
    current_time = 0
    completed = 0

    # classify into queues
    q0: deque = deque()   # RR    (priority 0‑1)
    q1: List[Process] = []    # SJF   (priority 2‑3)
    q2: deque = deque()   # FCFS  (priority 4+)

    idx = 0  # arrival pointer

    def enqueue_arrivals(t):
        nonlocal idx
        while idx < n and procs[idx].arrival_time <= t:
            p = procs[idx]
            if p.priority <= 1:
                q0.append(p)
            elif p.priority <= 3:
                q1.append(p)
            else:
                q2.append(p)
            idx += 1

    enqueue_arrivals(current_time)

    while completed < n:
        enqueue_arrivals(current_time)

        if q0:
            # ── Queue 0: Round Robin ──
            p = q0.popleft()
            if p.start_time == -1:
                p.start_time = current_time
                p.response_time = current_time - p.arrival_time

            exec_time = min(quantum, p.remaining_time)
            gantt.append({"pid": p.pid, "start": current_time,
                           "end": current_time + exec_time})
            p.execution_spans.append((current_time, current_time + exec_time))
            p.remaining_time -= exec_time
            current_time += exec_time

            enqueue_arrivals(current_time)

            if p.remaining_time == 0:
                p.completion_time = current_time
                p.turnaround_time = p.completion_time - p.arrival_time
                p.waiting_time = p.turnaround_time - p.burst_time
                completed += 1
            else:
                q0.append(p)

        elif q1:
            # ── Queue 1: SJF (non‑preemptive) ──
            q1.sort(key=lambda p: (p.burst_time, p.arrival_time, p.pid))
            p = q1.pop(0)
            if p.start_time == -1:
                p.start_time = current_time
                p.response_time = current_time - p.arrival_time

            gantt.append({"pid": p.pid, "start": current_time,
                           "end": current_time + p.burst_time})
            p.execution_spans.append((current_time, current_time + p.burst_time))
            current_time += p.burst_time
            p.remaining_time = 0
            p.completion_time = current_time
            p.turnaround_time = p.completion_time - p.arrival_time
            p.waiting_time = p.turnaround_time - p.burst_time
            completed += 1

        elif q2:
            # ── Queue 2: FCFS ──
            p = q2.popleft()
            if p.start_time == -1:
                p.start_time = current_time
                p.response_time = current_time - p.arrival_time

            gantt.append({"pid": p.pid, "start": current_time,
                           "end": current_time + p.burst_time})
            p.execution_spans.append((current_time, current_time + p.burst_time))
            current_time += p.burst_time
            p.remaining_time = 0
            p.completion_time = current_time
            p.turnaround_time = p.completion_time - p.arrival_time
            p.waiting_time = p.turnaround_time - p.burst_time
            completed += 1

        else:
            # all queues empty → idle until next arrival
            if idx < n:
                next_arr = procs[idx].arrival_time
                gantt.append({"pid": "idle", "start": current_time,
                              "end": next_arr})
                current_time = next_arr
                enqueue_arrivals(current_time)

    return gantt
