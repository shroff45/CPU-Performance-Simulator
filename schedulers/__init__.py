from .fcfs import fcfs_schedule
from .sjf import sjf_schedule
from .srtf import srtf_schedule
from .round_robin import round_robin_schedule
from .priority import priority_np_schedule, priority_p_schedule
from .multilevel import multilevel_queue_schedule

ALGORITHM_MAP = {
    "1": ("FCFS  (First Come First Serve)", fcfs_schedule, {}),
    "2": ("SJF   (Shortest Job First — Non‑Preemptive)", sjf_schedule, {}),
    "3": ("SRTF  (Shortest Remaining Time First)", srtf_schedule, {}),
    "4": ("RR    (Round Robin)", round_robin_schedule, {"quantum": None}),
    "5": ("Priority (Non‑Preemptive)", priority_np_schedule, {}),
    "6": ("Priority (Preemptive)", priority_p_schedule, {}),
    "7": ("Multilevel Queue", multilevel_queue_schedule, {"quantum": None}),
}
