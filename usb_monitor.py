import wmi
import time
import pythoncom

def monitor_usb(callback, stop_event):
    pythoncom.CoInitialize()  # 🔥 REQUIRED FOR THREADS

    c = wmi.WMI()
    watcher = c.Win32_VolumeChangeEvent.watch_for(notification_type="Creation")

    while not stop_event.is_set():
        try:
            event = watcher(timeout_ms=1000)
            if event and event.DriveName:
                callback(event.DriveName)
        except wmi.x_wmi_timed_out:
            continue
        except Exception as e:
            print("USB monitor error:", e)
            time.sleep(1)

    pythoncom.CoUninitialize()
