"""
Process data model used across all schedulers.
"""

from dataclasses import dataclass, field
from typing import List, Tuple


@dataclass
class Process:
    pid: int
    arrival_time: int
    burst_time: int
    priority: int = 0           # lower number = higher priority

    # ── runtime tracking (filled by schedulers) ──
    remaining_time: int = -1
    start_time: int = -1        # first time CPU was given
    completion_time: int = -1
    waiting_time: int = -1
    turnaround_time: int = -1
    response_time: int = -1

    # tracks which time‑slices this process held the CPU: [(start, end), ...]
    execution_spans: List[Tuple[int, int]] = field(default_factory=list)

    def __post_init__(self):
        if self.remaining_time == -1:
            self.remaining_time = self.burst_time

    def reset(self):
        """Reset runtime fields so the process can be reused."""
        self.remaining_time = self.burst_time
        self.start_time = -1
        self.completion_time = -1
        self.waiting_time = -1
        self.turnaround_time = -1
        self.response_time = -1
        self.execution_spans = []

    def __repr__(self):
        return (f"P{self.pid}(arr={self.arrival_time}, "
                f"burst={self.burst_time}, pri={self.priority})")


def deep_copy_processes(processes: List[Process]) -> List[Process]:
    """Return independent copies so each scheduler starts fresh."""
    copied = []
    for p in processes:
        new_p = Process(
            pid=p.pid,
            arrival_time=p.arrival_time,
            burst_time=p.burst_time,
            priority=p.priority,
        )
        copied.append(new_p)
    return copied
