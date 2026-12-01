import lvgl as lv
from .fonts import Fonts
from .colors import Colors


class Style:
    """Manages and initializes shared LVGL styles."""

    TILEVIEW_TRAFFIC_DISPLAY: lv.style_t = None
    SCROLLBAR_TRANSPARENT: lv.style_t = None
    LABEL_HEADING: lv.style_t = None
    LABEL_SUBHEADING: lv.style_t = None
    LABEL_BRAND_TRAFFIC_48: lv.style_t = None
    LABEL_BRAND_DISPLAY_48: lv.style_t = None
    LABEL_BRAND_TRAFFIC_22: lv.style_t = None
    LABEL_BRAND_DISPLAY_22: lv.style_t = None
    LABEL_WIFI_CONNECTION: lv.style_t = None
    WIFI_STATUS_INDICATOR: lv.style_t = None
    CIRCLE_INITIALS: lv.style_t = None
    LABEL_INITIALS_LETTER: lv.style_t = None
    CIRCLE_INITIALS_FIRST: lv.style_t = None
    CIRCLE_INITIALS_SECOND: lv.style_t = None
    CIRCLE_INITIALS_THIRD: lv.style_t = None
    CIRCLE_INITIALS_FOURTH: lv.style_t = None
    CIRCLE_INITIALS_FIFTH: lv.style_t = None
    INITIALS_RED: lv.style_t = None
    INITIALS_TURQUOISE: lv.style_t = None
    INITIALS_BLUE: lv.style_t = None
    INITIALS_ORANGE: lv.style_t = None
    INITIALS_PURPLE: lv.style_t = None
    LABEL_GROUP_NUM: lv.style_t = None
    LABEL_SWIPE: lv.style_t = None
    LABEL_BY: lv.style_t = None
    LABEL_NAMES: lv.style_t = None
    LABEL_VERSION: lv.style_t = None
    LABEL_TRAFIKLAB_DISCLAIMER: lv.style_t = None
    LABEL_TIME: lv.style_t = None
    LABEL_LINE: lv.style_t = None
    LABEL_DESTINATION: lv.style_t = None
    LABEL_POS: lv.style_t = None
    LABEL_TIME_ITEM: lv.style_t = None
    LABEL_TIME_ITEM_DELAY: lv.style_t = None
    LABEL_TIME_ITEM_POST: lv.style_t = None
    LABEL_LINE_ITEM: lv.style_t = None
    LABEL_LINE_ITEM_TRAIN: lv.style_t = None
    LABEL_LINE_ITEM_TRAIN_ID: lv.style_t = None
    LABEL_DESTINATION_ITEM: lv.style_t = None
    LABEL_POS_ITEM: lv.style_t = None
    LABEL_LOCATION_ICON: lv.style_t = None
    LABEL_LOCATION_STOP: lv.style_t = None
    LABEL_LOCATION_TYPE: lv.style_t = None
    LABEL_TRANSPORT_TYPE: lv.style_t = None
    LABEL_STOP: lv.style_t = None
    PANEL_INFORMATION: lv.style_t = None
    PANEL_LINE_TILE: lv.style_t = None
    PANEL_LINE_INFORMATION: lv.style_t = None
    PANEL_DEPARTURE_COLUMN: lv.style_t = None
    PANEL_LOCATION: lv.style_t = None
    PANEL_MESSAGE_BOX_SAVE: lv.style_t = None
    PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS: lv.style_t = None

    BUTTON_PAGINATOR_TILEVIEW: lv.style_t = None
    BUTTON_PAGINATOR_TILEVIEW_CHECKED: lv.style_t = None
    BUTTON_REFRESH_DATA: lv.style_t = None
    BUTTON_SAVE_TO_DEFAULT: lv.style_t = None
    BUTTON_RESET_TO_DEFAULT: lv.style_t = None
    BUTTON_SAVE_AND_RESET_PRESSED: lv.style_t = None
    BUTTON_MESSAGE_BOX: lv.style_t = None
    LABEL_SAVE_AND_RESET: lv.style_t = None

    DROPDOWN_TYPE_MAIN: lv.style_t = None
    DROPDOWN_MAIN_CHECKED: lv.style_t = None
    DROPDOWN_MAIN_PRESSED: lv.style_t = None
    DROPDOWN_LIST_SELECTED_CHECKED: lv.style_t = None
    DROPDOWN_LIST_SELECTED_PRESSED: lv.style_t = None
    DROPDOWN_STOP_MAIN: lv.style_t = None
    DROPDOWN_ICON: lv.style_t = None
    DROPDOWN_ARROW: lv.style_t = None
    ROTATION_180: lv.style_t = None

    CONTAINER_GROUP_INFO: lv.style_t = None
    CONTAINER_PAGINATOR_TILEVIEW: lv.style_t = None
    CONTAINER_DEPARTURES: lv.style_t = None
    PANEL_DEPARTURES_ITEM: lv.style_t = None
    IMAGE_LOGO: lv.style_t = None

    @staticmethod
    def create_style_object() -> lv.style_t:
        """Create and initialize an LVGL style object."""
        new_style = lv.style_t()
        new_style.init()
        return new_style

    @staticmethod
    def init():
        """Initialize the shared LVGL styles used throughout the interface."""
        # Set the main screen background and hide its scrollbar.
        Style.TILEVIEW_TRAFFIC_DISPLAY = Style.create_style_object()
        Style.TILEVIEW_TRAFFIC_DISPLAY.set_bg_color(lv.color_hex(Colors.BACKGROUND))
        Style.SCROLLBAR_TRANSPARENT = Style.create_style_object()
        # set_opa applies transparency to the whole object; TRANSP hides it.
        Style.SCROLLBAR_TRANSPARENT.set_opa(lv.OPA.TRANSP)

        # Style the home and page headings, branding, and Wi-Fi status.
        Style.LABEL_HEADING = Style.create_style_object()
        # Align anchors the label; x/y offset it and width/height set its bounds.
        Style.LABEL_HEADING.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_HEADING.set_x(24)
        Style.LABEL_HEADING.set_y(72)
        Style.LABEL_HEADING.set_width(552)
        Style.LABEL_HEADING.set_height(32)
        Style.LABEL_HEADING.set_pad_all(0)
        # Background opacity affects the fill, not the text.
        Style.LABEL_HEADING.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_HEADING.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_HEADING.set_text_font(Fonts.figtree_semibold_22)
        # COVER renders text fully opaque; text opacity is separate from fill.
        Style.LABEL_HEADING.set_text_opa(lv.OPA.COVER)
        Style.LABEL_HEADING.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.LABEL_SUBHEADING = Style.create_style_object()
        Style.LABEL_SUBHEADING.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_SUBHEADING.set_x(24)
        Style.LABEL_SUBHEADING.set_y(103)
        Style.LABEL_SUBHEADING.set_width(552)
        Style.LABEL_SUBHEADING.set_height(24)
        Style.LABEL_SUBHEADING.set_pad_all(0)
        Style.LABEL_SUBHEADING.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_SUBHEADING.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_SUBHEADING.set_text_font(Fonts.inter_light_12)
        Style.LABEL_SUBHEADING.set_text_opa(lv.OPA.COVER)
        Style.LABEL_SUBHEADING.set_text_color(lv.color_hex(Colors.ARROW))

        Style.LABEL_BRAND_TRAFFIC_48 = Style.create_style_object()
        Style.LABEL_BRAND_TRAFFIC_48.set_align(lv.ALIGN.TOP_MID)
        Style.LABEL_BRAND_TRAFFIC_48.set_x(-73)
        Style.LABEL_BRAND_TRAFFIC_48.set_y(64)
        Style.LABEL_BRAND_TRAFFIC_48.set_width(161)
        Style.LABEL_BRAND_TRAFFIC_48.set_height(56)
        Style.LABEL_BRAND_TRAFFIC_48.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_BRAND_TRAFFIC_48.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_BRAND_TRAFFIC_48.set_text_font(Fonts.figtree_semibold_48)
        Style.LABEL_BRAND_TRAFFIC_48.set_text_opa(lv.OPA.COVER)
        Style.LABEL_BRAND_TRAFFIC_48.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.LABEL_BRAND_DISPLAY_48 = Style.create_style_object()
        Style.LABEL_BRAND_DISPLAY_48.set_align(lv.ALIGN.TOP_MID)
        Style.LABEL_BRAND_DISPLAY_48.set_x(84)
        Style.LABEL_BRAND_DISPLAY_48.set_y(64)
        Style.LABEL_BRAND_DISPLAY_48.set_width(192)
        Style.LABEL_BRAND_DISPLAY_48.set_height(56)
        Style.LABEL_BRAND_DISPLAY_48.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_BRAND_DISPLAY_48.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_BRAND_DISPLAY_48.set_text_font(Fonts.figtree_semibold_48)
        Style.LABEL_BRAND_DISPLAY_48.set_text_opa(lv.OPA.COVER)
        Style.LABEL_BRAND_DISPLAY_48.set_text_color(lv.color_hex(Colors.TEXT_RED))

        Style.LABEL_BRAND_TRAFFIC_22 = Style.create_style_object()
        Style.LABEL_BRAND_TRAFFIC_22.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_BRAND_TRAFFIC_22.set_x(64)
        Style.LABEL_BRAND_TRAFFIC_22.set_y(15)
        Style.LABEL_BRAND_TRAFFIC_22.set_width(96)
        Style.LABEL_BRAND_TRAFFIC_22.set_height(32)
        Style.LABEL_BRAND_TRAFFIC_22.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_BRAND_TRAFFIC_22.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_BRAND_TRAFFIC_22.set_text_font(Fonts.figtree_semibold_22)
        Style.LABEL_BRAND_TRAFFIC_22.set_text_opa(lv.OPA.COVER)
        Style.LABEL_BRAND_TRAFFIC_22.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.LABEL_BRAND_DISPLAY_22 = Style.create_style_object()
        Style.LABEL_BRAND_DISPLAY_22.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_BRAND_DISPLAY_22.set_x(129)
        Style.LABEL_BRAND_DISPLAY_22.set_y(15)
        Style.LABEL_BRAND_DISPLAY_22.set_width(112)
        Style.LABEL_BRAND_DISPLAY_22.set_height(32)
        Style.LABEL_BRAND_DISPLAY_22.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_BRAND_DISPLAY_22.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_BRAND_DISPLAY_22.set_text_font(Fonts.figtree_semibold_22)
        Style.LABEL_BRAND_DISPLAY_22.set_text_opa(lv.OPA.COVER)
        Style.LABEL_BRAND_DISPLAY_22.set_text_color(lv.color_hex(Colors.TEXT_RED))

        Style.LABEL_WIFI_CONNECTION = Style.create_style_object()
        Style.LABEL_WIFI_CONNECTION.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_WIFI_CONNECTION.set_x(450)
        Style.LABEL_WIFI_CONNECTION.set_y(22)
        Style.LABEL_WIFI_CONNECTION.set_width(100)
        Style.LABEL_WIFI_CONNECTION.set_height(18)
        Style.LABEL_WIFI_CONNECTION.set_pad_all(0)
        Style.LABEL_WIFI_CONNECTION.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_WIFI_CONNECTION.set_text_align(lv.TEXT_ALIGN.RIGHT)
        Style.LABEL_WIFI_CONNECTION.set_text_font(Fonts.figtree_semibold_12)
        Style.LABEL_WIFI_CONNECTION.set_text_opa(lv.OPA.COVER)
        Style.LABEL_WIFI_CONNECTION.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.WIFI_STATUS_INDICATOR = Style.create_style_object()
        Style.WIFI_STATUS_INDICATOR.set_align(lv.ALIGN.TOP_LEFT)
        Style.WIFI_STATUS_INDICATOR.set_x(560)
        Style.WIFI_STATUS_INDICATOR.set_y(25)
        Style.WIFI_STATUS_INDICATOR.set_width(12)
        Style.WIFI_STATUS_INDICATOR.set_height(12)
        Style.WIFI_STATUS_INDICATOR.set_radius(6)
        Style.WIFI_STATUS_INDICATOR.set_pad_all(0)
        Style.WIFI_STATUS_INDICATOR.set_shadow_opa(lv.OPA.TRANSP)
        Style.WIFI_STATUS_INDICATOR.set_bg_opa(lv.OPA.COVER)
        Style.WIFI_STATUS_INDICATOR.set_bg_color(lv.color_hex(Colors.OFFLINE))
        Style.WIFI_STATUS_INDICATOR.set_border_opa(lv.OPA.TRANSP)

        # Style the contributor initials and group information.
        Style.CIRCLE_INITIALS = Style.create_style_object()
        Style.CIRCLE_INITIALS.set_align(lv.ALIGN.LEFT_MID)
        Style.CIRCLE_INITIALS.set_width(20)
        Style.CIRCLE_INITIALS.set_height(20)
        # OPA._20 makes the circle's background about 20% opaque.
        Style.CIRCLE_INITIALS.set_bg_opa(lv.OPA._20)
        Style.CIRCLE_INITIALS.set_border_opa(lv.OPA.TRANSP)
        # Padding is inner spacing; radius rounds the circle's corners.
        Style.CIRCLE_INITIALS.set_pad_all(0)
        Style.CIRCLE_INITIALS.set_radius(100)

        Style.LABEL_INITIALS_LETTER = Style.create_style_object()
        Style.LABEL_INITIALS_LETTER.set_align(lv.ALIGN.TOP_MID)
        Style.LABEL_INITIALS_LETTER.set_x(0)
        Style.LABEL_INITIALS_LETTER.set_y(0)
        Style.LABEL_INITIALS_LETTER.set_width(20)
        Style.LABEL_INITIALS_LETTER.set_height(20)
        Style.LABEL_INITIALS_LETTER.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_INITIALS_LETTER.set_pad_all(0)
        Style.LABEL_INITIALS_LETTER.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_INITIALS_LETTER.set_text_font(Fonts.inter_light_12)
        Style.LABEL_INITIALS_LETTER.set_text_opa(lv.OPA.COVER)

        Style.CIRCLE_INITIALS_FIRST = Style.create_style_object()
        Style.CIRCLE_INITIALS_FIRST.set_x(5)
        Style.CIRCLE_INITIALS_FIRST.set_y(0)

        Style.CIRCLE_INITIALS_SECOND = Style.create_style_object()
        Style.CIRCLE_INITIALS_SECOND.set_x(23)
        Style.CIRCLE_INITIALS_SECOND.set_y(0)

        Style.CIRCLE_INITIALS_THIRD = Style.create_style_object()
        Style.CIRCLE_INITIALS_THIRD.set_x(40)
        Style.CIRCLE_INITIALS_THIRD.set_y(0)

        Style.CIRCLE_INITIALS_FOURTH = Style.create_style_object()
        Style.CIRCLE_INITIALS_FOURTH.set_x(58)
        Style.CIRCLE_INITIALS_FOURTH.set_y(0)

        Style.CIRCLE_INITIALS_FIFTH = Style.create_style_object()
        Style.CIRCLE_INITIALS_FIFTH.set_x(75)
        Style.CIRCLE_INITIALS_FIFTH.set_y(0)

        Style.INITIALS_RED = Style.create_style_object()
        Style.INITIALS_RED.set_bg_color(lv.color_hex(Colors.BUS))
        Style.INITIALS_RED.set_text_color(lv.color_hex(Colors.BUS))

        Style.INITIALS_TURQUOISE = Style.create_style_object()
        Style.INITIALS_TURQUOISE.set_bg_color(lv.color_hex(Colors.TRAIN))
        Style.INITIALS_TURQUOISE.set_text_color(lv.color_hex(Colors.TRAIN))

        Style.INITIALS_BLUE = Style.create_style_object()
        Style.INITIALS_BLUE.set_bg_color(lv.color_hex(Colors.FERRY))
        Style.INITIALS_BLUE.set_text_color(lv.color_hex(Colors.FERRY))

        Style.INITIALS_ORANGE = Style.create_style_object()
        Style.INITIALS_ORANGE.set_bg_color(lv.color_hex(Colors.TEXT_LATE))
        Style.INITIALS_ORANGE.set_text_color(lv.color_hex(Colors.TEXT_LATE))

        Style.INITIALS_PURPLE = Style.create_style_object()
        Style.INITIALS_PURPLE.set_bg_color(lv.color_hex(Colors.ALL))
        Style.INITIALS_PURPLE.set_text_color(lv.color_hex(Colors.ALL))

        Style.LABEL_GROUP_NUM = Style.create_style_object()
        Style.LABEL_GROUP_NUM.set_align(lv.ALIGN.RIGHT_MID)
        Style.LABEL_GROUP_NUM.set_x(0)
        Style.LABEL_GROUP_NUM.set_y(3)
        Style.LABEL_GROUP_NUM.set_width(170)
        Style.LABEL_GROUP_NUM.set_height(24)
        Style.LABEL_GROUP_NUM.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_GROUP_NUM.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_GROUP_NUM.set_text_font(Fonts.inter_light_12)
        Style.LABEL_GROUP_NUM.set_text_opa(lv.OPA.COVER)
        Style.LABEL_GROUP_NUM.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        # Style home-page instructions, credits, version, and table headings.
        Style.LABEL_SWIPE = Style.create_style_object()
        Style.LABEL_SWIPE.set_align(lv.ALIGN.TOP_MID)
        Style.LABEL_SWIPE.set_x(0)
        Style.LABEL_SWIPE.set_y(124)
        Style.LABEL_SWIPE.set_width(552)
        Style.LABEL_SWIPE.set_height(24)
        Style.LABEL_SWIPE.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_SWIPE.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_SWIPE.set_text_font(Fonts.inter_light_12)
        Style.LABEL_SWIPE.set_text_opa(lv.OPA.COVER)
        Style.LABEL_SWIPE.set_text_color(lv.color_hex(Colors.ARROW))

        Style.LABEL_BY = Style.create_style_object()
        Style.LABEL_BY.set_align(lv.ALIGN.TOP_MID)
        Style.LABEL_BY.set_x(-112)
        Style.LABEL_BY.set_y(166)
        Style.LABEL_BY.set_width(24)
        Style.LABEL_BY.set_height(24)
        Style.LABEL_BY.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_BY.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_BY.set_text_font(Fonts.inter_light_12)
        Style.LABEL_BY.set_text_opa(lv.OPA.COVER)
        Style.LABEL_BY.set_text_color(lv.color_hex(Colors.ARROW))

        Style.LABEL_NAMES = Style.create_style_object()
        Style.LABEL_NAMES.set_align(lv.ALIGN.TOP_MID)
        Style.LABEL_NAMES.set_x(0)
        Style.LABEL_NAMES.set_y(166)
        Style.LABEL_NAMES.set_width(552)
        Style.LABEL_NAMES.set_height(24)
        Style.LABEL_NAMES.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_NAMES.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_NAMES.set_text_font(Fonts.inter_light_12)
        Style.LABEL_NAMES.set_text_opa(lv.OPA.COVER)
        Style.LABEL_NAMES.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.LABEL_VERSION = Style.create_style_object()
        Style.LABEL_VERSION.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_VERSION.set_x(450)
        Style.LABEL_VERSION.set_y(258)
        Style.LABEL_VERSION.set_width(84)
        Style.LABEL_VERSION.set_height(24)
        Style.LABEL_VERSION.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_VERSION.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_VERSION.set_text_font(Fonts.inter_light_12)
        Style.LABEL_VERSION.set_text_opa(lv.OPA.COVER)
        Style.LABEL_VERSION.set_text_color(lv.color_hex(Colors.ARROW))

        Style.LABEL_TRAFIKLAB_DISCLAIMER = Style.create_style_object()
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_x(24)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_y(390)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_width(300)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_height(20)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_text_font(Fonts.inter_light_12)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_text_letter_space(-1)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_text_opa(lv.OPA.COVER)
        Style.LABEL_TRAFIKLAB_DISCLAIMER.set_text_color(lv.color_hex(Colors.BORDER))

        Style.LABEL_TIME = Style.create_style_object()
        Style.LABEL_TIME.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_TIME.set_x(25)
        Style.LABEL_TIME.set_y(10)
        Style.LABEL_TIME.set_width(55)
        Style.LABEL_TIME.set_height(24)
        Style.LABEL_TIME.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_TIME.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_TIME.set_text_font(Fonts.figtree_semibold_12)
        Style.LABEL_TIME.set_text_opa(lv.OPA.COVER)
        Style.LABEL_TIME.set_text_color(lv.color_hex(Colors.TYPE))

        Style.LABEL_LINE = Style.create_style_object()
        Style.LABEL_LINE.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_LINE.set_x(125)
        Style.LABEL_LINE.set_y(10)
        Style.LABEL_LINE.set_width(50)
        Style.LABEL_LINE.set_height(24)
        Style.LABEL_LINE.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_LINE.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_LINE.set_text_font(Fonts.figtree_semibold_12)
        Style.LABEL_LINE.set_text_opa(lv.OPA.COVER)
        Style.LABEL_LINE.set_text_color(lv.color_hex(Colors.TYPE))

        Style.LABEL_DESTINATION = Style.create_style_object()
        Style.LABEL_DESTINATION.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_DESTINATION.set_x(225)
        Style.LABEL_DESTINATION.set_y(10)
        Style.LABEL_DESTINATION.set_width(110)
        Style.LABEL_DESTINATION.set_height(24)
        Style.LABEL_DESTINATION.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_DESTINATION.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_DESTINATION.set_text_font(Fonts.figtree_semibold_12)
        Style.LABEL_DESTINATION.set_text_opa(lv.OPA.COVER)
        Style.LABEL_DESTINATION.set_text_color(lv.color_hex(Colors.TYPE))

        Style.LABEL_POS = Style.create_style_object()
        Style.LABEL_POS.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_POS.set_x(490)
        Style.LABEL_POS.set_y(10)
        Style.LABEL_POS.set_width(50)
        Style.LABEL_POS.set_height(24)
        Style.LABEL_POS.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_POS.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_POS.set_text_font(Fonts.figtree_semibold_12)
        Style.LABEL_POS.set_text_opa(lv.OPA.COVER)
        Style.LABEL_POS.set_text_color(lv.color_hex(Colors.TYPE))

        # Style the time, line, destination, and platform in departure rows.
        Style.LABEL_TIME_ITEM = Style.create_style_object()
        Style.LABEL_TIME_ITEM.set_align(lv.ALIGN.LEFT_MID)
        Style.LABEL_TIME_ITEM.set_x(25)
        Style.LABEL_TIME_ITEM.set_y(0)
        Style.LABEL_TIME_ITEM.set_width(55)
        Style.LABEL_TIME_ITEM.set_height(24)
        Style.LABEL_TIME_ITEM.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_TIME_ITEM.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_TIME_ITEM.set_text_font(Fonts.figtree_semibold_16)
        Style.LABEL_TIME_ITEM.set_text_opa(lv.OPA.COVER)
        Style.LABEL_TIME_ITEM.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.LABEL_TIME_ITEM_DELAY = Style.create_style_object()
        Style.LABEL_TIME_ITEM_DELAY.set_align(lv.ALIGN.LEFT_MID)
        Style.LABEL_TIME_ITEM_DELAY.set_x(25)
        Style.LABEL_TIME_ITEM_DELAY.set_y(5)
        Style.LABEL_TIME_ITEM_DELAY.set_width(55)
        Style.LABEL_TIME_ITEM_DELAY.set_height(24)
        Style.LABEL_TIME_ITEM_DELAY.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_TIME_ITEM_DELAY.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_TIME_ITEM_DELAY.set_text_font(Fonts.figtree_semibold_16)
        Style.LABEL_TIME_ITEM_DELAY.set_text_opa(lv.OPA.COVER)
        Style.LABEL_TIME_ITEM_DELAY.set_text_color(lv.color_hex(Colors.TEXT_LATE))

        Style.LABEL_TIME_ITEM_POST = Style.create_style_object()
        Style.LABEL_TIME_ITEM_POST.set_align(lv.ALIGN.LEFT_MID)
        Style.LABEL_TIME_ITEM_POST.set_x(25)
        Style.LABEL_TIME_ITEM_POST.set_y(-9)
        Style.LABEL_TIME_ITEM_POST.set_width(55)
        Style.LABEL_TIME_ITEM_POST.set_height(24)
        Style.LABEL_TIME_ITEM_POST.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_TIME_ITEM_POST.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_TIME_ITEM_POST.set_text_font(Fonts.figtree_semibold_12)
        Style.LABEL_TIME_ITEM_POST.set_text_opa(lv.OPA.COVER)
        Style.LABEL_TIME_ITEM_POST.set_text_color(lv.color_hex(Colors.ARROW))
        Style.LABEL_TIME_ITEM_POST.set_text_decor(lv.TEXT_DECOR.STRIKETHROUGH)

        Style.LABEL_LINE_ITEM = Style.create_style_object()
        Style.LABEL_LINE_ITEM.set_align(lv.ALIGN.CENTER)
        Style.LABEL_LINE_ITEM.set_x(-126)
        Style.LABEL_LINE_ITEM.set_y(-3)
        Style.LABEL_LINE_ITEM.set_width(lv.SIZE_CONTENT)
        Style.LABEL_LINE_ITEM.set_min_width(25)
        Style.LABEL_LINE_ITEM.set_height(25)
        Style.LABEL_LINE_ITEM.set_pad_all(5)
        Style.LABEL_LINE_ITEM.set_pad_hor(9)
        Style.LABEL_LINE_ITEM.set_radius(5)
        Style.LABEL_LINE_ITEM.set_bg_opa(12)
        Style.LABEL_LINE_ITEM.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_LINE_ITEM.set_text_font(Fonts.inter_light_12)
        Style.LABEL_LINE_ITEM.set_text_opa(lv.OPA.COVER)

        Style.LABEL_LINE_ITEM_TRAIN = Style.create_style_object()
        Style.LABEL_LINE_ITEM_TRAIN.set_align(lv.ALIGN.LEFT_MID)
        Style.LABEL_LINE_ITEM_TRAIN.set_x(125)
        Style.LABEL_LINE_ITEM_TRAIN.set_y(-8)
        Style.LABEL_LINE_ITEM_TRAIN.set_width(50)
        Style.LABEL_LINE_ITEM_TRAIN.set_height(24)
        Style.LABEL_LINE_ITEM_TRAIN.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_LINE_ITEM_TRAIN.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_LINE_ITEM_TRAIN.set_text_font(Fonts.inter_light_14)
        Style.LABEL_LINE_ITEM_TRAIN.set_text_opa(lv.OPA.COVER)
        Style.LABEL_LINE_ITEM_TRAIN.set_text_color(lv.color_hex(Colors.TRAIN))

        Style.LABEL_LINE_ITEM_TRAIN_ID = Style.create_style_object()
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_align(lv.ALIGN.LEFT_MID)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_x(125)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_y(8)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_width(50)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_height(24)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_text_font(Fonts.inter_light_12)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_text_opa(lv.OPA.COVER)
        Style.LABEL_LINE_ITEM_TRAIN_ID.set_text_color(lv.color_hex(Colors.ARROW))

        Style.LABEL_DESTINATION_ITEM = Style.create_style_object()
        Style.LABEL_DESTINATION_ITEM.set_align(lv.ALIGN.LEFT_MID)
        Style.LABEL_DESTINATION_ITEM.set_x(241)
        Style.LABEL_DESTINATION_ITEM.set_y(0)
        Style.LABEL_DESTINATION_ITEM.set_width(lv.SIZE_CONTENT)
        Style.LABEL_DESTINATION_ITEM.set_height(24)
        Style.LABEL_DESTINATION_ITEM.set_pad_all(0)
        Style.LABEL_DESTINATION_ITEM.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_DESTINATION_ITEM.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_DESTINATION_ITEM.set_text_font(Fonts.inter_light_14)
        Style.LABEL_DESTINATION_ITEM.set_text_opa(lv.OPA.COVER)
        Style.LABEL_DESTINATION_ITEM.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.LABEL_POS_ITEM = Style.create_style_object()
        Style.LABEL_POS_ITEM.set_align(lv.ALIGN.LEFT_MID)
        Style.LABEL_POS_ITEM.set_x(490)
        Style.LABEL_POS_ITEM.set_y(0)
        Style.LABEL_POS_ITEM.set_width(35)
        Style.LABEL_POS_ITEM.set_height(24)
        Style.LABEL_POS_ITEM.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_POS_ITEM.set_text_align(lv.TEXT_ALIGN.RIGHT)
        Style.LABEL_POS_ITEM.set_text_font(Fonts.inter_light_14)
        Style.LABEL_POS_ITEM.set_text_opa(lv.OPA.COVER)
        Style.LABEL_POS_ITEM.set_text_color(lv.color_hex(Colors.ARROW))

        # Style the selected stop and transport labels.
        Style.LABEL_LOCATION_ICON = Style.create_style_object()
        Style.LABEL_LOCATION_ICON.set_align(lv.ALIGN.CENTER)
        Style.LABEL_LOCATION_ICON.set_x(0)
        Style.LABEL_LOCATION_ICON.set_y(0)
        Style.LABEL_LOCATION_ICON.set_pad_all(2)
        Style.LABEL_LOCATION_ICON.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_LOCATION_ICON.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_LOCATION_ICON.set_text_font(Fonts.inter_light_14)
        Style.LABEL_LOCATION_ICON.set_text_opa(lv.OPA.COVER)
        Style.LABEL_LOCATION_ICON.set_text_color(lv.color_hex(Colors.TYPE))

        Style.LABEL_LOCATION_STOP = Style.create_style_object()
        Style.LABEL_LOCATION_STOP.set_align(lv.ALIGN.LEFT_MID)
        Style.LABEL_LOCATION_STOP.set_x(0)
        Style.LABEL_LOCATION_STOP.set_y(0)
        Style.LABEL_LOCATION_STOP.set_width(lv.SIZE_CONTENT)
        Style.LABEL_LOCATION_STOP.set_height(lv.SIZE_CONTENT)
        Style.LABEL_LOCATION_STOP.set_pad_all(0)
        Style.LABEL_LOCATION_STOP.set_pad_hor(1)
        Style.LABEL_LOCATION_STOP.set_pad_bottom(2)
        Style.LABEL_LOCATION_STOP.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_LOCATION_STOP.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_LOCATION_STOP.set_text_font(Fonts.inter_light_14)
        Style.LABEL_LOCATION_STOP.set_text_opa(lv.OPA.COVER)
        Style.LABEL_LOCATION_STOP.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.LABEL_LOCATION_TYPE = Style.create_style_object()
        Style.LABEL_LOCATION_TYPE.set_align(lv.ALIGN.CENTER)
        Style.LABEL_LOCATION_TYPE.set_x(0)
        Style.LABEL_LOCATION_TYPE.set_y(0)
        Style.LABEL_LOCATION_TYPE.set_width(lv.SIZE_CONTENT)
        Style.LABEL_LOCATION_TYPE.set_height(lv.SIZE_CONTENT)
        Style.LABEL_LOCATION_TYPE.set_pad_all(0)
        Style.LABEL_LOCATION_TYPE.set_pad_hor(10)
        Style.LABEL_LOCATION_TYPE.set_pad_ver(5)
        Style.LABEL_LOCATION_TYPE.set_radius(10)
        Style.LABEL_LOCATION_TYPE.set_bg_opa(12)
        Style.LABEL_LOCATION_TYPE.set_bg_color(lv.color_hex(Colors.TYPE))
        Style.LABEL_LOCATION_TYPE.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_LOCATION_TYPE.set_text_font(Fonts.inter_light_12)
        Style.LABEL_LOCATION_TYPE.set_text_opa(lv.OPA.COVER)
        Style.LABEL_LOCATION_TYPE.set_text_color(lv.color_hex(Colors.TYPE))

        Style.LABEL_TRANSPORT_TYPE = Style.create_style_object()
        Style.LABEL_TRANSPORT_TYPE.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_TRANSPORT_TYPE.set_x(24)
        Style.LABEL_TRANSPORT_TYPE.set_y(167)
        Style.LABEL_TRANSPORT_TYPE.set_width(155)
        Style.LABEL_TRANSPORT_TYPE.set_height(20)
        Style.LABEL_TRANSPORT_TYPE.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_TRANSPORT_TYPE.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_TRANSPORT_TYPE.set_text_font(Fonts.inter_light_12)
        Style.LABEL_TRANSPORT_TYPE.set_text_opa(lv.OPA.COVER)
        Style.LABEL_TRANSPORT_TYPE.set_text_color(lv.color_hex(Colors.ARROW))

        Style.LABEL_STOP = Style.create_style_object()
        Style.LABEL_STOP.set_align(lv.ALIGN.TOP_LEFT)
        Style.LABEL_STOP.set_x(24)
        Style.LABEL_STOP.set_y(267)
        Style.LABEL_STOP.set_width(100)
        Style.LABEL_STOP.set_height(20)
        Style.LABEL_STOP.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_STOP.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.LABEL_STOP.set_text_font(Fonts.inter_light_12)
        Style.LABEL_STOP.set_text_opa(lv.OPA.COVER)
        Style.LABEL_STOP.set_text_color(lv.color_hex(Colors.ARROW))

        # Style the information panels, dividers, and location panel.
        Style.PANEL_INFORMATION = Style.create_style_object()
        Style.PANEL_INFORMATION.set_align(lv.ALIGN.TOP_LEFT)
        Style.PANEL_INFORMATION.set_x(24)
        Style.PANEL_INFORMATION.set_y(130)
        Style.PANEL_INFORMATION.set_width(552)
        Style.PANEL_INFORMATION.set_height(290)
        Style.PANEL_INFORMATION.set_pad_all(0)
        Style.PANEL_INFORMATION.set_radius(10)
        # Clip child content to rounded corners; COVER makes the panel fill solid.
        Style.PANEL_INFORMATION.set_clip_corner(True)
        Style.PANEL_INFORMATION.set_bg_opa(lv.OPA.COVER)
        Style.PANEL_INFORMATION.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        # Border opacity, width, and color control the panel outline.
        Style.PANEL_INFORMATION.set_border_opa(lv.OPA.COVER)
        Style.PANEL_INFORMATION.set_border_color(lv.color_hex(Colors.BORDER))

        Style.PANEL_LINE_TILE = Style.create_style_object()
        Style.PANEL_LINE_TILE.set_align(lv.ALIGN.TOP_LEFT)
        Style.PANEL_LINE_TILE.set_x(0)
        Style.PANEL_LINE_TILE.set_y(60)
        Style.PANEL_LINE_TILE.set_width(600)
        Style.PANEL_LINE_TILE.set_height(1)
        Style.PANEL_LINE_TILE.set_border_width(1)
        Style.PANEL_LINE_TILE.set_bg_opa(lv.OPA.TRANSP)
        Style.PANEL_LINE_TILE.set_border_opa(lv.OPA.COVER)
        Style.PANEL_LINE_TILE.set_border_color(lv.color_hex(Colors.BACKGROUND_PANEL))

        Style.PANEL_LINE_INFORMATION = Style.create_style_object()
        Style.PANEL_LINE_INFORMATION.set_align(lv.ALIGN.TOP_LEFT)
        Style.PANEL_LINE_INFORMATION.set_x(0)
        Style.PANEL_LINE_INFORMATION.set_y(245)
        Style.PANEL_LINE_INFORMATION.set_width(552)
        Style.PANEL_LINE_INFORMATION.set_height(1)
        Style.PANEL_LINE_INFORMATION.set_border_width(1)
        Style.PANEL_LINE_INFORMATION.set_bg_opa(lv.OPA.TRANSP)
        Style.PANEL_LINE_INFORMATION.set_border_opa(lv.OPA.COVER)
        Style.PANEL_LINE_INFORMATION.set_border_color(lv.color_hex(Colors.BORDER))

        Style.PANEL_DEPARTURE_COLUMN = Style.create_style_object()
        Style.PANEL_DEPARTURE_COLUMN.set_align(lv.ALIGN.TOP_MID)
        Style.PANEL_DEPARTURE_COLUMN.set_x(0)
        Style.PANEL_DEPARTURE_COLUMN.set_y(-2)
        Style.PANEL_DEPARTURE_COLUMN.set_width(552)
        Style.PANEL_DEPARTURE_COLUMN.set_height(40)
        Style.PANEL_DEPARTURE_COLUMN.set_pad_all(0)
        Style.PANEL_DEPARTURE_COLUMN.set_radius(0)
        Style.PANEL_DEPARTURE_COLUMN.set_bg_opa(16)
        Style.PANEL_DEPARTURE_COLUMN.set_bg_color(lv.color_hex(Colors.TYPE))
        Style.PANEL_DEPARTURE_COLUMN.set_border_opa(lv.OPA.COVER)
        Style.PANEL_DEPARTURE_COLUMN.set_border_color(lv.color_hex(Colors.BORDER))

        Style.PANEL_LOCATION = Style.create_style_object()
        Style.PANEL_LOCATION.set_align(lv.ALIGN.TOP_RIGHT)
        Style.PANEL_LOCATION.set_layout(lv.LAYOUT.FLEX)
        Style.PANEL_LOCATION.set_flex_track_place(lv.FLEX_ALIGN.CENTER)
        Style.PANEL_LOCATION.set_flex_flow(lv.FLEX_FLOW.ROW)
        Style.PANEL_LOCATION.set_flex_main_place(lv.FLEX_ALIGN.SPACE_EVENLY)
        Style.PANEL_LOCATION.set_flex_cross_place(lv.FLEX_ALIGN.CENTER)
        Style.PANEL_LOCATION.set_x(-24)
        Style.PANEL_LOCATION.set_y(71)
        Style.PANEL_LOCATION.set_width(lv.SIZE_CONTENT)
        Style.PANEL_LOCATION.set_height(43)
        Style.PANEL_LOCATION.set_pad_all(15)
        Style.PANEL_LOCATION.set_radius(10)
        Style.PANEL_LOCATION.set_bg_opa(lv.OPA.COVER)
        Style.PANEL_LOCATION.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.PANEL_LOCATION.set_border_opa(lv.OPA.COVER)
        Style.PANEL_LOCATION.set_border_color(lv.color_hex(Colors.TYPE))

        # Style save/reset dialogs, action buttons, and their labels.
        Style.PANEL_MESSAGE_BOX_SAVE = Style.create_style_object()
        Style.PANEL_MESSAGE_BOX_SAVE.set_align(lv.ALIGN.CENTER)
        # Style.PANEL_MESSAGE_BOX_SAVE.set_width(lv.SIZE_CONTENT)
        # Style.PANEL_MESSAGE_BOX_SAVE.set_height(lv.SIZE_CONTENT)
        Style.PANEL_MESSAGE_BOX_SAVE.set_pad_all(5)
        Style.PANEL_MESSAGE_BOX_SAVE.set_radius(10)
        Style.PANEL_MESSAGE_BOX_SAVE.set_bg_opa(lv.OPA._90)
        Style.PANEL_MESSAGE_BOX_SAVE.set_bg_color(lv.color_hex(Colors.BACKGROUND))
        Style.PANEL_MESSAGE_BOX_SAVE.set_border_opa(lv.OPA._90)
        Style.PANEL_MESSAGE_BOX_SAVE.set_border_width(1)
        Style.PANEL_MESSAGE_BOX_SAVE.set_border_color(lv.color_hex(Colors.BORDER))
        Style.PANEL_MESSAGE_BOX_SAVE.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.PANEL_MESSAGE_BOX_SAVE.set_text_font(Fonts.figtree_semibold_16)
        Style.PANEL_MESSAGE_BOX_SAVE.set_text_opa(lv.OPA.COVER)
        Style.PANEL_MESSAGE_BOX_SAVE.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS = Style.create_style_object()
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_align(lv.ALIGN.TOP_MID)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_x(0)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_y(358)
        # Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_width(lv.SIZE_CONTENT)
        # Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_height(lv.SIZE_CONTENT)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_pad_all(0)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_radius(10)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_bg_opa(lv.OPA._20)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_bg_color(lv.color_hex(Colors.TYPE))
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_border_opa(lv.OPA.COVER)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_border_width(2)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_border_color(lv.color_hex(Colors.BORDER))
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_text_font(Fonts.figtree_semibold_12)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_text_opa(lv.OPA.COVER)
        Style.PANEL_MESSAGE_BOX_SAVE_RESULT_SUCCESS.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.BUTTON_PAGINATOR_TILEVIEW = Style.create_style_object()
        Style.BUTTON_PAGINATOR_TILEVIEW.set_align(lv.ALIGN.CENTER)
        Style.BUTTON_PAGINATOR_TILEVIEW.set_width(6)
        Style.BUTTON_PAGINATOR_TILEVIEW.set_height(6)
        Style.BUTTON_PAGINATOR_TILEVIEW.set_pad_all(0)
        Style.BUTTON_PAGINATOR_TILEVIEW.set_radius(500)
        Style.BUTTON_PAGINATOR_TILEVIEW.set_bg_opa(lv.OPA.COVER)
        Style.BUTTON_PAGINATOR_TILEVIEW.set_bg_color(lv.color_hex(Colors.BACKGROUND_HIGHLIGHT))
        Style.BUTTON_PAGINATOR_TILEVIEW.set_shadow_opa(lv.OPA.TRANSP)

        Style.BUTTON_PAGINATOR_TILEVIEW_CHECKED = Style.create_style_object()
        Style.BUTTON_PAGINATOR_TILEVIEW_CHECKED.set_transform_width(6)
        Style.BUTTON_PAGINATOR_TILEVIEW_CHECKED.set_bg_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.BUTTON_REFRESH_DATA = Style.create_style_object()
        Style.BUTTON_REFRESH_DATA.set_align(lv.ALIGN.TOP_LEFT)
        Style.BUTTON_REFRESH_DATA.set_x(312)
        Style.BUTTON_REFRESH_DATA.set_y(78)
        Style.BUTTON_REFRESH_DATA.set_width(64)
        Style.BUTTON_REFRESH_DATA.set_height(30)
        Style.BUTTON_REFRESH_DATA.set_radius(15)
        Style.BUTTON_REFRESH_DATA.set_shadow_opa(lv.OPA.TRANSP)
        Style.BUTTON_REFRESH_DATA.set_bg_opa(lv.OPA.COVER)
        Style.BUTTON_REFRESH_DATA.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.BUTTON_REFRESH_DATA.set_border_opa(lv.OPA.COVER)
        Style.BUTTON_REFRESH_DATA.set_border_width(1)
        Style.BUTTON_REFRESH_DATA.set_border_color(lv.color_hex(Colors.BORDER))

        Style.BUTTON_SAVE_TO_DEFAULT = Style.create_style_object()
        Style.BUTTON_SAVE_TO_DEFAULT.set_align(lv.ALIGN.TOP_LEFT)
        Style.BUTTON_SAVE_TO_DEFAULT.set_x(412)
        Style.BUTTON_SAVE_TO_DEFAULT.set_y(78)
        Style.BUTTON_SAVE_TO_DEFAULT.set_width(64)
        Style.BUTTON_SAVE_TO_DEFAULT.set_height(30)
        Style.BUTTON_SAVE_TO_DEFAULT.set_radius(15)
        Style.BUTTON_SAVE_TO_DEFAULT.set_shadow_opa(lv.OPA.TRANSP)
        Style.BUTTON_SAVE_TO_DEFAULT.set_bg_opa(lv.OPA.COVER)
        Style.BUTTON_SAVE_TO_DEFAULT.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.BUTTON_SAVE_TO_DEFAULT.set_border_opa(lv.OPA.COVER)
        Style.BUTTON_SAVE_TO_DEFAULT.set_border_width(1)
        Style.BUTTON_SAVE_TO_DEFAULT.set_border_color(lv.color_hex(Colors.BORDER))

        Style.BUTTON_RESET_TO_DEFAULT = Style.create_style_object()
        Style.BUTTON_RESET_TO_DEFAULT.set_align(lv.ALIGN.TOP_LEFT)
        Style.BUTTON_RESET_TO_DEFAULT.set_x(512)
        Style.BUTTON_RESET_TO_DEFAULT.set_y(78)
        Style.BUTTON_RESET_TO_DEFAULT.set_width(64)
        Style.BUTTON_RESET_TO_DEFAULT.set_height(30)
        Style.BUTTON_RESET_TO_DEFAULT.set_radius(15)
        Style.BUTTON_RESET_TO_DEFAULT.set_shadow_opa(lv.OPA.TRANSP)
        Style.BUTTON_RESET_TO_DEFAULT.set_bg_opa(lv.OPA.COVER)
        Style.BUTTON_RESET_TO_DEFAULT.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.BUTTON_RESET_TO_DEFAULT.set_border_opa(lv.OPA.COVER)
        Style.BUTTON_RESET_TO_DEFAULT.set_border_width(1)
        Style.BUTTON_RESET_TO_DEFAULT.set_border_color(lv.color_hex(Colors.BORDER))

        Style.BUTTON_SAVE_AND_RESET_PRESSED = Style.create_style_object()
        Style.BUTTON_SAVE_AND_RESET_PRESSED.set_bg_color(lv.color_hex(Colors.BORDER))

        Style.BUTTON_MESSAGE_BOX = Style.create_style_object()
        #Style.BUTTON_MESSAGE_BOX.set_pad_all(0)
        Style.BUTTON_MESSAGE_BOX.set_radius(10)
        Style.BUTTON_MESSAGE_BOX.set_shadow_opa(lv.OPA.TRANSP)
        Style.BUTTON_MESSAGE_BOX.set_bg_opa(lv.OPA.COVER)
        Style.BUTTON_MESSAGE_BOX.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.BUTTON_MESSAGE_BOX.set_border_opa(lv.OPA.COVER)
        Style.BUTTON_MESSAGE_BOX.set_border_width(1)
        Style.BUTTON_MESSAGE_BOX.set_border_color(lv.color_hex(Colors.BORDER))
        Style.BUTTON_MESSAGE_BOX.set_text_font(Fonts.figtree_semibold_16)
        Style.BUTTON_MESSAGE_BOX.set_text_opa(lv.OPA.COVER)
        Style.BUTTON_MESSAGE_BOX.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.LABEL_SAVE_AND_RESET = Style.create_style_object()
        Style.LABEL_SAVE_AND_RESET.set_align(lv.ALIGN.CENTER)
        Style.LABEL_SAVE_AND_RESET.set_pad_all(0)
        Style.LABEL_SAVE_AND_RESET.set_bg_opa(lv.OPA.TRANSP)
        Style.LABEL_SAVE_AND_RESET.set_text_align(lv.TEXT_ALIGN.CENTER)
        Style.LABEL_SAVE_AND_RESET.set_text_font(Fonts.figtree_semibold_12)
        Style.LABEL_SAVE_AND_RESET.set_text_opa(lv.OPA.COVER)
        Style.LABEL_SAVE_AND_RESET.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        # Style the main dropdowns, their selected states, and indicators.
        Style.DROPDOWN_TYPE_MAIN = Style.create_style_object()
        Style.DROPDOWN_TYPE_MAIN.set_align(lv.ALIGN.TOP_LEFT)
        Style.DROPDOWN_TYPE_MAIN.set_x(24)
        Style.DROPDOWN_TYPE_MAIN.set_y(190)
        Style.DROPDOWN_TYPE_MAIN.set_width(552)
        Style.DROPDOWN_TYPE_MAIN.set_height(46)
        Style.DROPDOWN_TYPE_MAIN.set_pad_all(10)
        Style.DROPDOWN_TYPE_MAIN.set_radius(10)
        Style.DROPDOWN_TYPE_MAIN.set_clip_corner(True)
        Style.DROPDOWN_TYPE_MAIN.set_bg_opa(lv.OPA.COVER)
        Style.DROPDOWN_TYPE_MAIN.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.DROPDOWN_TYPE_MAIN.set_border_opa(lv.OPA.COVER)
        Style.DROPDOWN_TYPE_MAIN.set_border_color(lv.color_hex(Colors.BORDER))
        Style.DROPDOWN_TYPE_MAIN.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.DROPDOWN_TYPE_MAIN.set_text_font(Fonts.inter_light_14)
        Style.DROPDOWN_TYPE_MAIN.set_text_opa(lv.OPA.COVER)
        Style.DROPDOWN_TYPE_MAIN.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.DROPDOWN_MAIN_CHECKED = Style.create_style_object()
        Style.DROPDOWN_MAIN_CHECKED.set_border_opa(lv.OPA.COVER)
        Style.DROPDOWN_MAIN_CHECKED.set_border_color(lv.color_hex(Colors.TYPE))

        Style.DROPDOWN_MAIN_PRESSED = Style.create_style_object()
        Style.DROPDOWN_MAIN_PRESSED.set_color_filter_opa(lv.OPA.TRANSP)

        Style.DROPDOWN_LIST_SELECTED_CHECKED = Style.create_style_object()
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_align(lv.ALIGN.TOP_LEFT)
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_pad_all(10)
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_radius(10)
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_clip_corner(True)
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_bg_opa(lv.OPA.COVER)
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_border_opa(lv.OPA.COVER)
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_border_color(lv.color_hex(Colors.BORDER))
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_text_opa(lv.OPA.COVER)
        Style.DROPDOWN_LIST_SELECTED_CHECKED.set_text_color(lv.color_hex(Colors.TYPE))

        Style.DROPDOWN_LIST_SELECTED_PRESSED = Style.create_style_object()
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_pad_all(10)
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_radius(0)
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_clip_corner(True)
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_bg_opa(lv.OPA.COVER)
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_bg_color(lv.color_hex(Colors.BORDER))
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_border_opa(lv.OPA.COVER)
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_border_color(lv.color_hex(Colors.BORDER))
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_text_opa(lv.OPA.COVER)
        Style.DROPDOWN_LIST_SELECTED_PRESSED.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.DROPDOWN_STOP_MAIN = Style.create_style_object()
        Style.DROPDOWN_STOP_MAIN.set_align(lv.ALIGN.TOP_LEFT)
        Style.DROPDOWN_STOP_MAIN.set_x(24)
        Style.DROPDOWN_STOP_MAIN.set_y(290)
        Style.DROPDOWN_STOP_MAIN.set_width(552)
        Style.DROPDOWN_STOP_MAIN.set_height(46)
        Style.DROPDOWN_STOP_MAIN.set_max_height(228)
        Style.DROPDOWN_STOP_MAIN.set_pad_all(10)
        Style.DROPDOWN_STOP_MAIN.set_radius(10)
        Style.DROPDOWN_STOP_MAIN.set_clip_corner(True)
        Style.DROPDOWN_STOP_MAIN.set_bg_opa(lv.OPA.COVER)
        Style.DROPDOWN_STOP_MAIN.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.DROPDOWN_STOP_MAIN.set_border_opa(lv.OPA.COVER)
        Style.DROPDOWN_STOP_MAIN.set_border_color(lv.color_hex(Colors.BORDER))
        Style.DROPDOWN_STOP_MAIN.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.DROPDOWN_STOP_MAIN.set_text_font(Fonts.inter_light_14)
        Style.DROPDOWN_STOP_MAIN.set_text_opa(lv.OPA.COVER)
        Style.DROPDOWN_STOP_MAIN.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.DROPDOWN_ICON = Style.create_style_object()
        Style.DROPDOWN_ICON.set_x(0)
        Style.DROPDOWN_ICON.set_y(0)
        Style.DROPDOWN_ICON.set_bg_opa(lv.OPA.TRANSP)
        Style.DROPDOWN_ICON.set_text_align(lv.TEXT_ALIGN.LEFT)
        Style.DROPDOWN_ICON.set_text_font(Fonts.inter_light_14)
        Style.DROPDOWN_ICON.set_text_opa(lv.OPA.COVER)
        Style.DROPDOWN_ICON.set_text_color(lv.color_hex(Colors.TYPE))

        Style.DROPDOWN_ARROW = Style.create_style_object()
        Style.DROPDOWN_ARROW.set_text_align(lv.TEXT_ALIGN.RIGHT)
        Style.DROPDOWN_ARROW.set_text_font(lv.font_montserrat_14)
        Style.DROPDOWN_ARROW.set_text_opa(lv.OPA.COVER)
        Style.DROPDOWN_ARROW.set_text_color(lv.color_hex(Colors.TEXT_WHITE))

        Style.ROTATION_180 = Style.create_style_object()
        # LVGL rotation uses tenths of a degree; 1800 is 180 degrees.
        Style.ROTATION_180.set_transform_rotation(1800)

        # Style layout containers and the logo image.
        Style.CONTAINER_GROUP_INFO = Style.create_style_object()
        Style.CONTAINER_GROUP_INFO.set_align(lv.ALIGN.TOP_LEFT)
        Style.CONTAINER_GROUP_INFO.set_x(10)
        Style.CONTAINER_GROUP_INFO.set_y(255)
        Style.CONTAINER_GROUP_INFO.set_width(290)
        Style.CONTAINER_GROUP_INFO.set_height(24)
        Style.CONTAINER_GROUP_INFO.set_bg_opa(lv.OPA.TRANSP)
        Style.CONTAINER_GROUP_INFO.set_border_opa(lv.OPA.TRANSP)
        Style.CONTAINER_GROUP_INFO.set_pad_all(0)

        Style.CONTAINER_PAGINATOR_TILEVIEW = Style.create_style_object()
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_align(lv.ALIGN.TOP_MID)
        # Flex layout arranges children in a row with even spacing.
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_layout(lv.LAYOUT.FLEX)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_flex_flow(lv.FLEX_FLOW.ROW)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_flex_main_place(lv.FLEX_ALIGN.SPACE_EVENLY)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_flex_cross_place(lv.FLEX_ALIGN.CENTER)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_x(0)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_y(431)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_width(70)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_height(14)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_pad_all(0)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_bg_opa(lv.OPA.TRANSP)
        Style.CONTAINER_PAGINATOR_TILEVIEW.set_border_opa(lv.OPA.TRANSP)

        Style.CONTAINER_DEPARTURES = Style.create_style_object()
        Style.CONTAINER_DEPARTURES.set_align(lv.ALIGN.TOP_MID)
        Style.CONTAINER_DEPARTURES.set_layout(lv.LAYOUT.FLEX)
        Style.CONTAINER_DEPARTURES.set_flex_flow(lv.FLEX_FLOW.COLUMN)
        Style.CONTAINER_DEPARTURES.set_flex_main_place(lv.FLEX_ALIGN.START)
        Style.CONTAINER_DEPARTURES.set_flex_cross_place(lv.FLEX_ALIGN.CENTER)
        Style.CONTAINER_DEPARTURES.set_x(0)
        Style.CONTAINER_DEPARTURES.set_y(38)
        Style.CONTAINER_DEPARTURES.set_width(552)
        Style.CONTAINER_DEPARTURES.set_height(252)
        Style.CONTAINER_DEPARTURES.set_pad_all(0)
        Style.CONTAINER_DEPARTURES.set_pad_top(8)
        Style.CONTAINER_DEPARTURES.set_radius(0)
        Style.CONTAINER_DEPARTURES.set_bg_opa(lv.OPA.TRANSP)
        Style.CONTAINER_DEPARTURES.set_border_opa(lv.OPA.TRANSP)

        Style.PANEL_DEPARTURES_ITEM = Style.create_style_object()
        Style.PANEL_DEPARTURES_ITEM.set_align(lv.ALIGN.TOP_LEFT)
        Style.PANEL_DEPARTURES_ITEM.set_width(552)
        Style.PANEL_DEPARTURES_ITEM.set_height(lv.SIZE_CONTENT)
        Style.PANEL_DEPARTURES_ITEM.set_min_height(39)
        Style.PANEL_DEPARTURES_ITEM.set_pad_all(0)
        Style.PANEL_DEPARTURES_ITEM.set_pad_ver(5)
        Style.PANEL_DEPARTURES_ITEM.set_pad_top(2)
        Style.PANEL_DEPARTURES_ITEM.set_radius(0)
        Style.PANEL_DEPARTURES_ITEM.set_bg_opa(lv.OPA.COVER)
        Style.PANEL_DEPARTURES_ITEM.set_bg_color(lv.color_hex(Colors.BACKGROUND_PANEL))
        Style.PANEL_DEPARTURES_ITEM.set_border_opa(lv.OPA.COVER)
        Style.PANEL_DEPARTURES_ITEM.set_border_side(lv.BORDER_SIDE.BOTTOM)
        Style.PANEL_DEPARTURES_ITEM.set_border_width(1)
        Style.PANEL_DEPARTURES_ITEM.set_border_color(lv.color_hex(Colors.BORDER))

        Style.IMAGE_LOGO = Style.create_style_object()
        Style.IMAGE_LOGO.set_align(lv.ALIGN.TOP_LEFT)
        Style.IMAGE_LOGO.set_x(25)
        Style.IMAGE_LOGO.set_y(17)
        Style.IMAGE_LOGO.set_transform_scale(65)
