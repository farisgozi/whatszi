import subprocess
import os
from datetime import datetime

class AdbController:
    def __init__(self, adb_path="adb"):
        self.adb_path = adb_path
        self._check_adb()

    def _check_adb(self):
        try:
            subprocess.run([self.adb_path, "--version"], check=True, capture_output=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            raise RuntimeError("ADB is not installed or not in the system's PATH.")

    def _execute_command(self, command):
        try:
            result = subprocess.run(command, check=True, capture_output=True, text=True)
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"ADB command failed: {e.stderr}")

    def list_devices(self):
        output = self._execute_command([self.adb_path, "devices"])
        devices = [line.split('\t')[0] for line in output.splitlines()[1:] if line.strip()]
        return devices

    def take_screenshot(self, output_dir="screenshots"):
        devices = self.list_devices()
        if not devices:
            raise RuntimeError("No ADB devices found.")

        # For now, we assume the first device is the target
        device_id = devices[0]

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        device_path = f"/sdcard/screenshot_{timestamp}.png"
        local_path = os.path.join(output_dir, f"screenshot_{timestamp}.png")

        self._execute_command([self.adb_path, "-s", device_id, "shell", "screencap", "-p", device_path])
        self._execute_command([self.adb_path, "-s", device_id, "pull", device_path, local_path])
        self._execute_command([self.adb_path, "-s", device_id, "shell", "rm", device_path])

        return local_path
