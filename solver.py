from csp_base import CSP, conflicts, validate_data

def build_csp(data):
    """Build domains and the effective constraint graph."""
    validate_data(data)

    variables = [task["id"] for task in data["tasks"]]
    batteries = {
        robot["id"]: robot["battery"]
        for robot in data["robots"]
    }

    domains = {}
    neighbors = {var: [] for var in variables}
    stations = {}

    # Build domains and enforce node consistency
    for task in data["tasks"]:
        var = task["id"]
        stations[var] = task["station"]
        domains[var] = []

        for robot in task["allowed_robots"]:
            if task["energy"] <= batteries[robot]:
                for slot in task["allowed_slots"]:
                    domains[var].append((robot, slot))

    csp = CSP(variables, domains, neighbors, stations)

    # Build the undirected constraint graph
    for i, x in enumerate(variables):
        for y in variables[i + 1:]:
            if any(
                conflicts(csp, x, vx, y, vy)
                for vx in domains[x]
                for vy in domains[y]
            ):
                neighbors[x].append(y)
                neighbors[y].append(x)

    return csp




def select_unassigned_variable(csp, assignment, domains):
    """Select a variable using MRV and Degree Heuristic."""

    unassigned = [
        var for var in csp.variables
        if var not in assignment
    ]

    def priority(var):
        # MRV: number of remaining values
        mrv = len(domains[var])

        # Degree: number of unassigned neighbors
        degree = sum(
            1 for neighbor in csp.neighbors[var]
            if neighbor not in assignment
        )

        return (mrv, -degree)

    return min(unassigned, key=priority)



def order_domain_values(csp, var, assignment, domains):
    """Order domain values using LCV."""

    def score(value):
        removed = 0

        for neighbor in csp.neighbors[var]:
            if neighbor in assignment:
                continue

            for neighbor_value in domains[neighbor]:
                if conflicts(csp, var, value,
                             neighbor, neighbor_value):
                    removed += 1

        return removed

    return sorted(domains[var], key=score)



def is_consistent(csp, var, value, assignment):
    """Check consistency with already assigned neighbors."""

    for neighbor in csp.neighbors[var]:
        if neighbor in assignment:
            if conflicts(csp, var, value,
                         neighbor, assignment[neighbor]):
                return False

    return True



def forward_checking(csp, var, value, assignment, domains):
    """
    TODO 5:
    Remove incompatible values from unassigned
    neighbors after assigning var = value.

    Return:
        A new domains dictionary, or None
        if any unassigned domain becomes empty.

    Do not modify the parent domains.
    """
    raise NotImplementedError


def solve_csp(csp):
    """
    TODO 6:
    Implement Backtracking Search using
    the functions defined above.

    Return:
        A complete valid assignment, or None
        if no solution exists.
    """
    raise NotImplementedError
