"""
AutoPy - System Resource Monitor
Author: Mohamed Solaiman
Description: Real-time system resource monitor displaying CPU usage,
memory consumption, and disk usage. Built while learning system
administration with Python and the psutil library.
"""

import psutil
import time
import sys


def get_cpu_info():
    """Collect CPU usage information."""
    per_core = psutil.cpu_percent(interval=1, percpu=True)
    overall = psutil.cpu_percent(interval=0)
    core_count = psutil.cpu_count(logical=True)
    physical_cores = psutil.cpu_count(logical=False)
    return {
        'physical_cores': physical_cores,
        'logical_cores': core_count,
        'per_core_usage': per_core,
        'overall_usage': overall
    }


def get_memory_info():
    """Collect memory (RAM) usage information."""
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return {
        'total_gb': round(mem.total / (1024 ** 3), 2),
        'available_gb': round(mem.available / (1024 ** 3), 2),
        'used_gb': round(mem.used / (1024 ** 3), 2),
        'percent': mem.percent,
        'swap_total_gb': round(swap.total / (1024 ** 3), 2),
        'swap_used_gb': round(swap.used / (1024 ** 3), 2),
        'swap_percent': swap.percent
    }


def get_disk_info():
    """Collect disk partition usage information."""
    partitions = []
    for partition in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            partitions.append({
                'device': partition.device,
                'mountpoint': partition.mountpoint,
                'fstype': partition.fstype,
                'total_gb': round(usage.total / (1024 ** 3), 2),
                'used_gb': round(usage.used / (1024 ** 3), 2),
                'free_gb': round(usage.free / (1024 ** 3), 2),
                'percent': usage.percent
            })
        except PermissionError:
            continue
    return partitions


def display_report():
    """Print a formatted system resource report."""
    print("\n" + "=" * 50)
    print("  AutoPy - System Resource Monitor")
    print("=" * 50)

    # CPU Report
    cpu = get_cpu_info()
    print(f"\n  CPU ({cpu['physical_cores']} physical / {cpu['logical_cores']} logical cores)")
    print(f"  Overall usage: {cpu['overall_usage']}%")
    print("  Per-core usage:")
    for idx, usage in enumerate(cpu['per_core_usage']):
        bar_filled = int(usage / 5)
        bar_empty = 20 - bar_filled
        bar = '█' * bar_filled + '░' * bar_empty
        print(f"    Core {idx:2d}: [{bar}] {usage:5.1f}%")

    # Memory Report
    mem = get_memory_info()
    print(f"\n  Memory (RAM)")
    print(f"    Total:     {mem['total_gb']:.2f} GB")
    print(f"    Used:      {mem['used_gb']:.2f} GB ({mem['percent']}%)")
    print(f"    Available: {mem['available_gb']:.2f} GB")
    mem_bar_filled = int(mem['percent'] / 5)
    mem_bar_empty = 20 - mem_bar_filled
    mem_bar = '█' * mem_bar_filled + '░' * mem_bar_empty
    print(f"    [{mem_bar}] {mem['percent']}%")

    if mem['swap_total_gb'] > 0:
        print(f"\n  Swap")
        print(f"    Total: {mem['swap_total_gb']:.2f} GB | Used: {mem['swap_used_gb']:.2f} GB ({mem['swap_percent']}%)")

    # Disk Report
    disks = get_disk_info()
    print(f"\n  Disk Partitions")
    for disk in disks:
        print(f"    {disk['mountpoint']} ({disk['fstype']})")
        print(f"      Total: {disk['total_gb']:.2f} GB | Used: {disk['used_gb']:.2f} GB | Free: {disk['free_gb']:.2f} GB")
        disk_bar_filled = int(disk['percent'] / 5)
        disk_bar_empty = 20 - disk_bar_filled
        disk_bar = '█' * disk_bar_filled + '░' * disk_bar_empty
        print(f"      [{disk_bar}] {disk['percent']}%")

    print("\n" + "=" * 50)


def monitor_loop(interval=5):
    """Continuously monitor and display system resources."""
    try:
        while True:
            display_report()
            print(f"  Refreshing every {interval}s... (Ctrl+C to stop)")
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\n[AutoPy] Monitoring stopped.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--once":
        display_report()
    else:
        interval = 5
        if len(sys.argv) > 1:
            try:
                interval = int(sys.argv[1])
            except ValueError:
                pass
        print(f"[AutoPy] Starting system monitor (refresh: {interval}s)")
        monitor_loop(interval)
