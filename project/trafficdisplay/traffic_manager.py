import lvgl as lv

from .settings import Settings
from .bindings import Bindings
from .ui import UI
from .trafiklab_api import TrafiklabAPI


class TrafficManager:
    """
    TrafficManager is a static class that holds responsibility for which stop
    options and departures are shown within Traffic Display.
    It gets the available stops from Settings.traffic_stops_dict. With the
    TrafiklabAPI class, it gets its currently available departures for the
    selected stop. It also uses the UI class to update UI.container_departures
    with its currently available departures. It uses Bindings to get and
    update current settings configurations, but also to trigger its observers.

    Attribute information:
    ```
        container_departures: lv.obj <-- contains currently available
            departure items.
        container_journey: lv.obj <-- PLACEHOLDER for future updates.
        dropdown_type_selected_observer: lv.observer_t <-- from
            Bindings.transport_type_selected_text_bare, to update stop options.
        dropdown_stop_signal_observer: lv.observer_t <-- from
            Bindings.dropdown_stop_signal, to update departure elements within
            UI.container_departures.
        dropdown_stop_signal_timer: lv.timer_t <-- to trigger updates of
            departure elements every 60 seconds.
        dropdown_stop_options: "list[dict[str, dict]]" <-- keeps an
            indexed reference within a list to each element of information
            about the UI.dropdown_stop options which are currently in use.
    ```
    """
    container_departures: lv.obj = None
    container_journey: lv.obj = None
    dropdown_type_selected_observer: lv.observer_t = None
    dropdown_stop_signal_observer: lv.observer_t = None
    dropdown_stop_signal_timer: lv.timer_t = None

    dropdown_stop_options: "list[dict[str, dict]]" = []

    @staticmethod
    def init(container_departures: lv.obj, container_journey: lv.obj = None):
        """init is a static method that initializes all TrafficManager's
        attributes.

        Initialized attributes:
    ```
        container_departures: lv.obj
        container_journey: lv.obj
        dropdown_type_selected_observer: lv.observer_t
        dropdown_stop_signal_observer: lv.observer_t
        dropdown_stop_signal_timer: lv.timer_t
    ```
    """
        TrafficManager.container_departures = container_departures
        TrafficManager.container_journey = container_journey
        # Update dropdown_stop items based on selected transport_type
        TrafficManager.dropdown_type_selected_observer = \
            Bindings.transport_type_selected_text_bare.add_observer(
                TrafficManager.initialize_dropdown_stop_items,
                None
            )
        #  Fetch and display departures when the update signal changes.
        TrafficManager.dropdown_stop_signal_observer = \
            Bindings.dropdown_stop_signal.add_observer(
                TrafficManager.update_container_departures,
                None
            )
        #  Triggers an automatic signal_update every 60 seconds.
        TrafficManager.dropdown_stop_signal_timer = \
        lv.timer_create(
            TrafficManager.incite_dropdown_stop_signal,
            60000,
            None
        )

    @staticmethod
    def initialize_dropdown_stop_items(
        observer: lv.observer_t,
        subject: lv.subject_t
    ):
        """initialize_dropdown_stop_items is a static method that gets the
        stops from the Settings class, sorts them and updates the
        dropdown_stop_options, based on the selected transport_type, which are
        supposed to be displayed within UI.dropdown_stop's options."""

        options_text = ""
        options_list: list[str] = []

        #  Get the selected transport_type and change it to uppercase.
        transport_type = subject.get_string().upper()

        #  Use BOAT instead of FERRY to match Trafiklab's data.
        if transport_type == "FERRY":
            transport_type = "BOAT"

        #  Get the traffic stops from the Settings dict.
        traffic_stops = Settings.traffic_stops_dict
        TrafficManager.dropdown_stop_options = []

        #  Get the selected stop and change it to lowercase.
        stop_text_bare = Bindings.stop_selected_text_bare.get_string().lower()
        found_stop_index = 0

        #  Go through stops and sort them in alphabetical order
        for id_combined in sorted(
            traffic_stops,
            key=lambda id_combined: traffic_stops[id_combined]["stop"].lower()
        ):
            #  show all stops IF 'ALL' is selected, otherwise
            #  display the specific stops based on the selected transport_type.
            if transport_type == "ALL" or \
            transport_type in traffic_stops[id_combined]["transport_modes"]:

                #  ADD each selected stop name together
                #  with the position logo in options_list.
                options_list.append(
                    f"\uE902   {traffic_stops[id_combined]["stop"]}"
                )

                #  ADD each stop associated with its ID to
                #  dropdown_stop_options.
                TrafficManager.dropdown_stop_options.append(
                    {id_combined: traffic_stops[id_combined]}
                )

                #  IF the stop matches the previously selected stop
                #  store its index in found_stop_index.
                if stop_text_bare == (
                    traffic_stops[id_combined]["stop"].lower()):
                    found_stop_index = len(options_list) - 1
        # Join each stop with a newline character.
        options_text = ("\n").join(options_list)

        #  Update the Bindings subjects stop_selected_index_new
        #  and dropdown_stop_options_text.
        Bindings.stop_selected_index_new.set_int(found_stop_index)
        Bindings.dropdown_stop_options_text.copy_string(options_text)

    @staticmethod
    def update_container_departures(
        observer: lv.observer_t,
        subject: lv.subject_t
    ):
        """update_container_departures is a static method which gets
        and displays departures received from the TrafiklabAPI class,
        for the selected stop and transport type, within
        UI.container_departures by calling the
        UI.container_departures_add_row method."""

        #  Get the current stop_selected_index.
        index = Bindings.stop_selected_index.get_int()

        #  Get the transport_type_selected_text_bare and change it to
        #  lowercase.
        transport_type_selected: str = \
            Bindings.transport_type_selected_text_bare.get_string().lower()

        #  Save the scroll_to_y position and clean the container_departures
        scroll_y_position = TrafficManager.container_departures.get_scroll_y()
        TrafficManager.container_departures.clean()

        #  IF transport_type_selected is an empty string, return.
        #  this indicates that UI.dropdown_stop is empty of options.
        if transport_type_selected.strip() == "":
            return

        stop_selected_dict = TrafficManager.dropdown_stop_options[index]

        #  Get the stop's combined_id from stop_selected_dict.keys()
        # and divide it into parent_id and child_id with ':'.
        combined_id = next(iter(stop_selected_dict.keys()))
        parent_id, child_id = combined_id.split(":")

        #  Get and format the departure data.
        departures_data: list[dict] = TrafiklabAPI.get_data(parent_id)
        departures = TrafiklabAPI.format_all_departures(departures_data)

        for departure in departures:
            transport_type: str | None = departure.get("kind")
            time: str | None = departure.get("time")
            delay_mins: int | None = departure.get("delayMins")
            line: str | None = departure.get("line")
            destination: str | None = departure.get("destination")
            platform: str | None = departure.get("platform")
            train_number: str | None = departure.get("train_number")

            #  IF 'ALL' is selected, display departures for all transport_type
            #  otherwise, display only the departures for the selected
            #  transport_type
            if transport_type_selected == "all" or \
                transport_type_selected == transport_type:
                UI.container_departures_add_row(
                    transport_type,
                    time,
                    delay_mins,
                    line,
                    destination,
                    platform,
                    train_number
                )
        #  Restore TrafficManager.container_departures scroll y position
        TrafficManager.container_departures.scroll_to_y(scroll_y_position, 0)

    @staticmethod
    def incite_dropdown_stop_signal(timer: lv.timer_t):
        """incite_dropdown_stop_signal is a static method used by lv.timer_t
        that triggers departure updates every 60 seconds by changing the
        dropdown_stop_signal value."""
        Bindings.dropdown_stop_signal.set_int(
            1 - Bindings.dropdown_stop_signal.get_int()
    )
