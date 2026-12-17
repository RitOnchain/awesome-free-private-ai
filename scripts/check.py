#!/usr/bin/env python3
"""Check whether this computer can run the 6 GB model.

    python scripts/check.py

Reads system memory (RAM), NVIDIA GPU memory and free disk space. Only reads; changes nothing.
The verdicts are estimates from the file size (6.16 GB) plus working room, not measured speeds.
"""
import ctypes
import platform
import shutil
import subprocess

MODEL_GB = 6.16      # size of the model file
DISK_GB = 10         # model + engine source + build files


def ram_gb():
    system = platform.system()
    try:
        if system == "Linux":
            with open("/proc/meminfo") as f:
                for line in f:
                    if line.startswith("MemTotal:"):
                        return int(line.split()[1]) / 1024 / 1024
        if system == "Darwin":
            return int(subprocess.check_output(["sysctl", "-n", "hw.memsize"])) / 1024 ** 3
        if system == "Windows":
            class MS(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong), ("ullTotalPhys", ctypes.c_ulonglong),
                            ("ullAvailPhys", ctypes.c_ulonglong), ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong), ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
            m = MS()
            m.dwLength = ctypes.sizeof(MS)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            return m.ullTotalPhys / 1024 ** 3
    except Exception:
        pass
    return None


def nvidia():
    """(name, vram_gb) or (None, 0)."""
    if shutil.which("nvidia-smi"):
        try:
            out = subprocess.check_output(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"], text=True)
            rows = [r.rsplit(",", 1) for r in out.strip().splitlines() if r.strip()]
            return " + ".join(r[0].strip() for r in rows), sum(float(r[1]) for r in rows) / 1024
        except Exception:
            pass
    return None, 0


def verdict(ram, vram):
    """Return (emoji, headline, advice)."""
    if vram >= 10:
        return "✅", "Good fit: the whole model sits on your graphics card.", "Use the default settings."
    if vram >= 8:
        return "✅", "Fits on your graphics card with a small chat memory.", "If it runs out of memory, start with CTX=8192."
    if ram is None:
        return "❔", "Could not read your memory.", "You want 16 GB of RAM or more."
    if ram >= 15:
        return "✅", "Fits in your computer's memory.", "It runs on the CPU, so answers come slower than on a graphics card."
    if ram >= 11:
        return "⚠️", "Tight. It should load if you close other apps.", "Start with CTX=8192 and keep the browser light."
    return "❌", "Not enough memory for a 6 GB model.", "You need about 12 GB of RAM at the very least, 16 GB to be comfortable."


def main():
    ram = ram_gb()
    name, vram = nvidia()
    free = shutil.disk_usage(".").free / 1024 ** 3
    mac = platform.system() == "Darwin" and platform.machine() == "arm64"

    print("\nYour computer")
    print(f"  System : {platform.system()} {platform.machine()}")
    print(f"  Memory : {ram:.0f} GB RAM" if ram else "  Memory : unknown")
    print(f"  GPU    : {name} ({vram:.0f} GB)" if name else ("  GPU    : Apple Silicon (shares memory with the CPU)" if mac else "  GPU    : no NVIDIA card found (CPU mode)"))
    print(f"  Disk   : {free:.0f} GB free here")

    mark, head, advice = verdict(ram, vram)
    print(f"\n{mark} {head}\n   {advice}")
    if free < DISK_GB:
        print(f"⚠️  You need about {DISK_GB} GB of free disk space. You have {free:.0f} GB.")

    win = platform.system() == "Windows"
    print("\nNext")
    print("  " + (r".\scripts\install.ps1" if win else "bash scripts/install.sh"))
    print("  " + (r".\scripts\start.ps1" if win else "bash scripts/start.sh"))
    print(f"\n(The model file is {MODEL_GB} GB. These verdicts are estimates, not measured speeds.)\n")


if __name__ == "__main__":
    main()
