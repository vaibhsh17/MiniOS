
from memory_manager import allocated_memory, free_memory

processes = []
next_pid = 1


def start_process(name, burst_time, priority, owner="admin"):
    global next_pid

    process = {
        "pid": next_pid,
        "name": name,
        "burst_time": burst_time,
        "priority": priority,
        "owner": owner,
        "status": "Running"
    }

    processes.append(process)

    print(
        f"Process '{name}' started "
        f"with burst time {burst_time} ms "
        f"and priority {priority}."
    )
    print(f"Owner: {owner}")

    next_pid += 1


def list_processes():
    if not processes:
        print("No processes available.")
        return

    print("\nPID\tName\t\tOwner\t\tStatus")
    print("-----------------------------------------------")

    for process in processes:
        print(
            f"{process['pid']}\t"
            f"{process['name']}\t\t"
            f"{process['owner']}\t\t"
            f"{process['status']}"
        )


def get_processes():
    return processes.copy()


def stop_process(pid, current_user="admin", role=None):
    for process in processes:
        if process["pid"] == pid:

            if process["status"] == "Stopped":
                print(
                    f"Process '{process['name']}' "
                    "is already stopped."
                )
                return

            # Check process ownership
            if (
                process["owner"] != current_user
                and current_user != "admin"
                and role != "admin"
            ):
                print("Permission denied. You cannot stop this process.")
                return

            process["status"] = "Stopped"

            print(f"Process '{process['name']}' stopped.")

            # Release allocated memory
            if process["name"] in allocated_memory:
                free_memory(process["name"])

            return

    print("Process not found.")
