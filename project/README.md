# PA1484 – Software Development: Traffic Display
## TRAFIKLAB Data attribution 
Traffic Display uses data given from *[TRAFIKLAB](https://www.trafiklab.se/api/our-apis/trafiklab-realtime-apis/)* APIs. 
License *[Trafiklab APIs CC-BY 4.0 license](https://creativecommons.org/licenses/by/4.0/legalcode.txt)¨¨*

## Introduction
- What the system does:
The system allows users to select their preferred mode of transportation, choose a departure
stop and view real-time departure information.

- What problem it solves:
The system helps users to monitor when and where different transport types like
buses, trains and ferries depart in the Karlskrona area. It also gives easy access to real-time
live information including departure time, line for buses and track for train, delays,
destination and available transport types. It also updates the departure information every
60 seconds. 

- What technologies it uses:
LILYGO ESP32, touchscreen, Trafiklab Realtime API, PlatformIO, MicroPython, LVGL, Wi-Fi.

- What the main functionality is
Help a user understand what their transportation alternatives are. 

## How to get started  
 
### Prerequisites 
- LILYGO T4 S3 with ESP32-S3 processor 
   - *Visit [LilyGo-AMOLED-Series GitHub](https://github.com/Xinyuan-LilyGO/LilyGo-AMOLED-Series) and [LILYGO® T4 S3](https://lilygo.cc/products/t4-s3) for more information.*
- USB-C cable to bring power and connection to the device 
- Visual Studio Code 
- PlatformIO extension for Visual Studio Code 
- Trafiklab-API key for Trafiklab realtime APIs 	
   - *Visit [TRAFIKLAB](https://www.trafiklab.se/api/our-apis/trafiklab-realtime-apis/) for more information.* 
- Wi-Fi with internet connection 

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

### Linux: serial port access 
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

### initial deployment 
1. Open the project in Visual Studio Code. 
2. Check that `project/secrets.py` contains your Wi-Fi credentials and API key. 
3. Connect the ESP32 using a USB data cable. 
5. On the ESP32 device: 
   - Hold the **BOOT** button. 
   - Press and release **RESET/RST**. 
   - Release **BOOT**. 
6. Open the PlatformIO tab. 
7. Run **Deploy complete project**. 
8. Wait for deployment to finish successfully. 
9. Press **RESET** once if the board is in upload mode. 

**Deploy complete project** flashes on visual studio code task manager.

### update the application  
After firmware is installed, use **flash Python application** 
**Note:** Flashing the python application rebuilds the current files 

### Startup 
After firmware is deployed, on the ESP32: 
- press **RESET** to start the application

## How to operate the program 

### Navigation 
Swipe your finger across the touch screen to navigate between the available screens. 

### Home screen 
The home screen displays: 
- Project Name
- Group members/developers 
- Group name 
- Program version 

### Departure screen 
The departure screen displays: 
- Selected Transport type.
- Selected departure. 
- Time.
- Line. 
- Destination. 
- Position.
- Departure time status. 

### Setting screen 
The settings screen displays and allows users to: 
- Select departure in a dropdown menu **bus**, **Train**, **Ferry** or **all**. 
- Select stops in karlskrona in a dropdown menu. 
- save the current settings 
- reset current setting 
- refresh departure data  

## Save settings 
On the setting screen selevt **Save** to store the current settings as default on the device. 
Select **Reset** to reset the settings to your user saved settings. 
Saved setting survives restart and boot up on the saved settings. 

## Troubleshooting 

### The screen is black
Open PlatformIO Monitor after resetting. Startup errors are printed at 115200
baud and also stored as `/debug.log` on the device.

### Wi-Fi does not connect 
- Check the network name and password in `project/secrets.py`. 
- Use a supported network or hotspot. 
- Flash the Python application again after changing the credentials. 

### Departure data is not available 
- Check the Wi-Fi and live data status on the right corner of the screen. 
- Check that the Trafiklab API key in `project/secrets.py` is correct. 
- Use the manual refresh button to request updated departure data. 
- Inspect PlatformIO Monitor for error messages.

## Quality Assurance
See [Quality_assurance.md] for the project's quality assurance documentation.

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
