
from csp_base import CSP, conflicts, validate_data


def build_csp(data):
    """
    TODO 1:
    1. Validate input.
    2. Build initial domains.
    3. Enforce node consistency.
    4. Build the effective constraint graph.
    """
    validate_data(data)
    raise NotImplementedError


def select_unassigned_variable(csp, assignment, domains):
    """
    TODO 2:
    Select a variable using:
    - MRV
    - Degree heuristic for ties
    - Original task order for remaining ties
    """
    raise NotImplementedError


def order_domain_values(csp, var, assignment, domains):
    """
    TODO 3:
    Order values using LCV.

    Count the values removed from the current
    domains of unassigned neighbors.

    Preserve domain order when scores are equal.
    """
    raise NotImplementedError


def is_consistent(csp, var, value, assignment):
    """
    TODO 4:
    Check binary constraints against
    already assigned neighbors.
    """
    raise NotImplementedError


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
