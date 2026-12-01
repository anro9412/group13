## Introduction
- **What the system does**
The system allows users to select their preferred mode of transportation, choose a departure
stop and view real-time departure information.

- **What problem it solves**
The system helps users to monitor when and where different transport types like
buses, trains and ferries depart in the Karlskrona area. It also gives easy access to real-time
live information including departure time, line for buses and track for train, delays,
destination and available transport types. It also updates the departure information every
60 seconds. 

- **What technologies it uses**
LILYGO ESP32, touchscreen, Trafiklab Realtime API, PlatformIO, MicroPython, LVGL, Wi-Fi.

- **What the main functionality is**
Help a user understand what their transportation alternatives are. 

# How to get started
This section should guide a new developer through the steps of how to set up the
project and install the dependencies they need to start developing.
It can include:

### Prerequisites
- LILYGO T4-S3 ESP32
- USB-C data cable
- Git
- Visual Studio Code with PlatformIO IDE extenstion installed
- Wi-FI network or internet connectivity 
- Trafiklab API key

Supplied firmware already includes Micropython and LVGL

### Installation

1. Install Visual Studio Code
   * Visit [Visual Studio Code's website](https://code.visualstudio.com/download) and download the latest version or use the package manager of your system.
   * Run `Visual Studio Code` and follow the steps.
2. Install the correct extension.
   * Head over to the extensions tab on your left.
   * Search for ["PlatformIO IDE"](https://marketplace.visualstudio.com/items?itemName=platformio.platformio-ide) and install it.
3. Copy `project/secrets_example.py` to `project/secrets.py`.
4. Enter your Wi-Fi credentials and Trafiklab API key in `project/secrets.py`:

   ```python
   WIFI_SSID = "YOUR_NETWORK_NAME"
   WIFI_PASSWORD = "YOUR_NETWORK_PASSWORD"
   TRAFIKLAB_API_KEY = "YOUR_TRAFIKLAB_API_KEY"
   ```
5. Keep application changes inside the `project/` directory. The application entry point is `project/main.py`.

## Linux: serial port access

Windows and macOS need no extra setup. On Linux the board's serial port is
owned by a system group, so PlatformIO cannot open it until you grant access.
Install the PlatformIO udev rules once:

```bash
curl -fsSL https://raw.githubusercontent.com/platformio/platformio-core/develop/platformio/assets/system/99-platformio-udev.rules \
  | sudo tee /etc/udev/rules.d/99-platformio-udev.rules
sudo udevadm control --reload-rules
sudo udevadm trigger
```

Then unplug and reconnect the board. If the port is still unreadable, add
yourself to the group that owns it (`ls -l /dev/ttyACM0` shows which):
`dialout` on Debian/Ubuntu, `uucp` on Arch.

```bash
sudo usermod -aG dialout $USER   # or uucp
```

Log out and back in for the group change to take effect.

## How to run the program

1. Open the locally cloned repository with Visual Studio Code
    * If the "Do you trust the authors of the files in this folder?" dialog appears, click on "Yes, I trust the authors"
2. Open up the file `project/main.py`
3. Connect your ESP32 to your computer via a USB cable.
4. Open the PlatformIO tab in the left sidebar, expand
   **Project Tasks > t4s3-micropython > Custom**, and run **Deploy complete
   project**. This flashes the MicroPython firmware and your Python files in
   one step, and is what the Upload button runs too.

Once the board has firmware on it, **Flash Python application** is faster for
everyday work: it writes only your `project/` files and leaves the firmware
alone.

## Building and running
This is where you explain how to make the project run.
Examples of things to describe:
- How to build/upload the program to the ESP32
- What your startup procedure looks like
- If the program accepts different arguments or modes
- How to operate the program (e.g., touchscreen interaction)
## Features
- [x] US1.1: As a user, I want to see a starting screen displaying the project name, current program version, group number, and members' names. 
- [x] US1.2B: As a user, I want to see the departure screen showing departure data: departure time, line, destination, and departure status for any destinations in Karlskrona using live data from Trafiklab (https://www.trafiklab.se/sv/api/our-apis/trafiklab-realtime-apis/). 
- [x] US2.1: As a user, I want to navigate between different screens by sliding a finger over the touchscreen. 
- [x] US3.1: As a user, I want to access a settings screen. 
- [ ] US3.2C: As a user, I want to search and select different stops for US1.2B. 
- [x] US3.3: As a user, I want to select a transport type (bus, train, ferry, and all) using a dropdown. 
- [x] US3.4: As a user, I want to save my current settings as the default and have them restored when the device restarts. 
- [x] US3.5: As a user, I want to reset my current settings to the stored default settings. 
- [x] US4.1: As a user, I want the live departure data to update automatically in 60 seconds. 
- [x] US4.2B: As a user, I want to manually refresh the departure data with a button in the settings screen. 
- [x] US4.3: As a user, I want to see the current Wi-Fi connection and live data status on the settings screen. 
- [ ] US5.1: As a user, I want to access a journey selection screen. 
- [ ] US5.2B: As a user, I want to search for and select a starting stop and a final destination stop for US5.3. 
- [ ] US5.3B: As a user, I want to see the top matching journey, based on arrival time to the final destination, that shows the departure time for each intermediate stop where I must change transportation.
