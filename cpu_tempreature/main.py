"""
AutoPy - CPU Temperature Monitor
Author: Mohamed Solaiman
Description: Monitors and displays CPU temperature in Celsius,
Fahrenheit, or Kelvin. Supports continuous monitoring or timed runs.
Built while learning system monitoring in Python.
"""


import os
import sys
import getopt


def validate_seconds(val):
    """Ensure the runtime argument is a valid positive integer."""
    try:
        return int(val)
    except ValueError:
        return -1


def print_usage(error_flag, running, message):
    """Display usage information and exit."""
    print("\n[AutoPy] CPU Temperature Monitor - Usage:")
    print("  -h / --help            Show this help message")
    print("  -s / --seconds [N]     Run for N seconds")
    print("  -C / --celsius         Display in Celsius")
    print("  -F / --fahrenheit      Display in Fahrenheit")
    print("  -K / --kelvin          Display in Kelvin")
    print("  -a / --average         Show only the average result\n")
    if error_flag or running:
        print(message)
    sys.exit()


def detect_hardware():
    """Detect the thermal zone interface available on this system."""
    thermal_paths = [
        ("/sys/devices/LNXSYSTM:00/LNXTHERM:00/LNXTHERM:01/thermal_zone/temp", 4),
        ("/sys/bus/acpi/devices/LNXTHERM:00/thermal_zone/temp", 5),
        ("/proc/acpi/thermal_zone/THM0/temperature", 1),
        ("/proc/acpi/thermal_zone/THRM/temperature", 2),
        ("/proc/acpi/thermal_zone/THR1/temperature", 3),
    ]
    for path, hw_id in thermal_paths:
        if os.path.exists(path):
            return hw_id
    return 0


def pick_scale():
    """Prompt the user to choose a temperature scale."""
    scale = ""
    while scale == "":
        choice = input("[AutoPy] (F)ahrenheit, (C)elsius, (K)elvin: ")
        if choice.upper() in ("F", "FAHRENHEIT"):
            scale = "Fahrenheit"
        elif choice.upper() in ("C", "CELSIUS"):
            scale = "Celsius"
        elif choice.upper() in ("K", "KELVIN"):
            scale = "Kelvin"
    return scale


def read_temperature(hw_id):
    """Read the raw CPU temperature from the detected thermal zone."""
    zone_paths = {
        1: "/proc/acpi/thermal_zone/THM0/temperature",
        2: "/proc/acpi/thermal_zone/THRM/temperature",
        3: "/proc/acpi/thermal_zone/THR1/temperature",
        4: "/sys/devices/LNXSYSTM:00/LNXTHERM:00/LNXTHERM:01/thermal_zone/temp",
        5: "/sys/bus/acpi/devices/LNXTHERM:00/thermal_zone/temp",
    }
    path = zone_paths.get(hw_id, "")
    if not path or not os.path.exists(path):
        return 0
    raw = open(path).read().strip()
    if hw_id in (1, 2, 3):
        return raw.lstrip('temperature :').rstrip(' C')
    elif hw_id == 4:
        return raw.rstrip('000')
    elif hw_id == 5:
        return str(float(raw) / 10.0)
    return 0


def display_reading(temp_val, scale, mins, secs):
    """Print the current temperature reading."""
    sec_str = f"0{secs}" if secs < 10 else str(secs)
    print(f"\r[AutoPy] CPU Temp: {temp_val} {scale} (Running: {mins}:{sec_str})", end=' ')


def convert_scale(scale, temp_val):
    """Convert a Celsius temperature to the chosen scale."""
    temp_val = float(temp_val)
    if scale == "Fahrenheit":
        return temp_val * 9 / 5.0 + 32
    elif scale == "Kelvin":
        return temp_val + 273.15
    return temp_val


def main():
    show_avg = 0
    is_timed = 0
    show_help = 0
    has_error = 0
    duration = 5
    scale = 0
    msg = ""

    try:
        opts, _ = getopt.getopt(
            sys.argv[1:], "aCFKs:hV",
            ["average", "celsius", "kelvin", "fahrenheit", "seconds=", "help", "version"]
        )
    except getopt.GetoptError:
        has_error = 1
        msg = "Argument not recognized."
        print_usage(has_error, is_timed, msg)

    for opt, arg in opts:
        if opt in ("-h", "--help"):
            show_help = 1
        if opt in ("-C", "--celsius"):
            scale = "Celsius"
        if opt in ("-F", "--fahrenheit"):
            scale = "Fahrenheit"
        if opt in ("-K", "--kelvin"):
            scale = "Kelvin"
        if opt in ("-s", "--seconds"):
            is_timed = 1
            duration = arg
        if opt in ("-a", "--average"):
            show_avg = 1
            is_timed = 1

    if show_help:
        print_usage(has_error, is_timed, msg)

    if is_timed:
        duration = validate_seconds(duration)
        if duration < 1:
            print_usage(1, 1, "Seconds must be a positive integer.")

    hw = detect_hardware()
    if hw == 0:
        print("[AutoPy] Your hardware is not supported yet.")
        sys.exit()

    if scale == 0:
        if show_avg:
            scale = "Fahrenheit"
        else:
            scale = pick_scale()

    import datetime
    import time

    prev_temp = 21
    max_temp = 0
    min_temp = 1000
    start_time = int(time.time())
    elapsed_secs = 0
    last_tick = 0
    minutes = 0
    total_temp = 0
    readings = 0

    if not show_avg:
        print("[AutoPy] Press Ctrl+C to stop monitoring")

    try:
        while True:
            current_temp = read_temperature(hw)
            tick = int(time.time()) - start_time
            elapsed_secs += tick - last_tick
            last_tick = tick

            if elapsed_secs >= 60:
                minutes += 1
                elapsed_secs -= 60

            secs = tick - (60 * minutes)
            current_temp = float(current_temp)

            if prev_temp > 20 and current_temp < 18:
                current_temp = current_temp * 10

            prev_temp = current_temp
            current_temp = convert_scale(scale, current_temp)

            if not show_avg:
                display_reading(current_temp, scale, minutes, secs)

            if current_temp < min_temp:
                min_temp = current_temp
            if current_temp > max_temp:
                max_temp = current_temp

            total_temp += current_temp
            readings += 1

            if is_timed and duration <= elapsed_secs:
                break
            time.sleep(1)
            sys.stdout.flush()

    except KeyboardInterrupt:
        pass

    avg_temp = round(total_temp / readings, 1)
    if not show_avg:
        print(f"\n\n[AutoPy] Highest: {max_temp} {scale}")
        print(f"[AutoPy] Lowest:  {min_temp} {scale}")
    print(f"[AutoPy] Average: {avg_temp} {scale}\n")


if __name__ == '__main__':
    main()
