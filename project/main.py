"""Application entry point for the traffic display.

Initializes the board, connects to Wi-Fi, creates the LVGL interface, and
starts the application. If startup fails, the error is shown on the display
and written to the serial monitor.
"""

import sys
import time
import lvgl as lv
import network
import errno

from board_lvgl import start_board
from debug_log import log
from secrets import WIFI_SSID, WIFI_PASSWORD

from trafficdisplay.fonts import Fonts
from trafficdisplay.image import Image
from trafficdisplay.style import Style
from trafficdisplay.settings import Settings
from trafficdisplay.bindings import Bindings
from trafficdisplay.ui import UI
from trafficdisplay.traffic_manager import TrafficManager
from trafficdisplay.wifi_status import WiFiStatus


class Application:
    """Manage board initialization, Wi-Fi connection, and UI startup.

    The application is instantiated when this module is executed.
    """

    def __init__(self):
        """Initialize the board and create the traffic display application.

        Sets up the display refresh timer, attempts to connect to Wi-Fi,
        initializes the UI, and reports that startup is complete.
        """
        self.display = self.touch = self.handler = None
        self.display, self.touch, self.handler = start_board()
        self.station = self.connect_wifi()

        lv_refresh_timer = self.display.get_refr_timer()
        lv_refresh_timer.set_period(10)

        self.create_ui()
        log("student application ready")

    def create_ui(self):
        """Configure resources and initialize all parts of the traffic display.

        Registers the filesystem driver, initializes fonts, images, styles,
        settings, bindings, Wi-Fi status, and traffic data, then returns the
        active traffic display screen.

        Returns:
            lv.screen: The LVGL screen used for the traffic display.

        Raises:
            OSError: If a settings initialization error other than a missing
                file is encountered.
        """
        import fs_driver
        self.fs_drv = lv.fs_drv_t()
        fs_driver.fs_register(self.fs_drv, 'S')
        Fonts.init()
        Image.init()
        Style.init()
        exceptions = Settings.init()
        for exception in exceptions:
            if isinstance(
                exception,
                OSError
            ) and not (
                exception.args and
                exception.args[0] == errno.ENOENT
            ):
                raise exception

        Bindings.init()
        screen_traffic_display: lv.screen = UI.init()
        WiFiStatus.init(self.station)
        TrafficManager.init(UI.container_departures)

        return screen_traffic_display

    @staticmethod
    def connect_wifi():
        """Connect to the configured Wi-Fi network and return its station object.

        Wait for at most 15 seconds so startup can continue even when the network
        is unavailable; the returned object can still report later connectivity.

        Returns:
            network.WLAN or None: The configured Wi-Fi station, or None if
            network setup raises an OSError.
        """
        try:
            station = network.WLAN(network.STA_IF)
            station.active(True)
            station.connect(WIFI_SSID, WIFI_PASSWORD)
            # Use short sleeps to periodically check the connection.
            started = time.ticks_ms()
            while (not station.isconnected() and
                   time.ticks_diff(time.ticks_ms(), started) < 15_000):
                time.sleep_ms(250)
        except OSError:
            return None
        return station

    @staticmethod
    def show_error(error):
        """Show a startup error on the active LVGL screen.

        Args:
            error: The exception that caused startup to fail.

        Display rendering errors are intentionally ignored, while the original
        startup exception is handled and re-raised by the module entry-point
        block below.
        """
        try:
            screen = lv.screen_active()
            screen.clean()
            screen.set_style_bg_color(lv.color_hex(0x000000), 0)
            screen.set_style_bg_opa(lv.OPA.COVER, 0)
            label = lv.label(screen)
            label.set_width(552)
            label.set_style_text_font(lv.font_montserrat_20, 0)
            label.set_style_text_color(lv.color_hex(0xFFFFFF), 0)
            label.set_text("Startup failed: %r\nSee Serial Monitor." % error)
            label.center()
        except Exception:
            pass

try:
    app = Application()
except Exception as error:
    log("FATAL: %r" % (error,))
    sys.print_exception(error)
    Application.show_error(error)
    raise
