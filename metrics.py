"""
Compute aggregate performance metrics from completed processes.
"""

from typing import List, Dict
from process import Process


def compute_metrics(processes: List[Process],
                    gantt: List[dict]) -> Dict[str, float]:
    n = len(processes)
    if n == 0:
        return {}

    total_wt = sum(p.waiting_time for p in processes)
    total_tat = sum(p.turnaround_time for p in processes)
    total_rt = sum(p.response_time for p in processes)

    # timeline span
    first_event = min(g["start"] for g in gantt)
    last_event = max(g["end"] for g in gantt)
    total_span = last_event - first_event if last_event > first_event else 1

    # busy time (non‑idle)
    busy = sum(g["end"] - g["start"] for g in gantt if g["pid"] != "idle")
    cpu_util = (busy / total_span) * 100

    throughput = n / total_span

    # context switches (adjacent gantt entries with different pid)
    ctx = 0
    for i in range(1, len(gantt)):
        if gantt[i]["pid"] != gantt[i - 1]["pid"]:
            ctx += 1

    return {
        "avg_waiting_time": total_wt / n,
        "avg_turnaround_time": total_tat / n,
        "avg_response_time": total_rt / n,
        "cpu_utilization": cpu_util,
        "throughput": throughput,
        "context_switches": ctx,
        "total_time": total_span,
        "max_waiting_time": max(p.waiting_time for p in processes),
        "max_turnaround_time": max(p.turnaround_time for p in processes),
    }
