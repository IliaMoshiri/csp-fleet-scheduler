
import json
import sys

from csp_base import validate_assignment
from solver import build_csp, solve_csp


def run(data, plot=False):
    csp = build_csp(data)
    solution = solve_csp(csp)

    if solution is not None:
        if not validate_assignment(data, solution):
            raise RuntimeError("Solver returned an invalid assignment")

    result = {
        "status": "solved" if solution is not None else "no_solution",
        "assignment": solution
    }

    print(json.dumps(result, ensure_ascii=False, indent=2))

    if plot:
        from visualizer import plot_gantt_chart

        plot_gantt_chart(
            solution,
            data["robots"],
            data["time_slots"],
            data["tasks"]
        )

    return solution


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.json"

    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    run(data, plot="--plot" in sys.argv[2:])
