"""
Priority Scheduling — Non‑Preemptive and Preemptive variants.
Lower priority number ⇒ higher priority.
"""

from typing import List
from process import Process


# ──────────────────────────── Non‑Preemptive ──────────────────────────── #

def priority_np_schedule(processes: List[Process], **kwargs) -> List[dict]:
    procs = sorted(processes, key=lambda p: (p.arrival_time, p.pid))
    n = len(procs)
    completed = 0
    current_time = 0
    visited = [False] * n
    gantt: List[dict] = []

    while completed < n:
        ready = [
            (i, procs[i])
            for i in range(n)
            if not visited[i] and procs[i].arrival_time <= current_time
        ]

        if not ready:
            next_arrival = min(
                p.arrival_time for i, p in enumerate(procs) if not visited[i]
            )
            gantt.append({"pid": "idle", "start": current_time,
                          "end": next_arrival})
            current_time = next_arrival
            continue

        # sort by priority (ascending = higher), then arrival, then pid
        ready.sort(key=lambda x: (x[1].priority, x[1].arrival_time, x[1].pid))
        idx, p = ready[0]
        visited[idx] = True

        p.start_time = current_time
        p.response_time = current_time - p.arrival_time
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


# ──────────────────────────── Preemptive ──────────────────────────────── #

def priority_p_schedule(processes: List[Process], **kwargs) -> List[dict]:
    procs = sorted(processes, key=lambda p: (p.arrival_time, p.pid))
    n = len(procs)
    completed = 0
    current_time = 0
    gantt: List[dict] = []
    prev_pid = None
    span_start = 0

    max_time = max(p.arrival_time for p in procs) + sum(p.burst_time for p in procs) + 1

    while completed < n and current_time < max_time:
        ready = [p for p in procs
                 if p.arrival_time <= current_time and p.remaining_time > 0]

        if not ready:
            if prev_pid != "idle":
                if prev_pid is not None:
                    gantt.append({"pid": prev_pid, "start": span_start,
                                  "end": current_time})
                    for p in procs:
                        if p.pid == prev_pid:
                            p.execution_spans.append((span_start, current_time))
                            break
                span_start = current_time
                prev_pid = "idle"
            current_time += 1
            continue

        ready.sort(key=lambda p: (p.priority, p.arrival_time, p.pid))
        chosen = ready[0]

        if chosen.start_time == -1:
            chosen.start_time = current_time
            chosen.response_time = current_time - chosen.arrival_time

        if prev_pid != chosen.pid:
            if prev_pid is not None and prev_pid != "idle":
                gantt.append({"pid": prev_pid, "start": span_start,
                              "end": current_time})
                for p in procs:
                    if p.pid == prev_pid:
                        p.execution_spans.append((span_start, current_time))
                        break
            elif prev_pid == "idle":
                gantt.append({"pid": "idle", "start": span_start,
                              "end": current_time})
            span_start = current_time
            prev_pid = chosen.pid

        chosen.remaining_time -= 1
        current_time += 1

        if chosen.remaining_time == 0:
            chosen.completion_time = current_time
            chosen.turnaround_time = chosen.completion_time - chosen.arrival_time
            chosen.waiting_time = chosen.turnaround_time - chosen.burst_time
            completed += 1
            gantt.append({"pid": chosen.pid, "start": span_start,
                          "end": current_time})
            chosen.execution_spans.append((span_start, current_time))
            span_start = current_time
            prev_pid = None

    return gantt
