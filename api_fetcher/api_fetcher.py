"""
AutoPy - Public API Fetcher
Author: Mohamed Solaiman
Description: Fetches and displays data from public APIs.
Currently supports: weather (wttr.in), random quotes (quotable),
and ISS location (open-notify). Built while learning REST API
consumption and JSON handling with Python.
"""

import requests
import json
import sys
import datetime


def fetch_weather(location="London"):
    """Fetch current weather data from wttr.in API."""
    print(f"\n[AutoPy] Fetching weather for: {location}")
    try:
        url = f"https://wttr.in/{location}?format=j1"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        current = data.get('current_condition', [{}])[0]

        print(f"  Location:      {location}")
        print(f"  Temperature:   {current.get('temp_C', 'N/A')}°C / {current.get('temp_F', 'N/A')}°F")
        print(f"  Feels like:    {current.get('FeelsLikeC', 'N/A')}°C / {current.get('FeelsLikeF', 'N/A')}°F")
        print(f"  Humidity:      {current.get('humidity', 'N/A')}%")
        print(f"  Wind speed:    {current.get('windspeedKmph', 'N/A')} km/h")
        print(f"  Description:   {current.get('weatherDesc', [{}])[0].get('value', 'N/A')}")

    except requests.exceptions.RequestException as err:
        print(f"  [AutoPy] Error fetching weather: {err}")


def fetch_random_quote():
    """Fetch a random inspirational quote from the quotable API."""
    print("\n[AutoPy] Fetching a random quote...")
    try:
        url = "https://api.quotable.io/random"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        print(f'  "{data.get("content", "N/A")}"')
        print(f"  — {data.get('author', 'Unknown')}")

    except requests.exceptions.RequestException:
        # Fallback: use a hardcoded quote if API is down
        print('  "The only way to do great work is to love what you do."')
        print("  — Steve Jobs (fallback)")


def fetch_iss_location():
    """Fetch the current ISS position from open-notify API."""
    print("\n[AutoPy] Fetching ISS location...")
    try:
        url = "http://api.open-notify.org/iss-now.json"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        iss_pos = data.get('iss_position', {})
        timestamp = data.get('timestamp', 0)

        print(f"  Latitude:      {iss_pos.get('latitude', 'N/A')}")
        print(f"  Longitude:     {iss_pos.get('longitude', 'N/A')}")
        print(f"  Timestamp:     {datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')}")

    except requests.exceptions.RequestException as err:
        print(f"  [AutoPy] Error fetching ISS data: {err}")


def show_menu():
    """Display the interactive API fetcher menu."""
    print("\n" + "=" * 40)
    print("  AutoPy - Public API Fetcher")
    print("=" * 40)
    print("  1. Weather (wttr.in)")
    print("  2. Random Quote (quotable)")
    print("  3. ISS Location (open-notify)")
    print("  4. Fetch All")
    print("  0. Exit")
    print("=" * 40)


def main():
    """Main interactive loop."""
    if len(sys.argv) > 1:
        # CLI mode
        command = sys.argv[1].lower()
        if command == "weather":
            loc = sys.argv[2] if len(sys.argv) > 2 else "London"
            fetch_weather(loc)
        elif command == "quote":
            fetch_random_quote()
        elif command == "iss":
            fetch_iss_location()
        elif command == "all":
            fetch_weather()
            fetch_random_quote()
            fetch_iss_location()
        else:
            print("[AutoPy] Usage: python api_fetcher.py [weather|quote|iss|all]")
        return

    # Interactive mode
    while True:
        show_menu()
        choice = input("[AutoPy] Select an option: ").strip()

        if choice == "1":
            loc = input("[AutoPy] Enter city name (default: London): ").strip() or "London"
            fetch_weather(loc)
        elif choice == "2":
            fetch_random_quote()
        elif choice == "3":
            fetch_iss_location()
        elif choice == "4":
            loc = input("[AutoPy] Enter city name (default: London): ").strip() or "London"
            fetch_weather(loc)
            fetch_random_quote()
            fetch_iss_location()
        elif choice == "0":
            print("[AutoPy] Goodbye!")
            break
        else:
            print("[AutoPy] Invalid option. Try again.")

        input("\n[AutoPy] Press Enter to continue...")


if __name__ == "__main__":
    main()
