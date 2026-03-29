"""
Random process set generator and manual input helper.
"""

import random
from typing import List
from process import Process


def generate_random_processes(count: int = 6,
                              max_arrival: int = 10,
                              max_burst: int = 12,
                              max_priority: int = 5,
                              seed: int | None = None) -> List[Process]:
    if seed is not None:
        random.seed(seed)

    processes = []
    for i in range(1, count + 1):
        p = Process(
            pid=i,
            arrival_time=random.randint(0, max_arrival),
            burst_time=random.randint(1, max_burst),
            priority=random.randint(0, max_priority),
        )
        processes.append(p)
    return processes


def input_processes_manually() -> List[Process]:
    processes = []
    print("\n  Enter processes (type 'done' when finished):")
    print("  Format per line:  arrival_time  burst_time  priority")
    pid = 1
    while True:
        try:
            raw = input(f"    P{pid}: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if raw.lower() in ("done", "d", "q", ""):
            if processes:
                break
            print("    ⚠  Enter at least one process.")
            continue
        parts = raw.split()
        if len(parts) < 2:
            print("    ⚠  Need at least arrival_time and burst_time.")
            continue
        try:
            arrival = int(parts[0])
            burst = int(parts[1])
            priority = int(parts[2]) if len(parts) >= 3 else 0
        except ValueError:
            print("    ⚠  Please enter integers.")
            continue

        if burst <= 0:
            print("    ⚠  Burst time must be > 0.")
            continue

        processes.append(Process(pid=pid, arrival_time=arrival,
                                 burst_time=burst, priority=priority))
        pid += 1

    return processes


def get_demo_processes() -> List[Process]:
    """Hard‑coded demo set for quick testing."""
    return [
        Process(pid=1, arrival_time=0, burst_time=6,  priority=2),
        Process(pid=2, arrival_time=1, burst_time=8,  priority=1),
        Process(pid=3, arrival_time=2, burst_time=7,  priority=4),
        Process(pid=4, arrival_time=3, burst_time=3,  priority=0),
        Process(pid=5, arrival_time=5, burst_time=4,  priority=3),
        Process(pid=6, arrival_time=7, burst_time=5,  priority=1),
    ]
