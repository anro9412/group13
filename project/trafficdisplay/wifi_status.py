import lvgl as lv

from .bindings import Bindings


class WiFiStatus:
    """Keeps track of the device's Wi-Fi connection and updates
    the UI accordingly."""
    station = None
    timer: lv.timer_t = None

    @staticmethod
    def init(station):
        """Start periodic Wi-Fi status checks using the existing station."""
        WiFiStatus.station = station
        WiFiStatus.update_status()
        WiFiStatus.timer = lv.timer_create(
            WiFiStatus.update_status,
            2000,
            None
        )

    @staticmethod
    def update_status(_timer: lv.timer_t | None = None):
        """Publish the current station connection state to the UI binding."""
        connected = (
            WiFiStatus.station is not None
            and WiFiStatus.station.isconnected()
        )
        Bindings.wifi_connected.set_int(1 if connected else 0)
