import requests

from secrets import TRAFIKLAB_API_KEY


class TrafiklabAPI:
    """TrafiklabAPI is a static class that is responsible for loading
    departure and stop information data from Trafiklab using an API key.
    It also formats the data so it can be used by the TrafficManager class.

    Methods:
    ```
        get_data(stop_id)
        get_kind(transport_type)
        get_line(transport_type)
        get_platform(transport_type)
        clean_destination(value)
        format_departure(transport_type)
        format_all_departures(departures)
        _get_data_list()
    ```
    """
    @staticmethod
    def get_data(stop_id) -> list[dict]:
        """ get_data is a static method which fetches departure data
        from Trafiklab for the selected stop."""
        #  Create the url using the selected stop ID.
        url = "https://realtime-api.trafiklab.se/v1/departures/" + str(stop_id)
        #  request departure data from Trafiklab using the created API key.
        response = requests.get(url + "?key=" + TRAFIKLAB_API_KEY)

        try:
            #  Transform JSON response to a python dictionary.
            data = response.json()

            #  Returns a list of dictionaries for all departures.
            return data["departures"]

        finally:
            response.close()

    @staticmethod
    def get_kind(transport_type: dict) -> str:
        """get_kind is a static method that returns the
        transport_type (bus, train or ferry)."""

        #  Get transport_type from Trafiklab and change it to lowercase.
        kind = transport_type["route"]["transport_mode"].lower()

        #  Change 'boat' to 'ferry' to match the Traffic Display usage.
        if kind == "boat":
            kind = "ferry"
        return kind

    @staticmethod
    def get_line(transport_type: dict) -> str:
        """get_line is a static method which fetches line_number
        for bus or train name."""

        #  Get the route data from Trafiklab
        route = transport_type["route"]
        #  Get line number, and use "" IF it's missing.
        line = route.get("designation") or ""

        # Use shorter names for trains: 'Krös' instead of 'Krösatåg'
        # and 'Öst' instead of Öresundståg
        if TrafiklabAPI.get_kind(transport_type) == "train":
            name = route.get("name") or ""
            if "Krösatåg" in name:
                line = "Krös"
            elif "Karlskrona - Kristianstad - Malmö" in name:
                line = "Öst"

            #  Otherwise use the original route name
            else:
                line = name or line
        return str(line)

    @staticmethod
    def get_platform(transport_type: dict) -> "str | None":
        """get_platform is a static method that uses a dictionary containing
        information about a specific departure from Trafiklab
        and returns the platform designation corresponding to the key
        realtime_platform.
        IF realtime_platform is missing, use the scheduled_platform instead."""
        #  Get realtime_platform.
        platform = transport_type.get("realtime_platform")

        #  Use scheduled_platform if realtime_platform is missing.
        if not platform:
            platform = transport_type.get("scheduled_platform")

        #  Get the available platform number.
        if platform:
            return platform.get("designation")

        return None

    @staticmethod
    def clean_destination(value: "str | None") -> str:
        """Trim a destination and remove a duplicated phrase joined by a
        separator."""
        destination = (value or "").strip()
        # Test the recognized joiners and split only when both sides are identical.
        # This avoids altering legitimate destination names that contain punctuation.
        for separator in ("", " ", ", ", " - "):
            repeated_length = len(destination) - len(separator)
            if repeated_length > 0 and repeated_length % 2 == 0:
                half = repeated_length // 2
                first = destination[:half]
                middle = destination[half:half + len(separator)]
                second = destination[half + len(separator):]
                if middle == separator and first.strip() == second.strip():
                    return first.strip()
        return destination

    @staticmethod
    def format_departure(transport_type: dict) -> dict:
        """format_departure is a static method that uses a dictionary
        containing information about a specific departure from Trafiklab
        and creates a departure dictionary containing time in [hh:mm],
        line for bus or train name, platform, destination, transport_type
        using previously defined functions. It also checks for delays
        and converts them from seconds into minutes. It retrieves train_number
        if transport_type is train and returns the formatted departure so
        it matches the format used by the class TrafficManager."""

        route = transport_type["route"]

        departure = {
            "time": transport_type["scheduled"][11:16],
            "line": TrafiklabAPI.get_line(transport_type)
        }
        #  Get the platform from the transport_type dict and add it
        #  to the departure dict if it exists.
        platform = TrafiklabAPI.get_platform(transport_type)
        if platform:
            departure["platform"] = platform

        #  Get destination from the route dict and clean up potential
        # duplicates and add it to the departure dict.
        departure["destination"] = TrafiklabAPI.clean_destination(route.get("direction"))

        #  Get delay for transports in seconds or 0 if delay doesn't exist
        #  and assign it to variable delay.
        delay = transport_type.get("delay") or 0

        #  Convert delays of at least 60 seconds into minutes and add it to
        #  the departure dict.
        if delay >= 60:
            departure["delayMins"] = delay // 60

        #  Get the transport_type and add it to the departure dict.
        departure["kind"] = TrafiklabAPI.get_kind(transport_type)

        #  IF the selected transport_type is train
        if TrafiklabAPI.get_kind(transport_type) == "train":
            # Get the train number from the trip's technical_number.
            trip = transport_type.get("trip") or {}
            number = trip.get("technical_number")

            # Use the route designation, IF the train_number is missing.
            if not number:
                number = route.get("designation") or ""
            #  Change train_number from integer into string.
            departure["train_number"] = str(number)

        return departure

    @staticmethod
    def format_all_departures(departures: list) -> list:
        """format_all_departures is a static method that takes a list
        of departures from Trafiklab and iterates through
        each departure. It checks if the departure is not canceled
        and that the transport_type is of bus, train or ferry. It then uses
        format_departure() to format each departure and adds it to a new list,
        then returns the formatted list."""

        result = []

        #  FOR departure in departures list
        for transport_type in departures:
            #  IF departure is not canceled
            if not transport_type.get("canceled"):
                #  Get departure transport type
                kind = TrafiklabAPI.get_kind(transport_type)

                #  IF transport type is bus, train or ferry
                #  format the departure to work with the TrafficManager class
                #  and add it to the result list.
                if kind == "bus" or kind == "train" or kind == "ferry":
                    departure = TrafiklabAPI.format_departure(transport_type)
                    result.append(departure)

        return result

    @staticmethod
    def _get_data_list():
        """_get_data_list is a static method intended for internal use.
        It gets a list of stops from Trafiklab and iterates through each
        stop to check its position using latitude and longitude coordinates,
        in order to identify stops located within a specific area in
        Karlskrona. It also controls that the stop_groups are of type
        RIKSHALLPLATS. When a match is found, it prints the information about
        the stop_groups. Finally it returns the list of stops and closes the
        response from Trafiklab.

        _get_data_list() was used when constructing the factory
        traffic_stops_settings (Settings.traffic_stops_dict), which is used
        within Traffic Display.
        """

        url = "https://realtime-api.trafiklab.se/v1/stops/list"
        response = requests.get(url + "?key=" + TRAFIKLAB_API_KEY)

        try:
            data_list = response.json()
            #  Go through each stop_group from Trafiklab.
            for area in data_list["stop_groups"]:
                # Start searching from the first stop until the match is found.
                found = False
                index = 0

                while not found and index < len(area["stops"]):
                    stop = area["stops"][index]
                    #  Check longitude, latitude and stop_groups
                    if 56.146381 < stop["lat"] < 56.230882 and \
                            15.559490 < stop["lon"] < 15.693203 and \
                            area["area_type"] == "RIKSHALLPLATS":
                        #  Print the matching stop group.
                        print(area, "\n\n")
                        found = True

                    index = index + 1

            return data_list

        finally:
            response.close()
