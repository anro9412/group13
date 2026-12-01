Manual testing:
| Test | Expected Result | Actual Result | Status |
| --- | --- | --- | --- |
| Wi-Fi connection | Device connects to Wi-Fi. | As expected. | OK |
| API request | Departure data is retrieved successfully. | As expected. | OK |
| Theme selection | The selected color theme is applied correctly. | As expected. | OK |
| Wi-Fi disconnection | The connection indicator updates accordingly. | As expected. | OK |
| UI interactions | Buttons, dropdowns and other interactive elements respond correctly to user input | As Expected. | OK |
| UI visuals | All UI elements are readable and displayed correctly. | As expected. | OK |
| Startup without Wi-Fi | Device starts and operates with limited functionality. | Device fails to start correctly. | Failed |
| Data refresh without Wi-Fi | Device remains responsive and handles connection loss gracefully. | Device freezes when attempting to refresh data. | Failed |
| API rate limit | Device handles excessive API requests or rate-limit responses without freezing or crashing. | Device crashes due to Trafiklabs 25 req/min limit | Failed |
