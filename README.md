# CPU Performance Simulator

A terminal-based simulator that demonstrates how an Operating System schedules processes on a CPU. Implements **7 scheduling algorithms** with colored Gantt charts, per-process metrics, and a side-by-side comparison engine.

```
╔══════════════════════════════════════════════════════════════════╗
║        ██████╗██████╗ ██╗   ██╗    ███████╗██╗███╗   ███╗        ║
║       ██╔════╝██╔══██╗██║   ██║    ██╔════╝██║████╗ ████║        ║
║       ██║     ██████╔╝██║   ██║    ███████╗██║██╔████╔██║        ║
║       ██║     ██╔═══╝ ██║   ██║    ╚════██║██║██║╚██╔╝██║        ║
║       ╚██████╗██║     ╚██████╔╝    ███████║██║██║ ╚═╝ ██║        ║
║        ╚═════╝╚═╝      ╚═════╝     ╚══════╝╚═╝╚═╝     ╚═╝        ║
║              CPU  Performance  Simulator  v1.0                   ║
╚══════════════════════════════════════════════════════════════════╝
```

---

## What It Does

The CPU can only run **one process at a time**. When multiple processes compete for the CPU, the OS must decide: *who goes first, for how long, and what happens when a new process arrives?* This simulator answers that question by running 7 different scheduling strategies on the same workload and measuring the results.

---

## Algorithms Implemented

| # | Algorithm | Type | Key Trait |
|---|-----------|------|-----------|
| 1 | **FCFS** — First Come First Serve | Non-Preemptive | Simplest; arrival order wins |
| 2 | **SJF** — Shortest Job First | Non-Preemptive | Shortest burst runs next |
| 3 | **SRTF** — Shortest Remaining Time First | Preemptive | Optimal avg wait; most switches |
| 4 | **RR** — Round Robin | Preemptive | Fixed time quantum; fairest |
| 5 | **Priority (NP)** — Non-Preemptive | Non-Preemptive | Highest priority runs to completion |
| 6 | **Priority (P)** — Preemptive | Preemptive | Higher priority can interrupt |
| 7 | **Multilevel Queue** | Mixed | Q0=RR, Q1=SJF, Q2=FCFS by priority band |

---

## Project Structure

```
cpu_scheduler_simulator/
├── main.py              # Entry point & interactive menu
├── process.py           # Process data model (dataclass)
├── metrics.py           # Performance metrics calculator
├── visualizer.py        # Gantt chart & comparison tables (ANSI color)
├── generator.py         # Random process generator & manual input
└── schedulers/
    ├── __init__.py      # Algorithm registry (ALGORITHM_MAP)
    ├── fcfs.py
    ├── sjf.py
    ├── srtf.py
    ├── round_robin.py
    ├── priority.py      # Both NP and P variants
    └── multilevel.py
```

---

## Requirements

- Python **3.10+** (uses `int | None` union syntax)
- No external libraries — standard library only

---

## How to Run

```bash
git clone https://github.com/shroff45/CPU-Performance-Simulator.git
cd CPU-Performance-Simulator
python main.py
```

---

## Menu Options

```
1. Run a single scheduling algorithm
2. Compare ALL algorithms side-by-side
3. Enter processes manually
4. Generate random processes
5. Load demo process set
0. Exit
```

---

## Key Concepts

### Process Attributes

| Field | Meaning |
|-------|---------|
| `pid` | Unique process ID |
| `arrival_time` | When the process enters the ready queue |
| `burst_time` | Total CPU time the process needs |
| `priority` | Lower number = higher priority |
| `waiting_time` | Time spent waiting (TAT − Burst) |
| `turnaround_time` | Total time from arrival to completion (CT − Arrival) |
| `response_time` | Time until first CPU access (Start − Arrival) |

### Performance Metrics

| Metric | Formula | Goal |
|--------|---------|------|
| Avg Waiting Time | Σ(WT) / N | Lower ↓ |
| Avg Turnaround Time | Σ(TAT) / N | Lower ↓ |
| Avg Response Time | Σ(RT) / N | Lower ↓ |
| CPU Utilization | (Busy / Total) × 100% | Higher ↑ |
| Throughput | N / Total Time | Higher ↑ |
| Context Switches | Count of CPU switches | Lower ↓ |

---

## Sample Output

```
══════════════════════════════════════════════════════════════════════
  ALGORITHM COMPARISON
══════════════════════════════════════════════════════════════════════
  Algorithm                          │  Avg Wait │   Avg TAT │ CPU Util% │ Throughput │ Ctx Sw
  ────────────────────────────────────────────────────────────────────────────────────────────
  FCFS  (First Come First Serve)     │     12.50 │     18.00 │    100.0  │     0.1818 │      5
  SJF   (Shortest Job First)         │      8.83 │     14.33 │    100.0  │     0.1818 │      5
  SRTF  (Shortest Remaining Time)    │      5.83 │     11.33 │    100.0  │     0.1818 │      9
  RR    (Round Robin, q=2)           │     14.33 │     19.83 │    100.0  │     0.1818 │     15
  Priority (Non-Preemptive)          │      9.50 │     15.00 │    100.0  │     0.1818 │      5
  Priority (Preemptive)              │      8.33 │     13.83 │    100.0  │     0.1818 │     11
  Multilevel Queue                   │     10.00 │     15.50 │    100.0  │     0.1818 │      8

  ★ Best in each category:
    Avg Wait        → SRTF  (5.83)
    Avg TAT         → SRTF  (11.33)
    Avg Resp        → SRTF  (3.83)
    CPU Util%       → FCFS  (100.0)
    Throughput      → FCFS  (0.1818)
    Ctx Sw          → FCFS  (5)
```

---

## Algorithm Trade-offs

| Algorithm | Strength | Weakness | Starvation? |
|-----------|----------|----------|-------------|
| FCFS | Simple, no starvation | Convoy effect, high avg wait | No |
| SJF | Minimum avg wait (NP) | Needs burst time upfront | Yes |
| SRTF | Optimal avg wait | High context switches, overhead | Yes |
| Round Robin | Fair, good response time | High avg wait, many switches | No |
| Priority (NP) | Important tasks first | Low-priority starvation | Yes |
| Priority (P) | Urgent tasks preempt | More starvation risk | Yes |
| Multilevel Queue | Flexible, realistic | Complex, lower-queue starvation | Yes |

---

## Architecture Notes

- **Modular design** — each algorithm is self-contained in its own file. Adding a new one requires one file + one line in `schedulers/__init__.py`.
- **Deep copy** — `deep_copy_processes()` ensures each algorithm gets a fresh, unmodified process list for fair comparison.
- **Gantt data** — every scheduler returns `[{"pid", "start", "end"}, ...]` which `visualizer.py` renders independently of the scheduler logic.
- **Side-effect metrics** — schedulers fill `waiting_time`, `turnaround_time`, etc. directly on process objects; `metrics.py` aggregates them.

---

## Demo Process Set

```
PID  Arrival  Burst  Priority
 P1      0      6       2
 P2      1      8       1
 P3      2      7       4
 P4      3      3       0
 P5      5      4       3
 P6      7      5       1
```

Total CPU work: 33 units. All processes arrive before any finish, making it a good stress test for all algorithms.
