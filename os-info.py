import os
import platform
import subprocess
import getpass
from datetime import datetime

# ====== Utility Functions ======
def getprop(prop):
    try:
        return subprocess.check_output(
            ["getprop", prop],
            stderr=subprocess.DEVNULL
        ).decode().strip()
    except Exception:
        return "N/A"

def run(cmd):
    try:
        return subprocess.check_output(
            cmd,
            shell=True,
            stderr=subprocess.DEVNULL
        ).decode().strip()
    except Exception:
        return "N/A"

def section(title):
    print(f"\n{'─' * 10} {title} {'─' * 10}")

def info(label, value):
    print(f"{label:<15}: {value}")

# ====== Header ======
print("\n" + "=" * 45)
print("        ⚡ TERMUX SYSTEM INFO TOOL ⚡")
print("=" * 45)

# ====== User Info ======
section("USER INFO")
info("User", getpass.getuser())
info("Shell", os.environ.get("SHELL", "N/A"))

# ====== System Info ======
section("SYSTEM INFO")
info("OS", platform.system())
info("Kernel", platform.release())
info("Architecture", platform.machine())
info("Python Version", platform.python_version())

# ====== Android Info ======
section("ANDROID INFO")
info("Brand", getprop("ro.product.brand"))
info("Model", getprop("ro.product.model"))
info("Android Version", getprop("ro.build.version.release"))
info("SDK Level", getprop("ro.build.version.sdk"))

# ====== Performance Stats ======
section("SYSTEM STATS")
info("Uptime", run("uptime -p"))
info("Storage", run("df -h / | tail -1"))

# ====== Extra Info ======
section("EXTRA")
info("Current Time", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# ====== Footer ======
print("\n" + "=" * 45)
print("✅ Status: All systems operational")
print("=" * 45 + "\n")
