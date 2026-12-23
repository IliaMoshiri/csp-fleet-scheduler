# 🤖 CSP Fleet Scheduler

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-CSP-blue)
![Tests](https://img.shields.io/badge/Tests-100%2F100_Passed-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)
![Course](https://img.shields.io/badge/Course-Artificial_Intelligence-orange)

A Python-based Constraint Satisfaction Problem (CSP) solver for scheduling robotic fleets in a warehouse environment.

Developed as the second computer assignment of the Artificial Intelligence course.

---

## 📖 Overview

The goal of this project is to assign warehouse tasks to available robots and time slots while satisfying all scheduling constraints.

Each task must be assigned exactly one robot and one time slot. The solver uses Backtracking Search combined with constraint propagation and search heuristics to find a valid schedule.

The project focuses on finding a feasible solution rather than optimizing the makespan or balancing robot workloads.

## ✨ Features

- Constraint Satisfaction Problem modeling
- Node Consistency
- Effective Constraint Graph construction
- Backtracking Search
- Minimum Remaining Values (MRV)
- Degree Heuristic
- Least Constraining Value (LCV)
- Forward Checking
- Automatic solution validation
- Solvable and unsolvable instance generation
- Gantt chart visualization
- JSON-based input and output

## 🧩 Problem Formulation

The scheduling problem is modeled as a CSP consisting of variables, domains, and constraints.

| Component | Description |
|---|---|
| Variables | Warehouse tasks |
| Domains | Allowed robot and time-slot pairs |
| Unary Constraints | Robot battery capacity |
| Binary Constraints | Robot and station availability |
| Solution | A complete and consistent task assignment |

### Constraints

**1. Energy Constraint**

A robot can perform a task only if its battery capacity is sufficient for that task.

**2. Robot Constraint**

A robot cannot perform multiple tasks during the same time slot.

**3. Station Constraint**

Multiple tasks cannot occupy the same workstation during the same time slot, even when assigned to different robots.

Energy feasibility is evaluated independently for each task.

## 🧠 Algorithms and Heuristics

| Technique | Purpose |
|---|---|
| Node Consistency | Removes values violating unary constraints |
| Constraint Graph | Identifies potentially conflicting tasks |
| MRV | Selects the variable with the smallest remaining domain |
| Degree Heuristic | Breaks MRV ties using unassigned neighbors |
| LCV | Prioritizes values that eliminate fewer neighboring options |
| Consistency Checking | Detects conflicts with assigned variables |
| Forward Checking | Removes incompatible values from unassigned neighbors |
| Backtracking | Explores alternative assignments when a branch fails |

When heuristic scores are equal, the original task order or current domain order is preserved as required.

### Search Workflow

1. Validate the input data.
2. Construct and filter variable domains.
3. Build the effective constraint graph.
4. Select an unassigned variable using MRV and Degree.
5. Order its domain values using LCV.
6. Check consistency with existing assignments.
7. Apply Forward Checking.
8. Continue recursively or backtrack if necessary.
9. Return the first complete valid solution or report failure.

## 📁 Project Structure

```text
csp-fleet-scheduler/
├── csp_base.py
├── generator.py
├── main.py
├── main.ipynb
├── sample.json
├── solver.py
├── visualizer.py
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| `solver.py` | Main CSP solver and heuristic implementations |
| `csp_base.py` | CSP data structure, constraints, and validation |
| `generator.py` | Warehouse problem instance generator |
| `main.py` | Command-line entry point |
| `main.ipynb` | Interactive Jupyter Notebook |
| `sample.json` | Sample warehouse problem |
| `visualizer.py` | Gantt chart visualization |
| `.gitignore` | Git exclusion rules |
| `README.md` | Project documentation |

## ⚙️ Requirements

- Python 3
- Matplotlib (optional, for visualization)
- Jupyter Notebook (optional, for interactive execution)

The core CSP solver uses Python's standard library and does not require external dependencies.

To install the visualization dependency:

```bash
python -m pip install matplotlib
```

## 🚀 Getting Started

Open a terminal in the project directory.

### Run the Sample Problem

```bash
python main.py sample.json
```

### Run with Visualization

```bash
python main.py sample.json --plot
```

### Generate a Solvable Instance

```bash
python -c "from generator import generate_warehouse_data; from main import run; run(generate_warehouse_data(mode='solvable'))"
```

### Generate an Unsolvable Instance

```bash
python -c "from generator import generate_warehouse_data; from main import run; run(generate_warehouse_data(mode='unsolvable'))"
```

### Generate a Larger Instance

```bash
python -c "from generator import generate_warehouse_data; from main import run; run(generate_warehouse_data(num_robots=6, num_tasks=20, num_time_slots=6, num_stations=4, seed=42, mode='solvable'))"
```

## 📥 Input Format

The program accepts JSON files containing robots, tasks, and available time slots.

Example:

```json
{
  "robots": [
    {
      "id": "R1",
      "battery": 8
    }
  ],
  "tasks": [
    {
      "id": "T1",
      "station": "S1",
      "energy": 4,
      "allowed_robots": ["R1"],
      "allowed_slots": [1, 2]
    }
  ],
  "time_slots": [1, 2]
}
```

Each task specifies its workstation, energy requirement, allowed robots, and allowed time slots.

## 📤 Output Format

### Solved Instance

```json
{
  "status": "solved",
  "assignment": {
    "T4": ["R3", 1],
    "T1": ["R1", 2],
    "T5": ["R2", 3],
    "T6": ["R4", 4],
    "T2": ["R1", 1],
    "T3": ["R2", 1]
  }
}
```

### Unsolvable Instance

```json
{
  "status": "no_solution",
  "assignment": null
}
```

Any complete assignment satisfying all constraints is considered valid.

## 📊 Visualization

The visualization module generates two Gantt charts:

- **Robot schedules:** Displays assigned tasks for each robot.
- **Station schedules:** Displays assigned tasks for each workstation.

These charts provide a visual representation of the generated schedule and help identify potential scheduling conflicts.

### Sample Schedule

| Task | Robot | Station | Time Slot |
|---|---|---|---|
| T1 | R1 | S1 | 2 |
| T2 | R1 | S2 | 1 |
| T3 | R2 | S3 | 1 |
| T4 | R3 | S1 | 1 |
| T5 | R2 | S1 | 3 |
| T6 | R4 | S1 | 4 |

## 🧪 Testing and Results

The solver was evaluated using the provided instance generator, sample data, and boundary cases.

### Automated Testing

| Test Category | Total | Passed | Failed |
|---|---:|---:|---:|
| Solvable instances | 50 | 50 | 0 |
| Unsolvable instances | 50 | 50 | 0 |
| **Total** | **100** | **100** | **0** |

**Observed pass rate: 100%**

### Additional Tests

| Test Case | Result |
|---|---|
| Sample warehouse problem | Passed |
| Larger instance with 20 tasks | Passed |
| Empty task list | Passed |
| Empty allowed robot list | Passed |
| Conflicting workstation assignments | Passed |
| Sample Gantt chart | Passed |
| Generated instance Gantt chart | Passed |

All tested solvable instances returned valid assignments, and all tested unsolvable instances were correctly identified.

## 🛡️ Implementation Details

- Original function signatures and data formats are preserved.
- The constraint graph remains fixed during search.
- Domain filtering preserves the order of remaining values.
- Forward Checking uses independent domain copies.
- Failed assignments are removed during backtracking.
- No solutions are hardcoded.
- Search terminates after finding the first valid solution.

## 🎯 Learning Objectives

This project demonstrates:

- Modeling real-world scheduling problems as CSPs.
- Applying unary and binary constraints.
- Implementing recursive Backtracking Search.
- Using heuristics to guide variable and value selection.
- Applying constraint propagation to prune the search space.
- Evaluating algorithm correctness on different problem instances.

## 👨‍💻 Author

**Ilia Moshiri**

- Course: Artificial Intelligence
- Assignment: Computer Assignment 2
- Semester: Fall 1405

## 📚 References

- Artificial Intelligence course lecture notes.
- Computer Assignment 2 — CSP Fleet Scheduling specification.
- Instructor-provided starter code and problem generator.

---

🤖 **Constraint-based scheduling with intelligent search and efficient pruning.**