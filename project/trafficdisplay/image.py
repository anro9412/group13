class Image:
    """
    Image is a static class that holds responsibility for image source
    filepaths to images which are stored on the LILYGO device. The image
    sources are used within Traffic Display by lv.image objects.

    Images that are currently used within Traffic Display:
    ```
        traffic_display_logo: str <-- can be found on the left side of the
            Traffic Display text as an icon.
    ```
    """
    traffic_display_logo: str = ""

    @staticmethod
    def init():
        """
        init is a static method that assigns all image source filepaths to
        their respective attributes within the class Image.
        """
        Image.traffic_display_logo = (
            "S:/trafficdisplay/fontsandimages/traffic_display_logo.bin"
        )
