"""
AutoPy - Website Blocker
Author: Mohamed Solaiman
Description: Blocks websites by adding them to the system's hosts file.
Redirects specified domains to 127.0.0.1. Supports Linux, macOS,
and Windows. Requires admin/root privileges.
"""


import ctypes
import sys
from sys import platform
import os
from os import system
from elevate import elevate


class SiteBlocker:
    """Manages website blocking via the OS hosts file."""

    def __init__(self, hosts_path, os_type):
        self.hosts_path = hosts_path
        self.redirect_ip = "127.0.0.1"
        self.blocked_sites = []
        self.os_type = os_type
        self.should_exit = False

        print("[AutoPy] Blocked Sites: None")

    def run_menu(self):
        """Display the interactive blocking menu."""
        if self.os_type == 2:
            self._backup_hosts_file()

        while not self.should_exit:
            print("\n" + "=" * 30)
            print("  AutoPy Website Blocker")
            print("=" * 30)
            print("  Type '+' to block a website")
            print("  Type 'exit' to unblock all and quit")
            choice = input("[AutoPy] Enter command: ")

            if choice == '+':
                self._add_blocked_site()
                print("[AutoPy] Currently blocked sites:")
                for site in self.blocked_sites:
                    print(f"  - {site}")
            elif choice == 'exit':
                print("[AutoPy] Restoring hosts file...")
                self._restore_hosts()
                print("[AutoPy] All sites unblocked. Goodbye!")
                self.should_exit = True
            else:
                print("[AutoPy] Invalid input. Try again.")

    def _restore_hosts(self):
        """Remove blocked site entries from the hosts file."""
        with open(self.hosts_path, 'r+') as f:
            lines = f.readlines()
            f.seek(0)
            for line in lines:
                if not any(site in line for site in self.blocked_sites):
                    f.write(line)
            f.truncate()

    def _backup_hosts_file(self):
        """Create a backup of the hosts file (Windows only)."""
        pass

    def _add_blocked_site(self):
        """Add a website to the block list and hosts file."""
        site_url = input("[AutoPy] Enter website to block (e.g. facebook.com): ")
        self.blocked_sites.append(site_url)
        with open(self.hosts_path, 'r+') as f:
            f.write(f"{self.redirect_ip} {site_url}\n")

    def _clear_screen(self):
        if self.os_type == 2:
            _ = system('cls')
        else:
            _ = system('clear')


def detect_os():
    """Return an OS identifier: 0=Linux, 1=macOS, 2=Windows."""
    if platform == "linux" or platform == "linux2":
        return 0
    elif platform == "darwin":
        return 1
    elif platform == "win32":
        return 2


def launch_blocker():
    """Elevate privileges and start the website blocker."""
    os_type = detect_os()

    if os_type == 2:
        if ctypes.windll.shell32.IsUserAnAdmin() == 0:
            ctypes.windll.shell32.ShellExecuteW(
                None, "runas", sys.executable, __file__, None, 1
            )
    else:
        if os.getuid() == 0:
            elevate(graphical=False)

    print("[AutoPy] Running with admin privileges.")

    os_type = detect_os()
    hosts_map = {
        0: "/etc/hosts",
        1: "/etc/hosts",
        2: r"C:\Windows\System32\drivers\etc\hosts"
    }
    os_labels = {0: "Linux", 1: "macOS", 2: "Windows"}

    print(f"[AutoPy] Detected OS: {os_labels[os_type]}")
    blocker = SiteBlocker(hosts_map[os_type], os_type)
    blocker.run_menu()


if __name__ == "__main__":
    launch_blocker()
