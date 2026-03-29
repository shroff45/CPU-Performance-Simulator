"""
Terminal‑based Gantt chart drawer and comparison table printer.
"""

from typing import List, Dict
from process import Process

# ─────────────────────── colours (ANSI) ──────────────────────── #

COLORS = [
    "\033[42m",   # green
    "\033[44m",   # blue
    "\033[45m",   # magenta
    "\033[43m",   # yellow
    "\033[46m",   # cyan
    "\033[41m",   # red
    "\033[47m",   # white
    "\033[100m",  # dark grey
    "\033[104m",  # bright blue
    "\033[102m",  # bright green
]
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
IDLE_COLOR = "\033[90m"


def _color_for(pid) -> str:
    if pid == "idle":
        return IDLE_COLOR
    return COLORS[pid % len(COLORS)]

# ─────────────────────── Gantt Chart ─────────────────────────── #

def print_gantt_chart(gantt: List[dict], title: str = ""):
    if not gantt:
        print("  (empty schedule)")
        return

    if title:
        print(f"\n{BOLD}{'═' * 70}")
        print(f"  GANTT CHART — {title}")
        print(f"{'═' * 70}{RESET}")

    # merge consecutive same‑pid entries for cleaner display
    merged: List[dict] = [gantt[0].copy()]
    for g in gantt[1:]:
        if g["pid"] == merged[-1]["pid"] and g["start"] == merged[-1]["end"]:
            merged[-1]["end"] = g["end"]
        else:
            merged.append(g.copy())

    # Row 1: boxes
    row_boxes = "  "
    row_times = "  "
    for g in merged:
        length = g["end"] - g["start"]
        width = max(length * 3, 5)
        label = f"P{g['pid']}" if g["pid"] != "idle" else "idle"
        color = _color_for(g["pid"])
        cell = f" {label:^{width - 2}} "
        row_boxes += f"{color}\033[30m{cell}{RESET}"
        time_label = str(g["start"])
        row_times += f"{time_label:<{width}}"
    # final time
    row_times += str(merged[-1]["end"])

    print()
    print(row_boxes)
    print(f"{DIM}{row_times}{RESET}")
    print()

# ─────────────────── Process Detail Table ────────────────────── #

def print_process_table(processes: List[Process], title: str = ""):
    if title:
        print(f"\n{BOLD}  Process Details — {title}{RESET}")
    procs = sorted(processes, key=lambda p: p.pid)
    hdr = (f"  {'PID':>4} │ {'Arrival':>7} │ {'Burst':>5} │ "
           f"{'Priority':>8} │ {'Start':>5} │ {'End':>5} │ "
           f"{'Wait':>5} │ {'TAT':>5} │ {'Resp':>5}")
    print(f"  {'─' * (len(hdr) - 2)}")
    print(hdr)
    print(f"  {'─' * (len(hdr) - 2)}")
    for p in procs:
        print(f"  {'P' + str(p.pid):>4} │ {p.arrival_time:>7} │ "
              f"{p.burst_time:>5} │ {p.priority:>8} │ "
              f"{p.start_time:>5} │ {p.completion_time:>5} │ "
              f"{p.waiting_time:>5} │ {p.turnaround_time:>5} │ "
              f"{p.response_time:>5}")
    print(f"  {'─' * (len(hdr) - 2)}")

# ─────────────────── Metrics Summary ─────────────────────────── #

def print_metrics(metrics: Dict[str, float], title: str = ""):
    if title:
        print(f"\n{BOLD}  Performance Metrics — {title}{RESET}")
    print(f"  ┌──────────────────────────────────┬────────────┐")
    print(f"  │ Avg Waiting Time                 │ {metrics['avg_waiting_time']:>10.2f} │")
    print(f"  │ Avg Turnaround Time              │ {metrics['avg_turnaround_time']:>10.2f} │")
    print(f"  │ Avg Response Time                │ {metrics['avg_response_time']:>10.2f} │")
    print(f"  │ CPU Utilization                  │ {metrics['cpu_utilization']:>9.1f}% │")
    print(f"  │ Throughput (proc/unit)           │ {metrics['throughput']:>10.4f} │")
    print(f"  │ Context Switches                 │ {metrics['context_switches']:>10.0f} │")
    print(f"  │ Max Waiting Time                 │ {metrics['max_waiting_time']:>10.2f} │")
    print(f"  │ Total Schedule Length            │ {metrics['total_time']:>10.0f} │")
    print(f"  └──────────────────────────────────┴────────────┘")

# ─────────────────── Comparison Table ────────────────────────── #

def print_comparison_table(results: Dict[str, Dict[str, float]]):
    print(f"\n{BOLD}{'═' * 100}")
    print(f"  ALGORITHM COMPARISON")
    print(f"{'═' * 100}{RESET}")

    names = list(results.keys())
    fields = [
        ("Avg Wait", "avg_waiting_time", "{:.2f}"),
        ("Avg TAT", "avg_turnaround_time", "{:.2f}"),
        ("Avg Resp", "avg_response_time", "{:.2f}"),
        ("CPU Util%", "cpu_utilization", "{:.1f}"),
        ("Throughput", "throughput", "{:.4f}"),
        ("Ctx Sw", "context_switches", "{:.0f}"),
    ]

    # header
    hdr = f"  {'Algorithm':<35}"
    for label, _, _ in fields:
        hdr += f"│ {label:>10} "
    print(hdr)
    print(f"  {'─' * (len(hdr) - 2)}")

    for name in names:
        m = results[name]
        row = f"  {name:<35}"
        for _, key, fmt in fields:
            row += f"│ {fmt.format(m[key]):>10} "
        print(row)
    print(f"  {'─' * (len(hdr) - 2)}")

    # highlight best
    print(f"\n  {BOLD}★ Best in each category:{RESET}")
    for label, key, fmt in fields:
        if key == "cpu_utilization" or key == "throughput":
            best = max(results, key=lambda n: results[n][key])
        else:
            best = min(results, key=lambda n: results[n][key])
        val = fmt.format(results[best][key])
        print(f"    {label:<15} → {best}  ({val})")
    print()
