
import random


def generate_warehouse_data(
    num_robots=4,
    num_tasks=6,
    num_time_slots=3,
    num_stations=3,
    seed=42,
    mode="random",
):
    params = (
        num_robots,
        num_tasks,
        num_time_slots,
        num_stations,
    )

    if any(type(v) is not int for v in params):
        raise ValueError("Sizes must be integers")

    if (
        min(num_robots, num_time_slots, num_stations) < 1
        or num_tasks < 0
    ):
        raise ValueError("Invalid problem size")

    if mode not in {"random", "solvable", "unsolvable"}:
        raise ValueError("Unknown mode")

    if mode == "unsolvable" and num_tasks < 2:
        raise ValueError("At least two tasks are required")

    capacity = min(num_robots, num_stations) * num_time_slots

    if mode == "solvable" and num_tasks > capacity:
        raise ValueError("Too many tasks for a feasible schedule")

    rng = random.Random(seed)

    robots = [
        {
            "id": f"R{i + 1}",
            "battery": rng.randint(3, 10),
        }
        for i in range(num_robots)
    ]

    slots = list(range(1, num_time_slots + 1))
    stations = [f"S{i + 1}" for i in range(num_stations)]
    robot_ids = [r["id"] for r in robots]
    battery = {r["id"]: r["battery"] for r in robots}

    def shuffled(items):
        result = list(items)
        rng.shuffle(result)
        return result

    tasks = []

    if mode == "solvable":
        # Build a hidden feasible schedule.
        # Larger instances also contain a search trap.
        gadget = (
            num_tasks >= 4
            and num_robots >= 3
            and num_time_slots >= 4
        )

        used_robot_slots = set()
        used_station_slots = set()

        if gadget:
            ra, rb, rc = shuffled(robot_ids)[:3]
            bad, good, third, fourth = shuffled(slots)[:4]
            station = rng.choice(stations)

            chosen = [
                (ra, good, station),
                (rb, bad, station),
                (rc, third, station),
                (rb, fourth, station),
            ]

            gadget_specs = [
                ([ra], [bad, good]),
                ([rb], [bad, third]),
                ([rc], [bad, third]),
                ([ra, rb, rc], [good, fourth]),
            ]

            for i, ((wr, ws, st), (rr, ss)) in enumerate(
                zip(chosen, gadget_specs)
            ):
                tasks.append({
                    "id": f"T{i + 1}",
                    "station": st,
                    "energy": 1,
                    "allowed_robots": shuffled(rr),
                    "allowed_slots": shuffled(ss),
                })

                used_robot_slots.add((wr, ws))
                used_station_slots.add((st, ws))

        active_count = max(
            1,
            (num_tasks + num_time_slots - 1) // num_time_slots
        )

        active_stations = shuffled(stations)[:active_count]

        if gadget and station not in active_stations:
            active_stations[-1] = station

        witnesses = []

        for slot in slots:
            r_order = shuffled([
                r for r in robot_ids
                if (r, slot) not in used_robot_slots
            ])

            s_order = shuffled([
                s for s in active_stations
                if (s, slot) not in used_station_slots
            ])

            for r, s in zip(r_order, s_order):
                witnesses.append((r, slot, s))

        rng.shuffle(witnesses)

        remaining = num_tasks - len(tasks)

        if len(witnesses) < remaining:
            raise AssertionError("Insufficient witness capacity")

        for i, (w_robot, w_slot, task_station) in enumerate(
            witnesses[:remaining],
            start=len(tasks)
        ):
            energy = rng.randint(1, battery[w_robot])

            available_r = [w_robot] + [
                r for r in robot_ids
                if r != w_robot and rng.random() < 0.50
            ]

            available_s = [w_slot] + [
                s for s in slots
                if s != w_slot and rng.random() < 0.50
            ]

            tasks.append({
                "id": f"T{i + 1}",
                "station": task_station,
                "energy": energy,
                "allowed_robots": shuffled(available_r),
                "allowed_slots": shuffled(available_s),
            })

    else:
        # Every task starts with at least one
        # energy-feasible robot/slot combination.
        for i in range(num_tasks):
            witness_robot = rng.choice(robots)
            energy = rng.randint(
                1, witness_robot["battery"]
            )
            witness_slot = rng.choice(slots)

            available_r = [witness_robot["id"]] + [
                r for r in robot_ids
                if (
                    r != witness_robot["id"]
                    and rng.random() < 0.50
                )
            ]

            available_s = [witness_slot] + [
                s for s in slots
                if s != witness_slot and rng.random() < 0.50
            ]

            tasks.append({
                "id": f"T{i + 1}",
                "station": rng.choice(stations),
                "energy": energy,
                "allowed_robots": shuffled(available_r),
                "allowed_slots": shuffled(available_s),
            })

        if mode == "unsolvable":
            # k tasks share one station but only k-1
            # available time slots (pigeonhole principle).
            k = max(
                2,
                min(num_tasks, num_time_slots, 4)
            )

            chosen_slots = shuffled(slots)[:k - 1]
            bottleneck_station = rng.choice(stations)

            for task in tasks[:k]:
                task["station"] = bottleneck_station
                task["energy"] = 1

                task["allowed_robots"] = shuffled(
                    robot_ids
                )[:min(2, num_robots)]

                task["allowed_slots"] = shuffled(
                    chosen_slots
                )

    rng.shuffle(tasks)

    return {
        "robots": robots,
        "tasks": tasks,
        "time_slots": slots,
    }
