# PA1484 – Software Development: Traffic Display

# Part 1 – Project Description

## Trafiklab Data Attribution

Traffic Display uses data provided by [Trafiklab](https://www.trafiklab.se/api/our-apis/trafiklab-realtime-apis/) APIs.

**License:** [Trafiklab APIs – CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.txt)

---

## Introduction

### What the system does

The system allows users to select their preferred mode of transportation and choose a departure stop.

### What problem it solves

The difficulty of knowing when and where different modes of transportation depart.

### Technologies used

LILYGO ESP32, touchscreen, Trafiklab API, PlatformIO, MicroPython, LVGL, and Wi-Fi.

### Main functionality

Help users understand their available transportation alternatives.

---

## Prerequisites

Before developing or running the project, the following hardware and software are required:

- LILYGO T4 S3 with ESP32-S3 processor.
  - [LilyGo AMOLED Series – GitHub](https://github.com/Xinyuan-LilyGO/LilyGo-AMOLED-Series)
  - [LILYGO T4 S3 – Official Product Page](https://lilygo.cc/products/t4-s3)
- USB-C cable for power and connection to the device.
- Visual Studio Code.
- PlatformIO extension for Visual Studio Code.
- Trafiklab API key for Trafiklab Realtime APIs. Visit [Trafiklab](https://www.trafiklab.se/api/our-apis/trafiklab-realtime-apis/) for more information.
- Wi-Fi with an internet connection.

---

## Features

The following checklist shows which user stories were implemented in the project.

- [x] US1.1: As a user, I want to see a starting screen displaying the project name, current program version, group number, and members' names.
- [x] US1.2B: As a user, I want to see the departure screen showing departure data: departure time, line, destination, and departure status for any destinations in Karlskrona using live data from Trafiklab ([Trafiklab Realtime APIs](https://www.trafiklab.se/sv/api/our-apis/trafiklab-realtime-apis/)).
- [x] US2.1: As a user, I want to navigate between different screens by sliding a finger over the touchscreen.
- [x] US3.1: As a user, I want to access a settings screen.
- [ ] US3.2C: As a user, I want to search and select different stops for US1.2B.
- [x] US3.3: As a user, I want to select a transport type (bus, train, ferry, and all) using a dropdown.
- [x] US3.4: As a user, I want to save my current settings as the default and have them restored when the device restarts.
- [x] US3.5: As a user, I want to reset my current settings to the stored default settings.
- [x] US4.1: As a user, I want the live departure data to update automatically every 60 seconds.
- [x] US4.2B: As a user, I want to manually refresh the departure data with a button in the settings screen.
- [x] US4.3: As a user, I want to see the current Wi-Fi connection and live data status on the settings screen.
- [ ] US5.1: As a user, I want to access a journey selection screen.
- [ ] US5.2B: As a user, I want to search for and select a starting stop and a final destination stop for US5.3.
- [ ] US5.3B: As a user, I want to see the top matching journey, based on arrival time to the final destination, that shows the departure time for each intermediate stop where I must change transportation.

---

# Part 2 – ESP32-T4-S3-MicroPython-Template

Welcome to the lab using the ESP32-T4-S3 LilyGO!

This repository serves as a foundation for software engineering projects aimed at the ESP32 hardware. This document will guide you through the setup process and help you prepare to work with your ESP32 hardware.

The supplied firmware already contains MicroPython and LVGL. You write Python; you do not compile MicroPython, LVGL, or a GUI library.

---

## How to Get Started

The student workflow works on Windows, Linux, and macOS. The first PlatformIO setup can take several minutes while tools are installed.

### PlatformIO

1. Install Visual Studio Code.
   - Visit [Visual Studio Code's website](https://code.visualstudio.com/download) and download the latest version or use the package manager of your system.
   - Run Visual Studio Code and follow the steps.

2. Install the correct extension.
   - Head over to the Extensions tab on your left.
   - Search for [PlatformIO IDE](https://marketplace.visualstudio.com/items?itemName=platformio.platformio-ide) and install it.

### Linux: Serial Port Access

Windows and macOS need no extra setup. On Linux the board's serial port is owned by a system group, so PlatformIO cannot open it until you grant access.

Install the PlatformIO udev rules once:

```bash
curl -fsSL https://raw.githubusercontent.com/platformio/platformio-core/develop/platformio/platformio/assets/system/99-platformio-udev.rules \
  | sudo tee /etc/udev/rules.d/99-platformio-udev.rules
```

Then reload the rules:

```bash
sudo udevadm control --reload-rules
sudo udevadm trigger
```

Then unplug and reconnect the board. If the port is still unreadable, add yourself to the group that owns it (`ls -l /dev/ttyACM0` shows which): `dialout` on Debian/Ubuntu, `uucp` on Arch.

```bash
sudo usermod -aG dialout $USER   # or uucp
```

Log out and back in for the group change to take effect.

---

## How to Run the Program

1. Open the locally cloned repository with Visual Studio Code.
   - If the "Do you trust the authors of the files in this folder?" dialog appears, click on "Yes, I trust the authors".
2. Open up the file `project/main.py`.
3. Connect your ESP32 to your computer via a USB cable.
4. Open the PlatformIO tab in the left sidebar, expand **Project Tasks > t4s3-micropython > Custom**, and run **Deploy complete project**. This flashes the MicroPython firmware and your Python files in one step, and is what the Upload button runs too.

Once the board has firmware on it, **Flash Python application** is faster for everyday work: it writes only your `project/` files and leaves the firmware alone.

![PlatformIO tasks for this project](./assets/screenshot.png)

---

## Saving Settings

On the Settings screen, choose a transport and stop, then select **Save** to store them as the defaults on the device.

**Reset** restores those saved defaults; before the first save, it uses the factory defaults.

The settings survive a restart, but flashing the Python application rebuilds the device filesystem and clears saved settings.

---

## What to Add Where

Your code belongs in the `/project` folder. The only place you should add, change, or remove things from is the [**/project**](project/main.py) folder. Changing anything else might break the code and cause a lot of headaches for all involved parties.

---

## How to Connect to Wi-Fi

The T4-S3 has built-in Wi-Fi, but it cannot connect to eduroam. Use another network or a phone hotspot.

Copy `project/secrets_example.py` to `project/secrets.py`, then set the SSID (network name), password, and Trafiklab API key.

The local `secrets.py` file is excluded from Git and will be copied to the device when you flash the Python application.

```python
WIFI_SSID = "SSID"
WIFI_PASSWORD = "PWD"
TRAFIKLAB_API_KEY = "YOUR_TRAFIKLAB_API_KEY"
```

Never commit real credentials to GitHub. `project/secrets.py` is excluded by the supplied `.gitignore`.

---

## Troubleshooting

### The Screen Still Shows the Old Interface, and Touch Does Nothing

The board is probably still in upload mode. Tap **RESET/RST once**.

A retained image on the AMOLED does not mean the application is running.

### Upload Cannot Connect

1. Stop PlatformIO Monitor with `Ctrl+C`.
2. Disconnect and reconnect the USB cable if the port is locked.
3. Repeat the BOOT/RESET upload-mode sequence.
4. Start Upload again.

On Linux, `Permission denied` on `/dev/ttyACM0` means the udev rules above are not installed.

### Upload Stops at "Stub Running... No Serial Data Received"

The board flashes over the ESP32-S3's built-in USB port, where the baud rate is virtual and cannot be renegotiated.

Check that `upload_speed` in `platformio.ini` is still `115200`; raising it produces exactly this error.

After a failed upload the board may not restart on its own. Press **RESET** by hand before retrying.

### Upload Fails with "Invalid Head of Packet"

This appears once a Python application is already running on the board: it prints to the same USB port the uploader needs, and the automatic reset into upload mode cannot interrupt it.

Enter upload mode by hand instead.

1. Hold **BOOT**.
2. Tap **RESET**.
3. Release **BOOT**.
4. Start the upload task immediately.

The board stays in upload mode afterwards, so press **RESET** once when the upload finishes to start your application.

Close PlatformIO Monitor first if it is running; anything else holding the serial port causes the same error.

### The Screen Is Black

Open PlatformIO Monitor after resetting. Startup errors are printed at 115200 baud and also stored as `/debug.log` on the device.

---

## LilyGO Tutorial

Visit the [LilyGO AMOLED Series GitHub repository](https://github.com/Xinyuan-LILYGO/LilyGo-AMOLED-Series) for more information and tutorials.
