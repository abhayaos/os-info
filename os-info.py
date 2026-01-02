import os
import platform
import subprocess
import getpass
import time

def getprop(prop):
    try:
        return subprocess.check_output(
            ["getprop", prop], stderr=subprocess.DEVNULL
        ).decode().strip()
    except:
        return "N/A"

def run(cmd):
    try:
        return subprocess.check_output(
            cmd, shell=True, stderr=subprocess.DEVNULL
        ).decode().strip()
    except:
        return "N/A"

print("=" * 35)
print("      TERMUX OS INFO TOOL")
print("=" * 35)

print(f"👤 User        : {getpass.getuser()}")
print(f"💻 OS          : {platform.system()}")
print(f"🧠 Kernel      : {platform.release()}")
print(f"🏗️ Architecture: {platform.machine()}")
print(f"🐍 Python Ver  : {platform.python_version()}")
print(f"🐚 Shell       : {os.environ.get('SHELL', 'N/A')}")

print("\n📱 Android Info")
print(f"   Brand       : {getprop('ro.product.brand')}")
print(f"   Model       : {getprop('ro.product.model')}")
print(f"   Android Ver : {getprop('ro.build.version.release')}")
print(f"   SDK Level   : {getprop('ro.build.version.sdk')}")

print("\n📊 System Stats")
print(f"   Uptime      : {run('uptime -p')}")
print(f"   Storage     : {run('df -h / | tail -1')}")

print("\n🔥 Status      : All systems vibing")
