
def plot_gantt_chart(
    assignment,
    robots_data,
    time_slots,
    tasks_data=None
):
    if assignment is None:
        print("No feasible schedule to visualize.")
        return

    if not assignment:
        print("Valid empty schedule: no tasks.")
        return

    import matplotlib.pyplot as plt

    robots = [r["id"] for r in robots_data]
    station_of = None

    if tasks_data is not None:
        station_of = {
            t["id"]: t["station"]
            for t in tasks_data
        }

        if set(assignment) - set(station_of):
            raise ValueError(
                "Assignment contains a task without station data"
            )

        stations = list(dict.fromkeys(
            t["station"] for t in tasks_data
        ))

        groups = [
            (
                "Robot schedules",
                robots,
                lambda task, robot: robot
            ),
            (
                "Station schedules",
                stations,
                lambda task, robot: station_of[task]
            ),
        ]

    else:
        groups = [
            (
                "Robot schedules",
                robots,
                lambda task, robot: robot
            )
        ]

    fig, axes = plt.subplots(
        len(groups),
        1,
        figsize=(11, 3.0 + 2.3 * len(groups)),
        squeeze=False
    )

    palette = plt.get_cmap("tab20")

    task_colors = {
        task: palette(i % 20)
        for i, task in enumerate(sorted(assignment))
    }

    ordered = sorted(
        assignment.items(),
        key=lambda item: (item[1][1], item[0])
    )

    for ax, (title, labels, get_group) in zip(
        axes[:, 0],
        groups
    ):
        positions = {
            name: i for i, name in enumerate(labels)
        }

        for task, (robot, slot) in ordered:
            group = get_group(task, robot)

            if group not in positions:
                raise ValueError(
                    f"Unknown group for task {task}: {group}"
                )

            y = positions[group]

            ax.broken_barh(
                [(slot - 0.4, 0.8)],
                (y - 0.35, 0.7),
                facecolors=task_colors[task],
                edgecolors="white"
            )

            ax.text(
                slot, y, task,
                ha="center",
                va="center",
                fontsize=9,
                color="black"
            )

        ax.set_title(title)

        ax.set_yticks(
            list(positions.values()),
            labels=labels
        )

        ax.set_xticks(time_slots)
        ax.set_xlabel("Time slot")

        ax.set_ylabel(
            "Robot" if title == "Robot schedules"
            else "Station"
        )

        ax.grid(
            axis="x",
            linestyle="--",
            alpha=0.25
        )

        ax.set_axisbelow(True)

        ax.set_xlim(
            min(time_slots) - 0.6,
            max(time_slots) + 0.6
        )

        ax.set_ylim(
            -0.7,
            max(len(labels) - 0.3, 0.7)
        )

    fig.suptitle(
        "Warehouse CSP schedule",
        fontsize=14
    )

    fig.tight_layout()
    plt.show()

    return fig
