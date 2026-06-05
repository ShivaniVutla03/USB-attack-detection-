import wmi
import time

c = wmi.WMI()

print("USB Attack Detection System Started...")
print("Monitoring USB devices...\n")

connected_devices = set()

# Trusted vendors (example)
trusted_vendors = ["VID_0951", "VID_0781", "VID_046D"]

while True:

    current_devices = set()

    for device in c.Win32_USBHub():
        device_id = device.DeviceID
        current_devices.add(device_id)

    new_devices = current_devices - connected_devices

    for dev in new_devices:

        print("\nUSB Device Connected:", dev)

        attack = True

        for vendor in trusted_vendors:
            if vendor in dev:
                attack = False

        if attack:
            print("🚨 USB ATTACK DETECTED 🚨")
            print("Unknown or suspicious USB device!")
        else:
            print("Safe USB Device")

        print("----------------------------------")

    removed_devices = connected_devices - current_devices

    for dev in removed_devices:
        print("USB Device Removed:", dev)
        print("----------------------------------")

    connected_devices = current_devices

    time.sleep(3)