"""
AutoPy - System Information Viewer
Author: Mohamed Solaiman
Description: Displays key system and CPU information including OS
details, boot time, CPU frequency, and per-core usage.
Built while studying system administration with Python.
"""


import psutil
import platform
from datetime import datetime


def show_os_details():
    """Print operating system and hardware information."""
    print("=" * 35)
    print("   AutoPy - System Information")
    print("=" * 35)
    sys_data = platform.uname()
    print(f"  OS:         {sys_data.system}")
    print(f"  Version:    {sys_data.version}")
    print(f"  Release:    {sys_data.release}")
    print(f"  Machine:    {sys_data.machine}")
    print(f"  Processor:  {sys_data.processor}")


def show_boot_time():
    """Print the last system boot timestamp."""
    boot_ts = psutil.boot_time()
    boot_dt = datetime.fromtimestamp(boot_ts)
    print(f"\n  Booted on:  {boot_dt.day}/{boot_dt.month}/{boot_dt.year}")
    print(f"  Boot time:  {boot_dt.hour}:{boot_dt.minute}:{boot_dt.second}")


def show_cpu_info():
    """Print CPU frequency and per-core usage."""
    print("\n" + "=" * 35)
    print("   AutoPy - CPU Information")
    print("=" * 35)

    freq = psutil.cpu_freq()
    print(f"  Current freq:  {freq.current:.0f} MHz")
    print(f"  Max freq:      {freq.max:.0f} MHz")
    print(f"  Min freq:      {freq.min:.0f} MHz")

    print("\n  Per-core usage:")
    for core_idx, usage in enumerate(psutil.cpu_percent(percpu=True, interval=1)):
        print(f"    Core {core_idx}: {usage}%")


if __name__ == "__main__":
    show_os_details()
    show_boot_time()
    show_cpu_info()
