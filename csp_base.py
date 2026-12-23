
from dataclasses import dataclass


@dataclass
class CSP:
    variables: list
    domains: dict
    neighbors: dict
    stations: dict


def validate_data(data):
    if not isinstance(data, dict):
        raise ValueError("Input must be a JSON object")

    required = ("robots", "tasks", "time_slots")
    if not all(k in data for k in required):
        raise ValueError("Missing required fields")

    robots = data["robots"]
    tasks = data["tasks"]
    slots = data["time_slots"]

    if not all(isinstance(x, list) for x in (robots, tasks, slots)):
        raise ValueError("Invalid input lists")

    if not slots or any(type(s) is not int or s < 1 for s in slots):
        raise ValueError("Invalid time slots")

    if len(set(slots)) != len(slots):
        raise ValueError("Duplicate time slot")

    robot_ids = []
    for robot in robots:
        if (
            not isinstance(robot, dict)
            or not isinstance(robot.get("id"), str)
            or not robot["id"]
        ):
            raise ValueError("Invalid robot id")

        battery = robot.get("battery")
        if type(battery) is not int or battery < 0:
            raise ValueError("Invalid battery")

        robot_ids.append(robot["id"])

    if len(set(robot_ids)) != len(robot_ids):
        raise ValueError("Duplicate robot id")

    task_ids = []
    for task in tasks:
        if (
            not isinstance(task, dict)
            or not isinstance(task.get("id"), str)
            or not task["id"]
        ):
            raise ValueError("Invalid task id")

        energy = task.get("energy")
        if type(energy) is not int or energy < 0:
            raise ValueError("Invalid energy")

        station = task.get("station")
        if not isinstance(station, str) or not station:
            raise ValueError("Invalid station")

        allowed_robots = task.get("allowed_robots")
        allowed_slots = task.get("allowed_slots")

        if (
            not isinstance(allowed_robots, list)
            or not isinstance(allowed_slots, list)
        ):
            raise ValueError("Invalid allowed values")

        if any(not isinstance(r, str) for r in allowed_robots):
            raise ValueError("Invalid allowed robot")

        if any(type(s) is not int for s in allowed_slots):
            raise ValueError("Invalid allowed slot")

        if (
            len(set(allowed_robots)) != len(allowed_robots)
            or len(set(allowed_slots)) != len(allowed_slots)
        ):
            raise ValueError("Duplicate allowed value")

        if (
            not set(allowed_robots).issubset(robot_ids)
            or not set(allowed_slots).issubset(slots)
        ):
            raise ValueError("Unknown robot or time slot")

        task_ids.append(task["id"])

    if len(set(task_ids)) != len(task_ids):
        raise ValueError("Duplicate task id")


def conflicts(csp, x, value_x, y, value_y):
    robot_x, slot_x = value_x
    robot_y, slot_y = value_y

    return slot_x == slot_y and (
        robot_x == robot_y
        or csp.stations[x] == csp.stations[y]
    )


def validate_assignment(data, assignment):
    validate_data(data)

    if not isinstance(assignment, dict):
        return False

    tasks = {t["id"]: t for t in data["tasks"]}
    batteries = {r["id"]: r["battery"] for r in data["robots"]}

    if set(assignment) != set(tasks):
        return False

    values = {}

    for task_id, raw_value in assignment.items():
        if not isinstance(raw_value, (tuple, list)) or len(raw_value) != 2:
            return False

        robot, slot = raw_value

        if not isinstance(robot, str) or type(slot) is not int:
            return False

        task = tasks[task_id]

        if (
            robot not in task["allowed_robots"]
            or slot not in task["allowed_slots"]
            or task["energy"] > batteries[robot]
        ):
            return False

        values[task_id] = (robot, slot)

    task_ids = list(tasks)

    for i, x in enumerate(task_ids):
        for y in task_ids[i + 1:]:
            robot_x, slot_x = values[x]
            robot_y, slot_y = values[y]

            if slot_x == slot_y and (
                robot_x == robot_y
                or tasks[x]["station"] == tasks[y]["station"]
            ):
                return False

    return True
