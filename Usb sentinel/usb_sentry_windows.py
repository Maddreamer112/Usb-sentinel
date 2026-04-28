# usb_sentry_windows.py
import time
import argparse
import subprocess

# Whitelisted USB VendorID:ProductID
WHITELIST = {
    "0781:5567": "SanDisk",
    "046d:c534": "Logitech",
    "0bda:0328": "Realtek",
}

# Demo devices (for presentation without USB)
DEMO_DEVICES = [
    ("0781:5567", "SanDisk Ultra USB"),
    ("046d:c534", "Logitech USB Receiver"),
    ("1234:abcd", "Unknown USB Device"),
]

def get_usb_devices_windows():
    devices = []
    try:
        output = subprocess.check_output(
            'wmic path Win32_PnPEntity where "PNPDeviceID like \'USB%\'" get Name,PNPDeviceID',
            shell=True,
            text=True
        )

        for line in output.splitlines():
            if "USB\\" in line:
                parts = line.strip().split("USB\\")
                if len(parts) > 1:
                    desc = parts[0].strip()
                    id_part = parts[1]

                    # Extract VID & PID
                    vid = None
                    pid = None

                    for segment in id_part.split("&"):
                        if segment.startswith("VID_"):
                            vid = segment.replace("VID_", "").lower()
                        elif segment.startswith("PID_"):
                            pid = segment.replace("PID_", "").lower()

                    if vid and pid:
                        devices.append((f"{vid}:{pid}", desc))

    except Exception:
        pass

    return devices


def check_device(dev_id, desc):
    if dev_id in WHITELIST:
        print(f"[ALLOW] {dev_id} - {desc} ({WHITELIST[dev_id]})")
    else:
        print(f"[BLOCK] {dev_id} - {desc} (Not Whitelisted)")


def main():
    parser = argparse.ArgumentParser(description="USB Sentry - Windows USB Whitelisting")
    parser.add_argument("--demo", action="store_true", help="Run demo mode")
    parser.add_argument("--once", action="store_true", help="Scan once and exit")
    args = parser.parse_args()

    print("=== USB Sentry (Windows) ===")
    print("Whitelisted:", WHITELIST)
    print()

    while True:
        devices = DEMO_DEVICES if args.demo else get_usb_devices_windows()

        if not devices:
            print("[INFO] No USB devices found")
        else:
            for dev_id, desc in devices:
                check_device(dev_id, desc)

        if args.once:
            break

        print()
        time.sleep(3)


if __name__ == "__main__":
    main()# usb_sentry_windows.py
import time
import argparse
import subprocess

# Whitelisted USB VendorID:ProductID
WHITELIST = {
    "0781:5567": "SanDisk",
    "046d:c534": "Logitech",
    "0bda:0328": "Realtek",
}

# Demo devices (for presentation without USB)
DEMO_DEVICES = [
    ("0781:5567", "SanDisk Ultra USB"),
    ("046d:c534", "Logitech USB Receiver"),
    ("1234:abcd", "Unknown USB Device"),
]

def get_usb_devices_windows():
    devices = []
    try:
        output = subprocess.check_output(
            'wmic path Win32_PnPEntity where "PNPDeviceID like \'USB%\'" get Name,PNPDeviceID',
            shell=True,
            text=True
        )

        for line in output.splitlines():
            if "USB\\" in line:
                parts = line.strip().split("USB\\")
                if len(parts) > 1:
                    desc = parts[0].strip()
                    id_part = parts[1]

                    # Extract VID & PID
                    vid = None
                    pid = None

                    for segment in id_part.split("&"):
                        if segment.startswith("VID_"):
                            vid = segment.replace("VID_", "").lower()
                        elif segment.startswith("PID_"):
                            pid = segment.replace("PID_", "").lower()

                    if vid and pid:
                        devices.append((f"{vid}:{pid}", desc))

    except Exception:
        pass

    return devices


def check_device(dev_id, desc):
    if dev_id in WHITELIST:
        print(f"[ALLOW] {dev_id} - {desc} ({WHITELIST[dev_id]})")
    else:
        print(f"[BLOCK] {dev_id} - {desc} (Not Whitelisted)")


def main():
    parser = argparse.ArgumentParser(description="USB Sentry - Windows USB Whitelisting")
    parser.add_argument("--demo", action="store_true", help="Run demo mode")
    parser.add_argument("--once", action="store_true", help="Scan once and exit")
    args = parser.parse_args()

    print("=== USB Sentry (Windows) ===")
    print("Whitelisted:", WHITELIST)
    print()

    while True:
        devices = DEMO_DEVICES if args.demo else get_usb_devices_windows()

        if not devices:
            print("[INFO] No USB devices found")
        else:
            for dev_id, desc in devices:
                check_device(dev_id, desc)

        if args.once:
            break

        print()
        time.sleep(3)


if __name__ == "__main__":
    main()
