"""
Shortest Remaining Time First (SRTF) — Preemptive SJF
At every time unit the process with the least remaining time runs.
"""

from typing import List
from process import Process


def srtf_schedule(processes: List[Process], **kwargs) -> List[dict]:
    procs = sorted(processes, key=lambda p: (p.arrival_time, p.pid))
    n = len(procs)
    current_time = 0
    completed = 0
    gantt: List[dict] = []
    prev_pid = None
    span_start = 0

    max_time = max(p.arrival_time for p in procs) + sum(p.burst_time for p in procs) + 1

    while completed < n and current_time < max_time:
        # ready queue
        ready = [p for p in procs if p.arrival_time <= current_time and p.remaining_time > 0]

        if not ready:
            # idle
            if prev_pid != "idle":
                if prev_pid is not None:
                    gantt.append({"pid": prev_pid, "start": span_start, "end": current_time})
                    for p in procs:
                        if p.pid == prev_pid:
                            p.execution_spans.append((span_start, current_time))
                            break
                span_start = current_time
                prev_pid = "idle"
            current_time += 1
            continue

        # pick shortest remaining, break ties by arrival then pid
        ready.sort(key=lambda p: (p.remaining_time, p.arrival_time, p.pid))
        chosen = ready[0]

        if chosen.start_time == -1:
            chosen.start_time = current_time
            chosen.response_time = current_time - chosen.arrival_time

        # context switch detection (different pid than previous)
        if prev_pid != chosen.pid:
            if prev_pid is not None and prev_pid != "idle":
                gantt.append({"pid": prev_pid, "start": span_start, "end": current_time})
                for p in procs:
                    if p.pid == prev_pid:
                        p.execution_spans.append((span_start, current_time))
                        break
            elif prev_pid == "idle":
                gantt.append({"pid": "idle", "start": span_start, "end": current_time})
            span_start = current_time
            prev_pid = chosen.pid

        chosen.remaining_time -= 1
        current_time += 1

        if chosen.remaining_time == 0:
            chosen.completion_time = current_time
            chosen.turnaround_time = chosen.completion_time - chosen.arrival_time
            chosen.waiting_time = chosen.turnaround_time - chosen.burst_time
            completed += 1
            # close span
            gantt.append({"pid": chosen.pid, "start": span_start, "end": current_time})
            chosen.execution_spans.append((span_start, current_time))
            span_start = current_time
            prev_pid = None

    # close any remaining span
    if prev_pid is not None and prev_pid != "idle" and span_start < current_time:
        pass  # already closed above on completion

    return gantt
