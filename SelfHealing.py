
import psutil
import time
import logging

logging.basicConfig(
    filename="cpu_monitor.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

CPU_THRESHOLD = 90
CHECK_INTERVAL = 30

def get_top_cpu_processes():

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "username"]
    ):
        try:
            process.cpu_percent(interval=None)

        except (psutil.NoSuchProcess,
                psutil.AccessDenied):
            continue

        processes.append(process)

    time.sleep(1)

    process_details = []

    for process in processes:
        try:
            cpu = process.cpu_percent(interval=None)

            process_details.append({
                "pid": process.pid,
                "name": process.name(),
                "username": process.username(),
                "cpu": cpu
            })

        except (psutil.NoSuchProcess,
                psutil.AccessDenied):
            continue

    return sorted(
        process_details,
        key=lambda item: item["cpu"],
        reverse=True
    )


def monitor_cpu():

    while True:

        host_cpu = psutil.cpu_percent(interval=1)

        if host_cpu > CPU_THRESHOLD:

            logging.warning(
                f"High host CPU detected: {host_cpu}%"
            )

            processes = get_top_cpu_processes()

            for process in processes[:5]:

                logging.info(
                    f"PID={process['pid']} "
                    f"Name={process['name']} "
                    f"User={process['username']} "
                    f"CPU={process['cpu']}%"
                )

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    monitor_cpu()
