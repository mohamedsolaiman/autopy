"""
AutoPy - Internet Speed Tester
Author: Mohamed Solaiman
Description: Tests download speed, upload speed, and ping latency
using the speedtest library. Also pings Google to measure latency.
"""


import speedtest
import subprocess
import platform
import re


def measure_ping():
    """Ping Google and return the result string, or False on failure."""
    try:
        os_name = platform.system().lower()
        flag = "n" if os_name == "windows" else "c"
        result = subprocess.check_output(
            f"ping -{flag} 10 google.com",
            shell=True, universal_newlines=True
        )
        if "unreachable" in result:
            return False
        return result
    except Exception:
        return False


def run_speed_test():
    """Run a full speed test: download, upload, and ping."""
    print("[AutoPy] Running speed test... (this may take a moment)")
    unit_labels = ["bps", "Kbps", "Mbps", "Gbps"]

    tester = speedtest.Speedtest()

    # Measure download
    dl_speed = tester.download()
    dl_idx = 0
    while dl_speed > 999:
        dl_speed /= 1000
        dl_idx += 1

    # Measure upload
    ul_speed = tester.upload()
    ul_idx = 0
    while ul_speed > 999:
        ul_speed /= 1000
        ul_idx += 1

    # Measure ping
    ping_result = measure_ping()
    if ping_result:
        latencies = re.findall(r"(?<=time=)\d+\.?\d*", ping_result)
        latencies = [float(t) for t in latencies]
        avg_ping = sum(latencies) / len(latencies)
        print(f"[AutoPy] Average ping to google.com: {avg_ping:.1f} ms")
    else:
        print("[AutoPy] Could not reach google.com for ping test.")

    print(f"[AutoPy] Download speed: {round(dl_speed, 3)} {unit_labels[dl_idx]}")
    print(f"[AutoPy] Upload speed:   {round(ul_speed, 3)} {unit_labels[ul_idx]}")


if __name__ == "__main__":
    run_speed_test()
