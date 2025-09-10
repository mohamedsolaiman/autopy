"""
AutoPy - Auto Shutdown Timer
Author: Mohamed Solaiman
Description: Schedules a system shutdown after a specified number
of minutes. Useful for leaving downloads running overnight.
"""


import os
import time
import platform


def trigger_shutdown():
    """Issue the appropriate shutdown command for the current OS."""
    current_os = platform.system().lower()
    if current_os == "windows":
        os.system("shutdown /s /t 1")
    else:
        os.system("shutdown -h now")


if __name__ == "__main__":
    try:
        delay_minutes = int(input("[AutoPy] Shutdown after how many minutes? "))
    except ValueError:
        print("[AutoPy] Please enter a valid number.")
        exit(1)

    print(f"[AutoPy] Computer will shut down in {delay_minutes} minute(s).")
    print("[AutoPy] Press Ctrl+C to cancel.")

    try:
        time.sleep(delay_minutes * 60)
        print("\n[AutoPy] Shutting down now!")
        time.sleep(2)
        trigger_shutdown()
    except KeyboardInterrupt:
        print("\n[AutoPy] Shutdown cancelled.")
