#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════╗
║              CPU  PERFORMANCE  SIMULATOR                    ║
║  Demonstrates CPU scheduling & resource management clearly  ║
╚══════════════════════════════════════════════════════════════╝

Run:  python main.py
"""

import os
import sys
from typing import List, Dict

from process import Process, deep_copy_processes
from generator import generate_random_processes, input_processes_manually, get_demo_processes
from metrics import compute_metrics
from visualizer import (print_gantt_chart, print_process_table,
                         print_metrics, print_comparison_table)
from schedulers import ALGORITHM_MAP


BOLD = "\033[1m"
RESET = "\033[0m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"


# ──────────────────────── helpers ──────────────────────────── #

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(f"""
{CYAN}╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║        ██████╗██████╗ ██╗   ██╗    ███████╗██╗███╗   ███╗        ║
║       ██╔════╝██╔══██╗██║   ██║    ██╔════╝██║████╗ ████║        ║
║       ██║     ██████╔╝██║   ██║    ███████╗██║██╔████╔██║        ║
║       ██║     ██╔═══╝ ██║   ██║    ╚════██║██║██║╚██╔╝██║        ║
║       ╚██████╗██║     ╚██████╔╝    ███████║██║██║ ╚═╝ ██║        ║
║        ╚═════╝╚═╝      ╚═════╝     ╚══════╝╚═╝╚═╝     ╚═╝        ║
║                                                                  ║
║              CPU  Performance  Simulator  v1.0                   ║
║              ─────────────────────────────────                   ║
╚══════════════════════════════════════════════════════════════════╝{RESET}
""")


def show_process_set(processes: List[Process]):
    print(f"\n  {BOLD}Current Process Set ({len(processes)} processes):{RESET}")
    print(f"  {'PID':>4}   {'Arrival':>7}   {'Burst':>5}   {'Priority':>8}")
    print(f"  {'─' * 35}")
    for p in sorted(processes, key=lambda p: p.pid):
        print(f"  {'P' + str(p.pid):>4}   {p.arrival_time:>7}"
              f"   {p.burst_time:>5}   {p.priority:>8}")
    print()


def ask_quantum() -> int:
    while True:
        try:
            q = int(input(f"  Enter time quantum (e.g. 2): "))
            if q > 0:
                return q
        except ValueError:
            pass
        print("  ⚠  Enter a positive integer.")

# ────────────── run single algorithm ─────────────────────── #

def run_single(processes: List[Process]):
    print(f"\n  {BOLD}Select Scheduling Algorithm:{RESET}")
    for key, (name, _, _) in ALGORITHM_MAP.items():
        print(f"    {key}. {name}")
    choice = input(f"\n  Choice [1‑7]: ").strip()

    if choice not in ALGORITHM_MAP:
        print("  ⚠  Invalid choice.")
        return

    name, func, extra = ALGORITHM_MAP[choice]
    kwargs = {}

    if "quantum" in extra:
        kwargs["quantum"] = ask_quantum()

    procs = deep_copy_processes(processes)
    gantt = func(procs, **kwargs)
    metrics = compute_metrics(procs, gantt)

    print_gantt_chart(gantt, title=name)
    print_process_table(procs, title=name)
    print_metrics(metrics, title=name)
    input(f"\n  Press Enter to continue...")

# ────────────── run comparison ───────────────────────────── #

def run_comparison(processes: List[Process]):
    quantum = ask_quantum()
    print(f"\n  {BOLD}Running all algorithms...{RESET}\n")

    all_metrics: Dict[str, Dict[str, float]] = {}

    for key in sorted(ALGORITHM_MAP.keys()):
        name, func, extra = ALGORITHM_MAP[key]
        kwargs = {}
        if "quantum" in extra:
            kwargs["quantum"] = quantum

        procs = deep_copy_processes(processes)
        gantt = func(procs, **kwargs)
        metrics = compute_metrics(procs, gantt)
        all_metrics[name] = metrics

        print_gantt_chart(gantt, title=name)
        print_process_table(procs, title=name)
        print_metrics(metrics, title=name)

    print_comparison_table(all_metrics)
    input(f"  Press Enter to continue...")

# ────────────── main menu ────────────────────────────────── #

def main():
    processes: List[Process] = get_demo_processes()

    while True:
        clear()
        banner()
        show_process_set(processes)

        print(f"  {YELLOW}{'─' * 50}{RESET}")
        print(f"  {BOLD}MAIN MENU{RESET}")
        print(f"  {YELLOW}{'─' * 50}{RESET}")
        print(f"    1.  Run a single scheduling algorithm")
        print(f"    2.  Compare ALL algorithms side‑by‑side")
        print(f"    3.  Enter processes manually")
        print(f"    4.  Generate random processes")
        print(f"    5.  Load demo process set")
        print(f"    0.  Exit")
        print(f"  {YELLOW}{'─' * 50}{RESET}")

        choice = input(f"\n  Your choice: ").strip()

        if choice == "1":
            run_single(processes)

        elif choice == "2":
            run_comparison(processes)

        elif choice == "3":
            new = input_processes_manually()
            if new:
                processes = new
                print(f"\n  {GREEN}✓ Loaded {len(processes)} processes.{RESET}")
            else:
                print("  No processes entered.")
            input("  Press Enter to continue...")

        elif choice == "4":
            try:
                cnt = int(input("  How many processes? [6]: ").strip() or "6")
            except ValueError:
                cnt = 6
            try:
                seed_str = input("  Random seed (blank=random): ").strip()
                seed = int(seed_str) if seed_str else None
            except ValueError:
                seed = None
            processes = generate_random_processes(count=cnt, seed=seed)
            print(f"\n  {GREEN}✓ Generated {cnt} random processes.{RESET}")
            input("  Press Enter to continue...")

        elif choice == "5":
            processes = get_demo_processes()
            print(f"\n  {GREEN}✓ Demo set loaded.{RESET}")
            input("  Press Enter to continue...")

        elif choice == "0":
            print(f"\n  {CYAN}Goodbye!{RESET}\n")
            sys.exit(0)

        else:
            print("  ⚠  Invalid choice.")
            input("  Press Enter to continue...")


if __name__ == "__main__":
    main()
