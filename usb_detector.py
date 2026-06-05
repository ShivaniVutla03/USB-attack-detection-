import wmi
import time

c = wmi.WMI()

usb_devices = set()
logs = []

def monitor_usb():
    global usb_devices, logs

    while True:
        current_devices = set()

        for device in c.Win32_USBHub():
            current_devices.add(device.DeviceID)

        # Detect new USB
        new_devices = current_devices - usb_devices
        for dev in new_devices:
            msg = f"⚠ USB Device Inserted: {dev}"
            print(msg)
            logs.append(msg)

        # Detect removed USB
        removed_devices = usb_devices - current_devices
        for dev in removed_devices:
            msg = f"USB Device Removed: {dev}"
            print(msg)
            logs.append(msg)

        usb_devices = current_devices
        time.sleep(3)

def get_logs():
    return logs