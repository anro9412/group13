# PA1484 – Software Development: Project (Template)
## Template information
This template should help your team write a good README file for your project.
(Your file should be named `README.md` in your project directory.) You are of
course free to add more sections to your README if you want to.
Readme-files on GitHub are formatted using Markdown. You can find information about
how to format using Markdown here:
https://docs.github.com/en/get-started/writing-on-github/getting-started-with-
writing-and-formatting-on-github/basic-writing-and-formatting-syntax
Your README file should include the at least the following sections:
## Introduction
This part should give a general introduction to your project. Briefly describe your
project:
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
## Getting started
This section should guide a new developer through the steps of how to set up the
project and install the dependencies they need to start developing.
It can include:
### Prerequisites
### Installation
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